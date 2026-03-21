import json
import product_dao
from product_encoder import ProductEncoder
from product_decoder import ProductDecoder
from pos.product import Product
from pos.configuration import Configuration
from pos.exception.illegal_operation_exception import IllegalOperationException

class ProductDAOJSON:
    def __init__(self) -> None:
        self.products:list[Product] = []
        config = Configuration()
        self.autosave = config.autosave
        return
    
    def search_product(self, id):
        for product in self.products:
            if product.id == id: return product
        raise IllegalOperationException
    
    def id_exists(self, id) -> bool:
        return bool([p for p in self.products if p.id == id])
    
    def create_product(self, id, name, price) -> Product:
        if self.id_exists(id): raise IllegalOperationException
        new_product = Product(id, name, price)
        self.products.append(new_product)
        return new_product
    
    def retrieve_products(self, name) -> list[Product]:
        return [p for p in self.products if name in p.name]
    
    def update_product(self, old_id, new_id, new_name, new_price):
        if old_id != new_id and self.id_exists(new_id): raise IllegalOperationException
        product = self.search_product(old_id)
        product.id = new_id
        product.name = new_name
        product.price = new_price
        return product

    def delete_product(self, id) -> Product:
        product = self.search_product(id)
        self.products.remove(product)
        return product
    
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