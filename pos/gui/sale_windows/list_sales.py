import sys
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QStandardItemModel, QStandardItem
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  
                             QMessageBox, QMenu, QHBoxLayout, QTableView, QHeaderView)

class ListSales(QWidget):
    def __init__(self, menu):
        super().__init__()
        self.menu = menu
        self.controller = menu.dashboard.main_menu.controller

        self.setWindowTitle("List of Sales")
        self.setFixedSize(700, 500)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        label = QLabel("List of Sales")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(label)

        self.table = QTableView()
        layout.addWidget(self.table)

        model = QStandardItemModel()
        model.setHorizontalHeaderLabels(["ID", "Date", "Total", "GST", "PST", "Customer Total"])

        sales = self.controller.list_sales()
        for s in sales:
                row = [
                    QStandardItem(str(s.id)),
                    QStandardItem(str(s.date)),
                    QStandardItem(f"{s.total:.2f}"),
                    QStandardItem(f"{s.gst:.2f}"),
                    QStandardItem(f"{s.pst:.2f}"),
                    QStandardItem(f"{s.customer_total:.2f}")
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
        self.close()
        self.menu.show()