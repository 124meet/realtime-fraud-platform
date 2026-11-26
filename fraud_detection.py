def check_transaction(amount):

    if amount > 3000:
        return "Flagged for review"
    else:
        return "Normal transaction"