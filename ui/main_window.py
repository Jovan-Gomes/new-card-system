
# from PyQt6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QStackedWidget, QFrame, QVBoxLayout
# from PyQt6.QtGui import QIcon, QPalette, QColor

# from .sidebar import Sidebar
# from .pages.dashboard import DashboardPage
# from .pages.customers import CustomersPage
# from .pages.issue_card import IssueCardPage
# from .pages.recharge import RechargePage
# from .pages.transactions import TransactionsPage


# class MainWindow(QMainWindow):
#     def __init__(self, user, logo_path=None):
#         super().__init__()

#         self.user = user
#         self.logo_path = logo_path

#         self.setWindowTitle("Petrol Pump Prepaid Card System")
#         self.resize(1200, 760)

#         # Apply window icon if logo exists
#         if self.logo_path:
#             self.setWindowIcon(QIcon(self.logo_path))

#         # Main layout
#         central = QWidget()
#         root_layout = QHBoxLayout(central)
#         root_layout.setContentsMargins(0, 0, 0, 0)
#         root_layout.setSpacing(0)

#         # Sidebar
#         self.sidebar = Sidebar()
#         self.sidebar.navigate.connect(self.switch_page)
#         root_layout.addWidget(self.sidebar)

#         #Content Wrapper
#         self.content = QFrame()
#         self.content.setStyleSheet("background-color: #FFFFFF;")
#         content_layout = QVBoxLayout(self.content)
#         content_layout.setContentsMargins(15, 15, 15, 15)

#         # Pages
#         self.pages = QStackedWidget()
#         self.page_map = {
#             "dashboard": DashboardPage(self.user),
#             "customers": CustomersPage(),
#             "issue_card": IssueCardPage(),
#             "recharge": RechargePage(self.user.id),
#             "transactions": TransactionsPage(self.user.id)
#         }

#         for page in self.page_map.values():
#             self.pages.addWidget(page)

#         content_layout.addWidget(self.pages)
#         root_layout.addWidget(self.content)

#         self.setCentralWidget(central)

#         # Default page
#         self.sidebar.activate("dashboard")
#         self.switch_page("dashboard")

#     def switch_page(self, key):
#         if self.pages.currentWidget() == self.page_map[key]:
#             return

#         self.pages.setCurrentWidget(self.page_map[key])
#         #self.sidebar.activate(key)

#         if key == "dashboard":
#             self.page_map["dashboard"].refreshDashboard()



from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout,
    QStackedWidget, QFrame, QVBoxLayout
)
from PyQt6.QtGui import QIcon, QFontDatabase

from .sidebar import Sidebar
from .pages.dashboard import DashboardPage
from .pages.customers import CustomersPage
from .pages.issue_card import IssueCardPage
from .pages.recharge import RechargePage
from .pages.transactions import TransactionsPage
from core.utils import resource_path


class MainWindow(QMainWindow):
    def __init__(self, user, logo_path=None):
        super().__init__()

        self.user = user
        self.logo_path = resource_path(logo_path) if logo_path else None

        self.setWindowTitle("Petrol Pump Prepaid Card System")
        self.resize(1200, 760)

        # Load global stylesheet
        self.load_styles()

        # Load custom fonts
        QFontDatabase.addApplicationFont(resource_path("fonts/Inter-Regular.ttf"))
        QFontDatabase.addApplicationFont(resource_path("fonts/Inter-Bold.ttf"))

        if self.logo_path:
            self.setWindowIcon(QIcon(self.logo_path))

        # Root layout
        central = QWidget()
        root_layout = QHBoxLayout(central)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        # Sidebar
        self.sidebar = Sidebar()
        self.sidebar.setObjectName("sidebar") # For QSS targeting
        self.sidebar.navigate.connect(self.switch_page)
        root_layout.addWidget(self.sidebar)

        # Content wrapper
        self.content = QFrame()
        # Removed hardcoded background-color to let QSS handle it
        content_layout = QVBoxLayout(self.content)
        content_layout.setContentsMargins(0, 0, 0, 0) # Page handles its own margins

        # Pages
        self.pages = QStackedWidget()
        self.page_map = {
            "dashboard": DashboardPage(self.user),
            "customers": CustomersPage(),
            "issue_card": IssueCardPage(),
            "recharge": RechargePage(self.user.id),
            "transactions": TransactionsPage(self.user.id)
        }

        for page in self.page_map.values():
            self.pages.addWidget(page)

        content_layout.addWidget(self.pages)
        root_layout.addWidget(self.content)

        self.setCentralWidget(central)

        # Default page
        self.sidebar.activate("dashboard")
        self.switch_page("dashboard")

    def load_styles(self):
        try:
            with open(resource_path("ui/style.qss"), "r") as f:
                self.setStyleSheet(f.read())
        except Exception as e:
            print(f"Error loading stylesheet: {e}")

    def switch_page(self, key):
        if self.pages.currentWidget() == self.page_map[key]:
            return

        self.pages.setCurrentWidget(self.page_map[key])

        if key == "dashboard":
            self.page_map["dashboard"].refreshDashboard()
