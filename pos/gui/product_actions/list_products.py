#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  
                             QMessageBox, QMenu, QHBoxLayout, QListWidget)

class ListProducts(QWidget):
    def __init__(self, menu):
        super().__init__()
        self.menu = menu
        self.controller = menu.dashboard.main_menu.controller

        self.setWindowTitle("Retrieve Product Menu")

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        label = QLabel("Retrieve Product Menu")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(label)

        self.list_widget = QListWidget()
        layout.addWidget(self.list_widget)

        products = self.controller.list_products()
        print_list = []
        for p in products:
                text = ""    
                text = (str(p.upc))
                text = text + "; " + (p.description)
                text = text + "; " + (str(p.price))
                print_list.append(text)
        
        self.list_widget.addItems(print_list)

        btn_cancel = QPushButton("Cancel")
        btn_cancel.clicked.connect(self.cancel_button_clicked)
        layout.addWidget(btn_cancel)

        self.setLayout(layout)

    def cancel_button_clicked(self):
        self.list_widget.clear()
        self.close()
        self.menu.show()
