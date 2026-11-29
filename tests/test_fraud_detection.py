from fraud_detection import check_transaction


def test_normal_transaction():

    result = check_transaction(500)

    assert result == "Normal transaction"


def test_flagged_transaction():
    result = check_transaction(5000)
    assert result == "Flagged for review"


def test_transaction_at_threshold():
    result = check_transaction(3000)
    assert result == "Normal transaction"


def test_invalid_transaction():
    result = check_transaction(-3000)
    assert result == "Invalid transaction"


def test_zero_transaction():
    result = check_transaction(0)
    assert result == "Invalid transaction"


def test_text_input():
    result = check_transaction("hello")
    assert result == "Invalid transaction amount"

def test_decimal_transaction():
    result = check_transaction(25.50)
    assert result == "Normal transaction"

def test_decimal_above_limit():
    result = check_transaction(3000.50)
    assert result == "Flagged for review"