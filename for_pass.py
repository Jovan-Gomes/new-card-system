from supabase import create_client

url = "https://hiyrnkaqhosnuunjbvxj.supabase.co"
service_key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImhpeXJua2FxaG9zbnV1bmpidnhqIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc2MzU2OTI3OSwiZXhwIjoyMDc5MTQ1Mjc5fQ.yhzab9VtDmLquKNDJhg8PYSrCW90tFenXW-kQMwuGzg"

supabase = create_client(url, service_key)

user_email = "jovan.gomesofficially@gmail.com"
new_password = "yuiop123"

supabase.auth.admin.update_user_by_email(user_email, {
    "password": new_password
})

print("Password update successful!")


#base code for creating page:
"""
from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout

class RechargePage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Recharge Page"))
        self.setLayout(layout)
"""
