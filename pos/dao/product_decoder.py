import json
from pos.product import Product

class ProductDecoder(json.JSONDecoder):
    # Initialize the base JSONDecoder, but override its object_hook
    # so that every decoded JSON object passes through our custom hook.
    def __init__(self, *args, **kwargs):
        super().__init__(object_hook=self.object_hook, *args, **kwargs)
        return
    
    def object_hook(self, obj):
        """
        Intercepts every JSON
        """
        if obj.get("__type__") == "Product":
            # Rebuild a Product instance using the stored fields
            return Product(id = obj["id"], name = obj["name"], price = obj["price"])
        # For all other objects, return them unchanged
        return obj