# controller.py
import hashlib
from datetime import *
from pos.product import Product
from pos.sale_line_item import SaleLineItem
from pos.sale import Sale
from pos.sale_line_item import SaleLineItem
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
		self.username = "user"
		self.username2 = "ali"
		self.username3 = "kala"

		self.password = "8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92"
		self.password2 = "6394ffec21517605c1b426d43e6fa7eb0cff606ded9c2956821c2c36bfee2810"

		self.logged_in = False

		self.products = []
		self.sales = []
		self.sale_line_items = []

		self.current_sale = None
		self.last_finished_sale = None
		self.cur_sale_id = 0

		self.cur_item_id = 0

		self.autosave = False

	#Login Functions
	def get_password_hash(self, password):
		'''Stole this from Lab 9.'''
		encoded_password = password.encode('utf-8')
		hash_object = hashlib.sha256(encoded_password)
		hex_dig = hash_object.hexdigest()
		return hex_dig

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
		if self.logged_in:
			raise DuplicateLoginException

		password_hash = self.get_password_hash(pwd)
		if (user == self.username and password_hash == self.password) or (user == self.username2 and password_hash == self.password2):
			self.logged_in = True
			return True
		else:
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
		if not self.logged_in:
			raise InvalidLogoutException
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
		if not self.logged_in:
			return None
		return True
	
	"""
	Receives:
		id = unique id | string
	Function:
		Check if an id is already being used for a product
	Returns:
		True if its already being used
		False if not in use
	"""
	def id_exists(self, id):
		for p in self.products:
			if p.id == id:
				return True
		return False
	
	""" New File Here """
	def get_password_hash(self, password):
		encoded_password = password.encode('utf-8')
		hash_object = hashlib.sha256(encoded_password)
		hex_dig = hash_object.hexdigest()
		return hex_dig

	
	#Product Functions
	
	"""
	Receives:
		id= unique id of a product | string
	Function:
		To search for the product with the unique id
	Returns:
		The product if it is found
		None if no product is found with the id
	"""
	def search_product(self, id):
		for p in self.products:
			if p.id == id:
				return p
		raise IllegalAccessException

	"""
	Receives:
		id = unique id | string
		name = name of product | string
		price = price of product | float
	Function:
		To create a Product object with the inputted variables
	Returns:
		None if not logged in | id already exists
		The new product if successfully created
	"""
	def create_product(self, id, name, price):
		if not self.check_login():
			raise IllegalAccessException
		if self.id_exists(id):
			raise IllegalOperationException

		new_product = Product(id, name, price)
		self.products.append(new_product)
		return new_product
	
	"""
	Receives:
		keyword = keyword used to search for a product | string
	Function:
		Retrieves a product based off of the key word
	Returns:
		None if not logged in
		The product if the keyword is found in the name of a product
	"""
	def retrieve_products(self, keyword):
		if not self.check_login():
			raise IllegalAccessException

		return [p for p in self.products if keyword in p.name]
	
	"""
	Receives:
		search_id = unique id that already exists | string
		new_id = unique id | string
		new_name = name of product | string
		new_price = price of product | float
	Function:
		Updates an existing product with the new information provided
	Returns:
		None if not logged in | id already exists | product doesn't exist
		Updated product if successfully updated
	"""
	def update_product(self, search_id, new_id = None, new_name = None, new_price = None):
		if not self.check_login():
			raise IllegalAccessException
		product = self.search_product(search_id)
		if product is None:
			raise IllegalOperationException
		if new_id is not None and new_id != product.id:
			if self.id_exists(new_id):
				raise IllegalOperationException

		if new_id is not None:
			product.id = new_id
		if new_name is not None:
			product.name = new_name
		if new_price is not None:
			product.price = new_price

		return product
	
	"""
	Receives:
		id = unique id | string
	Function:
		Delete's an existing product
	Returns:
		None if not logged in | product doesn't exist
		The deleted product
	"""
	def	delete_product(self, id):
		if not self.check_login():
			raise IllegalAccessException
		product = self.search_product(id)
		if product is None:
			raise IllegalOperationException

		self.products.remove(product)
		return product
	
	"""
	Receives:
		Nothing	
	Function:
		Returns the list of products
	Returns:
		None if not logged in
		The list of products
	"""
	def list_products(self):
		if not self.check_login():
			raise IllegalAccessException

		return self.products
	
	#Sale Functions
	
	"""
	Receives:
		sale = an existing sale | Sale
	Function:
		Adds sale to the list of sale's
	Returns:
		Nothing
	"""
	def add_sale(self, sale):
		self.sales.append(sale)
	
	"""
	Receives:
		index = search index  
	Function:
		Finds the sale at the given index in the list and returns it
	Returns:
		None if not logged in | index is out of bounds
		The sale at the given index
	"""
	def search_sale(self, index):
		if not self.check_login():
			raise IllegalAccessException

		if index-1 >= len(self.sales):
			return None
		return self.sales[index-1]
	
	"""
	Receives:
		Nothing
	Function:
		Return the list of sales
	Returns:
		None if not logged in
		The list of sale
	"""
	def list_sales(self):
		if not self.check_login():
			raise IllegalAccessException

		return self.sales
	
	"""
	Receives:
		Nothing
	Function:
		Initiates a sale in the variable current_sale
	Returns:
		None if not logged in
		False if a sale already exists
		True if it successfull initiates a sale
	"""
	def initiate_sale(self):
		if not self.check_login():
			raise IllegalAccessException
		if self.current_sale is not None:
			raise IllegalOperationException

		self.current_sale = Sale(None, None, 0.00, 0.00, 0.00, 0.00)
		return True

	"""
	Receives:
		Nothing
	Function:
		Cancels the current sale
	Returns:
		None if not logged in
		False if there isn't a current sale
		True if it successfully cancels the sale
	"""
	def cancel_current_sale(self):
		if not self.check_login():
			raise IllegalAccessException
		if self.current_sale is None:
			raise NoCurrentSaleException

		self.current_sale = None

	"""
	Receives:
		Nothing
	Function:
		Return the current sale
	Returns:
		None if not logged in
		Current sale
	"""
	def get_current_sale(self):
		if not self.check_login():
			raise IllegalAccessException

		return self.current_sale
	
	"""
	Receives:
		Nothing
	Function:
		Returns the number of sales
	Returns:
		None if not logged in
		The number of sales
	"""
	def get_number_sales(self):
		if not self.check_login():
			raise IllegalAccessException

		return self.cur_sale_id
	
	"""
	Receives:
		Nothing
	Function:
		Prints the sale receipt from the Sale class
	Returns:
		None if not logged in | there isn't a current sale | there are no sale_line_item's 
			| no previous sale
	"""
	def print_sale_receipt(self):
		if not self.check_login():
			raise IllegalAccessException
		if self.current_sale is None:
			raise NoCurrentSaleException

		if self.get_current_sale().get_number_sale_line_items() == 0:
			return None
		if self.last_finished_sale is None:
			return None

		print(self.last_finished_sale.get_sale_receipt())

	"""
	Receives:
		Nothing
	Function:
		Finish the current sale: sets the current sale none, sets the prevous sale to this sale,
		calls print_sale_receipt and returns the finished sale
	Returns:
		None if not logged in  there isn't a current sale | there are no sale_line_item's
		The finished sale
	"""
	def finish_current_sale(self):
		if not self.check_login():
			raise IllegalAccessException
		if self.current_sale is None:
			raise NoCurrentSaleException
		if self.get_current_sale().get_number_sale_line_items() == 0:
			raise IllegalOperationException
		
		finished_sale = self.current_sale
		self.current_sale = None
		self.cur_sale_id = self.cur_sale_id + 1
		finished_sale.id = self.cur_sale_id

		finished_sale.controller = self

		self.last_finished_sale = finished_sale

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
		if not self.check_login():
			raise IllegalAccessException
		if self.current_sale is None:
			raise NoCurrentSaleException
		product = self.search_product(code)
		if product is None:
			raise InvalidProductException

		self.cur_item_id = self.cur_item_id + 1
		item = SaleLineItem(self.cur_item_id, amount, product.price, code)
		self.sale_line_items.append(item)
		return self.current_sale.add_item(amount, product)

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
		if self.current_sale is None:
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
		if self.current_sale is None:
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
		if self.current_sale is None:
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
		if self.current_sale is None:
			raise NoCurrentSaleException

		if self.get_current_sale().get_number_sale_line_items() == 0:
			return None # Why shouldn't this raise IllegalOperationException? There's nothing in controller_test() testing for this.
		output = ""
		for line_code in range(1, len(self.sale_line_items) + 1):
			line = self.print_sale_line_item(line_code)
			if line is not None:
				output += line

		return output
	


		
		
			
		

		
	

	