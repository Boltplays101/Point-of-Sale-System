import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import *
from pos.controller import Controller


class SaleLineMenu(QWidget):
    def __init__(self, menu):
        super().__init__()
        self.menu = menu
        self.controller:Controller = menu.dashboard.main_menu.controller
        
        self.setWindowTitle("Sale Line Started")
        #self.setFixedSize(1000, 1000)
        
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Title
        label = QLabel("Sale Line")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(label)
        
        # Quantity
        quantity_label = QLabel("Quantity")
        layout.addWidget(quantity_label)
        self.quantity_text = QLineEdit()
        self.quantity_text.setInputMask('d')
        layout.addWidget(self.quantity_text)
        
        # UPC
        upc_label = QLabel("Product Code")
        layout.addWidget(upc_label)
        self.upc_text = QLineEdit()
        self.upc_text.setInputMask('00000000')
        layout.addWidget(self.upc_text)
        
        # Button Group
        btn_layout = QHBoxLayout()
        
        # Cancel Button
        cancel_btn = QPushButton("Cancel Sale")
        cancel_btn.clicked.connect(self.cancel_clicked)
        btn_layout.addWidget(cancel_btn)
        btn_layout.addSpacing(20)
        
        # Finish Button
        finish_btn = QPushButton("Finish Sale")
        finish_btn.clicked.connect(self.funtion)
        btn_layout.addWidget(finish_btn)
        
        # Collapse Layouts
        layout.addLayout(btn_layout)
        self.setLayout(layout)
        
        try: self.controller.initiate_sale()
        except: self.initiatlization_error()
        
    def cancel_clicked(self):
        self.close()
        self.menu.show()
        
    def initiatlization_error(self):
        QMessageBox.warning(self, "Initialization Error!", "There was an error creating a new sale. Exiting...")
        self.close()
        self.menu.show()