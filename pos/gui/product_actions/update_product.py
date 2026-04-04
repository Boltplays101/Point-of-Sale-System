#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  
                             QMessageBox, QHBoxLayout)

#Import Exceptions
from pos.exception.illegal_operation_exception import IllegalOperationException

class UpdateProduct(QWidget):
    """
    A PyQt6 window that allows the user to update an existing product in the POS system.

    The user searches for a product by UPC. If found, the product fields become
    editable, allowing the user to modify the UPC, description, and price. The
    widget validates input, confirms changes, and handles illegal operations such
    as attempting to update a product to a UPC that already exists.

    Parameters
    ----------
    menu : QWidget
        The parent menu window that opened this UpdateProduct window.
        When this window closes, control returns to `menu`.
    """

    def __init__(self, menu):
        """
        Initialize the UpdateProduct window, build the UI, and prepare the
        search and update controls.
        """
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

        label_code = QLabel("Product Code")
        self.text_code = QLineEdit()
        self.text_code.setInputMask('00000000')
        label_description = QLabel("Description")
        self.text_description = QLineEdit()
        label_price = QLabel("Price")
        self.text_price = QLineEdit()

        self.text_code.setEnabled(False)
        self.text_description.setEnabled(False)
        self.text_price.setEnabled(False)

        layout.addWidget(label_code)
        layout.addWidget(self.text_code)
        layout.addWidget(label_description)
        layout.addWidget(self.text_description)
        layout.addWidget(label_price)
        layout.addWidget(self.text_price)

        self.search_code = QLineEdit()
        self.search_code.setInputMask('00000000')

        self.btn_search = QPushButton("Search")
        self.btn_search.clicked.connect(self.search_button_clicked)

        btn_clear = QPushButton("Clear")
        btn_clear.clicked.connect(self.clear_button_clicked)

        search_layout = QHBoxLayout()
        search_layout.addWidget(self.search_code)
        search_layout.addSpacing(5)
        search_layout.addWidget(self.btn_search)
        search_layout.addSpacing(5)
        search_layout.addWidget(btn_clear)

        layout.addLayout(search_layout)

        btn_change = QPushButton("Update")
        btn_change.clicked.connect(self.change_button_clicked)

        btn_cancel = QPushButton("Cancel")
        btn_cancel.clicked.connect(self.cancel_button_clicked)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(btn_change)
        buttons_layout.addSpacing(15)
        buttons_layout.addWidget(btn_cancel)

        layout.addLayout(buttons_layout)

        self.setLayout(layout)

    def change_button_clicked(self):
        """
        Apply updates to the selected product.

        Steps:
        1. Validate the original UPC and the new UPC.
        2. Validate the new price.
        3. Confirm the update with the user.
        4. Attempt to update the product via the controller.
        5. Handle duplicate UPC errors.
        6. Clear fields and return to the menu on success.
        """
        current_key_text = self.search_code.text()
        try:
            current_key = int(current_key_text)
        except ValueError:
            QMessageBox.warning(self, "Invalid Code", "Please enter a valid numeric code.")
            return

        key_text = self.text_code.text()
        try:
            key = int(key_text)
        except ValueError:
            QMessageBox.warning(self, "Invalid Code", "Please enter a valid numeric code.")
            return
        
        description = self.text_description.text()

        price_text = self.text_price.text()
        try:
            price = float(price_text)
        except ValueError:
            QMessageBox.warning(self, "Invalid Price", "Please enter a valid numeric code.")
            return
            
        confirm = QMessageBox.question(
            self,
            "Confirm Update",
            f"Are you sure you want to update product {current_key}?\n\n"
            f"New UPC: {key}\n"
            f"New Description: {description}\n"
            f"New Price: {price:.2f}",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        if confirm != QMessageBox.StandardButton.Yes:
            return

        try:
            self.controller.update_product(current_key_text, key_text, description, price)
        except IllegalOperationException:
            QMessageBox.warning(self, "Invalid UPC", "Cannot have two products with the same UPC")
            return

        self.text_code.clear()
        self.text_description.clear()
        self.text_price.clear()

        self.close()
        self.menu.show()

    def search_button_clicked(self):
        """
        Search for a product using the UPC entered in the search field.

        If found:
        - The product fields are populated.
        - Editing is enabled.
        - The search button is disabled until Clear is pressed.

        If not found:
        - A warning is shown.
        - All fields are cleared.
        """
        key_text = self.search_code.text()
        try:
            key = int(key_text)
        except ValueError:
            QMessageBox.warning(self, "Invalid Code", "Please enter a valid numeric code.")
            return
        product = self.controller.search_product(key_text)

        if product:
            # Show product in the fields
            self.text_code.setText(str(product.upc))
            self.text_description.setText(product.description)
            self.text_price.setText(f"{product.price:.2f}")

            # Disable search until Clear is pressed
            self.btn_search.setEnabled(False)

            self.text_code.setEnabled(True)
            self.text_description.setEnabled(True)
            self.text_price.setEnabled(True)

        else:
            QMessageBox.warning(self, "Not Found", f"No product found with code {key}.")
            self.clear_button_clicked()

    def clear_button_clicked(self):
        """
        Clear all fields and re-enable searching.
        """
        self.text_code.setText("")
        self.text_description.setText("")
        self.text_price.setText("")
        self.search_code.clear()

        self.btn_search.setEnabled(True)

    def cancel_button_clicked(self):
        """
        Close the UpdateProduct window and return to the parent menu.
        """
        self.close()
        self.menu.show()