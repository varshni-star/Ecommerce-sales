"""Add derived validation fields and quality flags without deleting records."""

import pandas as pd

from .data_cleaning import identify_duplicate_candidates


GROSS_REVIEW_TOLERANCE = 1.0


def preprocess_transactions(transactions: pd.DataFrame) -> pd.DataFrame:
    """Create analytical fields and non-destructive quality indicators."""
    processed = transactions.copy()
    processed["DATE"] = pd.to_datetime(processed["DATE"], errors="coerce")
    processed["MONTH"] = processed["DATE"].dt.to_period("M").astype("string")
    processed["EXPECTED_GROSS_AMT"] = processed["PCS"] * processed["RATE"]
    processed["GROSS_VARIANCE"] = (
        processed["GROSS_AMT"] - processed["EXPECTED_GROSS_AMT"]
    )
    processed["GROSS_VALIDATION"] = "within_tolerance"
    processed.loc[
        processed["GROSS_VARIANCE"].abs() > GROSS_REVIEW_TOLERANCE,
        "GROSS_VALIDATION",
    ] = "review_required"

    source_month = pd.to_datetime(
        processed["SOURCE_MONTH_LABEL"],
        format="%y-%b",
        errors="coerce",
    )
    source_month_match = (
        source_month.dt.to_period("M").eq(processed["DATE"].dt.to_period("M"))
    )
    processed["MONTH_LABEL_VALIDATION"] = "unrecognized_source_label"
    processed.loc[source_month.notna(), "MONTH_LABEL_VALIDATION"] = "mismatch"
    processed.loc[source_month_match.fillna(False), "MONTH_LABEL_VALIDATION"] = "match"

    processed["IS_SERVICE_LINE"] = (
        processed["STYLE"].str.upper().eq("SHIPPING").fillna(False)
        | processed["SKU"].str.upper().eq("SHIPPING").fillna(False)
    )
    processed["PRODUCT_PCS"] = processed["PCS"].where(
        ~processed["IS_SERVICE_LINE"],
        0,
    )
    processed["DUPLICATE_CANDIDATE"] = identify_duplicate_candidates(processed)
    processed["MISSING_SKU"] = processed["SKU"].isna()
    for column in ["PCS", "RATE", "GROSS_AMT"]:
        lower = processed[column].quantile(0.25)
        upper = processed[column].quantile(0.75)
        spread = upper - lower
        low_bound = lower - 1.5 * spread
        high_bound = upper + 1.5 * spread
        flag_column = f"{column}_IQR_OUTLIER"
        processed[flag_column] = (
            processed[column].lt(low_bound) | processed[column].gt(high_bound)
        )
    return processed
