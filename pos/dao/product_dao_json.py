import json
import product_dao
from product_encoder import ProductEncoder
from product_decoder import ProductDecoder
from pos.product import Product
from pos.configuration import Configuration
from pos.exception.illegal_operation_exception import IllegalOperationException

class ProductDAO:
    def __init__(self) -> None:
        self.products:list[Product] = []
        config = Configuration()
        self.autosave = config.autosave
        self.savefile = config.products_file
        return
    
    ### Helper Methods
    
    def search_product(self, key):
        for product in self.products:
            if product.id == key: return product
        raise IllegalOperationException
    
    def id_exists(self, id):
        return bool([p for p in self.products if p.id == id])
    
    ### CRUD
    
    def create_product(self, product:Product):
        if self.id_exists(id): raise IllegalOperationException
        self.products.append(product)
        return bool(True)
    
    def retrieve_products(self, search_string):
        return [p for p in self.products if search_string in p.name]
    
    def update_product(self, key, product:Product):
        updated_product = self.search_product(key)
        if product.id != updated_product.id and self.id_exists(product.id): raise IllegalOperationException
        updated_product.id = product.id
        updated_product.name = product.name
        updated_product.price = product.price
        return bool(True)

    def delete_product(self, key):
        product = self.search_product(key)
        self.products.remove(product)
        return bool(True)
    
    ### Derivative Methods
    
    def list_products(self):
        return self.products


#Ignore this.
'''
class ProductDAOJSON:
    def __init__(self):
        self.products = []
        self.filename = "products.json"
        try:
            with open(self.filename, 'r') as file:
                self.products = json.load(file, cls=ProductDecoder)
                #file.close()
        except Exception as e:
            print(e) # For testing only.
            self.products = []
        return
    
    def create_product(self):
        #code
        with open(self.filename, 'w') as file:
            file.write(json.dumps(file, cls=ProductEncoder))
            #file.close()
        #code
        pass

    def retrieve_product(self):
        pass

    def update_product(self):
        pass

    def delete_product(self):
        pass
'''