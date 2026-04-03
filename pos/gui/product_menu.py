#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  QMessageBox, QMenu)

#Import files
from pos.gui.product_actions.add_product import AddProduct
from pos.gui.product_actions.search_product import SearchProduct
from pos.gui.product_actions.retrieve_product import RetrieveProduct
from pos.gui.product_actions.update_product import UpdateProduct
from pos.gui.product_actions.remove_product import RemoveProduct
from pos.gui.product_actions.list_products import ListProducts

class ProductMenu(QWidget):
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
        if self.add_menu is None:
            self.add_menu = AddProduct(self)
        self.hide()
        self.add_menu.show()

    def search_button_clicked(self):
        if self.search_menu is None:
            self.search_menu = SearchProduct(self)
        if self.search_menu is not None:
            self.search_menu = None
            self.search_menu = SearchProduct(self)
        self.hide()
        self.search_menu.show()

    def retrieve_button_clicked(self):
        if self.retrieve_menu is None:
            self.retrieve_menu = RetrieveProduct(self)
        self.hide()
        self.retrieve_menu.show()

    def update_button_clicked(self):
        if self.update_menu is None:
            self.update_menu = UpdateProduct(self)
        if self.update_menu is not None:
            self.update_menu = None
            self.update_menu = UpdateProduct(self)
        self.hide()
        self.update_menu.show()

    def remove_button_clicked(self):
        if self.remove_menu is None:
            self.remove_menu = RemoveProduct(self)
        if self.remove_menu is not None:
            self.remove_menu = None
            self.remove_menu = RemoveProduct(self)
        self.hide()
        self.remove_menu.show()

    def list_button_clicked(self):
        if self.list_menu is None:
            self.list_menu = ListProducts(self)
        if self.list_menu is not None:
            self.list_menu = None
            self.list_menu = ListProducts(self)
        self.hide()
        self.list_menu.show()

    def return_button_clicked(self):
        self.hide()
        self.dashboard.show()