#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel)

#Import files
from pos.gui.product_actions.add_product import AddProduct
from pos.gui.product_actions.search_product import SearchProduct
from pos.gui.product_actions.retrieve_product import RetrieveProduct
from pos.gui.product_actions.update_product import UpdateProduct
from pos.gui.product_actions.remove_product import RemoveProduct
from pos.gui.product_actions.list_products import ListProducts

class ProductMenu(QWidget):
    """
    The ProductMenu class provides the main navigation interface for all
    product‑related operations in the POS system. It acts as a hub that
    routes the user to different product action windows such as:

        • Add Product
        • Search Product by UPC
        • Retrieve Product by Text
        • Update Product
        • Remove Product
        • List All Products

    This widget is opened from the Dashboard and allows the user to return
    to the Dashboard at any time.

    Parameters
    ----------
    dashboard : QWidget
        The parent dashboard window that launched this menu.
    """
    def __init__(self, dashboard):
        super().__init__()
        self.dashboard = dashboard

        self.setWindowTitle("Product Menu")
        self.setFixedSize(500, 300)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        label = QLabel("Product Menu")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(label)

        #Add Product Button
        add_btn = QPushButton("Add new Product")
        add_btn.clicked.connect(self.add_button_clicked)
        layout.addWidget(add_btn)

        #Search Product Button
        search_btn = QPushButton("Search Products by UPC")
        search_btn.clicked.connect(self.search_button_clicked)
        layout.addWidget(search_btn)

        #Retrieve Product Button
        retrieve_btn = QPushButton("Retrieve Product by Text")
        retrieve_btn.clicked.connect(self.retrieve_button_clicked)
        layout.addWidget(retrieve_btn)

        #Change Product Button
        change_btn = QPushButton("Update Product Data")
        change_btn.clicked.connect(self.update_button_clicked)
        layout.addWidget(change_btn)

        #Remove Product Button
        remove_btn = QPushButton("Remove Product")
        remove_btn.clicked.connect(self.remove_button_clicked)
        layout.addWidget(remove_btn)

        #List Products Button
        list_btn = QPushButton("List all Products")
        list_btn.clicked.connect(self.list_button_clicked)
        layout.addWidget(list_btn)

        #Return Product Button
        return_btn = QPushButton("Return to Main Menu")
        return_btn.clicked.connect(self.return_button_clicked)
        layout.addWidget(return_btn)

        self.setLayout(layout)

        #Refrences
        self.add_menu = None
        self.search_menu = None
        self.retrieve_menu = None
        self.update_menu = None
        self.remove_menu = None
        self.list_menu = None

    def add_button_clicked(self):
        """
        Opens the AddProduct window. Creates a new instance only once.
        """
        if self.add_menu is None:
            self.add_menu = AddProduct(self)
        self.hide()
        self.add_menu.show()

    def search_button_clicked(self):
        """
        Opens the SearchProduct window. Always creates a fresh instance
        to ensure search fields reset properly.
        """
        if self.search_menu is None:
            self.search_menu = SearchProduct(self)
        if self.search_menu is not None:
            self.search_menu = None
            self.search_menu = SearchProduct(self)
        self.hide()
        self.search_menu.show()

    def retrieve_button_clicked(self):
        """
        Opens the RetrieveProduct window. Creates a new instance only once.
        """
        if self.retrieve_menu is None:
            self.retrieve_menu = RetrieveProduct(self)
        self.hide()
        self.retrieve_menu.show()

    def update_button_clicked(self):
        """
        Opens the UpdateProduct window. Always creates a fresh instance
        to ensure updated fields reset properly.
        """
        if self.update_menu is None:
            self.update_menu = UpdateProduct(self)
        if self.update_menu is not None:
            self.update_menu = None
            self.update_menu = UpdateProduct(self)
        self.hide()
        self.update_menu.show()

    def remove_button_clicked(self):
        """
        Opens the UpdateProduct window. Always creates a fresh instance
        to ensure updated fields reset properly.
        """
        if self.remove_menu is None:
            self.remove_menu = RemoveProduct(self)
        if self.remove_menu is not None:
            self.remove_menu = None
            self.remove_menu = RemoveProduct(self)
        self.hide()
        self.remove_menu.show()

    def list_button_clicked(self):
        """
        Opens the ListProducts window. Always creates a new instance
        so the product list is refreshed.
        """
        if self.list_menu is None:
            self.list_menu = ListProducts(self)
        if self.list_menu is not None:
            self.list_menu = None
            self.list_menu = ListProducts(self)
        self.hide()
        self.list_menu.show()

    def return_button_clicked(self):
        """
        Returns the user to the main Dashboard.
        """
        self.hide()
        self.dashboard.show()