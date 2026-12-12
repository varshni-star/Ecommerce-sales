"""Aggregate customer sales and calculate revenue contribution."""

import pandas as pd


def analyze_customers(transactions: pd.DataFrame) -> pd.DataFrame:
    """Rank customers by gross sales and units."""
    result = (
        transactions.groupby("CUSTOMER", dropna=False)
        .agg(
            GROSS_SALES=("GROSS_AMT", "sum"),
            UNITS_SOLD=("PRODUCT_PCS", "sum"),
            TRANSACTION_ROWS=("SOURCE_ROW_NUMBER", "size"),
            SERVICE_LINES=("IS_SERVICE_LINE", "sum"),
        )
        .reset_index()
        .sort_values(["GROSS_SALES", "UNITS_SOLD"], ascending=False)
    )
    total_sales = result["GROSS_SALES"].sum()
    result["REVENUE_SHARE"] = (
        result["GROSS_SALES"] / total_sales if total_sales else 0.0
    )
    result["CUMULATIVE_REVENUE_SHARE"] = result["REVENUE_SHARE"].cumsum()
    return result
