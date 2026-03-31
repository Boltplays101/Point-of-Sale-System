#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  QMessageBox, QMenu)

class RemoveProduct(QWidget):
    def __init__(self, menu):
        super().__init__()
        self.menu = menu
        self.controller = menu.dashboard.main_menu.controller

        self.setWindowTitle("Update Product")
        self.setFixedSize(400, 300)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        label = QLabel("Update Product")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(label)

        label_code = QLabel("Product Code:")
        self.text_code = QLabel("")
        label_description = QLabel("Description:")
        self.text_description = QLabel("")
        label_price = QLabel("Price:")
        self.text_price = QLabel("")

        layout.addWidget(label_code)
        layout.addWidget(self.text_code)
        layout.addWidget(label_description)
        layout.addWidget(self.text_description)
        layout.addWidget(label_price)
        layout.addWidget(self.text_price)