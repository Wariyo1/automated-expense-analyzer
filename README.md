# Automated Expense & Budget Analyzer

A Python financial analytics CLI tool powered by **Pandas**, **Matplotlib**, and **PyTest** that parses multi-bank CSV statements, classifies transactions, detects recurring subscription leaks, triggers budget threshold alerts, and exports visual spending charts.

## Sample Output Chart
![Spending Breakdown](docs/spending_summary.png)

## Quickstart Setup
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m src.analyzer
pytest -v
```
