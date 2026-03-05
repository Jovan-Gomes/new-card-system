
# from PyQt6.QtWidgets import (
#     QWidget, QVBoxLayout, QLabel, QScrollArea, QPushButton,
#     QHBoxLayout, QFrame, QMessageBox, QLineEdit, QDateEdit, QTableWidget,
#     QTableWidgetItem
# )
# from PyQt6.QtCore import Qt, QDate
# from datetime import datetime
# from core.supabase_client import search_transactions


# class TransactionsPage(QWidget):
#     def __init__(self, user_id=None):
#         super().__init__()
#         self.user_id = user_id
#         self.current_offset = 0
#         self.page_size = 20
#         self.init_ui()

#     def init_ui(self):
#         layout = QVBoxLayout(self)

#         title = QLabel("Transactions")
#         title.setAlignment(Qt.AlignmentFlag.AlignCenter)
#         title.setStyleSheet("font-size: 22px; font-weight: bold; margin: 10px;")
#         layout.addWidget(title)

#         # 🔎 Filters
#         filter_layout = QHBoxLayout()

#         self.search_input = QLineEdit()
#         self.search_input.setPlaceholderText("Search by Name or Card ID")
#         filter_layout.addWidget(self.search_input)

#         filter_layout.addWidget(QLabel("From:"))
#         self.date_from = QDateEdit()
#         self.date_from.setCalendarPopup(True)
#         self.date_from.setDisplayFormat("dd-MM-yyyy")
#         self.date_from.setDate(QDate.currentDate().addDays(-7))
#         filter_layout.addWidget(self.date_from)

#         filter_layout.addWidget(QLabel("To:"))
#         self.date_to = QDateEdit()
#         self.date_to.setCalendarPopup(True)
#         self.date_to.setDisplayFormat("dd-MM-yyyy")
#         self.date_to.setDate(QDate.currentDate())
#         filter_layout.addWidget(self.date_to)

#         search_btn = QPushButton("Apply Filter")
#         search_btn.clicked.connect(self.reset_and_reload)
#         filter_layout.addWidget(search_btn)

#         layout.addLayout(filter_layout)

#         # 📋 Table view
#         self.table = QTableWidget()
#         self.table.setColumnCount(5)
#         self.table.setHorizontalHeaderLabels(["Name", "Card Number", "Amount", "Date", ""])
#         self.table.setColumnWidth(0, 180)
#         self.table.setColumnWidth(1, 150)
#         self.table.setColumnWidth(2, 100)
#         self.table.setColumnWidth(3, 150)
#         self.table.setColumnWidth(4, 80)
#         layout.addWidget(self.table)

#         # ⏭ Pagination Controls
#         nav_layout = QHBoxLayout()
#         self.prev_btn = QPushButton("Previous")
#         self.prev_btn.clicked.connect(self.go_prev)
#         nav_layout.addWidget(self.prev_btn)

#         self.page_label = QLabel("Page 1")
#         nav_layout.addWidget(self.page_label)

#         self.next_btn = QPushButton("Next")
#         self.next_btn.clicked.connect(self.go_next)
#         nav_layout.addWidget(self.next_btn)

#         layout.addLayout(nav_layout)

#         self.load_transactions()

#     def load_transactions(self):
#         query = self.search_input.text().strip() or None
#         start = self.date_from.date().toString("yyyy-MM-dd") if self.date_from.date() else None
#         end = self.date_to.date().toString("yyyy-MM-dd") if self.date_to.date() else None

#         resp = search_transactions(
#             query=query,
#             start_date=start,
#             end_date=end,
#             offset=self.current_offset,
#             limit=self.page_size
#         )

#         if resp["error"]:
#             print("Error fetching transactions:", resp["error"])
#             return

#         data = resp["data"] or []
#         self.table.setRowCount(0)

#         for t in data:
#             r = self.table.rowCount()
#             self.table.insertRow(r)

#             cust = t.get("customers") or {}

#             self.table.setItem(r, 0, QTableWidgetItem(cust.get("full_name", "N/A")))
#             self.table.setItem(r, 1, QTableWidgetItem(t.get("card_number", "")))
#             self.table.setItem(r, 2, QTableWidgetItem(str(t.get("amount", 0))))

#             ts = t.get("timestamp")
#             if ts:
#                 try:
#                     dt = datetime.fromisoformat(ts)
#                 except Exception:
#                     dt = datetime.now()
#                 date_str = dt.strftime("%d-%m-%Y %H:%M")
#             else:
#                 date_str = ""
#             self.table.setItem(r, 3, QTableWidgetItem(date_str))

#             # View button
#             view_btn = QPushButton("View")
#             view_btn.clicked.connect(lambda _, row=t: self.show_transaction_details(row))
#             self.table.setCellWidget(r, 4, view_btn)

#         # 🔄 Pagination state
#         self.prev_btn.setEnabled(self.current_offset > 0)
#         self.next_btn.setEnabled(len(data) == self.page_size)

#         page_number = (self.current_offset // self.page_size) + 1
#         self.page_label.setText(f"Page {page_number}")

#     def show_transaction_details(self, t):
#         cust = t.get("customers") or {}
#         ts = t.get("timestamp")
#         try:
#             dt = datetime.fromisoformat(ts)
#         except:
#             dt = datetime.now()

#         details = (
#             f"Customer: {cust.get('full_name', 'N/A')}\n"
#             f"Card Number: {t.get('card_number', '')}\n"
#             f"Type: {t.get('transaction_type', '')}\n"
#             f"Amount: {t.get('amount', 0)}\n"
#             f"Date: {dt.strftime('%d-%m-%Y %H:%M')}"
#         )
#         QMessageBox.information(self, "Transaction Details", details)

#     def reset_and_reload(self):
#         self.current_offset = 0
#         self.load_transactions()

#     def go_next(self):
#         self.current_offset += self.page_size
#         self.load_transactions()

#     def go_prev(self):
#         if self.current_offset >= self.page_size:
#             self.current_offset -= self.page_size
#         self.load_transactions()


from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton,
    QHBoxLayout, QFrame, QMessageBox, QLineEdit, QDateEdit,
    QTableWidget, QTableWidgetItem, QHeaderView,
    QGraphicsDropShadowEffect
)
from PyQt6.QtCore import Qt, QDate
from PyQt6.QtGui import QColor
from datetime import datetime

from core.supabase_client import search_transactions


class TransactionsPage(QWidget):
    def __init__(self, user_id=None):
        super().__init__()
        self.user_id = user_id
        self.current_offset = 0
        self.page_size = 20
        self.init_ui()

    def init_ui(self):
        # Background handled by QSS

        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 32, 32, 32)
        layout.setSpacing(24)

        # ---------------- Header ----------------
        header = QVBoxLayout()
        header.setSpacing(4)

        title = QLabel("Transactions")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #064e3b;")
        header.addWidget(title)

        subtitle = QLabel("View and filter transaction history")
        subtitle.setStyleSheet("font-size: 14px; color: #059669;")
        header.addWidget(subtitle)

        layout.addLayout(header)

        # ---------------- Filters ----------------
        filter_card = QFrame()
        filter_card.setObjectName("card_frame") # Targeted by QSS
        self._apply_shadow(filter_card)

        filter_layout = QHBoxLayout(filter_card)
        filter_layout.setContentsMargins(20, 16, 20, 16)
        filter_layout.setSpacing(16)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by Name or Card ID...")
        # QSS handles style
        filter_layout.addWidget(self.search_input, 1)

        filter_layout.addWidget(QLabel("From:"))
        self.date_from = QDateEdit()
        self.date_from.setCalendarPopup(True)
        self.date_from.setDisplayFormat("dd-MM-yyyy")
        self.date_from.setDate(QDate.currentDate().addDays(-7))
        filter_layout.addWidget(self.date_from)

        filter_layout.addWidget(QLabel("To:"))
        self.date_to = QDateEdit()
        self.date_to.setCalendarPopup(True)
        self.date_to.setDisplayFormat("dd-MM-yyyy")
        self.date_to.setDate(QDate.currentDate())
        filter_layout.addWidget(self.date_to)

        search_btn = QPushButton("Apply Filter")
        search_btn.setObjectName("primary_btn") # Targeted by QSS
        search_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        search_btn.clicked.connect(self.reset_and_reload)
        filter_layout.addWidget(search_btn)

        layout.addWidget(filter_card)

        # ---------------- Table ----------------
        table_card = QFrame()
        table_card.setObjectName("card_frame") # Targeted by QSS
        self._apply_shadow(table_card)

        table_layout = QVBoxLayout(table_card)
        table_layout.setContentsMargins(0, 0, 0, 0)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(
            ["Customer", "Card Number", "Amount", "Date & Time", ""]
        )
        self.table.setStyleSheet("""
            QTableWidget {
                border: none;
                background-color: white;
                gridline-color: #f0fdf4;
            }
            QTableWidget::item {
                padding: 12px;
                border-bottom: 1px solid #f0fdf4;
            }
            QHeaderView::section {
                background-color: #f0fdf4;
                color: #064e3b;
                font-weight: 600;
                padding: 14px 16px;
                border: none;
                border-bottom: 1px solid #d1fae5;
            }
        """)
        # ... rest of table setup
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        self.table.setColumnWidth(1, 150)
        self.table.setColumnWidth(2, 120)
        self.table.setColumnWidth(3, 180)
        self.table.setColumnWidth(4, 80)
        self.table.verticalHeader().setVisible(False)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setAlternatingRowColors(True)

        table_layout.addWidget(self.table)

        # ---------------- Pagination ----------------
        pagination = QFrame()
        pagination.setStyleSheet(
            "background-color: #f8fafc; border-bottom-left-radius: 16px; border-bottom-right-radius: 16px;"
        )
        nav_layout = QHBoxLayout(pagination)
        nav_layout.setContentsMargins(20, 12, 20, 12)

        self.prev_btn = QPushButton("← Previous")
        self.prev_btn.clicked.connect(self.go_prev)
        nav_layout.addWidget(self.prev_btn)

        nav_layout.addStretch()

        self.page_label = QLabel("Page 1")
        nav_layout.addWidget(self.page_label)

        nav_layout.addStretch()

        self.next_btn = QPushButton("Next →")
        self.next_btn.clicked.connect(self.go_next)
        nav_layout.addWidget(self.next_btn)

        table_layout.addWidget(pagination)
        layout.addWidget(table_card, 1)

        self.load_transactions()

    # ---------------- Helpers ----------------
    def _apply_shadow(self, widget):
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setYOffset(4)
        shadow.setColor(QColor(0, 0, 0, 25))
        widget.setGraphicsEffect(shadow)

    # ---------------- Logic ----------------
    def load_transactions(self):
        query = self.search_input.text().strip() or None
        start = self.date_from.date().toString("yyyy-MM-dd")
        end = self.date_to.date().toString("yyyy-MM-dd")

        resp = search_transactions(
            query=query,
            start_date=start,
            end_date=end,
            offset=self.current_offset,
            limit=self.page_size
        )

        if resp["error"]:
            print("Error fetching transactions:", resp["error"])
            return

        data = resp["data"] or []
        self.table.setRowCount(0)

        for t in data:
            r = self.table.rowCount()
            self.table.insertRow(r)
            self.table.setRowHeight(r, 56)

            cust = t.get("customers") or {}
            self.table.setItem(r, 0, QTableWidgetItem(cust.get("full_name", "N/A")))
            self.table.setItem(r, 1, QTableWidgetItem(t.get("card_number", "")))

            amount = t.get("amount", 0)
            trans_type = t.get("transaction_type", "")
            amount_text = f"+₹{amount:,.2f}" if trans_type == "recharge" else f"-₹{amount:,.2f}"
            amount_item = QTableWidgetItem(amount_text)
            amount_item.setForeground(
                QColor("#16a34a") if trans_type == "recharge" else QColor("#dc2626")
            )
            self.table.setItem(r, 2, amount_item)

            ts = t.get("timestamp")
            try:
                dt = datetime.fromisoformat(ts)
                date_str = dt.strftime("%d %b %Y, %H:%M")
            except Exception:
                date_str = ""
            self.table.setItem(r, 3, QTableWidgetItem(date_str))

            view_btn = QPushButton("View")
            view_btn.clicked.connect(lambda _, row=t: self.show_transaction_details(row))
            self.table.setCellWidget(r, 4, view_btn)

        self.prev_btn.setEnabled(self.current_offset > 0)
        self.next_btn.setEnabled(len(data) == self.page_size)

        page_number = (self.current_offset // self.page_size) + 1
        self.page_label.setText(f"Page {page_number}")

    def show_transaction_details(self, t):
        cust = t.get("customers") or {}
        try:
            dt = datetime.fromisoformat(t.get("timestamp"))
        except Exception:
            dt = datetime.now()

        details = (
            f"Customer: {cust.get('full_name', 'N/A')}\n"
            f"Card Number: {t.get('card_number', '')}\n"
            f"Type: {t.get('transaction_type', '').title()}\n"
            f"Amount: ₹{t.get('amount', 0):,.2f}\n"
            f"Date: {dt.strftime('%d %b %Y, %H:%M')}"
        )
        QMessageBox.information(self, "Transaction Details", details)

    def reset_and_reload(self):
        self.current_offset = 0
        self.load_transactions()

    def go_next(self):
        self.current_offset += self.page_size
        self.load_transactions()

    def go_prev(self):
        if self.current_offset >= self.page_size:
            self.current_offset -= self.page_size
        self.load_transactions()
