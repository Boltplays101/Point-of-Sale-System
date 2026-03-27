import json
from pos.product import Product

class ProductEncoder(json.JSONEncoder):
	# Custom JSON encoder that knows how to serialize Product objects.
	def default(self, obj):
		# If the object is a Product instance, convert it to a serializable dict.
		if isinstance(obj, Product): return {"__type__": "Product", "id": obj.id, "name": obj.name, "price": obj.price}
		# For all other types, fall back to the parent class implementation.
		return super().default(obj)