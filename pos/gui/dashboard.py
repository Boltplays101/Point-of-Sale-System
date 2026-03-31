#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  QMessageBox)

#Import Files
from pos.gui.product_menu import ProductMenu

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
        prodcut_btn = QPushButton("Product Menu")
        prodcut_btn.clicked.connect(self.product_button_clicked)
        layout.addWidget(prodcut_btn)

        #Logout
        logout_btn = QPushButton("Logout")
        logout_btn.clicked.connect(self.logout)
        layout.addWidget(logout_btn)

        self.setLayout(layout)

        self.product_menu = None

    def product_button_clicked(self):
        if self.product_menu is None:
            self.product_window = ProductMenu()
        self.hide()
        self.product_window.show()

    def logout(self):
        self.main_menu.controller.logout()
        self.close()
        self.main_menu.show()