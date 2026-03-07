# controller.py
import product
class Controller:

	def __init__(self):
		self.username = "user"
		self.password = "pos2026"

		self.logged_in = False

		self.products = []

	def login(self, user, pwd):
		if self.logged_in:
			#add possible string to print
			return

		if user == self.username and pwd == self.password:
			self.logged_in = True
			print("Successful Login")
		else:
			print("Incorrect username or password")

	def logout(self):
		if not self.logged_in:
			print("not logged in")
		else:
			self.logged_in = False
			print("Logout successful")

	def create_product(self, id, name, price):
		if not self.logged_in:
			print("Not logged in")
			return None
		for p in self.products:
			if p.id == id:
				print("Cannot have two products with the same id")
				return None

		new_product = product.Product(id, name, price)
		self.products.append(new_product)
		return new_product
	
	def search_product(self, id):
		for p in self.products:
			if p.id == id:
				return p
		return None
	
	def retrieve_products(self, name):
		if not self.logged_in:
			return None
		
		retrieved_products = []
		for p in self.products:
			if p.name == name:
				self.retrieve_products.append(p)
			
		return retrieved_products
	
