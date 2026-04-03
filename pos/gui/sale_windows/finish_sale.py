import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import *
from pos.controller import Controller

class FinishSale(QWidget):
    def __init__(self, menu, receipt):
        super().__init__()
        self.menu = menu
        self.controller:Controller = menu.dashboard.main_menu.controller
        
        self.setWindowTitle("Sale Line")
        self.setFixedSize(400, 600)
        
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        text_box = QPlainTextEdit(receipt)
        layout.addWidget(text_box)
        
        confirmation_btn = QPushButton("Confirm")
        confirmation_btn.clicked.connect(self.confirm_receipt)
        layout.addWidget(confirmation_btn)
        
        self.setLayout(layout)
        
    def confirm_receipt(self):
        self.close()
        self.menu.show()