from datetime import datetime
from core.models import Customer, Transaction

def test_customer_model_from_dict():
    data = {
        "id": "uuid-123",
        "card_number": "PPCS-101",
        "full_name": "Test User",
        "phone": "9999999999",
        "address": "Test Address",
        "current_balance": 500.50,
        "is_active": True,
        "created_at": "2024-03-04T12:00:00Z"
    }
    customer = Customer.from_dict(data)
    assert customer.id == "uuid-123"
    assert customer.full_name == "Test User"
    assert customer.current_balance == 500.50
    assert customer.is_active is True
    assert isinstance(customer.created_at, datetime)

def test_transaction_model_from_dict():
    data = {
        "id": 1,
        "card_number": "PPCS-101",
        "amount": 100.0,
        "transaction_type": "recharge",
        "performed_by": "admin-uuid",
        "timestamp": "2024-03-04T12:30:00Z",
        "customers": {"full_name": "Test User"}
    }
    tx = Transaction.from_dict(data)
    assert tx.amount == 100.0
    assert tx.customer_name == "Test User"
    assert tx.transaction_type == "recharge"
    assert isinstance(tx.timestamp, datetime)
