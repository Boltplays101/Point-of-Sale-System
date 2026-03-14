# sale.py
from datetime import *
from pos.sale_line_item import *

class Sale:
    def __init__(self, id:int, date:datetime, total:float, gst:float, pst:float, customer_total:float, sale_receipt:str):
        """_summary_

        Args:
            id (int): Unique sale ID.
            date (datetime): Time of sale. Uses the datetime module.
            total (float): Total… of something? I don't know what this could be, other than pre-tax total-price.
            gst (float): GST tax obv.
            pst (float): PST tax obv.
            customer_total (float): The customer's total price.
            sale_receipt (str): A list of all the line items sold.
        """
        self.id = id
        self.date = date
        self.total = total
        self.gst = gst
        self.pst = pst
        self.customer_total = customer_total
        self.sale_receipt = sale_receipt
        return
    def __eq__(self, other):
        return self.id == other.id # and self.date == other.date and self.total == other.total and self.gst == other.gst and self.pst == other.pst and self.customer_total == other.customer_total and self.sale_receipt == other.sale_receipt # Since the ID is always unique, there should never be a point where we would need to compare anything else.
    def __repr__(self):
        return f'Sale({self.id}, {self.date}, {self.total}, {self.gst}, {self.pst}, {self.customer_total}, {self.sale_receipt})'
    def __str__(self):
        return f'Sold {self.sale_receipt} on {self.date} for ${self.customer_total:.2f}'