# sale_line_item.py
from decimal import Decimal

class SaleLineItem:
    def __init__(self, code:int, quantity:float, price:float, upc:str):
        """_summary_
        
        Args:
            code (int): An auto-incrementing counter based on the current _sale_.
            quantity (float): The amount of items to be sold.
            price (float): The price per unit. Multipy by _quantity_ to get total cost.
            upc (str): The _product_'s UPC code.
        """
        self.code = int(code)
        self.quantity = Decimal(str(quantity))
        self.price = Decimal(str(price))
        self.upc = upc
        
        self.product_name = None
        
    def __eq__(self, other):
        return self.code == other.code # and self.quantity == other.quantity and self.price == other.price and self.upc == other.upc # Since the code it always increasing, there should never be a point where we need to compare anything else.
    def __repr__(self):
        return f'SaleLineItem({self.code},{self.quantity},{self.price},"{self.upc}")'
    def __str__(self):
        return f"{self.quantity} units of {self.upc} at ${self.price:.2f} each"