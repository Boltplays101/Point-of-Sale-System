# product_test.py
from unittest import TestCase
from unittest import main
from pos.controller import *
from pos.product import *

class ProductTest(TestCase):

    def setUp(self):
        self.controller = Controller()
        self.e_p_1 = Product("0576", "Chocolate Bar", 5.66)
        self.e_p_2 = Product("1903", "Soap", 7.89)
        self.e_p_3 = Product("7639", "Jell-o", 10.22)

    def test_product(self):
        self.assertIsNone(self.controller.create_product("0576", "Chocolate Bar", 5.66))
        self.assertTrue(self.controller.login("user", "pos2026"))
        product = self.controller.create_product("0576", "Chocolate Bar", 5.66)
        self.assertIsNotNone(product)
        self.assertEqual(product, self.e_p_1) 
        
        