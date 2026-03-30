import sys
from pos.configuration import Configuration
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QMessageBox, QVBoxLayout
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
        self.setWindowTitle("Main Menu")
        self.setFixedSize(300, 200)

        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmnetFlag.AlignCenter)
        central.setLayout(layout)

        title = QLabel("POS")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(title)

        login_btn = QPushButton("Login")
        login_btn.setFixedWidth(150)
        login_btn.clicked.connect(self.close)
        layout.addWidget(login_btn)

        quit_btn = QPushButton("Quit")
        quit_btn.setFixedWidth(150)
        quit_btn.clicked.connect(self.close)
        layout.addWidget(quit_btn)

        self.setLayout(layout)
       
        # connect the buttons' clicked signals to the slots below
        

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
