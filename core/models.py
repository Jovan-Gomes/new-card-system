from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

@dataclass
class Customer:
    id: str
    card_number: str
    full_name: str
    phone: str
    address: str
    current_balance: float
    is_active: bool
    created_at: datetime

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id=data.get("id"),
            card_number=data.get("card_number"),
            full_name=data.get("full_name"),
            phone=data.get("phone"),
            address=data.get("address"),
            current_balance=float(data.get("current_balance", 0)),
            is_active=bool(data.get("is_active", True)),
            created_at=datetime.fromisoformat(data.get("created_at").replace("Z", "+00:00")) if data.get("created_at") else None
        )

@dataclass
class Transaction:
    id: str
    card_number: str
    amount: float
    transaction_type: str  # 'recharge' or 'purchase'
    performed_by: str
    timestamp: datetime
    customer_name: Optional[str] = None

    @classmethod
    def from_dict(cls, data: dict):
        # Handle the joined customer name if it exists (via supabase !inner join)
        customer_data = data.get("customers", {})
        customer_name = customer_data.get("full_name") if isinstance(customer_data, dict) else None
        
        return cls(
            id=str(data.get("id")),
            card_number=data.get("card_number"),
            amount=float(data.get("amount", 0)),
            transaction_type=data.get("transaction_type"),
            performed_by=data.get("performed_by"),
            timestamp=datetime.fromisoformat(data.get("timestamp").replace("Z", "+00:00")),
            customer_name=customer_name
        )
