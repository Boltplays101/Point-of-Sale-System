#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  
                             QMessageBox, QHBoxLayout)

class SearchProduct(QWidget):
    """
    A PyQt6 window that allows the user to search for a single product by UPC.

    The user enters an 8‑digit product code, and if the product exists, its
    details (UPC, description, and price) are displayed. The search button is
    disabled until the user clears the results, preventing repeated searches
    without resetting the UI.

    Parameters
    ----------
    menu : QWidget
        The parent menu window that opened this SearchProduct window.
        When this window closes, control returns to `menu`.
    """

    def __init__(self, menu):
        """
        Initialize the SearchProduct window, build the UI, and prepare the
        search and display fields.
        """
        super().__init__()
        self.menu = menu
        self.controller = menu.dashboard.main_menu.controller

        self.setWindowTitle("Search Product Menu")
        self.setFixedSize(400, 300)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        label = QLabel("Search Product Menu")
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

        search_layout = QHBoxLayout()
        search_layout.addWidget(self.search_code)
        search_layout.addSpacing(15)
        search_layout.addWidget(self.btn_search)

        layout.addLayout(search_layout)

        btn_clear = QPushButton("Clear")
        btn_clear.clicked.connect(self.clear_button_clicked)
        
        btn_cancel = QPushButton("Cancel")
        btn_cancel.clicked.connect(self.cancel_button_clicked)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(btn_clear)
        buttons_layout.addSpacing(15)
        buttons_layout.addWidget(btn_cancel)

        layout.addLayout(buttons_layout)
        
        self.setLayout(layout)

    def search_button_clicked(self):
        """
        Search for a product using the UPC entered in the search field.

        Steps:
        1. Validate that the UPC is numeric.
        2. Query the controller for the product.
        3. If found, display its details and disable the search button.
        4. If not found, show a warning and clear the fields.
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
        Close the SearchProduct window and return to the parent menu.
        """
        self.close()
        self.menu.show()