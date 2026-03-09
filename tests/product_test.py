# product_test.py
from unittest import TestCase
from unittest import main
from pos.controller import Controller
from pos.product import Product

class ProductTest(TestCase):

    def setUp(self):
        self.controller = Controller()
    
    def test_create_search_product(self):
        e_p_1 = Product("0576", "Chocolate Bar", 5.66)
        e_p_2 = Product("1903", "Soap", 7.89)
        e_p_3 = Product("7639", "Jell-o", 10.22)

        self.assertIsNone(self.controller.create_product("0576", "Chocolate Bar", 5.66), "cannot create a product while not logged in")