"""Load the immutable source CSV and normalize its column labels."""

from pathlib import Path

import pandas as pd


EXPECTED_COLUMNS = [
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


def clean_column_names(columns: pd.Index) -> list[str]:
    """Return canonical uppercase names with whitespace represented by underscores."""
    return [
        "_".join(str(column).replace("\ufeff", "").strip().upper().split())
        for column in columns
    ]


def load_source_data(path: str | Path) -> pd.DataFrame:
    """Load source fields as text so parsing decisions remain explicit."""
    source_path = Path(path)
    if not source_path.is_file():
        raise FileNotFoundError(f"Source CSV was not found: {source_path}")

    frame = pd.read_csv(
        source_path,
        dtype=str,
        keep_default_na=False,
        encoding="utf-8-sig",
    )
    frame.columns = clean_column_names(frame.columns)
    if frame.columns.tolist() != EXPECTED_COLUMNS:
        raise ValueError(
            "Unexpected dataset columns. "
            f"Expected {EXPECTED_COLUMNS}, received {frame.columns.tolist()}."
        )
    return frame
