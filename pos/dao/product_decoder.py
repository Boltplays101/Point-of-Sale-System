import json
from pos.product import Product

class ProductDecoder(json.JSONDecoder):
    def __init__(self, *args, **kwargs):
        super().__init__(object_hook=self.object_hook, *args, **kwargs)
        return
    
    def object_hook(self, dct):
        if '__type__' in dct and dct['__type__'] == 'Car': return Product(dct['id'], dct['name'], dct['price'])
        return dct