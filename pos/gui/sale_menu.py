#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  QMessageBox, QTableView, QPlainTextEdit)

#Import files
from pos.gui.sale_windows.sale_line_menu import SaleLineMenu


class SaleMenu(QWidget):
    def __init__(self, dashboard):
        super().__init__()
        self.dashboard = dashboard
        
        self.setWindowTitle("Product Menu")
        self.setFixedSize(500, 300)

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
        
        #Seach Sales Button

        #Return to Main Menu Button
        return_btn = QPushButton("Return to Main Menu")
        return_btn.clicked.connect(self.return_button_clicked)
        layout.addWidget(return_btn)

        self.setLayout(layout)
        
        #Window Refs
        self.initiate_menu = None
        
    def intiate_button_clicked(self):
        if self.initiate_menu is None: self.initiate_menu = SaleLineMenu(self)
        self.hide()
        self.initiate_menu.show()
        
    def return_button_clicked(self):
        self.hide()
        self.dashboard.show()