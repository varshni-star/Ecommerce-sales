"""Aggregate product and size performance."""

import pandas as pd


def analyze_products(transactions: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Return style, SKU, and available-size aggregates."""
    service_mask = transactions["IS_SERVICE_LINE"]
    product_lines = transactions.loc[~service_mask]
    service_lines = transactions.loc[service_mask]
    styles = (
        product_lines.groupby("STYLE", dropna=False)
        .agg(
            GROSS_SALES=("GROSS_AMT", "sum"),
            UNITS_SOLD=("PCS", "sum"),
            TRANSACTION_ROWS=("SOURCE_ROW_NUMBER", "size"),
        )
        .reset_index()
        .sort_values("GROSS_SALES", ascending=False)
    )
    skus = (
        product_lines.groupby(["STYLE", "SKU"], dropna=False)
        .agg(
            GROSS_SALES=("GROSS_AMT", "sum"),
            UNITS_SOLD=("PCS", "sum"),
            TRANSACTION_ROWS=("SOURCE_ROW_NUMBER", "size"),
        )
        .reset_index()
        .sort_values("GROSS_SALES", ascending=False)
    )
    sizes = (
        product_lines.dropna(subset=["SIZE"])
        .groupby("SIZE", dropna=False)
        .agg(
            GROSS_SALES=("GROSS_AMT", "sum"),
            UNITS_SOLD=("PCS", "sum"),
            TRANSACTION_ROWS=("SOURCE_ROW_NUMBER", "size"),
        )
        .reset_index()
        .sort_values("UNITS_SOLD", ascending=False)
    )
    product_size = (
        product_lines.dropna(subset=["SIZE"])
        .groupby(["STYLE", "SIZE"], dropna=False)
        .agg(
            GROSS_SALES=("GROSS_AMT", "sum"),
            UNITS_SOLD=("PCS", "sum"),
            TRANSACTION_ROWS=("SOURCE_ROW_NUMBER", "size"),
        )
        .reset_index()
        .sort_values("UNITS_SOLD", ascending=False)
    )
    service = (
        service_lines.groupby(["STYLE", "SKU"], dropna=False)
        .agg(
            SOURCE_GROSS_AMOUNT=("GROSS_AMT", "sum"),
            SERVICE_LINES=("SOURCE_ROW_NUMBER", "size"),
        )
        .reset_index()
    )
    return {
        "style_sales": styles,
        "sku_sales": skus,
        "size_sales": sizes,
        "product_size_sales": product_size,
        "service_sales": service,
    }
