#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  QMessageBox, QTableView, QPlainTextEdit)

#Import files
from pos.gui.sale_windows.sale_line import SaleLine
from pos.gui.sale_windows.search_sales import SearchSales

class SaleMenu(QWidget):
    def __init__(self, dashboard):
        super().__init__()
        self.dashboard = dashboard
        
        self.setWindowTitle("Product Menu")
        self.setFixedSize(300, 200)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        label = QLabel("Sale Menu")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(label)
        
        #Initiate Sale Button 
        initiate_btn = QPushButton("Start New Sale")
        initiate_btn.clicked.connect(self.intiate_button_clicked)
        layout.addWidget(initiate_btn)

        ''' # Don't need this anymore, Search Sales has it.
        #List Sales Button
        list_btn = QPushButton("List Sales")
        list_btn.clicked.connect(self.list_button_clicked)
        layout.addWidget(list_btn)
        '''
        
        #Search Sales Button
        search_btn = QPushButton("Search Existing Sales")
        search_btn.clicked.connect(self.search_button_clicked)
        layout.addWidget(search_btn)

        #Return to Main Menu Button
        return_btn = QPushButton("Return to Main Menu")
        return_btn.clicked.connect(self.return_button_clicked)
        layout.addWidget(return_btn)

        self.setLayout(layout)

        ''' # References aren't needed since nothing references them.
        # References
        self.sale_line_menu = None
        #self.list_sales_menu = None
        '''
        self.search_sales_menu = None

    def intiate_button_clicked(self):
        #if self.sale_line_menu is None: # Don't want persistent windows.
        self.sale_line_menu = SaleLine(self)
        self.hide()
        self.sale_line_menu.show()
        
    def search_button_clicked(self):
        #if self.search_sales_menu is None: # Can't have persistent windows.
        self.search_sales_menu = SearchSales(self)
        self.hide()
        self.search_sales_menu.show()

    ''' # Don't need this anymore.
    def list_button_clicked(self):
        if self.list_sales_menu is None:
            self.list_sales_menu = ListSales(self)
        self.hide()
        self.list_sales_menu.show()
    '''
        
    def return_button_clicked(self):
        self.hide()
        self.dashboard.show()