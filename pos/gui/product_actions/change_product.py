#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  
                             QMessageBox, QMenu, QHBoxLayout)

#Import Exceptions
from pos.exception.illegal_operation_exception import IllegalOperationException

class ChangeProduct(QWidget):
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

        btn_change = QPushButton("Change")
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
        new_key_present = False
        new_description_present = False
        new_price_present = False

        key_text = self.text_code.text()
        check_key_text = key_text.strip()
        if not check_key_text:
            pass
        else:
            try:
                key = int(key_text)
                new_key_present = True
            except ValueError:
                QMessageBox.warning(self, "Invalid Code", "Please enter a valid numeric code.")
                return
        
        description = self.text_description.text()
        check_description = description.strip()
        if not check_description:
            pass
        else:
            new_description_present = True

        price_text = self.text_price.text()
        check_price_text = price_text.strip()
        if not check_price_text:
            pass
        else:
            try:
                price = float(price_text)
                new_price_present = True
            except ValueError:
                QMessageBox.warning(self, "Invalid Price", "Please enter a valid numeric code.")
                return
            
        #Add checks for whether any combination is present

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

    def search_button_clicked(self):
        key_text = self.search_code.text()
        try:
            key = int(key_text)
        except ValueError:
            QMessageBox.warning(self, "Invalid Code", "Please enter a valid numeric code.")
            return
        product = self.controller.search_product(key)

        if product:
            # Show product in the fields
            self.text_code.setText(str(product.upc))
            self.text_description.setText(product.description)
            self.text_price.setText(str(product.price))

            # Disable search until Clear is pressed
            self.btn_search.setEnabled(False)

            self.text_code.setEnabled(True)
            self.text_description.setEnabled(True)
            self.text_price.setEnabled(True)

        else:
            QMessageBox.warning(self, "Not Found", f"No product found with code {key}.")
            self.clear_button_clicked()

    def clear_button_clicked(self):
        self.text_code.setText("")
        self.text_description.setText("")
        self.text_price.setText("")
        self.search_code.clear()

        self.btn_search.setEnabled(True)

    def cancel_button_clicked(self):
        self.close()
        self.menu.show()