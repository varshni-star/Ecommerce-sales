"""Build reproducible management reports from processed sales aggregates."""

from numbers import Integral, Real
from pathlib import Path

import pandas as pd


def _format(value: object, percent: bool = False, integer: bool = False) -> str:
    if pd.isna(value):
        return "Not available"
    if percent:
        return f"{float(value):.2%}"
    if integer:
        return f"{int(value):,}"
    if isinstance(value, Integral):
        return f"{value:,}"
    if isinstance(value, Real):
        return f"{value:,.2f}"
    return str(value)


def _markdown_table(
    frame: pd.DataFrame,
    columns: list[str],
    percent_columns: set[str] | None = None,
) -> str:
    if frame.empty:
        return "_No data available._"
    percent_columns = percent_columns or set()
    integer_columns = {
        "PCS",
        "UNITS_SOLD",
        "TRANSACTION_ROWS",
        "SERVICE_LINES",
        "STYLE_COUNT",
    }
    header = "| " + " | ".join(columns) + " |"
    divider = "| " + " | ".join("---" for _ in columns) + " |"
    rows = []
    for row in frame[columns].itertuples(index=False, name=None):
        rows.append(
            "| "
            + " | ".join(
                _format(
                    value,
                    percent=column in percent_columns,
                    integer=column in integer_columns,
                )
                for column, value in zip(columns, row)
            )
            + " |"
        )
    return "\n".join([header, divider, *rows])


def build_sales_analysis_report(
    raw: pd.DataFrame,
    processed: pd.DataFrame,
    quality: dict,
    sales: dict[str, pd.DataFrame],
    customers: pd.DataFrame,
    products: dict[str, pd.DataFrame],
    chart_paths: list[Path],
) -> str:
    """Create the full sales analysis report and chart-by-chart commentary."""
    totals = sales["sales_totals"].iloc[0]
    monthly = sales["monthly_sales"]
    top_customers = customers.head(10)
    top_styles = products["style_sales"].head(10)
    top_skus = products["sku_sales"].head(10)
    low_styles = products["style_sales"].nsmallest(10, "GROSS_SALES")
    top_sizes = products["size_sales"].head(10)
    sku_totals = (
        products["sku_sales"].dropna(subset=["SKU"])
        .groupby("SKU", as_index=False, dropna=False)
        .agg(
            GROSS_SALES=("GROSS_SALES", "sum"),
            UNITS_SOLD=("UNITS_SOLD", "sum"),
            STYLE_COUNT=("STYLE", "nunique"),
        )
        .sort_values("GROSS_SALES", ascending=False)
    )
    top_sku_totals = sku_totals.head(10)
    chart_names = {path.stem: path.name for path in chart_paths}

    top_customer = customers.iloc[0] if not customers.empty else None
    top_style = products["style_sales"].iloc[0] if not products["style_sales"].empty else None
    top_units_style = (
        products["style_sales"].nlargest(1, "UNITS_SOLD").iloc[0]
        if not products["style_sales"].empty
        else None
    )
    top_sku = top_sku_totals.iloc[0] if not top_sku_totals.empty else None
    peak_sales_month = monthly.loc[monthly["GROSS_SALES"].idxmax()] if not monthly.empty else None
    peak_units_month = monthly.loc[monthly["UNITS_SOLD"].idxmax()] if not monthly.empty else None
    latest_date = (
        pd.Timestamp(quality["date_range"]["max"])
        if quality["date_range"]["max"]
        else None
    )
    partial_month = (
        latest_date is not None and latest_date.day < latest_date.days_in_month
    )
    partial_month_note = (
        f"{latest_date.strftime('%B %Y')} is partial through {latest_date.date()}"
        if partial_month
        else "the latest source month has complete calendar-day coverage"
    )
    top_ten_share = (
        float(top_customers["GROSS_SALES"].sum() / totals["GROSS_SALES"])
        if totals["GROSS_SALES"]
        else 0.0
    )

    def chart_link(stem: str) -> str:
        filename = chart_names.get(stem)
        return f"![{stem.replace('_', ' ').title()}](../charts/{filename})" if filename else "_Chart not generated._"

    chart_sections = [
        {
            "title": "Monthly Gross Sales",
            "stem": "monthly_gross_sales",
            "question": "How does reported gross amount change by transaction month?",
            "insight": (
                f"{peak_sales_month['MONTH']} is the highest month at "
                f"{_format(peak_sales_month['GROSS_SALES'])}."
                if peak_sales_month is not None
                else "No monthly data is available."
            ),
            "interpretation": (
                "Gross amount is descriptive source value, includes SHIPPING lines, and has no currency metadata. "
                + (
                    f"The latest month is partial through {latest_date.date()}."
                    if partial_month
                    else "The latest source month is complete by calendar-day coverage."
                )
            ),
            "action": "Use the pattern for review and planning only after checking period completeness and confirming currency.",
        },
        {
            "title": "Top 10 Customers",
            "stem": "top_customers",
            "question": "Which customers generate the highest gross amount?",
            "insight": (
                f"{top_customer['CUSTOMER']} leads at {_format(top_customer['GROSS_SALES'])}."
                if top_customer is not None
                else "No customer data is available."
            ),
            "interpretation": "Rank is based on source gross amount; it is not profit or customer lifetime value.",
            "action": "Review the leading accounts for retention and cross-sell opportunities with the account owners.",
        },
        {
            "title": "Top 10 Styles",
            "stem": "top_styles",
            "question": "Which recorded styles lead by gross amount?",
            "insight": (
                f"{top_style['STYLE']} leads at {_format(top_style['GROSS_SALES'])}."
                if top_style is not None
                else "No style data is available."
            ),
            "interpretation": "SHIPPING rows are excluded; other ambiguous style labels remain until classified.",
            "action": "Validate the leading styles with merchandising before adjusting assortment or buying plans.",
        },
        {
            "title": "Top 10 SKUs",
            "stem": "top_skus",
            "question": "Which recorded SKU labels lead by gross amount?",
            "insight": (
                f"SKU {top_sku['SKU']} leads aggregated SKU gross amount at "
                f"{_format(top_sku['GROSS_SALES'])}."
                if top_sku is not None
                else "No SKU data is available."
            ),
            "interpretation": "This groups source SKU labels; 1,434 transaction rows lack a SKU and are shown separately in quality outputs.",
            "action": "Validate leaders against the product master and repair SKU completeness before replenishment decisions.",
        },
        {
            "title": "Customer Contribution",
            "stem": "customer_contribution",
            "question": "How concentrated is gross amount across customers?",
            "insight": f"The top ten customers contribute {top_ten_share:.2%} of observed gross amount.",
            "interpretation": "Contribution uses source gross amount and is not a measure of margin or risk-adjusted account value.",
            "action": "Review retention exposure and set an approved account-concentration threshold.",
        },
        {
            "title": "Size Demand",
            "stem": "size_demand",
            "question": "Which recorded sizes have the greatest observed PCS demand?",
            "insight": (
                f"Size {top_sizes.iloc[0]['SIZE']} leads recorded sizes at "
                f"{_format(top_sizes.iloc[0]['UNITS_SOLD'])} PCS."
                if not top_sizes.empty
                else "No recorded size data is available."
            ),
            "interpretation": f"{quality['missing_size_count']:,} transactions have no recorded size, so this is not complete size coverage.",
            "action": "Use as a limited historical signal; request consistent size data before full size-curve planning.",
        },
        {
            "title": "Monthly Quantity Trend",
            "stem": "monthly_quantity",
            "question": "Which transaction month has the greatest non-SHIPPING PCS?",
            "insight": (
                f"{peak_units_month['MONTH']} leads at "
                f"{_format(peak_units_month['UNITS_SOLD'])} PCS."
                if peak_units_month is not None
                else "No monthly PCS data is available."
            ),
            "interpretation": "PCS excludes rows labeled SHIPPING; ambiguous non-SHIPPING labels remain in totals pending classification review.",
            "action": "Confirm transaction line types before translating this chart into apparel inventory or production quantities.",
        },
    ]

    chart_report = []
    for item in chart_sections:
        chart_report.append(
            f"""### {item['title']}

- **Business question:** {item['question']}
- **Visualization:** {chart_link(item['stem'])}
- **Key insight:** {item['insight']}
- **Business interpretation:** {item['interpretation']}
- **Recommended action:** {item['action']}
"""
        )

    data_quality_rows = [
        ("Source rows", quality["source_shape"]["rows"]),
        ("Source columns", quality["source_shape"]["columns"]),
        ("Valid transactions", quality["valid_transaction_count"]),
        ("Malformed transaction candidates", quality["malformed_transaction_count"]),
        ("Summary/stock rows", quality["source_row_class_counts"].get("summary_or_stock", 0)),
        ("Repeated headers", quality["source_row_class_counts"].get("repeated_header", 0)),
        ("Missing SKU in valid transactions", quality["missing_sku_count"]),
        ("Missing size in valid transactions", quality["missing_size_count"]),
        ("Duplicate candidates (not removed)", quality["duplicate_candidate_count"]),
        ("Gross amount review flags", quality["gross_validation_counts"].get("review_required", 0)),
        ("PCS outlier flags (IQR)", quality["outlier_counts"].get("PCS", 0)),
        ("RATE outlier flags (IQR)", quality["outlier_counts"].get("RATE", 0)),
        ("GROSS_AMT outlier flags (IQR)", quality["outlier_counts"].get("GROSS_AMT", 0)),
    ]
    quality_table = _markdown_table(
        pd.DataFrame(data_quality_rows, columns=["Measure", "Value"]),
        ["Measure", "Value"],
    )

    return f"""# International Sales Analysis Report

## Executive Summary

The processed source contains **{len(processed):,} valid transaction rows** and reports **{_format(totals['GROSS_SALES'])}** in source gross amount. The source does not identify currency. **{_format(totals['UNITS_SOLD'], integer=True)} PCS** remain after excluding rows labeled `SHIPPING`; ambiguous non-SHIPPING labels have not been independently classified. The PCS-weighted source RATE outside SHIPPING rows is {_format(totals['WEIGHTED_AVERAGE_RATE'])}, with currency and rate basis unverified.

The largest customer is {top_customer['CUSTOMER'] if top_customer is not None else 'Not available'}; the top ten customers account for {top_ten_share:.2%} of observed gross amount. The leading style by gross amount is {top_style['STYLE'] if top_style is not None else 'Not available'}. {peak_sales_month['MONTH'] if peak_sales_month is not None else 'No month'} is the highest month by gross amount; {partial_month_note}.

## Business Objectives

- Establish reliable customer, style, SKU, monthly, and recorded-size performance views.
- Identify concentration, product demand, and timing patterns for management review.
- Provide traceable analysis from source records to processed exports and charts.
- Avoid unsupported profit, currency, country, or future-sales claims.

## Dataset Overview

- **Source file:** `International sale Report.csv`
- **Raw shape:** {raw.shape[0]:,} rows × {raw.shape[1]} columns
- **Available fields:** {", ".join(raw.columns)}
- **Transaction dates:** {quality['date_range']['min']} to {quality['date_range']['max']}
- **Valid processed rows:** {len(processed):,}
- **Unique customers:** {customers['CUSTOMER'].nunique():,}
- **Observed product styles:** {products['style_sales']['STYLE'].nunique():,} excluding rows labeled SHIPPING

## Data Quality Findings

{quality_table}

No source rows were deleted. Duplicate candidates and outliers are retained/flagged, not treated as confirmed errors. The shifted sales-with-stock section has no size field. Gross validation uses a technical review tolerance, not an approved finance correction rule.

## Sales KPIs

{_markdown_table(sales["sales_totals"], list(sales["sales_totals"].columns))}

Gross sales use source `GROSS_AMT` including SHIPPING lines. Quantity excludes SHIPPING labels only. The average RATE is weighted by PCS and is not currency-denominated.

## Monthly Sales Analysis

{_markdown_table(monthly, ["MONTH", "GROSS_SALES", "UNITS_SOLD", "GROSS_SALES_CHANGE", "GROSS_SALES_GROWTH_PCT", "UNITS_CHANGE", "UNITS_GROWTH_PCT"], {"GROSS_SALES_GROWTH_PCT", "UNITS_GROWTH_PCT"})}

{partial_month_note.capitalize()}. Period changes across missing calendar months are left unavailable rather than assuming zero sales.

## Customer Analysis

{_markdown_table(top_customers, ["CUSTOMER", "GROSS_SALES", "UNITS_SOLD", "REVENUE_SHARE", "CUMULATIVE_REVENUE_SHARE"], {"REVENUE_SHARE", "CUMULATIVE_REVENUE_SHARE"})}

Customer shares are shares of observed source gross amount, not customer profitability.

## Product Analysis

### Styles by gross amount

{_markdown_table(top_styles, ["STYLE", "GROSS_SALES", "UNITS_SOLD", "TRANSACTION_ROWS"])}

### Lowest observed styles

{_markdown_table(low_styles, ["STYLE", "GROSS_SALES", "UNITS_SOLD", "TRANSACTION_ROWS"])}

The lowest list is the ten lowest styles with observed transactions. The dataset has no active catalog, availability, cost, or product-launch dates, so low totals do not prove underperformance.

## SKU Analysis

{_markdown_table(top_sku_totals.head(10), ["SKU", "GROSS_SALES", "UNITS_SOLD", "STYLE_COUNT"])}

Missing SKU rows are flagged in the data-quality outputs. SKU names should be reconciled to an authoritative product master before stock decisions.

## Size Analysis

{_markdown_table(top_sizes, ["SIZE", "UNITS_SOLD", "GROSS_SALES", "TRANSACTION_ROWS"])}

Size analysis covers recorded values only. {quality['missing_size_count']:,} normalized transactions have no size value because the second source layout contains no size field. No size was inferred from SKU.

## Data Visualizations

{chr(10).join(chart_report)}

## Key Findings and Business Insights

- Gross amount and source RATE have no currency or rate-basis metadata.
- Customer revenue concentration is material enough to review: top ten contribute {top_ten_share:.2%}; this is a descriptive share, not a risk score.
- Validate ambiguous product/service line classifications before using PCS leaders in inventory decisions.
- Recorded size demand is incomplete because the second source layout lacks size.
- Gross amount, RATE, and PCS outliers are review flags only; no outliers are removed.

## Business Recommendations

1. Validate source layout reconstruction, service/packing labels, and financial gross rules with sales and finance owners.
2. Focus account reviews on leading customers while monitoring wider customer development.
3. Validate high-gross styles/SKUs against product availability and product master before buying decisions.
4. Treat the size report as partial and seek complete size data for future extracts.
5. Compare complete periods only; avoid interpreting a partial latest month as a monthly decline signal.

## Future Opportunities

- Add order/invoice IDs, currency, country, cost, channel, discount, returns, product category, and stock snapshot dates from authoritative systems.
- Build inventory-aware demand and margin analysis after those fields are verified.
- Add comparable multi-year periods before seasonality, growth, or forecasting decisions.

## Conclusion

The report establishes an auditable baseline and meaningful descriptive patterns from available fields. Business execution decisions that depend on profitability, currency, inventory position, or product classification require additional data and owner approval.
"""


def build_business_decision_report(
    sales: dict[str, pd.DataFrame],
    customers: pd.DataFrame,
    products: dict[str, pd.DataFrame],
    quality: dict,
) -> str:
    """Create an evidence-labelled business decision brief and 90-day roadmap."""
    totals = sales["sales_totals"].iloc[0]
    top_customers = customers.head(10)
    top_styles = products["style_sales"]
    top_style = top_styles.iloc[0] if not top_styles.empty else None
    unit_style = (
        top_styles.nlargest(1, "UNITS_SOLD").iloc[0]
        if not top_styles.empty
        else None
    )
    size_sales = products["size_sales"]
    top_size = size_sales.iloc[0] if not size_sales.empty else None
    low_styles = top_styles.nsmallest(10, "GROSS_SALES")
    top_ten_share = (
        top_customers["GROSS_SALES"].sum() / totals["GROSS_SALES"]
        if totals["GROSS_SALES"]
        else 0.0
    )
    monthly = sales["monthly_sales"]
    peak_month = monthly.loc[monthly["GROSS_SALES"].idxmax()] if not monthly.empty else None
    latest_month = monthly["MONTH"].max() if not monthly.empty else None
    latest_date = (
        pd.Timestamp(quality["date_range"]["max"])
        if quality["date_range"]["max"]
        else None
    )
    latest_period_note = (
        f"{latest_month} is partial through {latest_date.date()}"
        if latest_date is not None and latest_date.day < latest_date.days_in_month
        else f"{latest_month} is the latest source month"
    )
    top_customer = customers.iloc[0] if not customers.empty else None

    decision_items = [
        (
            "Which products should receive more attention?",
            f"**Data-backed:** {top_style['STYLE']} leads style gross amount at {_format(top_style['GROSS_SALES'])}; {unit_style['STYLE']} leads recorded non-SHIPPING PCS at {_format(unit_style['UNITS_SOLD'], integer=True)} across {int(unit_style['TRANSACTION_ROWS']):,} row(s). Confirm product/service classification before inventory decisions."
            if top_style is not None and unit_style is not None
            else "**Data-backed:** No style aggregates are available.",
            "Prioritize a merchandising/account review of high-gross styles; validate product status, availability, and ambiguous service/product line classifications before changing buys.",
            "Active catalog status, margin, current stock, sell-through, and product lifecycle are required for assortment investment decisions.",
        ),
        (
            "Which customers should the business focus on?",
            f"**Data-backed:** {top_customer['CUSTOMER']} is largest at {_format(top_customer['GROSS_SALES'])} ({float(top_customer['REVENUE_SHARE']):.2%}); top ten account for {top_ten_share:.2%} of observed gross amount."
            if top_customer is not None
            else "**Data-backed:** No customer aggregates are available.",
            "Have account owners review retention and cross-sell plans for the leading accounts while setting a broader development plan.",
            "Margin, service cost, payment history, customer status, and retention/churn history are absent.",
        ),
        (
            "Which products need sales improvement?",
            f"**Data-backed:** The lowest ten observed styles include {', '.join(str(value) for value in low_styles['STYLE'].head(3).tolist())}; the lowest is {_format(low_styles.iloc[0]['GROSS_SALES'])} gross amount over {int(low_styles.iloc[0]['TRANSACTION_ROWS'])} row(s)."
            if not low_styles.empty
            else "**Data-backed:** No low-style results are available.",
            "Investigate the low-activity list with merchandising; do not discontinue or discount based on ranking alone.",
            "Catalog exposure dates, product availability, promotion history, margin, and an agreed low-performance threshold are needed.",
        ),
        (
            "How can monthly sales be increased?",
            f"**Data-backed:** {peak_month['MONTH']} is the highest observed month at {_format(peak_month['GROSS_SALES'])}; {latest_period_note}."
            if peak_month is not None
            else "**Data-backed:** No monthly aggregates are available.",
            "Review what campaigns, customer orders, and product availability coincided with observed peak months; test any campaign or account actions and compare against complete periods.",
            "Campaign, price, order, stock, and multi-year calendar data are needed to attribute peaks or forecast uplift.",
        ),
        (
            "How can customer retention be improved?",
            f"**Data-backed:** The largest customer represents {float(top_customer['REVENUE_SHARE']):.2%} of gross amount; the top ten represent {top_ten_share:.2%}."
            if top_customer is not None
            else "**Data-backed:** Customer shares are unavailable.",
            "Schedule account-owner reviews for major contributors and track repeat purchase intervals using a future order-level dataset.",
            "Customer contact, order IDs, service issues, tenure, cancellations, and retention outcomes are not present.",
        ),
        (
            "How should inventory planning be approached?",
            (
                f"**Data-backed:** Size {top_size['SIZE']} leads among recorded sizes at "
                f"{_format(top_size['UNITS_SOLD'], integer=True)} PCS; "
                f"{quality['missing_size_count']:,} normalized rows have no size. "
                f"{unit_style['STYLE']} leads style PCS at {_format(unit_style['UNITS_SOLD'])} "
                f"across {int(unit_style['TRANSACTION_ROWS']):,} row(s)."
                if top_size is not None and unit_style is not None
                else "**Data-backed:** Recorded size/quantity aggregates are unavailable."
            ),
            "Use historical demand only as a review input. Reconcile SKU/style labels, current stock, lead times, and size completeness before setting reorder quantities.",
            "Current inventory snapshot date, stock status, supplier lead time, open purchase orders, returns, and full size data are required.",
        ),
        (
            "What additional data should the company collect?",
            "**Data-backed:** Existing fields omit currency, cost, orders, region, channel, discount, returns, and sales ownership.",
            "Add authoritative order/invoice ID, currency, unit cost, transaction status, return quantity, destination country, channel, discounts, normalized product category, sales owner, and timestamped inventory snapshots.",
            "Confirm source-system ownership, definitions, and privacy/access rules for each new field.",
        ),
        (
            "What future business opportunities exist?",
            f"**Data-backed:** The current extract enables customer and product rankings; gross amount totals {_format(totals['GROSS_SALES'])}, but there is no profit or currency field.",
            "Once data gaps are closed, evaluate margin-led assortment, inventory-aware replenishment, customer-product cross-sell, geography, and campaign effectiveness.",
            "Profitability, geography, order, promotion, and inventory data are required before quantifying these opportunities.",
        ),
        (
            "What should management decide immediately?",
            (
                f"**Data-backed:** {quality['service_line_count']:,} SHIPPING rows are in gross-sales totals; "
                f"there are {quality['duplicate_candidate_count']:,} duplicate candidates, and "
                f"{quality['gross_validation_counts'].get('review_required', 0):,} gross comparisons "
                "are flagged for technical review. These are review counts, not confirmed errors."
            ),
            "Approve service-line treatment, gross amount reconciliation tolerance, second-layout mapping, ambiguous item classification, and an authoritative duplicate key before baselining KPIs.",
            "Sales, finance, and data owners must sign off on the data definitions and source-system corrections.",
        ),
        (
            "What is the next three-month business strategy?",
            "**Data-backed:** Historical leaders and data-quality flags provide a baseline; they do not prove future growth or causal impacts.",
            "Month 1: approve metric rules, resolve data definitions, and validate customer/product leaders. Month 2: pilot account retention/cross-sell and merchandising reviews for selected validated leaders. Month 3: compare complete-period gross amount, non-SHIPPING PCS, and approved account-activity metrics against the baseline; use repeat-purchase measures only after order IDs and definitions are available, and continue only evidence-supported actions.",
            "Agree owners, target accounts/styles, action logs, a complete-period comparison window, and follow-up data capture before launch.",
        ),
    ]

    sections = []
    for index, (question, evidence, recommendation, gap) in enumerate(decision_items, start=1):
        sections.append(
            f"""### {index}. {question}

- {evidence}
- **Recommended business action:** {recommendation}
- **Additional information / approval required:** {gap}
"""
        )

    return """# International Sales: Management Decision Brief

## Decision standard

- **Data-backed** means a descriptive value computed from the current processed dataset.
- **Recommended business action** is a proposal, not a proven causal improvement.
- **Additional information / approval required** lists dependencies that prevent a stronger claim.
- Gross amounts have no currency label; PCS excludes only rows labelled `SHIPPING`. Other ambiguous lines remain until classified.
- No profit, inventory availability, country performance, payment behavior, or forecast is asserted.

""" + "\n".join(sections)


def write_markdown_report(report: str, output_path: str | Path) -> Path:
    """Write a generated UTF-8 Markdown report and return its path."""
    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(report, encoding="utf-8")
    return destination
