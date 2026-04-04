#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  
                             QMessageBox, QHBoxLayout)

#Import Exceptions
from pos.exception.illegal_operation_exception import IllegalOperationException

class RemoveProduct(QWidget):
    """
    A PyQt6 window that allows the user to search for an existing product and
    remove it from the POS system.

    The user enters a UPC code, searches for the product, and if found, the
    product's details are displayed. The user may then confirm removal. The
    widget handles validation, missing products, and illegal operations raised
    by the controller.

    Parameters
    ----------
    menu : QWidget
        The parent menu window that opened this RemoveProduct window.
        When this window closes, control returns to `menu`.
    """


    def __init__(self, menu):
        """
        Initialize the RemoveProduct window, build the UI, and prepare the
        search and removal controls.
        """
        super().__init__()
        self.menu = menu
        self.controller = menu.dashboard.main_menu.controller

        self.setWindowTitle("Remove Product")
        self.setFixedSize(400, 300)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        label = QLabel("Remove Product")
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

        btn_remove = QPushButton("Remove")
        btn_remove.clicked.connect(self.remove_button_clicked)

        btn_cancel = QPushButton("Cancel")
        btn_cancel.clicked.connect(self.cancel_button_clicked)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(btn_remove)
        buttons_layout.addSpacing(15)
        buttons_layout.addWidget(btn_cancel)

        layout.addLayout(buttons_layout)

        self.setLayout(layout)

    def remove_button_clicked(self):
        """
        Attempt to remove the currently displayed product.

        Steps:
        1. Validate that a product is loaded (UPC and price must be numeric).
        2. Ask the user for confirmation.
        3. Call the controller to delete the product.
        4. Handle invalid removals (e.g., product no longer exists).
        5. Return to the parent menu on success.
        """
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
            f"Are you sure you want to remove product?\n"
            f"New UPC: {key}\n"
            f"New Description: {description}\n"
            f"New Price: {price:.2f}",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        if confirm != QMessageBox.StandardButton.Yes:
            return
        
        try:
            self.controller.delete_product(key_text)
        except IllegalOperationException:
            QMessageBox.warning(self, "Invalid Removal", "Cannot Remove an Object that doesn't exist")
            return
        
        self.hide()
        self.menu.show()
        

    def search_button_clicked(self):
        """
        Search for a product using the UPC entered in the search field.

        If found, the product details are displayed and the search button is
        disabled until the user presses Clear. If not found, a warning is shown.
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

        else:
            QMessageBox.warning(self, "Not Found", f"No product found with code {key}.")
            self.clear_button_clicked()

    def clear_button_clicked(self):
        """
        Clear all displayed product information and re-enable searching.
        """
        self.text_code.setText("")
        self.text_description.setText("")
        self.text_price.setText("")
        self.search_code.clear()

        self.btn_search.setEnabled(True)

    def cancel_button_clicked(self):
        """
        Close the RemoveProduct window and return to the parent menu.
        """
        self.close()
        self.menu.show()
        
