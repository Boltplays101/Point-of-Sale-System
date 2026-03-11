# sale_line_item_test.py
from unittest import *
from pos.sale_line_item import *

class SaleLineItemTest(TestCase):
    def setUp(self):
        self.item1 = SaleLineItem(0, 10, 26.97, "Ad93mu4F8")
        self.item1a = SaleLineItem(0, 11, 26.90, "Bd93mu4F8")
        self.item2 = SaleLineItem(1, 5, 11.32, "1nUneO83No8N")
        return
    def test_eq(self):
        self.assertTrue(self.item1 == self.item1a)
        self.assertFalse(self.item1 == self.item2)
        return
    def test_repr(self):
        self.assertTrue(repr(self.item1) == "SaleItemLine(0, 10.0, 26.97, \"Ad93mu4F8\")")
        self.assertTrue(repr(self.item1a) == "SaleItemLine(0, 11.0, 26.90, \"Bd93mu4F8\")")
        self.assertTrue(repr(self.item2) == "SaleItemLine(1, 5.0, 11.32, \"1nUneO83No8N\")")
    def test_str(self):
        self.assertTrue(str(self.item1) == "10.0 units of Ad93mu4F8 at 26.97 each.")
        self.assertTrue(str(self.item1a) == "11.0 units of Bd93mu4F8 at 26.90 each.")
        self.assertTrue(str(self.item2) == "5.0 units of 1nUneO83No8N at 11.32 each.")
        return
        
if __name__ == '__main__':
    main()