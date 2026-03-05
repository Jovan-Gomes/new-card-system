
# from PyQt6.QtWidgets import (
#     QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QLabel,
#     QPushButton, QListWidget, QMessageBox, QGroupBox,
#     QFormLayout, QButtonGroup, QRadioButton
# )
# from PyQt6.QtCore import Qt
# from core.supabase_client import search_customer, update_balance_and_log


# class RechargePage(QWidget):
#     def __init__(self, user_id, parent=None):
#         super().__init__(parent)
#         self.user_id = user_id
#         self.selected_customer = None

#         self.init_ui()

#     def init_ui(self):
#         main_layout = QVBoxLayout()

#         # Search bar
#         search_layout = QHBoxLayout()
#         self.search_input = QLineEdit()
#         self.search_input.setPlaceholderText("Search by name or card ID...")
#         search_btn = QPushButton("Search")
#         search_btn.clicked.connect(self.search_action)
#         search_layout.addWidget(self.search_input)
#         search_layout.addWidget(search_btn)

#         self.result_list = QListWidget()
#         self.result_list.itemClicked.connect(self.select_customer)

#         # Recharge / purchase form
#         form_group = QGroupBox("Transaction")
#         form_layout = QFormLayout()

#         self.balance_label = QLabel("Balance: -")
#         self.trans_amount_input = QLineEdit()
#         self.trans_amount_input.setPlaceholderText("Enter amount")

#         # Toggle: Recharge or Purchase
#         self.recharge_radio = QRadioButton("Recharge (+)")
#         self.purchase_radio = QRadioButton("Purchase (−)")
#         self.recharge_radio.setChecked(True)

#         trans_mode_group = QButtonGroup()
#         trans_mode_group.addButton(self.recharge_radio)
#         trans_mode_group.addButton(self.purchase_radio)

#         apply_btn = QPushButton("Confirm")
#         apply_btn.clicked.connect(self.apply_transaction)

#         form_layout.addRow("Balance:", self.balance_label)
#         form_layout.addRow("Amount:", self.trans_amount_input)
#         form_layout.addRow(self.recharge_radio)
#         form_layout.addRow(self.purchase_radio)
#         form_layout.addRow(apply_btn)

#         form_group.setLayout(form_layout)

#         main_layout.addLayout(search_layout)
#         main_layout.addWidget(self.result_list)
#         main_layout.addWidget(form_group)

#         self.setLayout(main_layout)

#     def search_action(self):
#         keyword = self.search_input.text().strip()
#         if not keyword:
#             QMessageBox.warning(self, "Input Error", "Please enter a search keyword.")
#             return

#         results = search_customer(keyword)
#         self.result_list.clear()

#         if results.data:
#             for cust in results.data:
#                 self.result_list.addItem(f"{cust['full_name']} - {cust['card_number']}")
#             self.search_result_data = results.data
#         else:
#             QMessageBox.information(self, "No Results", "No customers found.")
#             self.search_result_data = []
#             self.selected_customer = None

#     def select_customer(self, item):
#         index = self.result_list.row(item)
#         self.selected_customer = self.search_result_data[index]

#         balance = self.selected_customer["current_balance"]
#         self.balance_label.setText(f"Balance: ₹ {balance}")

#     def apply_transaction(self):
#         if not self.selected_customer:
#             QMessageBox.warning(self, "No Selection", "Please select a customer.")
#             return

#         try:
#             amount = float(self.trans_amount_input.text().strip())
#             if amount <= 0:
#                 raise ValueError
#         except ValueError:
#             QMessageBox.warning(self, "Input Error", "Enter a valid positive amount.")
#             return

#         if not self.selected_customer["is_active"]:
#             QMessageBox.critical(self, "Inactive", "Card is inactive. Cannot proceed.")
#             return

#         current_balance = self.selected_customer["current_balance"]
#         card_number = self.selected_customer["card_number"]

#         if self.purchase_radio.isChecked():
#             if current_balance < amount:
#                 QMessageBox.critical(self, "Insufficient Balance", "Cannot complete purchase.")
#                 return
#             new_balance = current_balance - amount
#             trans_type = "purchase"
#         else:
#             new_balance = current_balance + amount
#             trans_type = "recharge"

#         success = update_balance_and_log(
#             card_number,
#             new_balance,
#             trans_type,
#             amount,
#             self.user_id
#         )

#         if success:
#             QMessageBox.information(self, "Success", "Transaction successful!")
#             self.balance_label.setText(f"Balance: ₹ {new_balance}")
#             self.selected_customer["current_balance"] = new_balance
#             self.trans_amount_input.clear()
#         else:
#             QMessageBox.critical(self, "DB Error", "Failed to update database.")


from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QLabel,
    QPushButton, QListWidget, QMessageBox, QFrame,
    QButtonGroup, QRadioButton, QGraphicsDropShadowEffect
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor

from core.supabase_client import search_customer, update_balance_and_log
from core.validation import is_valid_amount
from core.logger import logger

class RechargePage(QWidget):
    def __init__(self, user_id, parent=None):
        super().__init__(parent)
        self.user_id = user_id
        self.selected_customer = None
        self.search_result_data = []
        self.init_ui()

    def init_ui(self):
        # Background handled by QSS

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(32, 32, 32, 32)
        main_layout.setSpacing(24)

        # ---------------- Header ----------------
        title = QLabel("Recharge Card")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #064e3b;")

        subtitle = QLabel("Add balance to customer prepaid cards")
        subtitle.setStyleSheet("color: #059669; font-size: 14px;")

        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)

        # ---------------- Content ----------------
        content = QHBoxLayout()
        content.setSpacing(24)

        # ========== LEFT: SEARCH ==========
        left_card = QFrame()
        left_card.setObjectName("card_frame") # Targeted by QSS
        self._apply_shadow(left_card)

        left_layout = QVBoxLayout(left_card)
        left_layout.setContentsMargins(24, 24, 24, 24)
        left_layout.setSpacing(16)

        search_title = QLabel("Find Customer")
        search_title.setStyleSheet("font-size: 16px; font-weight: bold; color: #064e3b;")
        left_layout.addWidget(search_title)

        search_row = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by name or card ID...")
        # Style now primarily handled by QSS for QLineEdit
        search_row.addWidget(self.search_input, 1)

        search_btn = QPushButton("Search")
        search_btn.setObjectName("primary_btn") # Targeted by QSS
        search_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        search_btn.clicked.connect(self.search_action)
        search_row.addWidget(search_btn)

        left_layout.addLayout(search_row)

        self.result_list = QListWidget()
        # Custom styling for list items to match theme
        self.result_list.setStyleSheet("""
            QListWidget {
                background-color: #f8fafc;
                border: 1px solid #d1fae5;
                border-radius: 10px;
                padding: 8px;
            }
            QListWidget::item {
                padding: 12px;
                border-radius: 8px;
            }
            QListWidget::item:hover {
                background-color: #dcfce7;
            }
            QListWidget::item:selected {
                background-color: #10b981;
                color: white;
            }
        """)
        self.result_list.itemClicked.connect(self.select_customer)
        left_layout.addWidget(self.result_list, 1)

        content.addWidget(left_card, 1)

        # ========== RIGHT: TRANSACTION ==========
        right_card = QFrame()
        right_card.setFixedWidth(420)
        right_card.setObjectName("card_frame") # Targeted by QSS
        self._apply_shadow(right_card)

        right_layout = QVBoxLayout(right_card)
        right_layout.setContentsMargins(24, 24, 24, 24)
        right_layout.setSpacing(20)

        form_title = QLabel("Transaction")
        form_title.setStyleSheet("font-size: 16px; font-weight: bold; color: #064e3b;")
        right_layout.addWidget(form_title)

        info_box = QFrame()
        info_box.setStyleSheet("background-color: #f0fdf4; border-radius: 12px; border: 1px solid #d1fae5;")
        info_layout = QVBoxLayout(info_box)
        info_layout.setContentsMargins(16, 16, 16, 16)

        self.selected_name = QLabel("No customer selected")
        self.selected_name.setStyleSheet("font-weight: bold; color: #064e3b;")
        info_layout.addWidget(self.selected_name)

        self.balance_label = QLabel("Balance: —")
        self.balance_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #10b981;")
        info_layout.addWidget(self.balance_label)

        right_layout.addWidget(info_box)

        self.trans_amount_input = QLineEdit()
        self.trans_amount_input.setPlaceholderText("Enter amount")
        self.trans_amount_input.textChanged.connect(self.validate_form)
        right_layout.addWidget(self.trans_amount_input)

        quick_row = QHBoxLayout()
        for amt in [500, 1000, 2000, 5000]:
            btn = QPushButton(f"₹{amt:,}")
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #f0fdf4;
                    border: 1px solid #d1fae5;
                    border-radius: 8px;
                    padding: 10px 16px;
                    color: #065f46;
                }
                QPushButton:hover {
                    background-color: #d1fae5;
                }
            """)
            btn.clicked.connect(lambda _, a=amt: self.trans_amount_input.setText(str(a)))
            quick_row.addWidget(btn)
        right_layout.addLayout(quick_row)

        self.recharge_radio = QRadioButton("Recharge (+)")
        self.recharge_radio.setChecked(True)
        self.purchase_radio = QRadioButton("Purchase (−)")

        group = QButtonGroup()
        group.addButton(self.recharge_radio)
        group.addButton(self.purchase_radio)

        type_row = QHBoxLayout()
        type_row.addWidget(self.recharge_radio)
        type_row.addWidget(self.purchase_radio)
        type_row.addStretch()

        right_layout.addLayout(type_row)
        right_layout.addStretch()

        self.apply_btn = QPushButton("Confirm Transaction")
        self.apply_btn.setObjectName("primary_btn") # Targeted by QSS
        self.apply_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.apply_btn.setEnabled(False)
        self.apply_btn.clicked.connect(self.apply_transaction)
        right_layout.addWidget(self.apply_btn)

        content.addWidget(right_card)
        main_layout.addLayout(content, 1)

    # ---------------- Helpers ----------------
    def _apply_shadow(self, widget):
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setYOffset(4)
        shadow.setColor(QColor(0, 0, 0, 25))
        widget.setGraphicsEffect(shadow)

    # ---------------- Logic ----------------
    def validate_form(self):
        amt_text = self.trans_amount_input.text().strip()
        is_valid = is_valid_amount(amt_text) and float(amt_text or 0) > 0

        self.trans_amount_input.setProperty("valid", "true" if is_valid or not amt_text else "false")
        self.trans_amount_input.style().unpolish(self.trans_amount_input)
        self.trans_amount_input.style().polish(self.trans_amount_input)

        self.apply_btn.setEnabled(is_valid and self.selected_customer is not None)

    def search_action(self):
        keyword = self.search_input.text().strip()
        if not keyword:
            return

        logger.info(f"Searching customers with keyword: {keyword}")
        results = search_customer(keyword)
        self.result_list.clear()

        if results.data:
            self.search_result_data = results.data
            for cust in results.data:
                self.result_list.addItem(f"{cust['full_name']} — {cust['card_number']}")
        else:
            QMessageBox.information(self, "No Results", f"No customers found matching '{keyword}'.")
            self.search_result_data = []
            self.selected_customer = None
            self.selected_name.setText("No customer selected")
            self.balance_label.setText("Balance: —")
            self.validate_form()

    def select_customer(self, item):
        index = self.result_list.row(item)
        self.selected_customer = self.search_result_data[index]
        self.selected_name.setText(self.selected_customer["full_name"])
        self.balance_label.setText(f"₹{self.selected_customer['current_balance']:,.2f}")
        self.validate_form()

    def apply_transaction(self):
        if not self.selected_customer:
            return

        try:
            amount = float(self.trans_amount_input.text().strip())
            current_balance = self.selected_customer["current_balance"]
            card_number = self.selected_customer["card_number"]

            if not self.selected_customer["is_active"]:
                logger.warning(f"Transaction denied: Card {card_number} is inactive")
                QMessageBox.critical(self, "Inactive", "This card is currently inactive.")
                return

            if self.purchase_radio.isChecked():
                if current_balance < amount:
                    logger.warning(f"Transaction denied: Insufficient balance on card {card_number}")
                    QMessageBox.critical(self, "Insufficient Balance", f"Required: ₹{amount:,.2f}, Available: ₹{current_balance:,.2f}")
                    return
                new_balance = current_balance - amount
                trans_type = "purchase"
            else:
                new_balance = current_balance + amount
                trans_type = "recharge"

            logger.info(f"Processing {trans_type} for card {card_number}: Amount ₹{amount}")
            success = update_balance_and_log(
                card_number, new_balance, trans_type, amount, self.user_id
            )

            if success:
                logger.info(f"Transaction successful: {trans_type} for card {card_number}")
                QMessageBox.information(self, "Success", f"Transaction successful! New balance: ₹{new_balance:,.2f}")
                self.balance_label.setText(f"₹{new_balance:,.2f}")
                self.selected_customer["current_balance"] = new_balance
                self.trans_amount_input.clear()
                self.validate_form()
            else:
                logger.error(f"Transaction failed: Database update error for card {card_number}")
                QMessageBox.critical(self, "DB Error", "Failed to update transaction in database.")

        except Exception as e:
            logger.error(f"Error in apply_transaction: {e}")
            QMessageBox.critical(self, "System Error", f"An unexpected error occurred: {str(e)}")

