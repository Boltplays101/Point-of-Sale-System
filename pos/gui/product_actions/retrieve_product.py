#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QStandardItemModel, QStandardItem
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  
                             QMessageBox, QMenu, QHBoxLayout, QTableView)

class RetrieveProduct(QWidget):
    def __init__(self, menu):
        super().__init__()
        self.menu = menu
        self.controller = menu.dashboard.main_menu.controller

        self.setWindowTitle("Retrieve Product Menu")
        self.setFixedSize(400, 300)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        label = QLabel("Retrieve Product Menu")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(label)

        self.table = QTableView()
        self.model = QStandardItemModel()
        self.model.setHorizontalHeaderLabels(["UPC", "Description", "Price"])
        self.table.setModel(self.model)
        self.table.horizontalHeader().setStretchLastSection(True)

        layout.addWidget(self.table)    

        self.search_word = QLineEdit()

        self.btn_search = QPushButton("Search")
        self.btn_search.clicked.connect(self.search_button_clicked)

        search_layout = QHBoxLayout()
        search_layout.addWidget(self.search_word)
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
        search_text = self.search_word.text()
        products = self.controller.retrieve_products(search_text)

        self.model.removeRows(0, self.model.rowCount()) 

        if products:
            for p in products:
                row = [
                    QStandardItem(str(p.upc)),
                    QStandardItem(p.description),
                    QStandardItem(f"{p.price:.2f}")
                ]
                self.model.appendRow(row)

            # Disable search until Clear is pressed
            self.btn_search.setEnabled(False)

        else:
            QMessageBox.warning(self, "Not Found", f"No product found with text {search_text}.")
            self.clear_button_clicked()

    def clear_button_clicked(self):
        self.model.removeRows(0, self.model.rowCount())
        self.search_word.clear()
        self.btn_search.setEnabled(True)

    def cancel_button_clicked(self):
        self.clear_button_clicked()
        self.close()
        self.menu.show()