"""Classify source sections and normalize transaction-shaped rows."""

import numpy as np
import pandas as pd


SOURCE_COLUMNS = [
    "INDEX",
    "DATE",
    "MONTHS",
    "CUSTOMER",
    "STYLE",
    "SKU",
    "SIZE",
    "PCS",
    "RATE",
    "GROSS_AMT",
]

OUTPUT_COLUMNS = [
    "SOURCE_ROW_NUMBER",
    "SOURCE_INDEX",
    "SOURCE_LAYOUT",
    "DATE",
    "SOURCE_MONTH_LABEL",
    "CUSTOMER",
    "STYLE",
    "SKU",
    "SIZE",
    "PCS",
    "RATE",
    "GROSS_AMT",
    "STOCK",
]


def _trim_text(values: pd.Series) -> pd.Series:
    return values.astype("string").str.strip().replace("", pd.NA)


def _parse_source_date(values: pd.Series) -> pd.Series:
    # Source examples and their month labels establish the US month/day/year format.
    return pd.to_datetime(values, format="%m/%d/%Y", errors="coerce")


def classify_source_rows(raw: pd.DataFrame) -> pd.DataFrame:
    """Classify every source row without dropping or overwriting source values."""
    source = raw.copy()
    source["SOURCE_ROW_NUMBER"] = np.arange(2, len(source) + 2)
    source["SOURCE_ROW_CLASS"] = "summary_or_stock"
    source["SOURCE_LAYOUT"] = pd.NA

    first_date = _parse_source_date(source["DATE"])
    second_date = _parse_source_date(source["MONTHS"])
    second_header = (
        source["DATE"].str.strip().str.upper().eq("CUSTOMER")
        & source["MONTHS"].str.strip().str.upper().eq("DATE")
        & source["CUSTOMER"].str.strip().str.upper().eq("MONTHS")
        & source["SKU"].str.strip().str.upper().eq("SKU")
    )

    first_shape = source[
        ["CUSTOMER", "STYLE", "SKU", "SIZE", "PCS", "RATE", "GROSS_AMT"]
    ].apply(lambda column: column.str.strip().ne(""))
    second_shape = source[
        ["STYLE", "SKU", "SIZE", "PCS", "RATE", "GROSS_AMT"]
    ].apply(lambda column: column.str.strip().ne(""))
    second_month_label = source["CUSTOMER"].str.fullmatch(
        r"\d{2}-[A-Za-z]{3}",
        case=False,
    )
    first_candidate = first_date.notna() | (
        source["DATE"].str.strip().ne("")
        & first_shape.all(axis=1)
        & ~second_date.notna()
        & ~second_month_label
        & ~second_header
    )
    second_candidate = (
        (second_date.notna() | (second_shape.all(axis=1) & second_month_label))
        & source["DATE"].str.strip().ne("")
        & ~first_candidate
        & ~second_header
    )

    source.loc[first_candidate, "SOURCE_LAYOUT"] = "original_sales_layout"
    source.loc[second_candidate, "SOURCE_LAYOUT"] = "sales_layout_with_stock"
    source.loc[first_candidate, "SOURCE_ROW_CLASS"] = "transaction_candidate"
    source.loc[second_candidate, "SOURCE_ROW_CLASS"] = "transaction_candidate"
    source.loc[second_header, "SOURCE_ROW_CLASS"] = "repeated_header"

    source["_PARSED_FIRST_DATE"] = first_date
    source["_PARSED_SECOND_DATE"] = second_date
    return source


def normalize_transactions(classified: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Normalize supported transaction layouts and return malformed candidates separately."""
    records: list[pd.DataFrame] = []

    first = classified.loc[
        classified["SOURCE_LAYOUT"].eq("original_sales_layout")
    ].copy()
    if not first.empty:
        first_records = pd.DataFrame(
            {
                "SOURCE_ROW_NUMBER": first["SOURCE_ROW_NUMBER"],
                "SOURCE_INDEX": first["INDEX"],
                "SOURCE_LAYOUT": first["SOURCE_LAYOUT"],
                "DATE": first["_PARSED_FIRST_DATE"],
                "SOURCE_MONTH_LABEL": first["MONTHS"],
                "CUSTOMER": _trim_text(first["CUSTOMER"]),
                "STYLE": _trim_text(first["STYLE"]),
                "SKU": _trim_text(first["SKU"]),
                "SIZE": _trim_text(first["SIZE"]),
                "PCS": pd.to_numeric(first["PCS"], errors="coerce"),
                "RATE": pd.to_numeric(first["RATE"], errors="coerce"),
                "GROSS_AMT": pd.to_numeric(first["GROSS_AMT"], errors="coerce"),
                "STOCK": np.nan,
            },
            index=first.index,
        )
        records.append(first_records)

    second = classified.loc[
        classified["SOURCE_LAYOUT"].eq("sales_layout_with_stock")
    ].copy()
    if not second.empty:
        second_records = pd.DataFrame(
            {
                "SOURCE_ROW_NUMBER": second["SOURCE_ROW_NUMBER"],
                "SOURCE_INDEX": second["INDEX"],
                "SOURCE_LAYOUT": second["SOURCE_LAYOUT"],
                "DATE": second["_PARSED_SECOND_DATE"],
                "SOURCE_MONTH_LABEL": second["CUSTOMER"],
                "CUSTOMER": _trim_text(second["DATE"]),
                "STYLE": _trim_text(second["STYLE"]),
                "SKU": _trim_text(second["SKU"]),
                "SIZE": pd.Series(pd.NA, index=second.index, dtype="string"),
                "PCS": pd.to_numeric(second["SIZE"], errors="coerce"),
                "RATE": pd.to_numeric(second["PCS"], errors="coerce"),
                "GROSS_AMT": pd.to_numeric(second["RATE"], errors="coerce"),
                "STOCK": pd.to_numeric(second["GROSS_AMT"], errors="coerce"),
            },
            index=second.index,
        )
        records.append(second_records)

    if records:
        transactions = pd.concat(records).sort_values("SOURCE_ROW_NUMBER")
    else:
        transactions = pd.DataFrame(columns=OUTPUT_COLUMNS)

    required = ["DATE", "CUSTOMER", "STYLE", "PCS", "RATE", "GROSS_AMT"]
    valid_mask = transactions[required].notna().all(axis=1)
    malformed = transactions.loc[~valid_mask].copy()
    missing_values = transactions.loc[~valid_mask, required]
    malformed["REQUIRED_FIELDS_MISSING"] = [
        ",".join(
            column
            for column, value in zip(required, row)
            if pd.isna(value)
        )
        for row in missing_values.itertuples(index=False, name=None)
    ]
    valid = transactions.loc[valid_mask].copy()
    valid["SOURCE_ROW_CLASS"] = "valid_transaction"
    malformed["SOURCE_ROW_CLASS"] = "malformed_transaction"
    return valid[OUTPUT_COLUMNS], malformed


def identify_duplicate_candidates(transactions: pd.DataFrame) -> pd.Series:
    """Flag matching transaction values; retain all rows because no order ID exists."""
    duplicate_key = [
        "DATE",
        "CUSTOMER",
        "STYLE",
        "SKU",
        "SIZE",
        "PCS",
        "RATE",
        "GROSS_AMT",
    ]
    return transactions.duplicated(subset=duplicate_key, keep=False)
