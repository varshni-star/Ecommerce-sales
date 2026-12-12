"""Build a data-backed management report from validated analysis outputs."""

from pathlib import Path

import pandas as pd


def _format_value(value: object) -> str:
    if pd.isna(value):
        return "Not available"
    if isinstance(value, (int, float)):
        return f"{value:,.2f}" if isinstance(value, float) else f"{value:,}"
    return str(value)


def _markdown_table(frame: pd.DataFrame, columns: list[str]) -> str:
    if frame.empty:
        return "_No rows available for this selection._"
    selected = frame[columns]
    header = "| " + " | ".join(columns) + " |"
    divider = "| " + " | ".join("---" for _ in columns) + " |"
    rows = []
    for row in selected.itertuples(index=False, name=None):
        cells = []
        for column, value in zip(columns, row):
            if column.endswith("_PCT") or column.endswith("_SHARE"):
                cells.append("Not available" if pd.isna(value) else f"{float(value):.2%}")
            else:
                cells.append(_format_value(value))
        rows.append("| " + " | ".join(cells) + " |")
    return "\n".join([header, divider, *rows])


def _section(
    title: str,
    question: str,
    code: str,
    output: str,
    interpretation: str,
    recommendation: str,
    next_decision: str,
) -> str:
    return f"""### {title}

- **Business question:** {question}
- **Python code:**

  ```python
  {code.replace(chr(10), chr(10) + "  ")}
  ```

- **Output:** {output}
- **Interpretation:** {interpretation}
- **Business recommendation:** {recommendation}
- **Next decision:** {next_decision}
"""


def build_business_analysis_report(
    transactions: pd.DataFrame,
    sales: dict[str, pd.DataFrame],
    customers: pd.DataFrame,
    products: dict[str, pd.DataFrame],
) -> str:
    """Render actual outputs and reproducible analysis snippets as Markdown."""
    totals = sales["sales_totals"].iloc[0]
    monthly = sales["monthly_sales"]
    top_customers = customers.head(10)
    top_styles = products["style_sales"].head(10)
    top_skus = products["sku_sales"].head(10)
    low_styles = products["style_sales"].nsmallest(10, "GROSS_SALES")
    top_sizes = products["size_sales"].head(10)
    top_product_size = products["product_size_sales"].head(10)
    top_customer = top_customers.iloc[0] if not top_customers.empty else None
    top_style = top_styles.iloc[0] if not top_styles.empty else None
    top_unit_style = (
        products["style_sales"].nlargest(1, "UNITS_SOLD").iloc[0]
        if not products["style_sales"].empty
        else None
    )
    peak_month = (
        monthly.loc[monthly["GROSS_SALES"].idxmax()]
        if not monthly.empty
        else None
    )
    top_ten_share = (
        float(top_customers["GROSS_SALES"].sum() / totals["GROSS_SALES"])
        if totals["GROSS_SALES"]
        else 0.0
    )
    latest_date = pd.to_datetime(transactions["DATE"], errors="coerce").max()
    latest_month_is_partial = (
        pd.notna(latest_date) and latest_date.day < latest_date.days_in_month
    )

    verified_insights = [
        f"- Processed source gross sales total **{_format_value(totals['GROSS_SALES'])}** across {len(transactions):,} valid transaction rows; no currency field is available.",
        f"- Non-shipping quantity totals **{_format_value(totals['UNITS_SOLD'])} PCS** after excluding {int(totals['SERVICE_LINES']):,} SHIPPING lines. Other labels have not been reclassified.",
        f"- The PCS-weighted source RATE outside SHIPPING lines is **{_format_value(totals['WEIGHTED_AVERAGE_RATE'])}**; its currency and basis remain unverified.",
    ]
    if top_customer is not None:
        verified_insights.append(
            f"- **{top_customer['CUSTOMER']}** is the largest customer by gross sales at {_format_value(top_customer['GROSS_SALES'])} ({float(top_customer['REVENUE_SHARE']):.2%} of observed gross sales)."
        )
    if len(top_customers) > 1:
        verified_insights.append(
            f"- The top ten customers account for **{top_ten_share:.2%}** of observed gross sales."
        )
    if top_style is not None:
        verified_insights.append(
            f"- **{top_style['STYLE']}** leads styles by gross sales at {_format_value(top_style['GROSS_SALES'])}; **{top_unit_style['STYLE']}** has the highest recorded non-SHIPPING PCS at {_format_value(top_unit_style['UNITS_SOLD'])}."
        )
    if peak_month is not None:
        verified_insights.append(
            f"- **{peak_month['MONTH']}** is the highest recorded month by gross sales ({_format_value(peak_month['GROSS_SALES'])}) and non-SHIPPING PCS ({_format_value(peak_month['UNITS_SOLD'])})."
        )
    if not top_sizes.empty:
        top_size = top_sizes.iloc[0]
        verified_insights.append(
            f"- Among transactions with a recorded size, **{top_size['SIZE']}** has the highest observed non-SHIPPING PCS ({_format_value(top_size['UNITS_SOLD'])}). The second layout has no size field, so this is a partial size view."
        )
    if top_unit_style is not None:
        verified_insights.append(
            f"- **{top_unit_style['STYLE']}** has the highest observed non-SHIPPING PCS ({_format_value(top_unit_style['UNITS_SOLD'])} PCS across {int(top_unit_style['TRANSACTION_ROWS']):,} transaction rows); verify line classification before using the ranking for inventory decisions."
        )
    if latest_month_is_partial:
        verified_insights.append(
            "- The latest calendar month is partial; do not compare its total directly with complete months."
        )
    growth_interpretation = (
        "Growth compares adjacent calendar months. The first month and zero-base percentages are unavailable. "
        "The latest month is partial and should not be compared directly with complete months."
        if latest_month_is_partial
        else "Growth compares adjacent calendar months. The first month and zero-base percentages are unavailable."
    )

    sections = [
        _section(
            "Total sales amount",
            "What is the total source gross amount for the processed transactions?",
            'processed["GROSS_AMT"].sum()',
            f"**{_format_value(totals['GROSS_SALES'])}** across {len(transactions):,} transaction rows.",
            "This is the sum of source gross amounts and includes lines labeled SHIPPING. Currency is not supplied.",
            "Use this as the source gross-sales baseline only after finance confirms how service-line gross amounts should be reported.",
            "Approve whether service-line gross belongs in the management sales KPI.",
        ),
        _section(
            "Total quantity sold",
            "How many PCS are represented by valid non-SHIPPING transactions?",
            'processed.loc[~processed["IS_SERVICE_LINE"], "PCS"].sum()',
            f"**{_format_value(totals['UNITS_SOLD'])}** PCS after excluding {int(totals['SERVICE_LINES']):,} SHIPPING rows.",
            "This is the sum of PCS outside rows labeled SHIPPING. Other labels have not been reclassified.",
            "Review non-apparel/service labels before using the total for apparel demand or inventory planning.",
            "Confirm which style/SKU labels should be classified as non-product quantities.",
        ),
        _section(
            "Monthly sales performance",
            "How does source gross amount vary by calendar month?",
            'monthly_sales[["MONTH", "GROSS_SALES", "UNITS_SOLD"]]',
            _markdown_table(
                monthly,
                ["MONTH", "GROSS_SALES", "UNITS_SOLD"],
            ),
            "The table reflects recorded transactions by parsed transaction date; it is descriptive, not a forecast.",
            "Use monthly patterns to guide review of seasonality and planning windows, subject to complete-period checks.",
            "Confirm whether the available period is sufficient for seasonal planning.",
        ),
        _section(
            "Customer-wise sales",
            "Which customers have the largest observed gross sales?",
            'customer_sales[["CUSTOMER", "GROSS_SALES", "UNITS_SOLD"]].head(10)',
            _markdown_table(
                top_customers,
                ["CUSTOMER", "GROSS_SALES", "UNITS_SOLD"],
            ),
            "Rankings use source gross amount; PCS counts exclude rows labeled SHIPPING. Other labels have not been reclassified.",
            "Review the leading accounts for retention and cross-sell opportunities; the dataset alone does not establish cause or future value.",
            "Assign account owners to validate opportunities and agree follow-up KPIs.",
        ),
        _section(
            "Style-wise sales",
            "Which observed product styles lead by gross amount?",
            'style_sales[["STYLE", "GROSS_SALES", "UNITS_SOLD"]].head(10)',
            _markdown_table(
                top_styles,
                ["STYLE", "GROSS_SALES", "UNITS_SOLD"],
            ),
            "Rows labeled SHIPPING are excluded from style ranking. Only styles with observed transactions can appear; other non-apparel labels are not automatically excluded.",
            "Review leading styles for continued assortment availability and customer fit.",
            "Confirm whether product managers want a threshold for material performance.",
        ),
        _section(
            "SKU-wise sales",
            "Which observed SKU groups have the largest gross amount?",
            'sku_sales[["STYLE", "SKU", "GROSS_SALES", "UNITS_SOLD"]].head(10)',
            _markdown_table(
                top_skus,
                ["STYLE", "SKU", "GROSS_SALES", "UNITS_SOLD"],
            ),
            "Missing SKU values are retained as an unavailable group; second-layout records use the embedded header mapping.",
            "Validate SKU leaders against the product master before using them for replenishment.",
            "Decide whether a product master or SKU completeness target will be added to future extracts.",
        ),
        _section(
            "Size-wise sales distribution",
            "Which recorded sizes have the largest piece demand?",
            'size_sales[["SIZE", "UNITS_SOLD", "GROSS_SALES"]]',
            _markdown_table(top_sizes, ["SIZE", "UNITS_SOLD", "GROSS_SALES"]),
            "Transactions with no recorded size are excluded from size grouping; no size is inferred from SKU.",
            "Use this as partial observed size demand, not a complete size curve.",
            "Request a source extract with an explicit size field before making full assortment decisions.",
        ),
        _section(
            "Weighted average selling rate",
            "What is the piece-weighted average of the recorded RATE outside SHIPPING lines?",
            'sum(processed.loc[~processed["IS_SERVICE_LINE"], "RATE"] * processed.loc[~processed["IS_SERVICE_LINE"], "PCS"]) / sum(processed.loc[~processed["IS_SERVICE_LINE"], "PCS"])',
            f"**{_format_value(totals['WEIGHTED_AVERAGE_RATE'])}** rate units per PCS (weighted by PCS; SHIPPING excluded).",
            "The metric uses source RATE and PCS. Currency and rate-unit metadata are unavailable; unclassified labels remain included.",
            "Use only for relative rate comparison after confirming that rates share a consistent currency and basis.",
            "Confirm rate currency/basis with finance before presenting this as a monetary price KPI.",
        ),
        _section(
            "Top 10 customers",
            "Which ten customers rank highest by gross sales?",
            'customer_sales.nlargest(10, "GROSS_SALES")',
            _markdown_table(
                top_customers,
                ["CUSTOMER", "GROSS_SALES", "REVENUE_SHARE"],
            ),
            "Revenue share is computed against all processed gross sales, including service-line gross values.",
            "Use the ranking to prioritize account reviews, not as a substitute for margin or account profitability.",
            "Confirm account segmentation and retention ownership.",
        ),
        _section(
            "Top 10 selling styles",
            "Which ten observed styles lead by source gross amount?",
            'style_sales.nlargest(10, "GROSS_SALES")',
            _markdown_table(
                top_styles,
                ["STYLE", "GROSS_SALES", "UNITS_SOLD"],
            ),
            "This ranks observed product sales only; it does not include inactive catalog products.",
            "Prioritize review of leading styles for assortment continuity and customer cross-selling.",
            "Validate the top styles with merchandising before changing purchase plans.",
        ),
        _section(
            "Lowest observed styles",
            "Which observed styles have the lowest gross amount in this dataset?",
            'style_sales.nsmallest(10, "GROSS_SALES")',
            _markdown_table(
                low_styles,
                ["STYLE", "GROSS_SALES", "UNITS_SOLD", "TRANSACTION_ROWS"],
            ),
            "These are the lowest observed styles among styles with transactions, not confirmed underperformers; exposure duration and inventory availability are unavailable.",
            "Investigate product age, availability, and sales coverage before promotion or discontinuation decisions.",
            "Agree minimum activity/history thresholds before labeling a style low-performing.",
        ),
        _section(
            "Monthly growth trends",
            "How did gross sales and product units change from the prior calendar month?",
            'monthly_sales[["MONTH", "GROSS_SALES_CHANGE", "GROSS_SALES_GROWTH_PCT", "UNITS_CHANGE", "UNITS_GROWTH_PCT"]]',
            _markdown_table(
                monthly,
                [
                    "MONTH",
                    "GROSS_SALES_CHANGE",
                    "GROSS_SALES_GROWTH_PCT",
                    "UNITS_CHANGE",
                    "UNITS_GROWTH_PCT",
                ],
            ),
            growth_interpretation,
            "Review large changes with sales owners and source coverage before acting.",
            "Set a minimum comparable-period rule for formal trend alerts.",
        ),
        _section(
            "Customer contribution",
            "How much gross sales and cumulative contribution are attributable to each customer?",
            'customer_sales[["CUSTOMER", "GROSS_SALES", "REVENUE_SHARE", "CUMULATIVE_REVENUE_SHARE"]].head(10)',
            _markdown_table(
                top_customers,
                [
                    "CUSTOMER",
                    "GROSS_SALES",
                    "REVENUE_SHARE",
                    "CUMULATIVE_REVENUE_SHARE",
                ],
            ),
            "Contribution is a share of observed gross sales; it is not profit or customer lifetime value.",
            "Balance retention plans for large contributors with broader customer development.",
            "Have management approve concentration bands and escalation thresholds.",
        ),
        _section(
            "Product demand patterns",
            "Which product-style and recorded-size combinations have the highest unit demand?",
            'product_size_sales.nlargest(10, "UNITS_SOLD")',
            _markdown_table(
                top_product_size,
                ["STYLE", "SIZE", "UNITS_SOLD", "GROSS_SALES"],
            ),
            "Demand is calculated from recorded product lines. Rows without a source size are not assigned to a size.",
            "Use the pattern as an exploratory input to product assortment discussions, with source-size coverage disclosed.",
            "Validate size coverage and product availability before adjusting size-level planning.",
        ),
    ]

    return """# Business Analysis Report

## Metric and evidence notes

- Results are generated from the current `dataset/processed/clean_sales.csv` during each backend run.
- Gross sales sum the source `GROSS_AMT`; no currency is present, and no currency symbol is implied.
- Product units and product rankings exclude lines where style or SKU is `SHIPPING`.
- Weighted average selling rate is calculated as `sum(RATE * PCS) / sum(PCS)` over non-service lines. It should not be presented as a currency-denominated price until rate currency/basis is confirmed.
- Bottom styles are the ten lowest observed styles with transactions, not proof of poor performance. Catalog history, availability, margin, and promotion data are not available.
- Recommendations and next decisions are proposals for management review, not causal findings.

## Verified business insights

""" + "\n".join(verified_insights) + """

## Reproducible context

```python
import pandas as pd

from backend.customer_analysis import analyze_customers
from backend.product_analysis import analyze_products
from backend.sales_analysis import analyze_sales

processed = pd.read_csv(
    "dataset/processed/clean_sales.csv",
    parse_dates=["DATE"],
)
sales = analyze_sales(processed)
monthly_sales = sales["monthly_sales"]
customer_sales = analyze_customers(processed)
product_analysis = analyze_products(processed)
style_sales = product_analysis["style_sales"]
sku_sales = product_analysis["sku_sales"]
size_sales = product_analysis["size_sales"]
product_size_sales = product_analysis["product_size_sales"]
```

""" + "\n".join(sections)


def write_business_analysis_report(
    report: str,
    path: str | Path,
) -> None:
    """Write the generated management report as UTF-8 Markdown."""
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(report, encoding="utf-8")
