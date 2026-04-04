#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  
                             QMessageBox, QHBoxLayout)

#Import Exceptions
from pos.exception.illegal_operation_exception import IllegalOperationException

class AddProduct(QWidget):
    """
    A PyQt6 window that allows the user to add a new product to the POS system.

    This widget collects a product code (UPC), description, and price from the user.
    It validates the input, forwards the data to the controller, and handles any
    exceptions raised by invalid operations (e.g., duplicate UPCs).

    Parameters
    ----------
    menu : QWidget
        The parent menu window that opened this AddProduct window. When this
        window closes, control returns to `menu`.
    """

    def __init__(self, menu):
        super().__init__()
        self.menu = menu
        self.controller = menu.dashboard.main_menu.controller

        self.setWindowTitle("Add Product")
        self.setFixedSize(300, 250)

        #Layout Setup

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Title label

        label = QLabel("Adds Product")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(label)

        # Input fields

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

        # Buttons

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
        """
        Handles the logic for the Add button.

        Steps:
        1. Validate product code (must be numeric).
        2. Validate description (must not be empty).
        3. Validate price (must be numeric).
        4. Attempt to create the product via the controller.
        5. Handle duplicate UPC errors.
        6. Clear fields and return to the menu on success.
        """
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
            self.controller.create_product(key_text, description, price)
        except IllegalOperationException:
            QMessageBox.warning(self, "Invalid UPC", "Cannot have two products with the same UPC")
            return

        self.text_code.clear()
        self.text_description.clear()
        self.text_price.clear()

        self.close()
        self.menu.show()

    def cancel_button_clicked(self):
        """
        Closes the AddProduct window and returns to the parent menu.
        """
        self.close()
        self.menu.show()