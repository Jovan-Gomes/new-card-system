import re

def is_valid_phone(phone: str) -> bool:
    """Validates Indian phone numbers (10 digits, optionally starting with +91)."""
    pattern = re.compile(r"^(\+91[\-\s]?)?[0]?(91)?[6789]\d{9}$")
    return bool(pattern.match(phone.replace(" ", "")))

def is_valid_card_number(card_number: str) -> bool:
    """Validates card numbers (Alpha-numeric, 4-16 chars)."""
    pattern = re.compile(r"^[A-Z0-9\-]{4,16}$")
    return bool(pattern.match(card_number.upper()))

def is_valid_amount(amount_text: str) -> bool:
    """Validates if the text is a positive decimal number."""
    try:
        val = float(amount_text)
        return val >= 0
    except ValueError:
        return False
