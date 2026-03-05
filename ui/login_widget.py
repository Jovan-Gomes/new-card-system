# ui/login_widget.py

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout,
    QHBoxLayout, QMessageBox, QFrame, QGraphicsDropShadowEffect
)
from PyQt6.QtGui import QPixmap, QColor
from core.supabase_client import signup, signin
from core.logger import logger


class LoginWidget(QWidget):
    logged_in = pyqtSignal(object, object)  # session, user

    def __init__(self, logo_path=None, parent=None):
        super().__init__(parent)
        self.logo_path = logo_path
        self.setWindowTitle("Login - Petrol Card System")
        self.setFixedSize(400, 550)
        self.init_ui()

    def init_ui(self):
        # Apply local styling for the login screen background
        self.setStyleSheet("""
            QWidget {
                background-color: #f0fdf4;
            }
        """)

        main_layout = QVBoxLayout(self)
        main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Login Card
        card = QFrame()
        card.setObjectName("card_frame")
        card.setFixedSize(340, 480)
        card.setStyleSheet("""
            QFrame#card_frame {
                background-color: white;
                border-radius: 20px;
                border: 1px solid #d1fae5;
            }
        """)
        
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(30)
        shadow.setYOffset(10)
        shadow.setColor(QColor(0, 0, 0, 30))
        card.setGraphicsEffect(shadow)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(30, 40, 30, 40)
        layout.setSpacing(15)

        # Logo
        if self.logo_path:
            pix = QPixmap(self.logo_path).scaledToWidth(120, Qt.TransformationMode.SmoothTransformation)
            logo = QLabel()
            logo.setPixmap(pix)
            logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
            layout.addWidget(logo)
            layout.addSpacing(10)

        # Title
        title = QLabel("Welcome Back")
        title.setStyleSheet("font-size: 22px; font-weight: 800; color: #064e3b;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        subtitle = QLabel("Login to manage your system")
        subtitle.setStyleSheet("font-size: 13px; color: #059669; margin-bottom: 10px;")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(subtitle)

        # Email
        self.email = QLineEdit()
        self.email.setPlaceholderText("Email Address")
        self.email.setMinimumHeight(45)
        layout.addWidget(self.email)

        # Password
        self.password = QLineEdit()
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.EchoMode.Password)
        self.password.setMinimumHeight(45)
        layout.addWidget(self.password)

        layout.addSpacing(10)

        # Buttons
        self.login_btn = QPushButton("Sign In")
        self.login_btn.setObjectName("primary_btn")
        self.login_btn.setMinimumHeight(48)
        self.login_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        layout.addWidget(self.login_btn)

        self.signup_btn = QPushButton("Create Account")
        self.signup_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.signup_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: #059669;
                font-weight: 600;
                border: none;
            }
            QPushButton:hover {
                color: #047857;
                text-decoration: underline;
            }
        """)
        layout.addWidget(self.signup_btn)

        # Events
        self.login_btn.clicked.connect(self.on_login)
        self.signup_btn.clicked.connect(self.on_signup)

        layout.addStretch()
        main_layout.addWidget(card)

    def extract_session_user(self, res):
        session = res.get("session")
        user = res.get("user") or (session.user if session else None)
        return session, user

    def on_login(self):
        email = self.email.text().strip()
        pwd = self.password.text().strip()

        if not email or not pwd:
            QMessageBox.warning(self, "Missing Info", "Please enter both email and password.")
            return

        res = signin(email, pwd)
        if "error" in res and res["error"]:
            logger.error(f"Login failed: {res['error']}")
            QMessageBox.critical(self, "Login Failed", res["error"])
            return

        session, user = self.extract_session_user(res)
        if session and user:
            logger.info(f"User logged in: {user.email}")
            self.logged_in.emit(session, user)
        else:
            QMessageBox.warning(self, "Error", "Invalid credentials or session error.")

    def on_signup(self):
        email = self.email.text().strip()
        pwd = self.password.text().strip()

        if not email or not pwd:
            QMessageBox.warning(self, "Missing Info", "Please enter both email and password.")
            return

        res = signup(email, pwd)
        if "error" in res and res["error"]:
            logger.error(f"Signup failed: {res['error']}")
            QMessageBox.critical(self, "Sign Up Failed", res["error"])
            return

        session, user = self.extract_session_user(res)
        if session and user:
            logger.info(f"New user registered: {user.email}")
            QMessageBox.information(self, "Success", "Account created! You are now logged in.")
            self.logged_in.emit(session, user)
        else:
            QMessageBox.information(self, "Pending", "Registration initiated. Please check your email if verification is required.")
