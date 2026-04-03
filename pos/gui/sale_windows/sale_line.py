import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QHBoxLayout, QPushButton, QMessageBox, QPlainTextEdit
from pos.controller import Controller

class SaleLine(QWidget):
    def __init__(self, menu):
        super().__init__()
        self.menu = menu
        self.controller:Controller = menu.dashboard.main_menu.controller
        
        self.setWindowTitle("Sale Line")
        self.setFixedSize(800, 400)
        
        outer_layout = QHBoxLayout()
        outer_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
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
        layout.addWidget(self.quantity_text)
        
        # UPC
        upc_label = QLabel("Product Code")
        layout.addWidget(upc_label)
        self.upc_text = QLineEdit()
        layout.addWidget(self.upc_text)
        
        ## Most Recent Item
        recent_label = QLabel("Last Added Item:")
        layout.addWidget(recent_label)
        self.recent_text = QLineEdit()
        self.recent_text.setReadOnly(True)
        layout.addWidget(self.recent_text)

        # Button Group
        btn_layout = QHBoxLayout()
        
        ## Cancel Button
        cancel_btn = QPushButton("Cancel Sale")
        cancel_btn.clicked.connect(self.cancel_clicked)
        btn_layout.addWidget(cancel_btn)
        btn_layout.addSpacing(20)
        
        ## Add Button
        add_btn = QPushButton("Add Sale")
        add_btn.clicked.connect(self.add_clicked)
        btn_layout.addWidget(add_btn)
        btn_layout.addSpacing(20)
        
        ## Finish Button
        finish_btn = QPushButton("Finish Sale")
        finish_btn.clicked.connect(self.finish_clicked)
        btn_layout.addWidget(finish_btn)
        
        # Finish Widget
        self.finish_text = QPlainTextEdit()
        
        
        # Collapse Layouts
        layout.addLayout(btn_layout)
        self.setLayout(layout)
        
        try: self.controller.initiate_sale()
        except: self.initiatlization_error()
        
    def cancel_clicked(self):
        try: self.controller.cancel_current_sale()
        except: QMessageBox.warning(self, "What.", "How did you get this?")
        self.close()
        self.menu.show()
        
    def add_clicked(self):
        try: self.controller.add_new_sale_line_item(float(self.quantity_text.text()), str(self.upc_text.text()))
        except:
            QMessageBox.warning(self, "Error", "Cannot add item.")
            return
        self.recent_text.setText("Last Added Item: " + str(self.controller.print_sale_line_item(self.controller.current_sale.get_number_sale_line_items())))
        
    def finish_clicked(self):
        try:
            receipt = self.controller.print_sale_receipt()
            self.controller.finish_current_sale()
        except:
            QMessageBox.warning(self, "Error", "Cannot finish sale, cancel and retry?")
            return
        self.menu.finish_sale_when_sale_line_open(receipt)
        self.close()
        
    def initiatlization_error(self):
        QMessageBox.warning(self, "Initialization Error!", "There was an error creating a new sale. Exiting...")
        self.close()
        self.menu.show()