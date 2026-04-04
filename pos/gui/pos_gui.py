#Import Files
from pos.configuration import Configuration
from pos.controller import Controller
from pos.gui.login import LoginWindow

#Import PyQt6
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton, QLabel)

class PosGUI(QMainWindow):
    """
    Main menu window for the Point of Sale (POS) system.

    This class represents the first screen users see when launching the
    application. It provides navigation to the login window and handles
    initialization of the system configuration and controller.

    Attributes
    ----------
    configuration : Configuration
        The system-wide configuration object. Autosave is enabled here.
    controller : Controller
        The main controller responsible for POS logic.
    login_window : LoginWindow or None
        A reference to the login window, created on demand.
    """

    def __init__(self):
        """
        Initialize the main menu window, configure autosave, and build the UI.
        """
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
        title = QLabel("Point of Sale System")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 20px; font-weight: bold;")
        layout.addWidget(title)

        # Login button
        login_btn = QPushButton("Login")
        login_btn.clicked.connect(self.login_button_clicked)
        layout.addWidget(login_btn)

        # Quit button
        quit_btn = QPushButton("Quit")
        quit_btn.clicked.connect(self.close)
        layout.addWidget(quit_btn)

        # Keep reference to login window
        self.login_window = None
       
    def login_button_clicked(self):
        """
        Handle the Login button click.

        Creates the login window if it does not already exist, hides the
        main menu, and displays the login screen.
        """
        if self.login_window is None:
            self.login_window = LoginWindow(self)

        self.hide()  # hide main menu
        self.login_window.show()
        self.login_window.raise_()
        self.login_window.activateWindow()

    def quit_button_clicked(self):
        """
        Quit the application.
        """
        QApplication.quit()



def main():
    """
    Entry point for launching the POS GUI application.
    """
    app = QApplication(sys.argv)
    window = PosGUI()
    window.show()
    app.exec()

if __name__ == '__main__':
    main()
