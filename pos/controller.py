# controller.py
import hashlib
from datetime import *
from pos.product import Product
from pos.sale_line_item import SaleLineItem
from pos.sale import Sale
from pos.sale_line_item import SaleLineItem
from pos.dao.product_dao_json import ProductDAO
from pos.dao.sale_dao_pickle import SaleDAO
from pos.configuration import Configuration
from pos.exception.invalid_login_exception import InvalidLoginException
from pos.exception.duplicate_login_exception import DuplicateLoginException
from pos.exception.invalid_logout_exception import InvalidLogoutException
from pos.exception.illegal_access_exception import IllegalAccessException
from pos.exception.illegal_operation_exception import IllegalOperationException
from pos.exception.no_current_sale_exception import NoCurrentSaleException
from pos.exception.invalid_product_exception import InvalidProductException

class Controller:

	"""
	Receives:
		Nothing
	Function:
		Initializes the variables used throughout the program
	Returns:
		Nothing
	"""
	def __init__(self):
		config = Configuration()
		self.autosave = config.autosave
		self.usernames = []
		self.passwords = []
		with open(config.users_file, 'r') as file:
			for line in file.readlines():
				line_list = line.strip().split(',')
				self.usernames.append(line_list[0])
				self.passwords.append(line_list[1])
				continue
			#file.close()
		
		'''
		self.username = "user"
		self.username2 = "ali"
		self.username3 = "kala"
		self.password = "8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92"
		self.password2 = "6394ffec21517605c1b426d43e6fa7eb0cff606ded9c2956821c2c36bfee2810"
		'''
		self.logged_in = False
		self.product_dao = ProductDAO()
		self.sale_dao = SaleDAO()

		self.cur_item_id = 0

	#Login Functions

	"""
	Receives:
		user = inputted username | string
		pwd = inputted password | string
	Function:
		Checks if inputted username and password are correct/if they are correct sets 
		logged_in to true
	Returns:
		False if the username and/or password are incorrce
		True if the username and passoword are both correct
	"""
	def login(self, user, pwd):
		if self.logged_in: raise DuplicateLoginException
		password_hash = self.get_password_hash(pwd)
		for username, password in zip(self.usernames, self.passwords):
			if username == user and password == password_hash:
				self.logged_in = True
				return True
			continue
		raise InvalidLoginException

	"""
	Receives:
		Nothing
	Function:
		To loggout the user so that the other functions can no longer be accessed/sets 
		logged_in to false if not already logged in
	Returns:
		False if not already logged in
		True if logged in and successfully loggod out
	"""
	def logout(self):
		if not self.logged_in: raise InvalidLogoutException
		else:
			self.logged_in = False
			return True

	#Helper functions

	"""
	Receives:
		Nothing
	Function:
		Checks if the user is logged in
	Returns:
		None if not logged in
		True if logged in
	"""
	def check_login(self):
		if not self.logged_in: return None
		return True
	
	""" New File Here """
	def get_password_hash(self, password):
		encoded_password = password.encode('utf-8')
		hash_object = hashlib.sha256(encoded_password)
		hex_dig = hash_object.hexdigest()
		return hex_dig

	#Product Functions
 
	def search_product(self, id):
		if not self.check_login(): raise IllegalAccessException
		return self.product_dao.search_product(id)

	def create_product(self, id, name, price):
		if not self.check_login(): raise IllegalAccessException
		new_product = Product(id, name, price)
		product = self.product_dao.create_product(new_product)
		if product is None:
			raise IllegalOperationException
		else:
			return product

	def retrieve_products(self, keyword):
		if not self.check_login(): raise IllegalAccessException
		return self.product_dao.retrieve_products(keyword)
	
	def update_product(self, search_id, new_id, new_name, new_price): #(self, search_id, new_id = None, new_name = None, new_price = None):
		'''Still need more info. Do we need the default values?'''
		if not self.check_login(): raise IllegalAccessException
		new_product = Product(new_id, new_name, new_price)
		return self.product_dao.update_product(search_id, new_product)

	def	delete_product(self, id):
		if not self.check_login(): raise IllegalAccessException
		return self.product_dao.delete_product(id)

	def list_products(self):
		if not self.check_login(): raise IllegalAccessException
		return self.product_dao.list_products()
	
	#Sale Functions --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
	
	def add_sale(self, sale:Sale):
		self.sale_dao.sales.append(sale)
	
	def search_sale(self, index):
		if not self.check_login(): raise IllegalAccessException
		return self.sale_dao.search_sale(index)
	
	def list_sales(self):
		if not self.check_login(): raise IllegalAccessException
		return self.sale_dao.list_sales()
	
	def initiate_sale(self):
		if not self.check_login(): raise IllegalAccessException
		return self.sale_dao.initiate_sale()

	def cancel_current_sale(self):
		if not self.check_login(): raise IllegalAccessException
		return self.sale_dao.cancel_current_sale()

	def get_current_sale(self):
		if not self.check_login(): raise IllegalAccessException
		return self.sale_dao.current_sale
	
	def get_number_sales(self):
		if not self.check_login(): raise IllegalAccessException
		return self.sale_dao.cur_sale_id
	
	def print_sale_receipt(self):
		if not self.check_login(): raise IllegalAccessException
		current = self.get_current_sale()
		last = self.sale_dao.last_finished_sale
		if current is not None:
			if current.get_number_sale_line_items() == 0:
				return None
			for item in self.sale_dao.last_finished_sale.sale_items:
				product = self.search_product(item.upc)
				item.product_name = product.name if product else f"Product {item.upc}"

			print(self.sale_dao.last_finished_sale.get_sale_receipt())
			return
		if last is not None:
			if last.get_number_sale_line_items() == 0: 
				return None
			for item in self.sale_dao.last_finished_sale.sale_items:
				product = self.search_product(item.upc)
				item.product_name = product.name if product else f"Product {item.upc}"

			print(self.sale_dao.last_finished_sale.get_sale_receipt())
			return
		raise NoCurrentSaleException

	def finish_current_sale(self):
		if not self.check_login(): raise IllegalAccessException
		if self.get_current_sale() is None: raise NoCurrentSaleException
		if self.get_current_sale().get_number_sale_line_items() == 0: raise IllegalOperationException
		finished_sale = self.sale_dao.finish_current_sale()
		self.print_sale_receipt()
		return finished_sale

	# Sale Line Functions

	"""
	Receives:
		Amount = the quantity of the product | int
		Code = unique id of a product | string
	Function:
		Adds a new sale_line_item to the list in both the controller and current sale
	Returns:
		None if not logged in | there isn't a current sale | if the product doesn't exist
		The sale_line_item
	"""
	def add_new_sale_line_item(self, amount, code):
		if not self.check_login(): raise IllegalAccessException
		if self.get_current_sale() is None: raise NoCurrentSaleException
		product = self.search_product(code)
		if product is None: raise InvalidProductException
		self.cur_item_id = self.cur_item_id + 1
		item = SaleLineItem(self.cur_item_id, amount, product.price, code)
		return self.sale_dao.add_sale_line_item(item)

	"""
	Receives:
		qty = quantity of the product | int
		price = price of product | float
		id = unique id of product | string
	Function:
		Creates a new sale_line_item with the given variables
	Returns:
		None if not logged in | there isn't a current sale
		The new sale_line_item
	"""
	def create_sale_line_item(self, qty, price, id):
		if not self.check_login():
			raise IllegalAccessException
		if self.get_current_sale is None:
			raise NoCurrentSaleException

		self.cur_item_id = self.cur_item_id + 1
		item = SaleLineItem(self.cur_item_id, qty, price, id)
		self.sale_line_items.append(item)
		return item
	
	"""
	Receives:
		index = search index | int
	Function:
		Searches for a sale_line_item based on its index in the list
	Returns:
		None if not logged in | there isn't a current sale | index out of bounds
		The item
	"""
	def search_sale_line_item(self, index):
		if not self.check_login():
			raise IllegalAccessException
		if self.get_current_sale is None:
			raise NoCurrentSaleException

		if index-1 >= len(self.sale_line_items):
			return None
		return self.sale_line_items[index-1]
	
	"""
	Receives:
		index = search index | int
	Function:
		Prints the searched item's quantity, price, subtotal, and name
	Returns:
		None if not logged in | there isn't a current sale | there are no sale_line_item's
			| if the product doesn't exist
		The printed item
	"""
	def print_sale_line_item(self, index):
		if not self.check_login():
			raise IllegalAccessException
		if self.get_current_sale is None:
			raise NoCurrentSaleException

		if self.get_current_sale().get_number_sale_line_items() == 0:
			return None # Why shouldn't this raise IllegalOperationException? There's nothing in controller_test() testing for this.
		item = self.sale_line_items[index - 1]
		product = self.search_product(item.upc)
		if product is None:
			return None
		name = product.name
		qty = f"{item.quantity:.2f}"
		unit = f"{item.price:.2f}"
		subtotal = f"{item.quantity * item.price:.2f}"
		line = f"{name:<30} - {qty:>6} x {unit:>6} - {subtotal:>6}\n"
		return line
	
	"""
	Receives:
		Nothing
	Function:
		Print out all the items in the list
	Returns:
		None if not logged in | there isn't a current sale | there are no sale_line_item's
		The list of strings of the sale_line_item's
	"""
	def print_sale_line_items(self):
		if not self.check_login():
			raise IllegalAccessException
		if self.get_current_sale is None:
			raise NoCurrentSaleException

		if self.get_current_sale().get_number_sale_line_items() == 0:
			return None # Why shouldn't this raise IllegalOperationException? There's nothing in controller_test() testing for this.
		output = ""
		for line_code in range(1, len(self.sale_line_items) + 1):
			line = self.print_sale_line_item(line_code)
			if line is not None:
				output += line

		return output	