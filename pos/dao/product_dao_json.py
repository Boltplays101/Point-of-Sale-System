import json
import os
from pos.dao.product_encoder import ProductEncoder
from pos.dao.product_decoder import ProductDecoder
from pos.product import Product
from pos.configuration import Configuration
from pos.exception.illegal_operation_exception import IllegalOperationException

class ProductDAO:
    def __init__(self) -> None:
        self.products: list[Product] = []
        config = Configuration()

        self.autosave = config.autosave
        self.savefile = config.products_file
        
        self._load()

    def _load(self):
        if not os.path.exists(self.savefile):
            self.products = []
            return
        
        try:
            with open(self.savefile, "r") as file:
                self.products = json.loads(file.read(), cls=ProductDecoder)
        except Exception:
            self.products = []

    def _save(self):
        if not self.autosave:
            return

        temp_file = self.savefile + ".tmp"

        with open(temp_file, "w") as file:
            file.write(json.dumps(self.products, cls=ProductEncoder))

        os.replace(temp_file, self.savefile)

    ### Helper Methods
    
    def search_product(self, key):
        return next((p for p in self.products if p.id == key), None)
    
    def id_exists(self, id):
        return any(p.id == id for p in self.products)
    
    ### CRUD
    
    def create_product(self, product:Product):
        if self.id_exists(product.id): return None
        self.products.append(product)
        self._save()
        return product
    
    def retrieve_products(self, name):
        return [p for p in self.products if name in p.name]
    
    def update_product(self, key, product):
        if not self.products: raise IllegalOperationException
        updated_product = self.search_product(key)
        if product.id != updated_product.id and self.id_exists(product.id): raise IllegalOperationException

        updated_product.id = product.id
        updated_product.name = product.name
        updated_product.price = product.price
        
        self._save()
        return True

    def delete_product(self, key):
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
        return self.products
