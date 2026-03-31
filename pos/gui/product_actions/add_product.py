#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  
                             QMessageBox, QMenu, QHBoxLayout)

#Import Exceptions
from pos.exception.illegal_operation_exception import IllegalOperationException

class AddProduct(QWidget):
    def __init__(self, menu):
        super().__init__()
        self.menu = menu
        self.controller = menu.dashboard.main_menu.controller

        self.setWindowTitle("Change Product")
        self.setFixedSize(400, 300)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        label = QLabel("Change Product")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(label)

        label_code = QLabel("Product Code")
        self.text_code = QLineEdit()
        self.text_code.setInputMask('00000000')
        label_description = QLabel("Description")
        self.text_description = QLineEdit()
        label_price = QLabel("Price")
        self.text_price = QLineEdit()

        layout.addWidget(label_code)
        layout.addWidget(self.text_code)
        layout.addWidget(label_description)
        layout.addWidget(self.text_description)
        layout.addWidget(label_price)
        layout.addWidget(self.text_price)

        btn_add = QPushButton("Add")
        btn_add.clicked.connect(self.add_button_clicked)

        btn_cancel = QPushButton("Cancel")
        btn_cancel.clicked.connect(self.cancel_button_clicked)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(btn_add)
        buttons_layout.addSpacing(15)
        buttons_layout.addWidget(btn_cancel)

        layout.addLayout(buttons_layout)

        self.setLayout(layout)

    def add_button_clicked(self):
        key_text = self.text_code.text()
        try:
            key = int(key_text)
        except ValueError:
            QMessageBox.warning(self, "Invalid Code", "Please enter a valid numeric code.")
            return
        description = self.text_description.text()
        check_description = description.strip()
        if not check_description:
            QMessageBox.warning(self, "Invalid Description", "Please enter text for description.")
            return
        price_text = self.text_price.text()
        try:
            price = float(price_text)
        except ValueError:
            QMessageBox.warning(self, "Invalid Price", "Please enter a valid numeric code.")
            return
        try:
            self.controller.create_product(key, description, price)
        except IllegalOperationException:
            QMessageBox.warning(self, "Invalid UPC", "Cannot have two products with the same UPC")
            return

        self.text_code.clear()
        self.text_description.clear()
        self.text_price.clear()

        self.close()
        self.menu.show()

    def cancel_button_clicked(self):
        self.close()
        self.menu.show()