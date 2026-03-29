import sys
from pos.configuration import Configuration
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QMessageBox
from PyQt6.QtWidgets import QGridLayout
from pos.controller import Controller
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
        self.setWindowTitle("Login")

        layout = QGridLayout()

        label_username = QLabel("Username")
        self.text_username = QLineEdit()
        label_password = QLabel("Password")
        self.text_password = QLineEdit()
        self.text_password.setEchoMode(QLineEdit.EchoMode.Password)
        self.button_login = QPushButton("Login")
        self.button_quit = QPushButton("Quit")

        layout.addWidget(label_username, 0, 0)
        layout.addWidget(self.text_username, 0, 1)
        layout.addWidget(label_password, 1, 0)
        layout.addWidget(self.text_password, 1, 1)
        layout.addWidget(self.button_login, 2, 0)
        layout.addWidget(self.button_quit, 2, 1)

        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)

        # connect the buttons' clicked signals to the slots below
        self.button_login.clicked.connect(self.login_button_clicked)
        self.button_quit.clicked.connect(self.quit_button_clicked)

    def login_button_clicked(self):
        ''' 'handles controller login '''

        username = self.text_username.text()
        password = self.text_password.text()
        

        try:
            self.controller.login(username, password)
            QMessageBox.information(self, "Login Successful", "You have logged in successfully")
        except DuplicateLoginException:
            QMessageBox.warning(self, "Already logged in")
        except InvalidLoginException:
            QMessageBox.warning(self, "Login Failed", "Incorrect username or password")

        self.text_username.clear()
        self.text_password.clear()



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
