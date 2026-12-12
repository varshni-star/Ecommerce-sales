"""Generate static business charts from validated aggregates."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def _save_line_chart(
    frame: pd.DataFrame,
    x_column: str,
    y_column: str,
    title: str,
    y_label: str,
    destination: Path,
) -> Path:
    fig, axis = plt.subplots(figsize=(12, 5))
    sns.lineplot(data=frame, x=x_column, y=y_column, marker="o", ax=axis)
    axis.set(title=title, xlabel="Month", ylabel=y_label)
    axis.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    fig.savefig(destination, dpi=160)
    plt.close(fig)
    return destination


def _save_horizontal_bars(
    frame: pd.DataFrame,
    label_column: str,
    value_column: str,
    title: str,
    destination: Path,
    measure_label: str = "Source gross amount (currency unspecified)",
) -> Path:
    plot_data = frame.sort_values(value_column).copy()
    fig, axis = plt.subplots(figsize=(10, max(5, 0.42 * len(plot_data))))
    sns.barplot(
        data=plot_data,
        x=value_column,
        y=label_column,
        color="#6F5AE8",
        ax=axis,
    )
    axis.set(title=title, xlabel=measure_label, ylabel="")
    fig.tight_layout()
    fig.savefig(destination, dpi=160)
    plt.close(fig)
    return destination


def generate_charts(
    monthly_sales: pd.DataFrame,
    customer_sales: pd.DataFrame,
    style_sales: pd.DataFrame,
    output_directory: str | Path,
    sku_sales: pd.DataFrame | None = None,
    size_sales: pd.DataFrame | None = None,
) -> list[Path]:
    """Write seven PNG charts and return paths for the charts that were created.

    The monthly and customer/style charts are always generated when their
    inputs contain data. SKU, size, and monthly quantity charts are generated
    when their optional aggregates are supplied.
    """
    destination = Path(output_directory)
    destination.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")
    outputs: list[Path] = []

    if not monthly_sales.empty:
        outputs.append(
            _save_line_chart(
                monthly_sales,
                "MONTH",
                "GROSS_SALES",
                "Monthly Gross Sales",
                "Source gross amount (currency unspecified)",
                destination / "monthly_gross_sales.png",
            )
        )
        if "UNITS_SOLD" in monthly_sales.columns:
            outputs.append(
                _save_line_chart(
                    monthly_sales,
                    "MONTH",
                    "UNITS_SOLD",
                    "Monthly PCS Trend (Excludes SHIPPING)",
                    "PCS",
                    destination / "monthly_quantity.png",
                )
            )

    for frame, label_column, filename, title in [
        (
            customer_sales,
            "CUSTOMER",
            "top_customers.png",
            "Top 10 Customers by Gross Sales",
        ),
        (
            style_sales,
            "STYLE",
            "top_styles.png",
            "Top 10 Styles by Gross Sales",
        ),
    ]:
        if frame.empty:
            continue
        plot_data = frame.nlargest(10, "GROSS_SALES").copy()
        outputs.append(
            _save_horizontal_bars(
                plot_data,
                label_column,
                "GROSS_SALES",
                title,
                destination / filename,
            )
        )

    if sku_sales is not None and not sku_sales.empty:
        sku_summary = (
            sku_sales.dropna(subset=["SKU"])
            .groupby("SKU", as_index=False, dropna=False)["GROSS_SALES"]
            .sum()
            .nlargest(10, "GROSS_SALES")
        )
        outputs.append(
            _save_horizontal_bars(
                sku_summary,
                "SKU",
                "GROSS_SALES",
                "Top 10 SKUs by Gross Sales",
                destination / "top_skus.png",
            )
        )

    if customer_sales is not None and not customer_sales.empty:
        contribution = customer_sales.nlargest(10, "GROSS_SALES")[
            ["CUSTOMER", "GROSS_SALES"]
        ].copy()
        remainder = customer_sales["GROSS_SALES"].sum() - contribution["GROSS_SALES"].sum()
        if remainder > 0:
            contribution.loc[len(contribution)] = ["Other customers", remainder]
        fig, axis = plt.subplots(figsize=(9, 7))
        axis.pie(
            contribution["GROSS_SALES"],
            labels=contribution["CUSTOMER"],
            autopct="%1.1f%%",
            startangle=90,
            pctdistance=0.78,
            wedgeprops={"width": 0.42, "edgecolor": "white"},
        )
        axis.set_title("Customer Contribution to Gross Sales")
        fig.tight_layout()
        path = destination / "customer_contribution.png"
        fig.savefig(path, dpi=160)
        plt.close(fig)
        outputs.append(path)

    if size_sales is not None and not size_sales.empty:
        plot_data = size_sales.nlargest(12, "UNITS_SOLD").copy()
        outputs.append(
            _save_horizontal_bars(
                plot_data,
                "SIZE",
                "UNITS_SOLD",
                "Size Demand by Recorded PCS",
                destination / "size_demand.png",
                "PCS",
            )
        )

    return outputs
