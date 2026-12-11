# Personal Expense & Budget Analyzer

BUDGET_LIMITS = {
    "Food": 120.00,
    "Transport": 60.00,
    "Study": 80.00,
    "Entertainment": 50.00,
    "Other": 50.00,
}

KEYWORDS = {
    "Food": ["tesco", "coffee", "lunch", "pizza", "groceries", "cafe"],
    "Transport": ["train", "bus", "uber", "ticket", "oyster", "fuel"],
    "Study": ["book", "udemy", "notebook", "course", "stationery"],
    "Entertainment": ["cinema", "spotify", "game", "netflix", "concert"],
}

# Pre-loaded sample transactions (Description, Amount in £)
transactions = [
    ("Tesco Groceries", 42.50),
    ("Train Ticket to London", 18.40),
    ("Python Reference Book", 29.99),
    ("Cinema Night", 15.00),
    ("Campus Cafe Coffee", 4.20),
    ("Monthly Bus Pass", 48.00),
    ("Spotify Subscription", 11.99),
    ("Pizza with Friends", 28.00),
]


def categorize(description):
    desc_lower = description.lower()
    for category, words in KEYWORDS.items():
        if any(word in desc_lower for word in words):
            return category
    return "Other"


def print_report(tx_list):
    totals = {cat: 0.0 for cat in BUDGET_LIMITS}

    for desc, amount in tx_list:
        cat = categorize(desc)
        totals[cat] += amount

    grand_total = sum(totals.values())
    total_budget = sum(BUDGET_LIMITS.values())

    print("=" * 52)
    print("         MONTHLY EXPENSE & BUDGET REPORT")
    print("=" * 52)

    for cat, spent in totals.items():
        limit = BUDGET_LIMITS[cat]
        pct = (spent / limit) * 100
        bar_length = min(int(pct / 5), 20)
        bar = "█" * bar_length + "░" * (20 - bar_length)
        status = "OVER BUDGET!" if spent > limit else "OK"

        print(f"{cat:<14} | £{spent:6.2f} / £{limit:6.2f} | {bar} {status}")

    print("-" * 52)
    print(f"TOTAL SPENT:   £{grand_total:.2f} / £{total_budget:.2f}")
    print(f"REMAINING:     £{total_budget - grand_total:.2f}")
    print("=" * 52)


# Run the report
print_report(transactions)
while True:
    choice = input("\nAdd an expense? (y/n): ").strip().lower()
    if choice != "y":
        break
    item = input("Item description: ")
    try:
        cost = float(input("Amount (£): "))
        transactions.append((item, cost))
        print_report(transactions)
    except ValueError:
        print("Invalid amount—please enter a number (e.g., 12.50).")
