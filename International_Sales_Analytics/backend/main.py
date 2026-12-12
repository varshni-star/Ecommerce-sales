"""Run the complete source-to-processed analytics pipeline."""

import json
from pathlib import Path

import pandas as pd

from .business_analysis import (
    build_business_analysis_report,
    write_business_analysis_report,
)
from .customer_analysis import analyze_customers
from .data_cleaning import classify_source_rows, normalize_transactions
from .data_loading import load_source_data
from .data_preprocessing import preprocess_transactions
from .exploratory_analysis import build_eda_summary, write_eda_summary
from .product_analysis import analyze_products
from .reporting import (
    build_business_decision_report,
    build_sales_analysis_report,
    write_markdown_report,
)
from .sales_analysis import analyze_sales
from .visualization import generate_charts


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SOURCE_PATH = PROJECT_ROOT / "dataset" / "original" / "International sale Report.csv"
PROCESSED_DIRECTORY = PROJECT_ROOT / "dataset" / "processed"
REPORT_DIRECTORY = PROJECT_ROOT / "outputs" / "reports"
EXPORT_DIRECTORY = PROJECT_ROOT / "outputs" / "exports"
CHART_DIRECTORY = PROJECT_ROOT / "outputs" / "charts"


def _write_frame(frame: pd.DataFrame, stem: str) -> None:
    EXPORT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    frame.to_csv(EXPORT_DIRECTORY / f"{stem}.csv", index=False)
    frame.to_json(
        EXPORT_DIRECTORY / f"{stem}.json",
        orient="records",
        date_format="iso",
        indent=2,
    )


def run_pipeline() -> dict:
    """Load, classify, preprocess, aggregate, and export project outputs."""
    raw = load_source_data(SOURCE_PATH)
    classified = classify_source_rows(raw)
    transactions, malformed = normalize_transactions(classified)
    classified.loc[
        classified["SOURCE_ROW_CLASS"].eq("transaction_candidate"),
        "SOURCE_ROW_CLASS",
    ] = "malformed_transaction"
    valid_rows = transactions["SOURCE_ROW_NUMBER"]
    classified.loc[
        classified["SOURCE_ROW_NUMBER"].isin(valid_rows),
        "SOURCE_ROW_CLASS",
    ] = "valid_transaction"
    processed = preprocess_transactions(transactions)

    PROCESSED_DIRECTORY.mkdir(parents=True, exist_ok=True)
    processed.to_csv(PROCESSED_DIRECTORY / "clean_sales.csv", index=False)
    malformed.to_csv(PROCESSED_DIRECTORY / "malformed_transactions.csv", index=False)
    classified_export = classified.drop(
        columns=["_PARSED_FIRST_DATE", "_PARSED_SECOND_DATE"]
    )
    classified_export.to_csv(
        PROCESSED_DIRECTORY / "classified_source_rows.csv", index=False
    )
    classified_export.loc[
        classified_export["SOURCE_ROW_CLASS"].ne("valid_transaction")
    ].to_csv(PROCESSED_DIRECTORY / "excluded_records.csv", index=False)

    summary = build_eda_summary(
        raw,
        classified,
        transactions,
        processed,
        malformed,
    )
    summary["source_file"] = SOURCE_PATH.name
    summary["gross_review_tolerance"] = 1.0
    summary["records_removed"] = 0
    write_eda_summary(summary, REPORT_DIRECTORY / "data_quality_report.json")

    sales = analyze_sales(processed)
    customers = analyze_customers(processed)
    products = analyze_products(processed)
    for name, frame in {
        **sales,
        "customer_sales": customers,
        **products,
        "top_10_customers": customers.head(10),
        "top_10_styles": products["style_sales"].head(10),
        "top_10_skus": products["sku_sales"].head(10),
        "low_performing_styles": products["style_sales"].nsmallest(
            10,
            "GROSS_SALES",
        ),
    }.items():
        _write_frame(frame, name)
    write_business_analysis_report(
        build_business_analysis_report(
            processed,
            sales,
            customers,
            products,
        ),
        REPORT_DIRECTORY / "business_analysis_report.md",
    )
    dashboard_data = processed[
        [
            "DATE",
            "MONTH",
            "CUSTOMER",
            "STYLE",
            "SKU",
            "SIZE",
            "PCS",
            "RATE",
            "PRODUCT_PCS",
            "GROSS_AMT",
            "IS_SERVICE_LINE",
        ]
    ]
    dashboard_data.to_json(
        EXPORT_DIRECTORY / "dashboard_data.json",
        orient="records",
        date_format="iso",
    )
    chart_paths = generate_charts(
        sales["monthly_sales"],
        customers,
        products["style_sales"],
        CHART_DIRECTORY,
        products["sku_sales"],
        products["size_sales"],
    )
    write_markdown_report(
        build_sales_analysis_report(
            raw,
            processed,
            summary,
            sales,
            customers,
            products,
            chart_paths,
        ),
        REPORT_DIRECTORY / "sales_analysis_report.md",
    )
    write_markdown_report(
        build_business_decision_report(sales, customers, products, summary),
        REPORT_DIRECTORY / "management_decision_brief.md",
    )
    return summary


if __name__ == "__main__":
    print(json.dumps(run_pipeline(), indent=2, default=str))
