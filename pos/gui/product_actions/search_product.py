#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  
                             QMessageBox, QMenu, QHBoxLayout)

class SearchProduct(QWidget):
    def __init__(self, menu):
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
        self.text_code.setText("")
        self.text_description.setText("")
        self.text_price.setText("")
        self.search_code.clear()

        self.btn_search.setEnabled(True)

    def cancel_button_clicked(self):
        self.close()
        self.menu.show()