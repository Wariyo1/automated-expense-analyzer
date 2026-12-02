import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from typing import Dict, List


CATEGORY_RULES = {
    "Groceries": ["trader joes", "whole foods", "walmart", "aldi", "kroger"],
    "Dining": ["chipotle", "starbucks", "mcdonalds", "cafe", "restaurant", "pizza"],
    "Subscriptions": ["netflix", "spotify", "hulu", "icloud", "adobe"],
    "Transportation": ["shell", "uber", "lyft", "exxon", "mbta", "amtrak"],
    "Utilities": ["electric", "water", "comcast", "verizon", "internet"],
}


def categorize_merchant(description: str) -> str:
    desc_lower = str(description).lower()
    for category, keywords in CATEGORY_RULES.items():
        if any(kw in desc_lower for kw in keywords):
            return category
    return "Other"


def analyze_expenses(
    csv_path: str,
    budgets: Dict[str, float],
    output_chart_path: str = "docs/spending_summary.png",
) -> Dict:
    df = pd.read_csv(csv_path)
    df["Date"] = pd.to_datetime(df["Date"])
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce").fillna(0.0)
    df["Category"] = df["Description"].apply(categorize_merchant)

    category_totals = df.groupby("Category")["Amount"].sum().round(2).to_dict()

    alerts: List[str] = []
    for category, limit in budgets.items():
        spent = category_totals.get(category, 0.0)
        if spent > limit:
            over = round(spent - limit, 2)
            alerts.append(f"ALERT: {category} exceeded budget (${spent:.2f} / ${limit:.2f}, +${over:.2f})")

    subscriptions = df[df["Category"] == "Subscriptions"][["Description", "Amount"]].to_dict(orient="records")

    out_dir = os.path.dirname(output_chart_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    series = pd.Series(category_totals).sort_values(ascending=False)
    series.plot(kind="bar", ax=ax, color="#2563eb", edgecolor="black")
    ax.set_title("Monthly Spending Breakdown by Category")
    ax.set_ylabel("Amount ($)")
    ax.set_xlabel("Category")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(output_chart_path)
    plt.close(fig)

    return {
        "total_spent": round(float(df["Amount"].sum()), 2),
        "category_totals": category_totals,
        "alerts": alerts,
        "subscriptions": subscriptions,
        "chart_path": os.path.abspath(output_chart_path),
    }


if __name__ == "__main__":
    sample_budgets = {"Groceries": 150.0, "Dining": 50.0, "Subscriptions": 25.0}
    report = analyze_expenses("sample_data/statement.csv", sample_budgets)
    print(f"Total Spent: ${report['total_spent']:.2f}")
    print("Category Breakdown:", report["category_totals"])
    for alert in report["alerts"]:
        print(alert)
