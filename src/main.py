import csv
from pathlib import Path
from collections import defaultdict
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = BASE_DIR / "data" / "expenses.csv"
REPORT_FILE = BASE_DIR / "reports" / "expense_summary.csv"

FIELDS = ["expense_id", "expense_date", "category", "description", "amount", "payment_method"]

def load_expenses():
    with DATA_FILE.open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    for row in rows:
        row["amount"] = float(row["amount"])
        datetime.strptime(row["expense_date"], "%Y-%m-%d")
    return rows

def category_summary(rows):
    totals = defaultdict(float)
    for row in rows:
        totals[row["category"]] += row["amount"]
    return sorted(totals.items(), key=lambda item: item[1], reverse=True)

def monthly_summary(rows):
    totals = defaultdict(float)
    for row in rows:
        month = row["expense_date"][:7]
        totals[month] += row["amount"]
    return sorted(totals.items())

def write_report(rows):
    REPORT_FILE.parent.mkdir(exist_ok=True)
    with REPORT_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["category", "total_amount"])
        for category, total in category_summary(rows):
            writer.writerow([category, f"{total:.2f}"])

def main():
    rows = load_expenses()
    total = sum(row["amount"] for row in rows)
    average = total / len(rows) if rows else 0

    print("Expense Tracker & Data Analysis")
    print("-" * 40)
    print(f"Number of expenses : {len(rows)}")
    print(f"Total expenses     : {total:.2f}")
    print(f"Average expense    : {average:.2f}")

    print("\nCategory Summary")
    for category, amount in category_summary(rows):
        print(f"{category:15} {amount:10.2f}")

    print("\nMonthly Summary")
    for month, amount in monthly_summary(rows):
        print(f"{month:15} {amount:10.2f}")

    largest = max(rows, key=lambda row: row["amount"])
    print(f"\nLargest expense    : {largest['description']} ({largest['amount']:.2f})")

    write_report(rows)
    print(f"\nReport written to: {REPORT_FILE}")

if __name__ == "__main__":
    main()
