def check_transaction(amount):

    if not isinstance(amount, (int, float)):
        return "Invalid transaction amount"

    if amount <= 0:
        return "Invalid transaction"

    if amount > 3000:
        return "Flagged for review"

    return "Normal transaction"