
# from PyQt6.QtWidgets import (
#     QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
#     QMessageBox, QScrollArea, QFrame
# )
# from PyQt6.QtCore import Qt
# from core.supabase_client import find_customers, toggle_customer_status, get_customer_by_card

# class CustomersPage(QWidget):
#     def __init__(self, parent=None):
#         super().__init__(parent)
#         self.selected_customer = None
#         self.result_frames = []
#         self.init_ui()

#     def init_ui(self):
#         root = QVBoxLayout()
#         root.setContentsMargins(20, 20, 20, 20)
#         root.setSpacing(12)

#         # Search row
#         row = QHBoxLayout()
#         self.search_input = QLineEdit()
#         self.search_input.setPlaceholderText("Search by name or card ID")
#         row.addWidget(self.search_input)

#         self.btn_search = QPushButton("Search")
#         self.btn_search.clicked.connect(self.on_search)
#         row.addWidget(self.btn_search)

#         self.btn_clear = QPushButton("Clear")
#         self.btn_clear.clicked.connect(self.on_clear)
#         row.addWidget(self.btn_clear)

#         root.addLayout(row)

#         # Scroll area for results
#         self.scroll = QScrollArea()
#         self.scroll.setWidgetResizable(True)
#         self.results_container = QWidget()
#         self.results_layout = QVBoxLayout()
#         self.results_layout.setSpacing(8)
#         self.results_layout.setContentsMargins(0,0,0,0)
#         self.results_container.setLayout(self.results_layout)
#         self.scroll.setWidget(self.results_container)

#         root.addWidget(self.scroll)

#         self.setLayout(root)

#         # initial load - list recent customers
#         self.load_customers("")

#     def clear_results(self):
#         # remove widgets
#         while self.results_layout.count():
#             item = self.results_layout.takeAt(0)
#             widget = item.widget()
#             if widget:
#                 widget.deleteLater()
#         self.result_frames.clear()

#     def create_result_row(self, customer):
#         """
#         customer is a dict with keys: card_number, full_name, current_balance, is_active, ...
#         """
#         frame = QFrame()
#         frame.setFrameShape(QFrame.Shape.StyledPanel)
#         frame.setStyleSheet("background-color: white; border-radius: 6px;")
#         frame.setProperty("card_number", customer.get("card_number"))

#         layout = QHBoxLayout()
#         layout.setContentsMargins(10, 6, 10, 6)

#         lbl_card = QLabel(str(customer.get("card_number")))
#         lbl_card.setFixedWidth(150)
#         layout.addWidget(lbl_card)

#         lbl_name = QLabel(customer.get("full_name") or "-")
#         lbl_name.setFixedWidth(200)
#         layout.addWidget(lbl_name)

#         bal = customer.get("current_balance") or 0
#         lbl_bal = QLabel(f"₹{bal}")
#         lbl_bal.setFixedWidth(110)
#         layout.addWidget(lbl_bal)

#         is_active = bool(customer.get("is_active"))
#         lbl_status = QLabel("Active" if is_active else "Inactive")
#         lbl_status.setFixedWidth(90)
#         layout.addWidget(lbl_status)

#         # Toggle active/inactive
#         toggle_btn = QPushButton("Deactivate" if is_active else "Activate")
#         toggle_btn.setProperty("card_number", customer.get("card_number"))
#         toggle_btn.setProperty("current_status", is_active)
#         toggle_btn.clicked.connect(self.on_toggle_status)
#         layout.addWidget(toggle_btn)

#         # View info
#         view_btn = QPushButton("View")
#         view_btn.setProperty("card_number", customer.get("card_number"))
#         view_btn.clicked.connect(self.on_view_customer)
#         layout.addWidget(view_btn)

#         layout.addStretch()
#         frame.setLayout(layout)

#         # Click row to select
#         frame.mousePressEvent = lambda event, c=customer, fr=frame: self.set_selected_customer(c, fr)

#         return frame

#     def set_selected_customer(self, customer, frame):
#         self.selected_customer = customer

#         # Reset all frames
#         for fr in self.result_frames:
#             fr.setStyleSheet("background-color: white; border-radius: 6px;")

#         # Highlight selected
#         frame.setStyleSheet("background-color: #DDE3EB; border-radius: 6px;")

#     def load_customers(self, query: str):
#         self.clear_results()

#         resp = find_customers(query)
#         if resp.get("error"):
#             QMessageBox.critical(self, "Error", f"Failed to fetch customers:\n{resp['error']}")
#             return

#         data = resp.get("data") or []
#         if not data:
#             lbl = QLabel("No customers found.")
#             lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
#             self.results_layout.addWidget(lbl)
#             return

#         for c in data:
#             widget = self.create_result_row(c)
#             self.results_layout.addWidget(widget)
#             self.result_frames.append(widget)

#     def on_search(self):
#         q = self.search_input.text().strip()
#         self.load_customers(q)

#     def on_clear(self):
#         self.search_input.clear()
#         self.load_customers("")

#     def on_toggle_status(self):
#         btn = self.sender()
#         card_number = btn.property("card_number")
#         current_status = btn.property("current_status")
#         new_status = not bool(current_status)
#         resp = toggle_customer_status(card_number, new_status)
#         if resp.get("error"):
#             QMessageBox.critical(self, "Error", f"Failed to update status:\n{resp['error']}")
#             return
#         QMessageBox.information(self, "Success", f"Set {'Active' if new_status else 'Inactive'} for {card_number}")
#         # refresh the list
#         self.on_search()

#     def on_view_customer(self):
#         btn = self.sender()
#         card_number = btn.property("card_number")
#         # simple detail dialog: we can expand to a better detail view
#         resp = get_customer_by_card(card_number)
#         if resp.get("error"):
#             QMessageBox.critical(self, "Error", f"Failed to fetch customer:\n{resp['error']}")
#             return
#         cust = resp.get("data")
#         if not cust:
#             QMessageBox.information(self, "Not found", "Customer not found.")
#             return
#         txt = (
#             f"Card ID: {cust.get('card_number')}\n"
#             f"Name: {cust.get('full_name')}\n"
#             f"Phone: {cust.get('phone')}\n"
#             f"Address: {cust.get('address')}\n"
#             f"Balance: ₹{cust.get('current_balance')}\n"
#             f"Status: {'Active' if cust.get('is_active') else 'Inactive'}\n"
#         )
#         QMessageBox.information(self, "Customer detail", txt)


from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QMessageBox, QScrollArea, QFrame, QGraphicsDropShadowEffect
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QColor

from core.supabase_client import (
    find_customers,
    toggle_customer_status,
    get_customer_by_card
)


class CustomersPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.selected_customer = None
        self.result_frames = []
        self.init_ui()

    # -------------------------------------------------
    # UI SETUP
    # -------------------------------------------------
    def init_ui(self):
        # Background handled by QSS

        root = QVBoxLayout(self)
        root.setContentsMargins(32, 32, 32, 32)
        root.setSpacing(24)

        # ---------- Header ----------
        title = QLabel("Customer Management")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #064e3b;")

        subtitle = QLabel("View and manage registered customers")
        subtitle.setStyleSheet("color: #059669; font-size: 14px;")

        root.addWidget(title)
        root.addWidget(subtitle)

        # ---------- Search Card ----------
        search_card = QFrame()
        search_card.setObjectName("card_frame") # Targeted by QSS
        self._apply_shadow(search_card)

        row = QHBoxLayout(search_card)
        row.setContentsMargins(16, 16, 16, 16)
        row.setSpacing(12)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by name or card ID...")
        # QSS handles style
        row.addWidget(self.search_input, 1)

        self.btn_search = QPushButton("Search")
        self.btn_search.setObjectName("primary_btn") # Targeted by QSS
        self.btn_search.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_search.clicked.connect(self.on_search)
        row.addWidget(self.btn_search)

        self.btn_clear = QPushButton("Clear")
        self.btn_clear.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_clear.setStyleSheet("""
            QPushButton {
                background-color: #f0fdf4;
                color: #065f46;
                border: 1px solid #d1fae5;
                border-radius: 8px;
                padding: 12px 24px;
            }
            QPushButton:hover {
                background-color: #d1fae5;
            }
        """)
        self.btn_clear.clicked.connect(self.on_clear)
        row.addWidget(self.btn_clear)

        root.addWidget(search_card)

        # ---------- Results Card ----------
        results_card = QFrame()
        results_card.setObjectName("card_frame") # Targeted by QSS
        self._apply_shadow(results_card)

        results_layout = QVBoxLayout(results_card)
        results_layout.setContentsMargins(0, 0, 0, 0)
        results_layout.setSpacing(0)

        # Table header
        header = QFrame()
        header.setStyleSheet("background-color: #f0fdf4; border-bottom: 1px solid #d1fae5;")
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(24, 16, 24, 16)

        for text, width in [
            ("Card Number", 150),
            ("Customer Name", 200),
            ("Balance", 120),
            ("Status", 100),
            ("Actions", 180)
        ]:
            lbl = QLabel(text)
            lbl.setStyleSheet("font-weight: 600; color: #064e3b;")
            lbl.setFixedWidth(width)
            header_layout.addWidget(lbl)

        header_layout.addStretch()
        results_layout.addWidget(header)

        # Scroll area
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setStyleSheet("border: none; background-color: transparent;")

        self.results_container = QWidget()
        self.results_container.setStyleSheet("background-color: white;")
        self.results_layout = QVBoxLayout(self.results_container)
        self.results_layout.setContentsMargins(0, 0, 0, 0)
        self.results_layout.setSpacing(0)

        self.scroll.setWidget(self.results_container)
        results_layout.addWidget(self.scroll)

        root.addWidget(results_card, 1)

        self.load_customers("")

    # -------------------------------------------------
    # HELPERS
    # -------------------------------------------------
    def _apply_shadow(self, widget):
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setYOffset(4)
        shadow.setColor(QColor(0, 0, 0, 25))
        widget.setGraphicsEffect(shadow)

    def clear_results(self):
        while self.results_layout.count():
            w = self.results_layout.takeAt(0).widget()
            if w:
                w.deleteLater()
        self.result_frames.clear()

    # -------------------------------------------------
    # ROW CREATION
    # -------------------------------------------------
    def create_result_row(self, customer):
        frame = QFrame()
        frame.setCursor(Qt.CursorShape.PointingHandCursor)
        frame.setStyleSheet("""
            QFrame {
                border-bottom: 1px solid #f1f5f9;
            }
            QFrame:hover {
                background-color: #f8fafc;
            }
        """)

        layout = QHBoxLayout(frame)
        layout.setContentsMargins(24, 16, 24, 16)

        layout.addWidget(self._label(customer.get("card_number"), 150, mono=True))
        layout.addWidget(self._label(customer.get("full_name"), 200))

        bal = customer.get("current_balance") or 0
        layout.addWidget(self._label(f"₹{bal:,.2f}", 120, bold=True))

        is_active = bool(customer.get("is_active"))
        status = QLabel("Active" if is_active else "Inactive")
        status.setAlignment(Qt.AlignmentFlag.AlignCenter)
        status.setFixedWidth(80)
        status.setStyleSheet(f"""
            background-color: {"#dcfce7" if is_active else "#f1f5f9"};
            color: {"#15803d" if is_active else "#64748b"};
            border-radius: 12px;
            padding: 6px 12px;
        """)
        layout.addWidget(status)

        btns = QHBoxLayout()
        toggle = QPushButton("Deactivate" if is_active else "Activate")
        toggle.setProperty("card_number", customer.get("card_number"))
        toggle.setProperty("current_status", is_active)
        toggle.clicked.connect(self.on_toggle_status)
        btns.addWidget(toggle)

        view = QPushButton("View")
        view.setProperty("card_number", customer.get("card_number"))
        view.clicked.connect(self.on_view_customer)
        btns.addWidget(view)

        layout.addLayout(btns)
        layout.addStretch()

        frame.mousePressEvent = lambda e, c=customer, f=frame: self.set_selected_customer(c, f)
        return frame

    def _label(self, text, width, bold=False, mono=False):
        lbl = QLabel(str(text or "-"))
        lbl.setFixedWidth(width)
        if bold:
            lbl.setStyleSheet("font-weight: bold;")
        if mono:
            lbl.setStyleSheet("font-family: monospace;")
        return lbl

    # -------------------------------------------------
    # DATA
    # -------------------------------------------------
    def load_customers(self, query):
        self.clear_results()
        resp = find_customers(query)
        if resp.get("error"):
            QMessageBox.critical(self, "Error", resp["error"])
            return

        data = resp.get("data") or []
        if not data:
            lbl = QLabel("No customers found.")
            lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
            lbl.setStyleSheet("padding: 40px; color: #64748b;")
            self.results_layout.addWidget(lbl)
            return

        for c in data:
            row = self.create_result_row(c)
            self.results_layout.addWidget(row)
            self.result_frames.append(row)

    # -------------------------------------------------
    # ACTIONS
    # -------------------------------------------------
    def on_search(self):
        self.load_customers(self.search_input.text().strip())

    def on_clear(self):
        self.search_input.clear()
        self.load_customers("")

    def on_toggle_status(self):
        btn = self.sender()
        resp = toggle_customer_status(
            btn.property("card_number"),
            not btn.property("current_status")
        )
        if resp.get("error"):
            QMessageBox.critical(self, "Error", resp["error"])
            return
        self.on_search()

    def on_view_customer(self):
        btn = self.sender()
        resp = get_customer_by_card(btn.property("card_number"))
        if resp.get("error"):
            QMessageBox.critical(self, "Error", resp["error"])
            return

        cust = resp.get("data")
        QMessageBox.information(
            self,
            "Customer Details",
            f"""Card ID: {cust.get('card_number')}
Name: {cust.get('full_name')}
Phone: {cust.get('phone')}
Address: {cust.get('address')}
Balance: ₹{cust.get('current_balance'):,.2f}
Status: {"Active" if cust.get('is_active') else "Inactive"}"""
        )
