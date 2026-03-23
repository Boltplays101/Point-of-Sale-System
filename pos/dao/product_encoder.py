import json
from pos.product import Product

class ProductEncoder(json.JSONEncoder):
	def default(self, obj):
		if isinstance(obj, Product): return {"__type__": "Product", "id": obj.id, "name": obj.name, "price": obj.price}
		return super().default(obj)