#Import Files
from pos.configuration import Configuration
from pos.controller import Controller
from pos.gui.login import LoginWindow

#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  QMessageBox)

#Import Exceptions
from pos.exception.invalid_login_exception import InvalidLoginException
from pos.exception.duplicate_login_exception import DuplicateLoginException
from pos.exception.invalid_logout_exception import InvalidLogoutException
from pos.exception.illegal_access_exception import IllegalAccessException
from pos.exception.illegal_operation_exception import IllegalOperationException
from pos.exception.no_current_sale_exception import NoCurrentSaleException
from pos.exception.invalid_product_exception import InvalidProductException



class PosGUI(QMainWindow):

    def __init__(self):
        super().__init__()
        # set autosave to True to ensure persistence is working
        self.configuration = Configuration()
        self.configuration.__class__.autosave = True
        # Continue here with your code!
        self.controller = Controller()
        self.setWindowTitle("Main Menu")
        self.setFixedSize(350, 250)

        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        central.setLayout(layout)

        # Title
        title = QLabel("Welcome to the System")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 20px; font-weight: bold;")
        layout.addWidget(title)

        # Login button
        login_btn = QPushButton("Login")
        login_btn.setFixedWidth(180)
        login_btn.clicked.connect(self.login_button_clicked)
        layout.addWidget(login_btn)

        # Quit button
        quit_btn = QPushButton("Quit")
        quit_btn.setFixedWidth(180)
        quit_btn.clicked.connect(self.close)
        layout.addWidget(quit_btn)

        # Keep reference to login window
        self.login_window = None
       
    def login_button_clicked(self):
        if self.login_window is None:
            self.login_window = LoginWindow(self)

        self.hide()  # hide main menu
        self.login_window.show()
        self.login_window.raise_()
        self.login_window.activateWindow()

    def quit_button_clicked(self):
        ''' quit the program '''
        
        QApplication.quit()



def main():
    app = QApplication(sys.argv)
    window = PosGUI()
    window.show()
    app.exec()

if __name__ == '__main__':
    main()
