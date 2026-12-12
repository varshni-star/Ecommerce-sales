"""Aggregate sales by time without deriving profit or unavailable dimensions."""

import numpy as np
import pandas as pd


def analyze_sales(transactions: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Return validated monthly and overall sales aggregates."""
    monthly_gross = (
        transactions.groupby("MONTH", dropna=False)
        .agg(
            GROSS_SALES=("GROSS_AMT", "sum"),
            TRANSACTION_ROWS=("SOURCE_ROW_NUMBER", "size"),
        )
        .reset_index()
    )
    monthly_units = (
        transactions.groupby("MONTH", dropna=False)
        .agg(UNITS_SOLD=("PRODUCT_PCS", "sum"))
        .reset_index()
    )
    monthly = monthly_gross.merge(monthly_units, on="MONTH").sort_values("MONTH")
    if not monthly.empty:
        monthly["MONTH"] = pd.PeriodIndex(monthly["MONTH"], freq="M")
        previous_sales = monthly["GROSS_SALES"].shift(1)
        previous_units = monthly["UNITS_SOLD"].shift(1)
        periods = pd.PeriodIndex(monthly["MONTH"], freq="M").astype("int64")
        adjacent_months = pd.Series(
            np.diff(periods.to_numpy(), prepend=periods[0]) == 1,
            index=monthly.index,
        )
        monthly["GROSS_SALES_CHANGE"] = (monthly["GROSS_SALES"] - previous_sales).where(
            adjacent_months
        )
        monthly["GROSS_SALES_GROWTH_PCT"] = (
            (monthly["GROSS_SALES"] / previous_sales - 1)
            .replace([np.inf, -np.inf], np.nan)
            .where(adjacent_months)
        )
        monthly["UNITS_CHANGE"] = (monthly["UNITS_SOLD"] - previous_units).where(
            adjacent_months
        )
        monthly["UNITS_GROWTH_PCT"] = (
            (monthly["UNITS_SOLD"] / previous_units - 1)
            .replace([np.inf, -np.inf], np.nan)
            .where(adjacent_months)
        )
        monthly["MONTH"] = monthly["MONTH"].astype(str)
    product_lines = transactions.loc[~transactions["IS_SERVICE_LINE"]]
    product_units = product_lines["PCS"].sum()
    weighted_average_rate = (
        (product_lines["RATE"] * product_lines["PCS"]).sum() / product_units
        if product_units
        else None
    )
    totals = pd.DataFrame(
        [
            {
                "GROSS_SALES": transactions["GROSS_AMT"].sum(),
                "UNITS_SOLD": product_units,
                "TRANSACTION_ROWS": len(transactions),
                "SERVICE_LINES": int(transactions["IS_SERVICE_LINE"].sum()),
                "WEIGHTED_AVERAGE_RATE": weighted_average_rate,
            }
        ]
    )
    return {"monthly_sales": monthly, "sales_totals": totals}
