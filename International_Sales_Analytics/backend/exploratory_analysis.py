"""Create a compact, reproducible EDA summary for processed transactions."""

import json
from pathlib import Path

import pandas as pd


def build_eda_summary(
    raw: pd.DataFrame,
    classified: pd.DataFrame,
    transactions: pd.DataFrame,
    processed: pd.DataFrame,
    malformed: pd.DataFrame,
) -> dict:
    """Summarize source coverage, types, missingness, duplicates, and exceptions."""
    source_missing = raw.replace("", pd.NA).isna().sum().to_dict()
    class_counts = classified["SOURCE_ROW_CLASS"].value_counts(dropna=False).to_dict()
    return {
        "source_shape": {"rows": int(len(raw)), "columns": int(len(raw.columns))},
        "source_columns": list(raw.columns),
        "source_missing_values": {
            key: int(value) for key, value in source_missing.items()
        },
        "source_unique_counts": {
            column: int(raw[column].replace("", pd.NA).nunique(dropna=True))
            for column in [
                "DATE",
                "MONTHS",
                "CUSTOMER",
                "STYLE",
                "SKU",
                "SIZE",
            ]
        },
        "source_row_class_counts": {
            str(key): int(value) for key, value in class_counts.items()
        },
        "valid_transaction_count": int(len(transactions)),
        "malformed_transaction_count": int(len(malformed)),
        "transaction_layout_counts": {
            str(key): int(value)
            for key, value in transactions["SOURCE_LAYOUT"].value_counts().items()
        },
        "missing_sku_count": int(transactions["SKU"].isna().sum()),
        "missing_size_count": int(transactions["SIZE"].isna().sum()),
        "service_line_count": int(processed["IS_SERVICE_LINE"].sum()),
        "product_line_count": int((~processed["IS_SERVICE_LINE"]).sum()),
        "malformed_missing_field_counts": {
            column: int(malformed[column].isna().sum())
            for column in ["DATE", "CUSTOMER", "STYLE", "PCS", "RATE", "GROSS_AMT"]
        },
        "date_range": {
            "min": processed["DATE"].min().date().isoformat()
            if not processed.empty
            else None,
            "max": processed["DATE"].max().date().isoformat()
            if not processed.empty
            else None,
        },
        "duplicate_candidate_count": int(processed["DUPLICATE_CANDIDATE"].sum()),
        "gross_validation_counts": {
            str(key): int(value)
            for key, value in processed["GROSS_VALIDATION"].value_counts().items()
        },
        "outlier_counts": {
            column: int(processed[f"{column}_IQR_OUTLIER"].sum())
            for column in ["PCS", "RATE", "GROSS_AMT"]
        },
        "numeric_summary": processed[
            ["PCS", "RATE", "GROSS_AMT"]
        ].describe().to_dict(),
        "numeric_correlations": processed[
            ["PCS", "RATE", "GROSS_AMT"]
        ].corr().to_dict(),
        "processed_column_types": {
            column: str(dtype) for column, dtype in processed.dtypes.items()
        },
    }


def write_eda_summary(summary: dict, path: str | Path) -> None:
    """Write JSON EDA summary, converting Pandas/NumPy scalar types."""
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(
        json.dumps(summary, indent=2, default=str),
        encoding="utf-8",
    )
