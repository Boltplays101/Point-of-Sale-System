import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QHBoxLayout, QPushButton, QMessageBox, QPlainTextEdit
from pos.controller import Controller

#Import Exceptions
from pos.exception.no_current_sale_exception import NoCurrentSaleException
from pos.exception.illegal_operation_exception import IllegalOperationException

class SaleLine(QWidget):
    def __init__(self, menu):
        super().__init__()
        self.menu = menu
        self.controller:Controller = menu.dashboard.main_menu.controller
        
        self.setWindowTitle("Sale Line")
        self.setFixedSize(900, 400)
        
        layout = QHBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Left Layout
        left_layout = QVBoxLayout()
        left_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Title
        label = QLabel("Sale Line")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setStyleSheet("font-size: 18px; font-weight: bold;")
        left_layout.addWidget(label)
        
        # UPC
        upc_label = QLabel("Product Code")
        left_layout.addWidget(upc_label)
        self.upc_text = QLineEdit()
        left_layout.addWidget(self.upc_text)
        
        # Quantity
        quantity_label = QLabel("Quantity")
        left_layout.addWidget(quantity_label)
        self.quantity_text = QLineEdit()
        left_layout.addWidget(self.quantity_text)
        
        # Most Recent Item
        recent_label = QLabel("Last Added Item:")
        left_layout.addWidget(recent_label)
        self.recent_text = QLineEdit()
        self.recent_text.setReadOnly(True)
        left_layout.addWidget(self.recent_text)

        # Button Group
        btn_layout = QHBoxLayout()
        btn_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Cancel Button
        self.cancel_btn = QPushButton("Cancel Sale")
        self.cancel_btn.clicked.connect(self.cancel_clicked)
        btn_layout.addWidget(self.cancel_btn)
        btn_layout.addSpacing(20)
        
        # Add Button
        self.add_btn = QPushButton("Add Sale")
        self.add_btn.clicked.connect(self.add_clicked)
        btn_layout.addWidget(self.add_btn)
        btn_layout.addSpacing(20)
        
        # Finish Button
        self.finish_btn = QPushButton("Finish Sale")
        self.finish_btn.clicked.connect(self.finish_clicked)
        btn_layout.addWidget(self.finish_btn)
        
        # Right Layout
        right_layout = QVBoxLayout()
        right_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Finish Widget
        self.finish_text = QPlainTextEdit()
        self.finish_text.setReadOnly(True)
        right_layout.addWidget(self.finish_text)
        
        # Complete Button
        self.complete_btn = QPushButton("Back To Sale Menu")
        self.complete_btn.clicked.connect(self.complete_clicked)
        self.complete_btn.setDisabled(True)
        right_layout.addWidget(self.complete_btn)
        
        # Collapse Layouts
        left_layout.addLayout(btn_layout)
        layout.addLayout(left_layout)
        layout.addLayout(right_layout)
        self.setLayout(layout)
 
    def showEvent(self, event):
        super().showEvent(event)
        try: self.controller.initiate_sale()
        except:
            QMessageBox.warning(self, "Initialization Error!", "There was an error creating a new sale. Did you start another one?")
            self.close()
            self.menu.show()

    ''' # This is never needed. A new widget is created whenever SaleMenu.
    def reset_fields(self):
        self.quantity_text.setEnabled(True)
        self.upc_text.setEnabled(True)
        self.recent_text.setEnabled(True)
        self.cancel_btn.setEnabled(True)
        self.add_btn.setEnabled(True)
        self.finish_btn.setEnabled(True)
        self.complete_btn.setDisabled(True)

        self.quantity_text.clear()
        self.upc_text.clear()
        self.recent_text.clear()
        self.finish_text.clear()
    '''

    def cancel_clicked(self):
        try: self.controller.cancel_current_sale()
        except: QMessageBox.warning(self, "Error", "Something went wrong. Are you sure you initiated the sale properly?")
        self.close()
        self.menu.show()
        
    def add_clicked(self):
        try:
            self.controller.add_new_sale_line_item(float(self.quantity_text.text()), str(self.upc_text.text()))
            self.finish_text.setPlainText(self.controller.print_sale_receipt())
        except:
            QMessageBox.warning(self, "Error", "Cannot add item. Are you sure the upc code is correct?")
            return
        self.recent_text.setText("Last Added Item: " + str(self.controller.print_sale_line_item(self.controller.current_sale.get_number_sale_line_items())))
        self.upc_text.clear()
        self.quantity_text.clear()
        self.upc_text.setFocus()
        
    def finish_clicked(self):
        try:
            final_sale = self.controller.finish_current_sale()
            self.finish_text.setPlainText(final_sale.get_sale_receipt())
        except:
            QMessageBox.warning(self, "Error", "Cannot finish sale. Is there at least 1 item added?")
            return
        self.quantity_text.setDisabled(True)
        self.upc_text.setDisabled(True)
        self.recent_text.setDisabled(True)
        self.cancel_btn.setDisabled(True)
        self.add_btn.setDisabled(True)
        self.finish_btn.setDisabled(True)
        self.complete_btn.setEnabled(True)
        
    def complete_clicked(self):
        self.close()
        self.menu.show()
        
    def initiatlization_error(self):
        QMessageBox.warning(self, "Initialization Error!", "There was an error creating a new sale. Exiting...")
        self.close()
        self.menu.show()