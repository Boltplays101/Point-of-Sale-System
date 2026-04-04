#Import PyQt6
import sys
from PyQt6.QtCore import Qt
<<<<<<< HEAD
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel)
=======
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel
>>>>>>> 4c6c973ce578b390f890f5fd54325261a289cea6

#Import files
from pos.gui.sale_windows.sale_line import SaleLine
from pos.gui.sale_windows.search_sales import SearchSales

class SaleMenu(QWidget):
    """
    SaleMenu provides the main navigation interface for all sale-related
    operations in the POS system. It acts as a central hub that allows the user
    to perform the following actions:

        • Start a new sale
        • List all recorded sales
        • Search for existing sales
        • Return to the main dashboard

    This window is opened from the Dashboard and can return control back to it.

    Parameters
    ----------
    dashboard : QWidget
        The main dashboard window that launched this menu.
    """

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

    def intiate_button_clicked(self):
<<<<<<< HEAD
        """
        Opens the SaleLine window to begin a new sale.
        Creates the window only once and reuses it.
        """
        if self.sale_line_menu is None:
            self.sale_line_menu = SaleLine(self)
=======
        self.sale_line_menu = SaleLine(self)
>>>>>>> 4c6c973ce578b390f890f5fd54325261a289cea6
        self.hide()
        self.sale_line_menu.show()
        
    def search_button_clicked(self):
<<<<<<< HEAD
        """
        Opens the SearchSales window.
        Creates the window only once and reuses it.
        """
        if self.search_sales_menu is None:
            self.search_sales_menu = SearchSales(self)
=======
        self.search_sales_menu = SearchSales(self)
>>>>>>> 4c6c973ce578b390f890f5fd54325261a289cea6
        self.hide()
        self.search_sales_menu.show()

    ''' # Don't need this anymore.
    def list_button_clicked(self):
        """
        Opens the ListSales window.
        Creates the window only once and reuses it.
        """
        if self.list_sales_menu is None:
            self.list_sales_menu = ListSales(self)
        self.hide()
        self.list_sales_menu.show()
    '''
        
    def return_button_clicked(self):
        """
        Returns the user to the main dashboard.
        """
        self.hide()
        self.dashboard.show()