
# from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QSizePolicy
# from PyQt6.QtGui import QIcon, QFont
# from PyQt6.QtCore import Qt, pyqtSignal, QSize

# class Sidebar(QWidget):
#     navigate = pyqtSignal(str)

#     def __init__(self):
#         super().__init__()

#         self.setFixedWidth(220)
#         self.setObjectName("sidebar")

#         self.setStyleSheet("""
#             QWidget#sidebar {
#                 background-color: #F8F9FA;
#             }
#             QPushButton {
#                 background-color: transparent;
#                 border: none;
#                 padding: 10px 14px;
#                 text-align: left;
#                 font-size: 14px;
#                 color: #333;
#                 border-radius: 6px;
#             }
#             QPushButton:hover {
#                 background-color: #E8E9EB;
#             }
#             QPushButton:checked {
#                 background-color: #DDE3EB;
#                 font-weight: bold;
#             }
#         """)

#         layout = QVBoxLayout()
#         layout.setContentsMargins(12, 18, 12, 18)
#         layout.setSpacing(10)

#         #Logo/Title Section
#         title = QLabel("Control Panel")
#         title.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
#         title.setAlignment(Qt.AlignmentFlag.AlignCenter)
#         layout.addWidget(title)

#         icon_map = {
#             "dashboard": QIcon.fromTheme("view-statistics"),
#             "customers": QIcon.fromTheme("user-group"),
#             "issue_card": QIcon.fromTheme("credit-card"),
#             "recharge": QIcon.fromTheme("wallet"),
#             "transactions": QIcon.fromTheme("view-list")
#         }

#         """import os

#         BASE_DIR = os.path.dirname(os.path.abspath(__file__))
#         ICON_DIR = os.path.join(BASE_DIR, "..", "assets", "icons")

#         icon_map = {
#             "dashboard": QIcon(os.path.join(ICON_DIR, "dashboard.png")),
#             "customers": QIcon(os.path.join(ICON_DIR, "customers.png")),
#             "issue_card": QIcon(os.path.join(ICON_DIR, "issue_card.png")),
#             "recharge": QIcon(os.path.join(ICON_DIR, "recharge.png")),
#             "transactions": QIcon(os.path.join(ICON_DIR, "transactions.png")),
#         }"""

#         self.buttons = {}
#         pages = [
#             ("Dashboard", "dashboard"),
#             ("Customers", "customers"),
#             ("Issue Card", "issue_card"),
#             ("Recharge", "recharge"),
#             ("Transactions", "transactions")
#         ]

#         for label, key in pages:
#             btn = QPushButton(label)
#             btn.setIcon(icon_map.get(key, QIcon.fromTheme("folder")))
#             btn.setIconSize(QSize(18, 18))
#             btn.setCheckable(True)
#             btn.clicked.connect(lambda _, k=key: self.activate(k))
            
#             self.buttons[key] = btn
#             layout.addWidget(btn)

#         layout.addStretch()
#         self.setLayout(layout)

#     def activate(self, key):
#         #if self.buttons[key].isChecked():
#         #    return

#         for k, btn in self.buttons.items():
#             btn.setChecked(k == key)
#         self.navigate.emit(key)

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QFrame
from PyQt6.QtGui import QIcon
from PyQt6.QtCore import Qt, pyqtSignal, QSize
import os


class Sidebar(QWidget):
    navigate = pyqtSignal(str)

    def __init__(self):
        super().__init__()

        self.setFixedWidth(260)
        self.setObjectName("sidebar")

        self.setStyleSheet("""
            QWidget#sidebar {
                background-color: #0f172a;
            }
            QLabel#brand {
                color: #f8fafc;
                font-size: 18px;
                font-weight: bold;
                padding: 8px 0;
            }
            QLabel#subtitle {
                color: #64748b;
                font-size: 12px;
            }
            QPushButton {
                background-color: transparent;
                border: none;
                padding: 12px 16px;
                text-align: left;
                font-size: 14px;
                color: #94a3b8;
                border-radius: 8px;
                margin: 2px 0;
            }
            QPushButton:hover {
                background-color: #1e293b;
                color: #e2e8f0;
            }
            QPushButton:checked {
                background-color: #0d9488;
                color: #ffffff;
                font-weight: 600;
            }
            QFrame#separator {
                background-color: #1e293b;
                max-height: 1px;
            }
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 24, 16, 24)
        layout.setSpacing(4)

        # Brand
        brand = QLabel("Control Panel")
        brand.setObjectName("brand")
        layout.addWidget(brand)

        subtitle = QLabel("Petrol Pump Management")
        subtitle.setObjectName("subtitle")
        layout.addWidget(subtitle)

        layout.addSpacing(24)

        # Separator
        sep = QFrame()
        sep.setObjectName("separator")
        sep.setFrameShape(QFrame.Shape.HLine)
        layout.addWidget(sep)

        layout.addSpacing(16)

        nav_label = QLabel("NAVIGATION")
        nav_label.setStyleSheet(
            "color: #64748b; font-size: 11px; font-weight: 600; letter-spacing: 1px;"
        )
        layout.addWidget(nav_label)
        layout.addSpacing(8)

        # Icon mapping
        icon_map = {
            "dashboard": "view-statistics",
            "customers": "system-users",
            "issue_card": "payment-card",
            "recharge": "wallet",
            "transactions": "view-list-details"
        }

        self.buttons = {}
        pages = [
            ("Dashboard", "dashboard"),
            ("Customers", "customers"),
            ("Issue Card", "issue_card"),
            ("Recharge", "recharge"),
            ("Transactions", "transactions")
        ]

        for label, key in pages:
            btn = QPushButton(f"  {label}")

            icon = QIcon.fromTheme(icon_map.get(key, "folder"))
            if icon.isNull():
                icon = QIcon.fromTheme("folder")

            btn.setIcon(icon)
            btn.setIconSize(QSize(20, 20))
            btn.setCheckable(True)
            btn.setMinimumHeight(44)
            btn.clicked.connect(lambda _, k=key: self.activate(k))

            self.buttons[key] = btn
            layout.addWidget(btn)

        layout.addStretch()

        footer = QLabel("v1.0.0")
        footer.setStyleSheet("color: #475569; font-size: 11px;")
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(footer)

    def activate(self, key):
        for k, btn in self.buttons.items():
            btn.setChecked(k == key)
        self.navigate.emit(key)
