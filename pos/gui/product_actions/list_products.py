#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QStandardItemModel, QStandardItem
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  
                             QMessageBox, QMenu, QHBoxLayout, QTableView, QHeaderView)

class ListProducts(QWidget):
    """
    A PyQt6 window that displays all products currently stored in the POS system.

    This widget retrieves product data from the controller, formats it into a
    QStandardItemModel, and displays it in a non-editable QTableView. The user
    can close the window to return to the previous menu.

    Parameters
    ----------
    menu : QWidget
        The parent menu window that opened this ListProducts window.
        When this window closes, control returns to `menu`.
    """

    def __init__(self, menu):
        """
        Initialize the ListProducts window, build the UI, and populate the table
        with product data retrieved from the controller.
        """
        super().__init__()
        self.menu = menu
        self.controller = menu.dashboard.main_menu.controller

        self.setWindowTitle("List Product Menu")
        self.setFixedSize(400, 300)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        label = QLabel("List of Products")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(label)

        self.table = QTableView()
        layout.addWidget(self.table)

        model = QStandardItemModel()
        model.setHorizontalHeaderLabels(["UPC", "Description", "Price"])

        products = self.controller.list_products()
        for p in products:
                row = [
                    QStandardItem(str(p.upc)),
                    QStandardItem(p.description),
                    QStandardItem(f"{p.price:.2f}")
                ]
                model.appendRow(row)
        
        self.table.setModel(model)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.resizeColumnsToContents()
        self.table.setSelectionBehavior(QTableView.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QTableView.EditTrigger.NoEditTriggers)

        btn_cancel = QPushButton("Close")
        btn_cancel.clicked.connect(self.cancel_button_clicked)
        layout.addWidget(btn_cancel)

        self.setLayout(layout)

    def cancel_button_clicked(self):
        """
        Closes the ListProducts window and returns to the parent menu.
        """
        self.close()
        self.menu.show()