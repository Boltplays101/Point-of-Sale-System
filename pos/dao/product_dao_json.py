import json
import os
from pos.dao.product_encoder import ProductEncoder
from pos.dao.product_decoder import ProductDecoder
from pos.product import Product
from pos.configuration import Configuration
from pos.exception.illegal_operation_exception import IllegalOperationException

class ProductDAO:
    """
    Data Access Object responsible for loading, storing, and mutating Product
    instances. Persistence is JSON‑based and controlled by Configuration.
    """

    def __init__(self) -> None:
        # In‑memory product list (authoritative state during runtime)
        self.products: list[Product] = []

        # Load configuration (autosave flag + file path)
        config = Configuration()
        self.autosave = config.autosave
        self.savefile = config.products_file

        # Attempt to load persisted products
        self._load()

    def _load(self):
        """
        Load product data from disk if the save file exists.
        Falls back to an empty list on any read/parse failure.
        """
        if not os.path.exists(self.savefile):
            self.products = []
            return
        
        try:
            with open(self.savefile, "r") as file:
                # ProductDecoder reconstructs Product objects from JSON
                self.products = json.loads(file.read(), cls=ProductDecoder)
        except Exception:
            # Corrupted or unreadable file → reset to empty
            self.products = []

    def _save(self):
        """
        Persist the current product list to disk if autosave is enabled.
        Uses a temp file + atomic replace to avoid partial writes.
        """
        if not self.autosave:
            return

        temp_file = self.savefile + ".tmp"

        with open(temp_file, "w") as file:
            file.write(json.dumps(self.products, cls=ProductEncoder))

        # Atomic replacement ensures no corrupted half‑written file
        os.replace(temp_file, self.savefile)

    # Helper Methods
    
    def search_product(self, key):
        """
        Return the product with the given ID, or None if not found.
        """
        return next((p for p in self.products if p.id == key), None)
    
    def id_exists(self, id):
        """
        Check whether a product with the given ID already exists.
        """
        return any(p.id == id for p in self.products)
    
    # CRUD
    
    def create_product(self, product:Product):
        """
        Insert a new product if its ID is unique.
        Returns the product on success, or None if the ID already exists.
        """
        if self.id_exists(product.id): return None
        self.products.append(product)
        self._save()
        return product
    
    def retrieve_products(self, name):
        """
        Return all products whose name contains the given substring.
        Case sensitivity is determined by the Product.name implementation.
        """
        return [p for p in self.products if name in p.name]
    
    def update_product(self, key, product):
        """
        Update an existing product identified by `key`.
        - Raises IllegalOperationException if the list is empty.
        - Raises IllegalOperationException if attempting to change the ID
          to one that already exists.
        """
        if not self.products: raise IllegalOperationException
        updated_product = self.search_product(key)

        # If changing ID, ensure the new ID is not already taken
        if product.id != updated_product.id and self.id_exists(product.id): raise IllegalOperationException

        # Apply updates in place
        updated_product.id = product.id
        updated_product.name = product.name
        updated_product.price = product.price
        
        self._save()
        return True

    def delete_product(self, key):
        """
        Remove a product by ID.
        - Raises IllegalOperationException if the list is empty.
        - Returns False if the product does not exist.
        """
        if not self.products:
            raise IllegalOperationException
        product = self.search_product(key)
        if product is None:
            return False  # or raise an exception

        self.products.remove(product)

        self._save()
        return True
    
    ### Derivative Methods
    
    def list_products(self):
        """
        Return the full list of products.
        """
        return self.products
