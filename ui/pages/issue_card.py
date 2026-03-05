
# from PyQt6.QtWidgets import (
#     QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton,
#     QMessageBox, QFormLayout, QGroupBox
# )
# from PyQt6.QtCore import Qt
# from core.supabase_client import insert_new_customer, check_card_exists


# class IssueCardPage(QWidget):
#     def __init__(self, parent=None):
#         super().__init__(parent)

#         self.initUI()

#     def initUI(self):
#         layout = QVBoxLayout()
#         layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

#         form_group = QGroupBox("Issue New Card")
#         form_layout = QFormLayout()

#         self.card_number_input = QLineEdit()
#         self.full_name_input = QLineEdit()
#         self.phone_input = QLineEdit()
#         self.address_input = QLineEdit()
#         self.balance_input = QLineEdit("0")

#         form_layout.addRow("Card Number:", self.card_number_input)
#         form_layout.addRow("Full Name:", self.full_name_input)
#         form_layout.addRow("Phone Number:", self.phone_input)
#         form_layout.addRow("Address:", self.address_input)
#         form_layout.addRow("Initial Balance:", self.balance_input)

#         form_group.setLayout(form_layout)

#         self.submit_btn = QPushButton("Issue Card")
#         self.submit_btn.clicked.connect(self.issue_card_action)

#         layout.addWidget(form_group)
#         layout.addWidget(self.submit_btn)

#         self.setLayout(layout)

#     def issue_card_action(self):
#         card_number = self.card_number_input.text().strip()
#         full_name = self.full_name_input.text().strip()
#         phone = self.phone_input.text().strip()
#         address = self.address_input.text().strip()
#         balance_text = self.balance_input.text().strip()

#         if not card_number or not full_name:
#             QMessageBox.warning(self, "Input Error", "Card Number and Full Name are required.")
#             return

#         try:
#             initial_balance = float(balance_text) if balance_text else 0.0
#         except ValueError:
#             QMessageBox.warning(self, "Input Error", "Invalid Balance Amount")
#             return

#         # Check if card already exists
#         exists = check_card_exists(card_number)
#         if exists.data and len(exists.data) > 0:
#             QMessageBox.critical(self, "Duplicate Card", "Card Number already exists!")
#             return

#         res = insert_new_customer(card_number, full_name, phone, address, initial_balance)

#         if res.data:
#             QMessageBox.information(self, "Success", "Card issued successfully!")

#             self.card_number_input.clear()
#             self.full_name_input.clear()
#             self.phone_input.clear()
#             self.address_input.clear()
#             self.balance_input.setText("0")
#         else:
#             QMessageBox.critical(self, "Database Error", "Failed to store card data in database.")


from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QMessageBox, QFrame, QGraphicsDropShadowEffect
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor

from core.supabase_client import insert_new_customer, check_card_exists
from core.validation import is_valid_phone, is_valid_card_number, is_valid_amount
from core.logger import logger

class IssueCardPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.initUI()

    def initUI(self):
        # Background handled by QSS (QMainWindow)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 32, 32, 32)
        layout.setSpacing(24)

        # ---------------- Header ----------------
        title = QLabel("Issue New Card")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #064e3b;")

        subtitle = QLabel("Register a new prepaid card for a customer")
        subtitle.setStyleSheet("color: #059669; font-size: 14px;")

        layout.addWidget(title)
        layout.addWidget(subtitle)

        # ---------------- Main Content ----------------
        content = QHBoxLayout()
        content.setSpacing(32)

        # ========== LEFT: FORM ==========
        form_card = QFrame()
        form_card.setObjectName("card_frame") # Targeted by QSS
        self._apply_shadow(form_card)

        form_layout = QVBoxLayout(form_card)
        form_layout.setContentsMargins(32, 32, 32, 32)
        form_layout.setSpacing(18)

        section_title = QLabel("Customer Details")
        section_title.setStyleSheet("font-size: 16px; font-weight: bold; color: #064e3b;")
        form_layout.addWidget(section_title)

        self.card_number_input = self._create_input("Card Number", "e.g. PPCS-1001")
        self.full_name_input = self._create_input("Full Name", "e.g. Rajesh Kumar")
        self.phone_input = self._create_input("Phone Number", "e.g. 9876543210")
        self.address_input = self._create_input("Address", "e.g. Mumbai, Maharashtra")
        self.balance_input = self._create_input("Initial Balance", "0.00")
        self.balance_input[1].setText("0")

        # ... (rest of form setup)

        # Validation error labels
        self.card_err = self._create_error_label()
        self.name_err = self._create_error_label()
        self.phone_err = self._create_error_label()
        self.bal_err = self._create_error_label()

        form_layout.addWidget(self.card_number_input[0])
        form_layout.addWidget(self.card_number_input[1])
        form_layout.addWidget(self.card_err)

        form_layout.addWidget(self.full_name_input[0])
        form_layout.addWidget(self.full_name_input[1])
        form_layout.addWidget(self.name_err)

        form_layout.addWidget(self.phone_input[0])
        form_layout.addWidget(self.phone_input[1])
        form_layout.addWidget(self.phone_err)

        form_layout.addWidget(self.address_input[0])
        form_layout.addWidget(self.address_input[1])

        form_layout.addWidget(self.balance_input[0])
        form_layout.addWidget(self.balance_input[1])
        form_layout.addWidget(self.bal_err)

        form_layout.addSpacing(12)

        self.submit_btn = QPushButton("Issue Card")
        self.submit_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.submit_btn.setEnabled(False)
        self.submit_btn.setStyleSheet("""
            QPushButton {
                background-color: #0d9488;
                color: white;
                border-radius: 10px;
                padding: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0f766e;
            }
            QPushButton:disabled {
                background-color: #94a3b8;
                color: #e2e8f0;
            }
        """)
        self.submit_btn.clicked.connect(self.issue_card_action)

        form_layout.addWidget(self.submit_btn)
        form_layout.addStretch()

        content.addWidget(form_card, 1)

        # ========== RIGHT: PREVIEW ==========
        preview_card = QFrame()
        preview_card.setFixedWidth(360)
        preview_card.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 16px;
                border: 1px solid #e2e8f0;
            }
        """)
        self._apply_shadow(preview_card)

        preview_layout = QVBoxLayout(preview_card)
        preview_layout.setContentsMargins(32, 32, 32, 32)
        preview_layout.setSpacing(24)

        preview_title = QLabel("Card Preview")
        preview_title.setStyleSheet("font-size: 16px; font-weight: bold; color: #0f172a;")
        preview_layout.addWidget(preview_title)

        card_visual = QFrame()
        card_visual.setFixedHeight(200)
        card_visual.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                stop:0 #0f172a, stop:1 #1e293b);
                border-radius: 16px;
            }
        """)

        card_inner = QVBoxLayout(card_visual)
        card_inner.setContentsMargins(24, 20, 24, 20)

        card_inner.addStretch()

        self.preview_card_number = QLabel("PPCS-XXXX")
        self.preview_card_number.setStyleSheet("color: white; font-size: 18px; font-weight: bold;")
        card_inner.addWidget(self.preview_card_number)

        self.preview_name = QLabel("CUSTOMER NAME")
        self.preview_name.setStyleSheet("color: #cbd5e1; font-size: 12px;")
        card_inner.addWidget(self.preview_name)

        preview_layout.addWidget(card_visual)

        self.preview_balance = QLabel("₹0.00")
        self.preview_balance.setStyleSheet("font-size: 28px; font-weight: bold; color: #0f172a;")
        preview_layout.addWidget(self.preview_balance)

        preview_layout.addStretch()

        content.addWidget(preview_card)
        layout.addLayout(content, 1)

        # Live validation and preview bindings
        self.card_number_input[1].textChanged.connect(self.validate_and_preview)
        self.full_name_input[1].textChanged.connect(self.validate_and_preview)
        self.phone_input[1].textChanged.connect(self.validate_and_preview)
        self.balance_input[1].textChanged.connect(self.validate_and_preview)

    # ---------------- Helpers ----------------
    def _apply_shadow(self, widget):
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setYOffset(4)
        shadow.setColor(QColor(0, 0, 0, 25))
        widget.setGraphicsEffect(shadow)

    def _create_input(self, label_text, placeholder):
        label = QLabel(label_text)
        label.setStyleSheet("font-size: 13px; font-weight: 500; color: #374151;")

        field = QLineEdit()
        field.setPlaceholderText(placeholder)
        field.setStyleSheet("""
            QLineEdit {
                background-color: #f8fafc;
                border: 1px solid #e2e8f0;
                border-radius: 10px;
                padding: 12px 14px;
            }
            QLineEdit:focus {
                border: 2px solid #0d9488;
                background-color: white;
            }
            QLineEdit[valid="false"] {
                border: 1px solid #ef4444;
                background-color: #fef2f2;
            }
        """)
        return label, field

    def _create_error_label(self):
        lbl = QLabel("")
        lbl.setStyleSheet("color: #ef4444; font-size: 11px; margin-top: -8px;")
        lbl.hide()
        return lbl

    def _set_input_validity(self, field, error_lbl, is_valid, msg=""):
        field.setProperty("valid", "true" if is_valid else "false")
        field.style().unpolish(field)
        field.style().polish(field)
        if not is_valid and msg:
            error_lbl.setText(msg)
            error_lbl.show()
        else:
            error_lbl.hide()

    # ---------------- Logic ----------------
    def validate_and_preview(self):
        # Update preview
        card_text = self.card_number_input[1].text() or "PPCS-XXXX"
        name_text = self.full_name_input[1].text().upper() or "CUSTOMER NAME"
        try:
            bal_val = float(self.balance_input[1].text() or 0)
        except ValueError:
            bal_val = 0

        self.preview_card_number.setText(card_text.upper())
        self.preview_name.setText(name_text)
        self.preview_balance.setText(f"₹{bal_val:,.2f}")

        # Validation
        c_valid = is_valid_card_number(self.card_number_input[1].text())
        n_valid = len(self.full_name_input[1].text().strip()) >= 3
        p_valid = is_valid_phone(self.phone_input[1].text())
        b_valid = is_valid_amount(self.balance_input[1].text())

        self._set_input_validity(self.card_number_input[1], self.card_err, c_valid, "Invalid Card Number (4-16 chars, alpha-numeric)")
        self._set_input_validity(self.full_name_input[1], self.name_err, n_valid, "Full Name must be at least 3 characters")
        self._set_input_validity(self.phone_input[1], self.phone_err, p_valid, "Invalid Indian phone number")
        self._set_input_validity(self.balance_input[1], self.bal_err, b_valid, "Invalid amount")

        # Enable/Disable Submit button
        self.submit_btn.setEnabled(c_valid and n_valid and p_valid and b_valid)

    def issue_card_action(self):
        card_number = self.card_number_input[1].text().strip()
        full_name = self.full_name_input[1].text().strip()
        phone = self.phone_input[1].text().strip()
        address = self.address_input[1].text().strip()
        balance_text = self.balance_input[1].text().strip()

        try:
            initial_balance = float(balance_text) if balance_text else 0.0
            
            # Final check before database
            logger.info(f"Attempting to issue card: {card_number}")
            exists = check_card_exists(card_number)
            if exists.data and len(exists.data) > 0:
                QMessageBox.critical(self, "Duplicate Card", f"Card Number '{card_number}' already exists!")
                return

            res = insert_new_customer(card_number, full_name, phone, address, initial_balance)

            if res.data:
                logger.info(f"Card issued successfully: {card_number}")
                QMessageBox.information(self, "Success", f"Card issued successfully for {full_name}!")
                
                # Reset form
                for f in [self.card_number_input[1], self.full_name_input[1], self.phone_input[1], self.address_input[1]]:
                    f.clear()
                self.balance_input[1].setText("0")
                self.validate_and_preview()
            else:
                logger.error(f"Failed to issue card {card_number}: Database update failed")
                QMessageBox.critical(self, "Database Error", "Failed to store card data.")

        except Exception as e:
            logger.error(f"Error in issue_card_action: {e}")
            QMessageBox.critical(self, "System Error", f"An unexpected error occurred: {str(e)}")
