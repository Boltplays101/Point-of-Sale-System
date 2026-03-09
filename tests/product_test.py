# product_test.py
from unittest import TestCase
from unittest import main
from pos.controller import Controller
from pos.product import Product

class ProductTest(TestCase):

    def setUp(self):
        self.controller = Controller()
    
    