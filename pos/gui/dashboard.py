#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  QMessageBox)

#Import Files
from pos.gui.product_menu import ProductMenu
from pos.gui.sale_menu import SaleMenu

class DashboardWindow(QWidget):
    def __init__(self, main_menu):
        super().__init__()
        self.main_menu = main_menu

        self.setWindowTitle("Dashboard")
        self.setFixedSize(300, 200)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        label = QLabel("Point of Sales System")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(label)

        #Open Product Menu
        product_btn = QPushButton("Product Menu")
        product_btn.clicked.connect(self.product_button_clicked)
        layout.addWidget(product_btn)

        #Open Sale Menu
        sale_btn = QPushButton("Sale Menu")
        sale_btn.clicked.connect(self.sale_button_clicked)
        layout.addWidget(sale_btn)

        #Logout
        logout_btn = QPushButton("Logout")
        logout_btn.clicked.connect(self.logout)
        layout.addWidget(logout_btn)

        self.setLayout(layout)

        #Refrences
        self.product_menu = None
        self.sale_menu = None

    def product_button_clicked(self):
        if self.product_menu is None:
            self.product_menu = ProductMenu(self)
        self.hide()
        self.product_menu.show()

    def sale_button_clicked(self):
        if self.sale_menu is None:
            self.sale_menu = SaleMenu(self)
        self.hide()
        self.sale_menu.show()

    def logout(self):
        confirm = QMessageBox.question(
            self,
            "Confirm Logout",
            f"Are you sure you want to logout?\n",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        if confirm != QMessageBox.StandardButton.Yes:
            return
        self.main_menu.controller.logout()
        self.close()
        self.main_menu.show()