from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = BASE_DIR / "data" / "expenses.csv"
OUTPUT_FILE = BASE_DIR / "reports" / "pandas_analysis.csv"

df = pd.read_csv(DATA_FILE, parse_dates=["expense_date"])
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
df = df.dropna(subset=["amount", "expense_date"])

category = (
    df.groupby("category", as_index=False)["amount"]
      .sum()
      .sort_values("amount", ascending=False)
)
category["amount"] = category["amount"].round(2)

monthly = (
    df.assign(month=df["expense_date"].dt.to_period("M").astype(str))
      .groupby("month", as_index=False)["amount"]
      .sum()
)
monthly["amount"] = monthly["amount"].round(2)

result = category.rename(columns={"category": "group", "amount": "total_amount"})
result.to_csv(OUTPUT_FILE, index=False)

print("Pandas analysis completed.")
print("\nCategory totals:")
print(category.to_string(index=False))
print("\nMonthly totals:")
print(monthly.to_string(index=False))
print(f"\nSaved category analysis to: {OUTPUT_FILE}")
