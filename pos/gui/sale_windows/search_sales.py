import sys
from PyQt6.QtCore import Qt, QAbstractTableModel
from PyQt6.QtGui import QStandardItemModel, QStandardItem
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  
                             QMessageBox, QHBoxLayout, QPlainTextEdit, QHeaderView, QTableView)
from pos.controller import Controller
from pos.sale import Sale

class SearchSales(QWidget):
    """
    A window for searching and viewing individual sales.

    This widget allows the user to:
    - Enter a sale ID
    - Retrieve the corresponding Sale object from the controller
    - Display sale metadata (date, total)
    - Display the full sale receipt

    The layout is divided into three vertical sections:
    - Left: (Currently unused placeholder for a future sales table)
    - Middle: Search controls and sale metadata
    - Right: Receipt display

    Parameters
    ----------
    menu : QWidget
        The parent menu window that opened this screen.

    Attributes
    ----------
    menu : QWidget
        Reference to the parent menu for navigation.
    controller : Controller
        The POS controller used to search for sales.
    id_text : QLineEdit
        Input field for entering the sale ID to search.
    date_text : QLineEdit
        Read‑only field showing the sale date.
    total_text : QLineEdit
        Read‑only field showing the sale total.
    receipt_text : QPlainTextEdit
        Displays the full sale receipt.
    """

    def __init__(self, menu):
        super().__init__()
        self.menu = menu
        self.controller:Controller = menu.dashboard.main_menu.controller
        
        self.setWindowTitle("Search Sales")
        self.setMinimumSize(1200,600)
        #self.setFixedSize(1200, 900)
        
        layout = QHBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Left Box
        left_layout = QVBoxLayout()
        left_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Left Title
        left_title = QLabel("Sales Table")
        left_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        left_title.setStyleSheet("font-size: 18px; font-weight: bold;")
        left_layout.addWidget(left_title)
        
        # All Sales Table
        self.table = QTableView()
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
        left_layout.addWidget(self.table)
        
        # Middle Box
        middle_layout = QVBoxLayout()
        middle_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Middle Title
        middle_title = QLabel("Search Sales")
        middle_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        middle_title.setStyleSheet("font-size: 18px; font-weight: bold;")
        middle_layout.addWidget(middle_title)
        
        # Sale ID << Accessable
        id_label = QLabel("Sale ID")
        middle_layout.addWidget(id_label)
        self.id_text = QLineEdit()
        middle_layout.addWidget(self.id_text)
        
        # Sale Date
        date_label = QLabel("Sale Date")
        middle_layout.addWidget(date_label)
        self.date_text = QLineEdit()
        self.date_text.setDisabled(True)
        middle_layout.addWidget(self.date_text)
        
        # Sale Total
        total_label = QLabel("Sale Total")
        middle_layout.addWidget(total_label)
        self.total_text = QLineEdit()
        self.total_text.setDisabled(True)
        middle_layout.addWidget(self.total_text)
        
        # Button Box
        btn_layout = QHBoxLayout()
        btn_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Return Button
        return_btn = QPushButton("Back To Sale Menu")
        return_btn.clicked.connect(self.return_clicked)
        btn_layout.addWidget(return_btn)
        btn_layout.addSpacing(25)
        
        # Search Button
        search_btn = QPushButton("Search")
        search_btn.clicked.connect(self.search_clicked)
        btn_layout.addWidget(search_btn)
        middle_layout.addLayout(btn_layout)
        
        # Right Box
        right_layout = QVBoxLayout()
        right_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Right Title
        right_title = QLabel("Sale Receipt")
        right_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        right_title.setStyleSheet("font-size: 18px; font-weight: bold;")
        right_layout.addWidget(right_title)
        
        # Receipt Display
        self.receipt_text = QPlainTextEdit()
        self.receipt_text.setReadOnly(True)
        right_layout.addWidget(self.receipt_text)
        
        # Collapse Layouts
        layout.addLayout(left_layout, 1)
        layout.addLayout(middle_layout)
        layout.addLayout(right_layout, 1)
        self.setLayout(layout)
        
    def buildTableArray(self) -> list[list]:
        """
        Builds a 2D list representing all sales for use in a table model.

        Returns
        -------
        list[list]
            Each row contains:
            [sale_id, sale_date, customer_total, number_of_items]
        """
        table_array = []
        for sale in self.controller.list_sales():
            table_array.append([sale.id, sale.date, sale.customer_total, sale.get_number_sale_line_items])
            continue
        print(table_array)
        return table_array
    
    def return_clicked(self):
        """
        Returns the user to the sale menu.
        """
        self.close()
        self.menu.show()
    
    def search_clicked(self):
        """
        Searches for a sale using the entered sale ID.

        If found:
        - Displays sale date
        - Displays sale total
        - Displays full receipt

        If not found or invalid input:
        - Shows an error message
        """
        try:
            sale:Sale = self.controller.search_sale(int(self.id_text.text()))
        except:
            QMessageBox.warning(self, "Error", "Can't find Sale. Are you sure you got the ID correct?")
            return
        if sale is None:
            QMessageBox.warning(self, "Error", "Cannot find Sale.")
            return
        self.date_text.setText(str(sale.date))
        self.total_text.setText(str(sale.customer_total))
        self.receipt_text.setPlainText(sale.get_sale_receipt())
        
'''-------------------------------------------------------------------------'''

class SaleTable(QAbstractTableModel):
    """
    A simple table model for displaying sales in a QTableView.

    Parameters
    ----------
    data : list[list]
        A 2D list where each inner list represents a row of sale data.

    Attributes
    ----------
    _data : list[list]
        Internal storage of the table rows.
    """
    def __init__(self, data):
        super().__init__()
        self._data = data
        
    def data(self, index, role):
        if role == Qt.ItemDataRole.DisplayRole: return self._data[index.row()][index.column()]
    
    def rowCount(self, index):
        return len(self._data)
    
    def columnCount(self, index):
        return len(self._data[0])