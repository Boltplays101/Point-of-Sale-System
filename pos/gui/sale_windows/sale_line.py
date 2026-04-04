import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QHBoxLayout, QPushButton, QMessageBox, QPlainTextEdit
from pos.controller import Controller

#Import Exceptions
from pos.exception.illegal_operation_exception import IllegalOperationException

class SaleLine(QWidget):
    """
    A window for creating and managing a single sale transaction.

    This widget provides the UI for:
    - Starting a new sale
    - Adding sale line items (quantity + UPC)
    - Displaying the running receipt
    - Finishing or canceling the sale
    - Returning to the sale menu after completion

    The class interacts directly with the application's `Controller`,
    which handles all business logic. The widget itself focuses solely
    on user interaction, validation, and presentation.

    Parameters
    ----------
    menu : QWidget
        The parent menu window that opened this screen. It is shown again
        when the user exits or completes the sale.

    Attributes
    ----------
    menu : QWidget
        Reference to the parent menu for navigation.
    controller : Controller
        The POS controller responsible for sale operations.
    quantity_text : QLineEdit
        Input field for the quantity of the item being added.
    upc_text : QLineEdit
        Input field for the product UPC.
    recent_text : QLineEdit
        Read‑only field showing the most recently added sale line item.
    finish_text : QPlainTextEdit
        Displays the running or final sale receipt.
    cancel_btn, add_btn, finish_btn, complete_btn : QPushButton
        Buttons controlling sale flow.
    """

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
        
        # Quantity
        quantity_label = QLabel("Quantity")
        left_layout.addWidget(quantity_label)
        self.quantity_text = QLineEdit()
        left_layout.addWidget(self.quantity_text)
        
        # UPC
        upc_label = QLabel("Product Code")
        left_layout.addWidget(upc_label)
        self.upc_text = QLineEdit()
        left_layout.addWidget(self.upc_text)
        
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
        
        try:
            self.controller.initiate_sale()
        except:
            self.initiatlization_error()
 
    def showEvent(self, event):
        """
        Ensures a sale is active whenever the widget becomes visible.

        If no sale exists (e.g., user canceled previously), a new one
        is automatically created. If creation fails, the user is returned
        to the menu.
        """
        super().showEvent(event)
        try:
            if self.controller.current_sale is None:
                self.controller.initiate_sale()
            self.reset_fields()
        except IllegalOperationException:
            self.initiatlization_error()

    def reset_fields(self):
        """
        Resets all input fields and re-enables the UI for a fresh sale.

        Called when the widget is shown or after a sale is completed.
        """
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

    def cancel_clicked(self):
        """
        Cancels the current sale and returns to the sale menu.

        If cancellation fails (which should not normally happen),
        a warning is shown.
        """
        try:
            self.controller.cancel_current_sale()
        except:
            QMessageBox.warning(self, "What.", "How did you get this?")
        self.close()
        self.menu.show()
        
    def add_clicked(self):
        """
        Adds a new sale line item using the entered quantity and UPC.

        Updates:
        - Running receipt
        - Most recent item display

        If the controller rejects the input, an error message is shown.
        """
        try:
            self.controller.add_new_sale_line_item(float(self.quantity_text.text()), str(self.upc_text.text()))
            self.finish_text.setPlainText(self.controller.print_sale_receipt())
        except:
            QMessageBox.warning(self, "Error", "Cannot add item.")
            return
        self.recent_text.setText("Last Added Item: " + str(self.controller.print_sale_line_item(self.controller.current_sale.get_number_sale_line_items())))
        
        self.quantity_text.clear()
        self.upc_text.clear()

        self.upc_text.setFocus()
        
    def finish_clicked(self):
        """
        Finalizes the sale and displays the completed receipt.

        After finishing:
        - All input fields are disabled
        - Only the 'Back to Sale Menu' button remains enabled
        """
        try:
            final_sale = self.controller.finish_current_sale()
            self.finish_text.setPlainText(final_sale.get_sale_receipt())
        except:
            QMessageBox.warning(self, "Error", "Cannot finish sale, cancel and retry?")
            return
        self.quantity_text.setDisabled(True)
        self.upc_text.setDisabled(True)
        self.recent_text.setDisabled(True)
        self.cancel_btn.setDisabled(True)
        self.add_btn.setDisabled(True)
        self.finish_btn.setDisabled(True)
        self.complete_btn.setEnabled(True)
        
    def complete_clicked(self):
        """
        Returns the user to the sale menu after a completed sale.
        """
        self.close()
        self.menu.show()
        
    def initiatlization_error(self):
        """
        Displays an error when a new sale cannot be created.

        The user is returned to the sale menu immediately.
        """
        QMessageBox.warning(self, "Initialization Error!", "There was an error creating a new sale. Exiting...")
        self.close()
        self.menu.show()