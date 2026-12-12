# Python Function-Level Documentation

This reference covers every function in `backend/`. Public pipeline functions and private formatting/chart helpers are documented so outputs and side effects can be maintained consistently.

## `backend/data_loading.py`

### `clean_column_names(columns)`

- **Purpose:** Normalize source field labels.
- **Inputs:** `pandas.Index` of source column names.
- **Output:** `list[str]` with BOM/outer whitespace removed, uppercase names, and whitespace runs replaced by underscores.
- **Processing:** Converts each label to text, removes a leading BOM, trims, uppercases, and joins whitespace-separated tokens with `_`.
- **Dependencies:** Python string operations; Pandas Index input.
- **Example:** `clean_column_names(pd.Index([" gross amt ", "DATE"]))` returns `["GROSS_AMT", "DATE"]`.

### `load_source_data(path)`

- **Purpose:** Load the immutable source CSV and enforce the expected schema.
- **Inputs:** `path: str | pathlib.Path`.
- **Output:** `pandas.DataFrame` with every source field initially read as text.
- **Processing:** Checks file existence, reads UTF-8-with-BOM CSV while preserving blanks as empty strings, normalizes labels, then requires the exact ordered ten-column schema. Raises `FileNotFoundError` or `ValueError` rather than silently proceeding.
- **Dependencies:** `pathlib.Path`, `pandas`, `EXPECTED_COLUMNS`, `clean_column_names`.
- **Example:** `raw = load_source_data("dataset/original/International sale Report.csv")`.

## `backend/data_cleaning.py`

### `_trim_text(values)`

- **Purpose:** Normalize text values while representing blank strings as missing.
- **Inputs:** `values: pandas.Series`.
- **Output:** Pandas nullable-string Series.
- **Processing:** Casts to Pandas `string`, trims both ends, and replaces empty strings with `pd.NA`.
- **Dependencies:** `pandas`.
- **Example:** `_trim_text(pd.Series(["  SET1 ", ""]))` returns `"SET1"` and `<NA>`.

### `_parse_source_date(values)`

- **Purpose:** Parse dates in the source-observed US month/day/year format.
- **Inputs:** `values: pandas.Series` of source date strings.
- **Output:** Datetime Series; unparseable values become `NaT`.
- **Processing:** Uses `pd.to_datetime(..., format="%m/%d/%Y", errors="coerce")`.
- **Dependencies:** `pandas`.
- **Example:** `_parse_source_date(pd.Series(["06/05/2021"]))`.

### `classify_source_rows(raw)`

- **Purpose:** Assign a traceable class and layout to every source row without dropping it.
- **Inputs:** `raw: pandas.DataFrame` with the canonical source columns.
- **Output:** Copy of the frame with source row number, row class, source layout, and temporary parsed-date columns.
- **Processing:** Detects original and shifted sales layouts from date/field shapes and embedded month labels; marks the repeated header; leaves summary/stock rows classified separately.
- **Dependencies:** `numpy`, `pandas`, `_parse_source_date`.
- **Example:** `classified = classify_source_rows(raw)`.

### `normalize_transactions(classified)`

- **Purpose:** Convert both observed sales layouts to one typed transaction-shaped frame and isolate malformed candidates.
- **Inputs:** `classified: pandas.DataFrame` returned by `classify_source_rows`.
- **Output:** `(valid, malformed)` tuple of DataFrames. Valid rows have the `OUTPUT_COLUMNS` schema; malformed rows include `REQUIRED_FIELDS_MISSING`.
- **Processing:** Maps shifted date/customer/quantity/rate/gross/stock fields using the embedded header layout; parses numeric fields; retains missing second-layout size as missing; validates required date, customer, style, PCS, RATE, and GROSS_AMT.
- **Dependencies:** `numpy`, `pandas`, `_trim_text`, `OUTPUT_COLUMNS`.
- **Example:** `transactions, malformed = normalize_transactions(classified)`.

### `identify_duplicate_candidates(transactions)`

- **Purpose:** Flag repeated available transaction values without deleting rows.
- **Inputs:** `transactions: pandas.DataFrame` in normalized schema.
- **Output:** Boolean `pandas.Series` aligned with input rows.
- **Processing:** Uses date, customer, style, SKU, size, PCS, RATE, and gross amount as a candidate key; marks all members of repeated groups (`keep=False`). No order ID exists to prove duplication.
- **Dependencies:** `pandas`.
- **Example:** `duplicate_flags = identify_duplicate_candidates(transactions)`.

## `backend/data_preprocessing.py`

### `preprocess_transactions(transactions)`

- **Purpose:** Add analysis dimensions and non-destructive validation flags.
- **Inputs:** `transactions: pandas.DataFrame` from `normalize_transactions`.
- **Output:** A processed DataFrame retaining all valid transaction rows.
- **Processing:** Parses date; derives month, expected gross, gross variance, month-label validation, shipping/service flag, product PCS, duplicate and missing-SKU flags, and IQR outlier flags for PCS/RATE/GROSS_AMT. Gross source values are not overwritten and no rows are removed.
- **Dependencies:** `pandas`, `identify_duplicate_candidates`, `GROSS_REVIEW_TOLERANCE`.
- **Example:** `processed = preprocess_transactions(transactions)`.

## `backend/exploratory_analysis.py`

### `build_eda_summary(raw, classified, transactions, processed, malformed)`

- **Purpose:** Produce the machine-readable EDA and data-quality summary.
- **Inputs:** Raw, classified, valid normalized, processed, and malformed DataFrames from the pipeline.
- **Output:** JSON-serializable `dict` containing row counts/classes, source missingness/cardinality, layout counts, date range, duplicate/gross/outlier flags, numeric summaries/correlations, and processed column types.
- **Processing:** Computes counts and descriptive statistics from the supplied data; converts scalar results to built-in Python values.
- **Dependencies:** `pandas`.
- **Example:** `summary = build_eda_summary(raw, classified, transactions, processed, malformed)`.

### `write_eda_summary(summary, path)`

- **Purpose:** Persist the EDA summary as UTF-8 JSON.
- **Inputs:** `summary: dict`; `path: str | pathlib.Path`.
- **Output:** `None`; creates parent directories and writes the file.
- **Processing:** Uses `json.dumps` with indentation and `default=str` for Pandas/NumPy values.
- **Dependencies:** `json`, `pathlib.Path`.
- **Example:** `write_eda_summary(summary, "outputs/reports/data_quality_report.json")`.

## Analysis modules

### `backend/sales_analysis.py` — `analyze_sales(transactions)`

- **Purpose:** Aggregate time-series and overall sales KPIs.
- **Inputs:** Processed transaction DataFrame.
- **Output:** Dictionary with `monthly_sales` and `sales_totals` DataFrames.
- **Processing:** Sums source gross by month (including SHIPPING); sums product PCS excluding SHIPPING; computes month-over-month changes only for adjacent calendar months; calculates PCS-weighted RATE outside SHIPPING.
- **Dependencies:** `numpy`, `pandas`.
- **Example:** `sales = analyze_sales(processed); monthly = sales["monthly_sales"]`.

### `backend/customer_analysis.py` — `analyze_customers(transactions)`

- **Purpose:** Rank customer contribution and quantities.
- **Inputs:** Processed transaction DataFrame.
- **Output:** Customer aggregate DataFrame sorted by gross amount then product PCS, with transaction/service counts and revenue/cumulative shares.
- **Processing:** Groups source gross and `PRODUCT_PCS` by customer; derives contribution against total source gross.
- **Dependencies:** `pandas`.
- **Example:** `customer_sales = analyze_customers(processed); leaders = customer_sales.head(10)`.

### `backend/product_analysis.py` — `analyze_products(transactions)`

- **Purpose:** Aggregate observed styles, style/SKU combinations, sizes, style/size combinations, and service lines.
- **Inputs:** Processed transaction DataFrame.
- **Output:** Dictionary of five DataFrames: `style_sales`, `sku_sales`, `size_sales`, `product_size_sales`, and `service_sales`.
- **Processing:** Excludes rows flagged as SHIPPING from product/size results; includes recorded sizes only; retains missing SKU as an explicit group; reports service gross separately.
- **Dependencies:** `pandas`.
- **Example:** `products = analyze_products(processed); size_sales = products["size_sales"]`.

## `backend/business_analysis.py`

### `_format_value(value)`

- **Purpose:** Render a scalar for the generated Markdown report.
- **Inputs:** Any scalar.
- **Output:** String; missing values become `"Not available"`, numeric values use grouping/decimal formatting.
- **Processing:** Checks missingness, formats Python numeric types, and stringifies other values.
- **Dependencies:** `pandas`.
- **Example:** `_format_value(1234.5)` returns `"1,234.50"`.

### `_markdown_table(frame, columns)`

- **Purpose:** Convert selected DataFrame columns into a Markdown table.
- **Inputs:** `frame: pandas.DataFrame`; `columns: list[str]`.
- **Output:** Markdown string, or a no-rows message for an empty frame.
- **Processing:** Builds table header and divider; percentage/share columns are rendered as percentages and other values use `_format_value`.
- **Dependencies:** `pandas`, `_format_value`.
- **Example:** `table = _markdown_table(customer_sales.head(3), ["CUSTOMER", "GROSS_SALES"])`.

### `_section(title, question, code, output, interpretation, recommendation, next_decision)`

- **Purpose:** Render a consistent analysis section.
- **Inputs:** Title, business question, Python snippet, output, interpretation, recommendation, and next-decision strings.
- **Output:** Markdown string with labeled fields and a fenced Python code block.
- **Processing:** Indents embedded code and interpolates each supplied value.
- **Dependencies:** Python string formatting.
- **Example:** `_section("Sales", "What total?", 'df["GROSS_AMT"].sum()', "Value", "Source amount", "Review", "Approve KPI")`.

### `build_business_analysis_report(transactions, sales, customers, products)`

- **Purpose:** Build the generated business-analysis report with 14 analyses and verified insights.
- **Inputs:** Processed transactions; `analyze_sales` output; customer aggregate; `analyze_products` output.
- **Output:** Markdown string containing actual values, reproducible snippets, interpretation, recommendation, and next decision.
- **Processing:** Derives rankings, shares, peak period, partial-month caveats, and report tables from passed aggregates.
- **Dependencies:** `pandas`, `_format_value`, `_markdown_table`, `_section`.
- **Example:** `report = build_business_analysis_report(processed, sales, customer_sales, products)`.

### `write_business_analysis_report(report, path)`

- **Purpose:** Write the generated business-analysis Markdown.
- **Inputs:** `report: str`; `path: str | pathlib.Path`.
- **Output:** `None`; creates parent directories and writes UTF-8 text.
- **Processing:** Delegates file writing to `Path.write_text`.
- **Dependencies:** `pathlib.Path`.
- **Example:** `write_business_analysis_report(report, "outputs/reports/business_analysis_report.md")`.

## `backend/visualization.py`

### `_save_line_chart(frame, x_column, y_column, title, y_label, destination)`

- **Purpose:** Save one line chart for a monthly aggregate.
- **Inputs:** DataFrame; x/y column names; title and y-axis label; destination `Path`.
- **Output:** The saved `Path`.
- **Processing:** Creates a Matplotlib figure, draws a Seaborn line with point markers, labels/rotates dates, writes PNG, and closes the figure.
- **Dependencies:** `matplotlib`, `seaborn`, `pandas`.
- **Example:** `_save_line_chart(monthly, "MONTH", "GROSS_SALES", "Monthly Sales", "Amount", Path("monthly.png"))`.

### `_save_horizontal_bars(frame, label_column, value_column, title, destination, measure_label="Source gross amount (currency unspecified)")`

- **Purpose:** Save a labeled horizontal ranking chart.
- **Inputs:** Aggregate DataFrame; category/value column names; chart title; destination `Path`; optional x-axis measure label.
- **Output:** The saved `Path`.
- **Processing:** Sorts by measure, creates a height-scaled figure, draws horizontal bars, saves PNG, and closes the figure.
- **Dependencies:** `matplotlib`, `seaborn`, `pandas`.
- **Example:** `_save_horizontal_bars(size_sales.head(10), "SIZE", "UNITS_SOLD", "Size Demand", Path("sizes.png"), "PCS")`.

### `generate_charts(monthly_sales, customer_sales, style_sales, output_directory, sku_sales=None, size_sales=None)`

- **Purpose:** Generate available static PNG views for gross sales, monthly PCS, top customers/styles/SKUs, customer contribution, and recorded size demand.
- **Inputs:** Monthly/customer/style aggregates; output directory; optional SKU and size aggregates.
- **Output:** List of generated chart `Path` objects. The current pipeline supplies all aggregates and generates seven charts.
- **Processing:** Creates the destination directory; builds charts from aggregate inputs; does not embed fixed analytical values.
- **Dependencies:** `pathlib.Path`, `matplotlib`, `seaborn`, `pandas`, `_save_line_chart`, `_save_horizontal_bars`.
- **Example:** `paths = generate_charts(monthly, customer_sales, style_sales, "outputs/charts", sku_sales, size_sales)`.

## `backend/reporting.py`

### `_format(value, percent=False, integer=False)`

- **Purpose:** Format values used in management report tables.
- **Inputs:** Scalar `value`; optional Booleans `percent` and `integer`.
- **Output:** Formatted text; missing values become `"Not available"`.
- **Processing:** Renders percentages or whole-number counts when requested; otherwise uses grouped decimal formatting and stringifies non-numeric objects.
- **Dependencies:** `numbers`, `pandas`.
- **Example:** `_format(0.125, percent=True)` returns `"12.50%"`; `_format(12345.0, integer=True)` returns `"12,345"`.

### `_markdown_table(frame, columns, percent_columns=None)`

- **Purpose:** Render selected values in a Markdown table.
- **Inputs:** DataFrame; ordered column list; optional set of percentage columns.
- **Output:** Markdown table string, or an empty-data message.
- **Processing:** Iterates selected values and applies `_format` with percentage mode for named fields and whole-number formatting for known count/PCS fields.
- **Dependencies:** `pandas`, `_format`.
- **Example:** `_markdown_table(customer_sales.head(2), ["CUSTOMER", "REVENUE_SHARE"], {"REVENUE_SHARE"})`.

### `build_sales_analysis_report(raw, processed, quality, sales, customers, products, chart_paths)`

- **Purpose:** Generate the comprehensive sales analysis report and chart-by-chart commentary.
- **Inputs:** Raw/processed DataFrames; EDA quality dictionary; sales/customer/product aggregates; generated chart paths.
- **Output:** Markdown string with objectives, quality findings, KPI/month/customer/style/SKU/size tables, seven chart descriptions, insights, recommendations, and caveats.
- **Processing:** Computes report tables and leaders from current aggregates, excludes missing SKU values from SKU rankings, links existing chart PNGs relative to the report directory, and qualifies unsupported interpretations.
- **Dependencies:** `pandas`, `pathlib.Path`, `_format`, `_markdown_table`.
- **Example:** `report = build_sales_analysis_report(raw, processed, quality, sales, customers, products, chart_paths)`.

### `build_business_decision_report(sales, customers, products, quality)`

- **Purpose:** Prepare management decisions and a three-month strategy while separating evidence from recommendations.
- **Inputs:** Sales aggregates, customer ranking, product aggregates, and EDA quality dictionary.
- **Output:** Markdown string answering ten business-decision questions.
- **Processing:** Pulls current customer/style/size/month/quality metrics from inputs; labels evidence, proposed actions, and dependencies separately.
- **Dependencies:** `pandas`, `_format`.
- **Example:** `brief = build_business_decision_report(sales, customers, products, quality)`.

### `write_markdown_report(report, output_path)`

- **Purpose:** Persist a generated Markdown report.
- **Inputs:** `report: str`; `output_path: str | pathlib.Path`.
- **Output:** The written `Path`.
- **Processing:** Creates parent directories and writes UTF-8 content.
- **Dependencies:** `pathlib.Path`.
- **Example:** `path = write_markdown_report(report, "outputs/reports/sales_analysis_report.md")`.

## `backend/main.py`

### `_write_frame(frame, stem)`

- **Purpose:** Write an analytical DataFrame to CSV and JSON.
- **Inputs:** DataFrame; output filename stem without extension.
- **Output:** `None`; writes into the configured `outputs/exports/` directory.
- **Processing:** Creates the export directory, writes headered CSV, then writes records-oriented JSON with ISO dates.
- **Dependencies:** `pandas`, `pathlib.Path`, module-level `EXPORT_DIRECTORY`.
- **Example:** `_write_frame(customer_sales, "customer_sales")`.

### `run_pipeline()`

- **Purpose:** Execute the complete source-to-analysis workflow.
- **Inputs:** None; uses `SOURCE_PATH` and module-level project output paths.
- **Output:** EDA summary dictionary. Also writes processed CSVs, classified/excluded records, reports, aggregate CSV/JSON, dashboard JSON, and static charts.
- **Processing:** Loads source; classifies and normalizes rows; preprocesses valid transactions; writes row-level outputs; calculates EDA/sales/customer/product aggregates; writes dashboard data and generated reports/charts.
- **Dependencies:** All backend analysis, cleaning, loading, reporting, and visualization modules; Pandas and JSON.
- **Example:** `summary = run_pipeline()` or run `python -m backend.main` from the project directory.
