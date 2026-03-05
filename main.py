# main.py
import sys
from PyQt6.QtWidgets import QApplication
from ui.login_widget import LoginWidget
from ui.main_window import MainWindow
from core.utils import resource_path

LOGO_PATH = resource_path("assets/temp_logo.jpg")


def main():
    app = QApplication(sys.argv)

    app.login_widget = LoginWidget(logo_path=LOGO_PATH)
    app.login_widget.show()

    # Only create MainWindow AFTER successful login
    def on_logged_in(session, user):
        print("Opening MainWindow with user:", user.email)
        app.main_window = MainWindow(user=user, logo_path=LOGO_PATH)
        app.main_window.show()
        app.login_widget.hide()

    app.login_widget.logged_in.connect(on_logged_in)

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
