# sale.py
from datetime import *
from pos.sale_line_item import *

class Sale:
    def __init__(self, id, date, total, gst, pst, customer_total, sale_items=None):
        """_summary_

        Args:
            id (int): Unique sale ID.
            date (datetime): Time of sale. Uses the datetime module.
            total (float): Pre-Tax Total price.
            gst (float): GST tax obv.
            pst (float): PST tax obv.
            customer_total (float): The customer's total price after gst and pst modifiers. 
            sale_items (list): A list of all the line items sold.
        """
        self.id = id
        self.date = date
        self.total = total
        self.gst = gst
        self.pst = pst
        self.customer_total = customer_total
        self.sale_items = sale_items if sale_items is not None else []
        return
    def __eq__(self, other):
        return self.id == other.id # and self.date == other.date and self.total == other.total and self.gst == other.gst and self.pst == other.pst and self.customer_total == other.customer_total # Since the ID is always unique, there should never be a point where we would need to compare anything else.
    def __repr__(self):
        return f'Sale({self.id}, {self.date}, {self.total}, {self.gst}, {self.pst}, {self.customer_total})'
    def __str__(self):
        return f'Sold on {self.date} for ${self.customer_total:.2f}'
    
    def add_item(self, amount, product):
        line_code = len(self.sale_items) + 1
        new_item = SaleLineItem(line_code, amount, product.price, product.id)
        self.sale_items.append(new_item)
        self.recalculate_totals()
        return new_item
    
    def recalculate_totals(self):
        self.total = sum(item.amount * item.price for item in self.sale_items)
        self.gst = self.total * 0.05
        self.pst = self.total * 0.07
        self.customer_total = self.total + self.gst + self.pst

    def get_number_of_sale_line_items(self):
        return len(self.sale_items)