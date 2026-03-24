import json
import pos.dao.product_dao
from pos.dao.product_encoder import ProductEncoder
from pos.dao.product_decoder import ProductDecoder
from pos.product import Product
from pos.configuration import Configuration
from pos.exception.illegal_operation_exception import IllegalOperationException

class ProductDAO:
    def __init__(self) -> None:
        self.products:list[Product] = []
        config = Configuration()
        self.autosave = config.autosave
        self.savefile = config.products_file
        try:
            with open(self.savefile, 'r') as file:
                self.products = json.loads(file.read(), cls=ProductDecoder)
            #file.close()
        except Exception as e:
            #print(e)
            self.products = []
        return
    
    ### Helper Methods
    
    def search_product(self, key):
        for p in self.products:
            if p.id == key:
                return p
        return None
        # raise IllegalOperationException("Product not found")
    
    def id_exists(self, id):
        return any(p.id == id for p in self.products)
    
    ### CRUD
    
    def create_product(self, product:Product):
        if self.id_exists(product.id): return None
        self.products.append(product)
        with open(self.savefile, "w") as file: file.write(json.dumps(self.products, cls=ProductEncoder))
        return product
    
    def retrieve_products(self, name):
        return [p for p in self.products if name in p.name]
    
    def update_product(self, key, product:Product):
        updated_product = self.search_product(key)
        if product.id != updated_product.id and self.id_exists(product.id): raise IllegalOperationException
        updated_product.id = product.id
        updated_product.name = product.name
        updated_product.price = product.price
        with open(self.savefile, "w") as file: file.write(json.dumps(self.products, cls=ProductEncoder))
        return True

    def delete_product(self, key):
        if not self.products:
            raise IllegalOperationException
        product = self.search_product(key)
        if product is None:
            return False  # or raise an exception

        self.products.remove(product)

        with open(self.savefile, "w") as file:
            file.write(json.dumps(self.products, cls=ProductEncoder))

        return True
    
    ### Derivative Methods
    
    def list_products(self):
        return self.products
