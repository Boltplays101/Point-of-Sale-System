# controller.py
import hashlib
from decimal import Decimal, ROUND_DOWN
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
    High‑level façade for the POS system.
    Handles authentication, product operations, sale operations, and delegates
    persistence to DAOs. Enforces access control and business rules.
    """

	def __init__(self):
		"""
        Initialize controller state:
        - Load configuration (autosave, file paths)
        - Load user credentials from file
        - Instantiate DAOs for products and sales
        - Track login state
        """
		config = Configuration()
		self.autosave = config.autosave

		# Load username/password hashes from file

		self.usernames = []
		self.passwords = []
		with open(config.users_file, 'r') as file:
			for line in file.readlines():
				line_list = line.strip().split(',')
				self.usernames.append(line_list[0])
				self.passwords.append(line_list[1])
				continue

		self.logged_in = False
		self.product_dao = ProductDAO()
		self.sale_dao = SaleDAO()

	#Login Functions
	
	def login(self, user, pwd):
		"""
		Validate username/password.
		- Prevents logging in twice
		- Passwords stored as SHA‑256 hashes
		- Raises InvalidLoginException on failure
		"""
		if self.logged_in: raise DuplicateLoginException
		password_hash = self.get_password_hash(pwd)
		for username, password in zip(self.usernames, self.passwords):
			if username == user and password == password_hash:
				self.logged_in = True
				return True
			continue
		raise InvalidLoginException

	def logout(self):
		"""
        Log out the current user.
        Raises InvalidLogoutException if no user is logged in.
        """
		if not self.logged_in: raise InvalidLogoutException
		else:
			self.logged_in = False
			return True

	#Helper functions

	def check_login(self):
		"""
        Return True if logged in, otherwise None.
        Many controller methods use this to enforce access control.
        """
		if not self.logged_in: return None
		return True
	
	def get_password_hash(self, password):
		"""
        Hash a plaintext password using SHA‑256.
        """
		encoded_password = password.encode('utf-8')
		hash_object = hashlib.sha256(encoded_password)
		hex_dig = hash_object.hexdigest()
		return hex_dig
	
	def trunc2(self, x: Decimal) -> Decimal:
		"""
        Truncate a Decimal to 2 decimal places (no rounding up).
        Used for monetary formatting.
        """
		return x.quantize(Decimal("0.00"), rounding=ROUND_DOWN)

	#Product Functions
 
	def search_product(self, id):
		"""
        Look up a product by UPC.
        Requires login.
        """
		if not self.check_login(): raise IllegalAccessException
		return self.product_dao.search_product(id)

	def create_product(self, id, name, price):
		"""
        Create a new product.
        Raises IllegalOperationException if DAO rejects creation.
        """
		if not self.check_login(): raise IllegalAccessException

		new_product = Product(id, name, price)
		product = self.product_dao.create_product(new_product)

		if product is None:
			raise IllegalOperationException
		
		return product

	def retrieve_products(self, keyword):
		"""
        Search for products by keyword.
        """
		if not self.check_login(): raise IllegalAccessException
		return self.product_dao.retrieve_products(keyword)
	
	def update_product(self, search_id, new_id, new_name, new_price):
		"""
        Update an existing product.
        Raises IllegalOperationException if update fails.
        """
		if not self.check_login(): raise IllegalAccessException
		new_product = Product(new_id, new_name, new_price)
		updated = self.product_dao.update_product(search_id, new_product)
		if not updated:
			raise IllegalOperationException
		return updated

	def	delete_product(self, id):
		"""
        Delete a product by UPC.
        """
		if not self.check_login(): raise IllegalAccessException
		deleted = self.product_dao.delete_product(id)
		if not deleted:
			raise IllegalOperationException
		return deleted

	def list_products(self):
		"""
        Return all products.
        """
		if not self.check_login(): raise IllegalAccessException
		return self.product_dao.list_products()
	
	#Sale Functions
	
	def add_sale(self, sale):
		"""
        Add a completed sale to persistent storage.
        """
		self.sale_dao.new_sale(sale)
	
	def search_sale(self, index):
		"""
        Retrieve a sale by index.
        """
		if not self.check_login(): raise IllegalAccessException
		return self.sale_dao.search_sale(index)
	
	def list_sales(self):
		"""
        Return all recorded sales.
        """
		if not self.check_login(): raise IllegalAccessException
		return self.sale_dao.list_sales()
	
	def initiate_sale(self):
		"""
        Begin a new sale session.
        """
		if not self.check_login(): raise IllegalAccessException
		return self.sale_dao.initiate_sale()

	def cancel_current_sale(self):
		"""
        Cancel the active sale.
        Resets item counter.
        """
		if not self.check_login(): raise IllegalAccessException
		return self.sale_dao.cancel_current_sale()

	def get_current_sale(self):
		"""
        Return the active sale object.
        """
		if not self.check_login(): raise IllegalAccessException
		return self.sale_dao.current_sale
	
	def get_number_sales(self):
		"""
        Return number of completed sales.
        """
		if not self.check_login(): raise IllegalAccessException
		return self.sale_dao.cur_sale_id
	
	def print_sale_receipt(self):
		"""
        Print the receipt for the current or last finished sale.
        - Populates product names dynamically (DAO stores only UPC)
        - Returns None if sale has no items
        - Raises NoCurrentSaleException if no sale exists
        """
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
		"""
        Finalize the current sale.
        - Must have an active sale
        - Must contain at least one item
        - Prints receipt automatically
        """
		if not self.check_login(): raise IllegalAccessException
		if self.get_current_sale() is None: raise NoCurrentSaleException
		if self.get_current_sale().get_number_sale_line_items() == 0: raise IllegalOperationException
		finished_sale = self.sale_dao.finish_current_sale()
		self.print_sale_receipt()
		self.cur_item_id = 0
		return finished_sale

	# Sale Line Functions

	def add_new_sale_line_item(self, amount, upc):
		"""
        Add a new line item to the current sale.
        - Validates login
        - Validates active sale
        - Validates product existence
        """
		if not self.check_login(): raise IllegalAccessException
		if self.get_current_sale() is None: raise NoCurrentSaleException
		product = self.search_product(upc)
		if product is None: raise InvalidProductException
		return self.sale_dao.add_sale_line_item(amount, product.price, upc)

	def create_sale_line_item(self, qty, price, id):
		"""
        Create a sale line item manually.
        (Used internally by DAO)
        """
		if not self.check_login(): raise IllegalAccessException
		if self.get_current_sale is None: raise NoCurrentSaleException
		return self.sale_dao.add_sale_line_item(qty, price, id)

	def search_sale_line_item(self, index):
		"""
        Retrieve a sale line item by index.
        """
		if not self.check_login(): raise IllegalAccessException
		return self.sale_dao.search_for_sale_line_item(index)

	def print_sale_line_item(self, index):
		"""
        Format a single sale line item for display.
        Returns a formatted string or None if product missing.
        """
		if not self.check_login():
			raise IllegalAccessException
		if self.get_current_sale() is None:
			raise NoCurrentSaleException

		if self.get_current_sale().get_number_sale_line_items() == 0:
			return None # Why shouldn't this raise IllegalOperationException? There's nothing in controller_test() testing for this.
		item = self.search_sale_line_item(index)
		product = self.search_product(item.upc)
		if product is None:
			return None
		name = product.name
		qty = f"{item.quantity:.2f}"
		unit = f"{item.price:.2f}"
		subtotal = f"{self.trunc2(item.quantity * item.price):.2f}"
		line = f"{name:<30} - {qty:>6} x {unit:>6} - {subtotal:>6}\n"
		return line
	
	def print_sale_line_items(self):
		"""
        Print all sale line items for the current sale.
        Returns a concatenated string or None if empty.
        """
		if not self.check_login():
			raise IllegalAccessException
		if self.get_current_sale() is None:
			raise NoCurrentSaleException

		if self.get_current_sale().get_number_sale_line_items() == 0:
			return None # Why shouldn't this raise IllegalOperationException? There's nothing in controller_test() testing for this.
		output = ""
		for line_code in range(1, self.sale_dao.cur_item_id + 1):
			line = self.print_sale_line_item(line_code)
			if line is not None:
				output += line

		return output	