# controller.py
from pos.product import Product
from pos.sale_line_item import SaleLineItem
from pos.sale import Sale
from datetime import *
class Controller:

	def __init__(self):
		self.username = "user"
		self.password = "pos2026"

		self.logged_in = False

		self.products = []
		self.sales = []

		self.current_sale = None
		self.cur_sale_id = 0

	#Login Functions

	def login(self, user, pwd):
		if self.logged_in:
			return False

		if user == self.username and pwd == self.password:
			self.logged_in = True
			print("Successful Login")
			return True
		else:
			print("Incorrect username or password")
			return False

	def logout(self):
		if not self.logged_in:
			return False
		else:
			self.logged_in = False
			print("Logout successful")
			return True

	#Helper functions

	def check_login(self):
		if not self.logged_in:
			return None
		return True
	
	def id_exists(self, id):
		for p in self.products:
			if p.id == id:
				return True
		return False
	
	#Product Functions
	
	def search_product(self, id):
		for p in self.products:
			if p.id == id:
				return p
		return None

	def create_product(self, id, name, price):
		if not self.check_login():
			return None
		
		
		if self.id_exists(id):
			print("Cannot have two products with the same id")
			return None

		new_product = Product(id, name, price)
		self.products.append(new_product)
		return new_product
	
	
	def retrieve_products(self, keyword):
		if not self.check_login():
			return None

		return [p for p in self.products if keyword in p.name]
	
	def update_product(self, search_id, new_id = None, new_name = None, new_price = None):
		if not self.check_login():
			return None
		
		product = self.search_product(search_id)
		if product is None:
			return None
		
		if new_id is not None and new_id != product.id:
			if self.id_exists(new_id):
				return None
		
		if new_id is not None:
			product.id = new_id
		if new_name is not None:
			product.name = new_name
		if new_price is not None:
			product.price = new_price

		return product
	
	def	delete_product(self, id):
		if not self.check_login():
			return None
		
		product = self.search_product(id)
		if product is None:
			return None
		
		self.products.remove(product)
		return product
	
	def list_products(self):
		if not self.check_login():
			return None
		
		return self.products
	
	#Sale Functions
	
	def add_sale(self, sale):
		self.sales.append(sale)
		
	def search_sale(self, index):
		if not self.check_login():
			return None
		if index-1 >= len(self.sales):
			return None
		return self.sales[index-1]
	
	def list_sales(self):
		if not self.check_login():
			return None
		return self.sales
	
	def initiate_sale(self):
		if not self.check_login():
			return None
		if self.current_sale is not None:
			return False
		self.cur_sale_id = self.cur_sale_id + 1
		self.current_sale = Sale(self.cur_sale_id, datetime.now(), 0.00, 0.00, 0.00, 0.00)
		return True

	def cancel_current_sale(self):
		if not self.check_login():
			return None
		if self.current_sale is None:
			return False
		self.current_sale = None

	def get_current_sale(self):
		return self.current_sale
	
	def get_number_sales(self):
		return self.cur_sale_id

	def add_new_sale_line_item(self, amount, code):
		if not self.check_login():
			return None
		if self.current_sale is None:
			return None
		
		product = self.search_product(code)
		if product is None:
			return None

		return self.current_sale.add_item(amount, product)
	
	def finish_current_sale(self):
		if not self.check_login():
			return None
		if self.current_sale is None:
			return None
		if self.get_current_sale().get_number_sale_line_items() == 0:
			return None
		finished_sale = self.current_sale
		self.current_sale = None
		return finished_sale
	
	def print_sale_receipt(self,sale):
		if not self.check_login():
			return None
		if self.current_sale is None:
			return None
		if self.get_current_sale().get_number_sale_line_items() == 0:
			return None
		lines_print = []
		lines_print.append("MARKET AT VICTORIA - SALES RECEIPT\n")
		lines_print.append("Sale # {sale.id}\n")
		lines_print.append("-----------------------------------------------------------\n")
		lines_print.append("ITEM NAME                      -    QTY x   UNIT - SUBTOTAL\n")
		for item in sale.sale_items:
			product = self.search_product(item.upc)
			name = product.name
			qty = f"{item.amount:.2f}"
			unit = f"{item.price:.2f}"
			subtotal = f"{item.amount * item.price:.2f}"

			line = f"{name:<30} - {qty:>6} x {unit:>6} - {subtotal:>6}"
			lines_print.append(line)
		
		lines_print.append("-----------------------------------------------------------\n")
		net = f"{sale.total:.2f}"
		gst = f"{sale.gst:.2f}"
		pst = f"{sale.pst:.2f}"
		total = f"{sale.customer_total:.2f}"

		lines_print.append(f"NET SALE                                         - {net:>6}")
		lines_print.append(f"GST (5%)                                         - {gst:>6}")
		lines_print.append(f"PST (7%)                                         - {pst:>6}")
		lines_print.append("-----------------------------------------------------------\n")
		lines_print.append(f"TOTAL SALE                                       - {total:>6}")

		receipt_text = "\n".join(lines)
		print(receipt_text)
		return receipt_text
			
		# lines_print.append("\n")

		
	

	