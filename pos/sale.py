# sale.py
from datetime import *
from pos.sale_line_item import *
import math
from decimal import Decimal, ROUND_DOWN, ROUND_HALF_UP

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
        return isinstance(other, Sale) and self.id == other.id
    
    def __repr__(self):
        return (
            f"Sale(id={self.id}, date={self.date}, total={self.total}, "
            f"gst={self.gst}, pst={self.pst}, customer_total={self.customer_total}, "
            f"items={len(self.sale_items)})"
        )

    def __str__(self):
        return f"Sold on {self.date} for ${self.customer_total:.2f}"
    
    """
    Recieves:
        the quantity of the product | int
        the product itself | Product
    Function:
        Adds a new sale_line_item to the current sale
    Returns:
        The newly added item
    """
    def add_item(self, amount, product):
        line_code = len(self.sale_items) + 1
        new_item = SaleLineItem(line_code, amount, product.price, product.id)
        self.sale_items.append(new_item)
        self.recalculate_totals()
        return new_item
    
    """
    Recieves:
        The float that is bring truncated or rounded
    Function:
        Truncates or rounds the given float value
    Returns:
        The altered float
    """
    def trunc2(self, x):
        return x.quantize(Decimal("0.00"), rounding=ROUND_DOWN)
    def round2(self, x: Decimal) -> Decimal:
        return x.quantize(Decimal("0.00"), rounding=ROUND_HALF_UP)

    """
    Recieves:
        Nothing
    Function:
        Recalculates the values of the total, gst, pst, and customer_total as each sale_line_item
        is added to the current sale
    Returns:
        Nothing
    """
    def recalculate_totals(self):
        # Convert everything to Decimal early
        subtotals = []
        for item in self.sale_items:
            qty = Decimal(str(item.quantity))
            price = Decimal(str(item.price))
            subtotal = self.trunc2(qty * price)
            subtotals.append(subtotal)

        self.total = sum(subtotals)

        self.gst = self.round2(self.total * Decimal("0.05"))
        self.pst = self.round2(self.total * Decimal("0.07"))


        self.customer_total = self.total + self.gst + self.pst

    """
    Returns:
        The number of sale_line_item's in the current sale
    """
    def get_number_sale_line_items(self):
        return len(self.sale_items)
    
    """
    Recieves:
        Nothing
    Function:
        Comprehensively goes through and gets all necessary variables for the receipt and puts
        them all into string format
    Returns:
        Returns the printed receipt
    """
    def get_sale_receipt(self):
        self.date = datetime.now()
        lines_print = []
        lines_print.append("MARKET AT VICTORIA - SALES RECEIPT")
        lines_print.append("")
        lines_print.append(f"Sale # {self.id}")
        lines_print.append("")
        lines_print.append("-----------------------------------------------------------")
        lines_print.append("ITEM NAME                      -    QTY x   UNIT - SUBTOTAL")
        lines_print.append("")
        for item in self.sale_items:
            product = self.controller.search_product(item.upc)
            name = product.name if product else f"Product {item.product_id}"

            qty = f"{item.quantity:.2f}"
            unit = f"{item.price:.2f}"
            subtotal = f"{item.quantity * item.price:.2f}"

            line = f"{name:<30} - {qty:>6} x {unit:>6} - {subtotal:>6}"
            lines_print.append(line)

        lines_print.append("-----------------------------------------------------------")
        net = f"{self.total:.2f}"
        gst = f"{self.gst:.2f}"
        pst = f"{self.pst:.2f}"
        total = f"{self.customer_total:.2f}"

        lines_print.append(f"NET SALE                                         - {net:>6}")
        lines_print.append(f"GST (5%)                                         - {gst:>6}")
        lines_print.append(f"PST (7%)                                         - {pst:>6}")
        lines_print.append("-----------------------------------------------------------")
        lines_print.append(f"TOTAL SALE                                       - {total:>6}")
        lines_print.append("")

        return "\n".join(lines_print)
    
        