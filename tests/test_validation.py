from core.validation import is_valid_phone, is_valid_card_number, is_valid_amount

def test_phone_validation():
    assert is_valid_phone("9876543210") is True
    assert is_valid_phone("+91 9876543210") is True
    assert is_valid_phone("12345") is False
    assert is_valid_phone("abcdefghij") is False

def test_card_number_validation():
    assert is_valid_card_number("PPCS-1001") is True
    assert is_valid_card_number("123456") is True
    assert is_valid_card_number("ABC") is False # Too short
    assert is_valid_card_number("VERY-LONG-CARD-NUMBER-12345") is False # Too long

def test_amount_validation():
    assert is_valid_amount("100") is True
    assert is_valid_amount("50.50") is True
    assert is_valid_amount("-10") is False
    assert is_valid_amount("abc") is False
