import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  QMessageBox, QHBoxLayout, QPlainTextEdit, QTableView, QHeaderView
from PyQt6.QtGui import QStandardItemModel, QStandardItem
from pos.controller import Controller
from pos.sale import Sale

class SearchSales(QWidget):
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

    def return_clicked(self):
        self.close()
        self.menu.show()
    
    def search_clicked(self):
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