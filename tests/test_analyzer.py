import os
from src.analyzer import categorize_merchant, analyze_expenses


def test_categorize_merchant():
    assert categorize_merchant("Trader Joes Grocery") == "Groceries"
    assert categorize_merchant("Netflix Subscription") == "Subscriptions"
    assert categorize_merchant("Unknown Local Shop") == "Other"


def test_analyze_expenses_and_alerts(tmp_path):
    csv_file = tmp_path / "test_bank.csv"
    csv_file.write_text(
        "Date,Description,Amount\n"
        "2026-10-01,Whole Foods Market,180.00\n"
        "2026-10-02,Netflix Subscription,15.99\n"
        "2026-10-03,Spotify Premium,11.99\n"
    )
    chart_out = tmp_path / "chart.png"
    budgets = {"Groceries": 150.0, "Subscriptions": 25.0}

    result = analyze_expenses(str(csv_file), budgets, output_chart_path=str(chart_out))

    assert result["total_spent"] == 207.98
    assert result["category_totals"]["Groceries"] == 180.00
    assert len(result["alerts"]) == 2
    assert len(result["subscriptions"]) == 2
    assert os.path.exists(chart_out)
