transactions = [500, 1200, 5000, 250, 8000]

print("===== TRANSACTION PROCESSOR =====")

for amount in transactions:

    print("Processing:", amount)

    if amount > 3000:

        print("Status: Flagged for review")

    else:

        print("Status: Passed amount check")

    print("--------------------")