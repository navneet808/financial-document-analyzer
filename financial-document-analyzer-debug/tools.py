import pandas as pd

def read_financial_document(file_path: str):
    try:
        df = pd.read_excel(file_path)

        # Ensure column names lowercase
        df.columns = df.columns.str.lower()

        # Revenue calculation
        if "amount" in df.columns:
            total_revenue = df["amount"].sum()
        else:
            total_revenue = 0

        # Expenses (example: if cost column exists)
        if "cost" in df.columns:
            total_expenses = df["cost"].sum()
        else:
            total_expenses = 0

        total_profit = total_revenue - total_expenses

        # Financial health logic
        if total_profit > 0:
            health = "Good"
            recommendation = "Buy"
            risk = "Low"
        elif total_profit == 0:
            health = "Average"
            recommendation = "Hold"
            risk = "Medium"
        else:
            health = "Poor"
            recommendation = "Sell"
            risk = "High"

        report = f"""
FINANCIAL ANALYSIS REPORT
---------------------------
Total Revenue: {total_revenue}
Total Expenses: {total_expenses}
Total Profit: {total_profit}

Financial Health: {health}
Investment Recommendation: {recommendation}
Risk Level: {risk}
"""

        return report

    except Exception as e:
        return f"Error reading file: {str(e)}"