#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,  QMessageBox)

#Import Exceptions
from pos.exception.invalid_login_exception import InvalidLoginException
from pos.exception.duplicate_login_exception import DuplicateLoginException

#Import Files
from pos.gui.dashboard import DashboardWindow

class LoginWindow(QWidget):
    def __init__(self, main_menu):
        super().__init__()
        self.controller = main_menu.controller 
        self.main_menu = main_menu

        self.setWindowTitle("Login")
        self.setFixedSize(300,200)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        #Title
        title = QLabel("Login")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(title)

        #Username
        self.username = QLineEdit()
        self.username.setPlaceholderText("Username")
        layout.addWidget(self.username)

        #Password
        self.password = QLineEdit()
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.EchoMode.Password)
        layout.addWidget(self.password)

        #Login Button
        login_btn = QPushButton("Submit")
        login_btn.clicked.connect(self.submit_login)
        layout.addWidget(login_btn)

        #Cancel Button
        cancel_btn = QPushButton("Cancel")
        cancel_btn.clicked.connect(self.cancel_login)
        layout.addWidget(cancel_btn)

        self.setLayout(layout)

        #Reference
        self.dashboard = None

    def submit_login(self):
        username = self.username.text()
        password = self.password.text()

        try:
            self.controller.login(username, password)
            self.dashboard = DashboardWindow(self.main_menu)   # keep a reference
            self.dashboard.show()
            self.close()
        except DuplicateLoginException:
            QMessageBox.warning(self, "Already logged in")
        except InvalidLoginException:
            QMessageBox.warning(self, "Login Failed", "Incorrect username or password")

        self.username.clear()
        self.password.clear()

    def cancel_login(self):
        self.close()
        self.main_menu.show()