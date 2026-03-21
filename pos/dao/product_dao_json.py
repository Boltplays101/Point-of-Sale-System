import json
import product_dao
from product_encoder import ProductEncoder
from product_decoder import ProductDecoder

class ProductDAOJSON:
	def __init__(self):
		pass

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