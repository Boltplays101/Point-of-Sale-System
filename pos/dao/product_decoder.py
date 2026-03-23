import json
from pos.product import Product

class ProductDecoder(json.JSONDecoder):
    def __init__(self, *args, **kwargs):
        super().__init__(object_hook=self.object_hook, *args, **kwargs)
        return
    
    def object_hook(self, obj):
        if obj.get("__type__") == "Product":
            return Product(id = obj["id"], name = obj["name"], price = obj["Price"])
        return obj