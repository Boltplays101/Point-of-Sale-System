#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  
                             QMessageBox, QMenu, QHBoxLayout)

class SearchProduct(QWidget):
    def __init__(self, menu):
        super().__init__()
        self.menu = menu

        self.setWindowTitle("Search Product Menu")
        self.setFixedSize(400, 300)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        label = QLabel("Search Product Menu")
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

        btn_search = QPushButton("Search")
        btn_search.clicked.connect(self.search_button_clicked)

        btn_clear = QPushButton("Clear")
        btn_clear.clicked.connect(self.clear_button_clicked)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(btn_search)
        buttons_layout.addSpacing(15)
        buttons_layout.addWidget(btn_clear)

        layout.addLayout(buttons_layout)
        
        btn_cancel = QPushButton("Cancel")
        btn_cancel.clicked.connect(self.cancel_button_clicked)
        layout.addWidget(btn_cancel)

        self.setLayout(layout)

    def search_button_clicked(self):
        pass

    def clear_button_clicked(self):
        pass

    def cancel_button_clicked(self):
        self.close()
        self.menu.show()