import sys
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QStandardItemModel, QStandardItem
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QTableView, QHeaderView)

class ListSales(QWidget):
    """
    A window that displays a table of all recorded sales.

    This widget retrieves sales data from the application's controller,
    formats it into a QStandardItemModel, and presents it inside a QTableView.
    The window is read‑only and provides a simple "Close" button to return
    to the previous menu.

    Parameters
    ----------
    menu : QWidget
        The parent menu window that opened this screen. It is shown again
        when the user closes the ListSales window.

    Attributes
    ----------
    menu : QWidget
        Reference to the parent menu for navigation.
    controller : Controller
        The main application controller used to fetch sales data.
    table : QTableView
        The table widget used to display the sales list.
    """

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
        """
        Handles the Close button click.

        Closes the current window and returns the user to the parent menu.
        """
        self.close()
        self.menu.show()