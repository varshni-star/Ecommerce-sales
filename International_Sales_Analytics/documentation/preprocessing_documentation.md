# Preprocessing Documentation

## Source Preservation

The source file is read as text with `keep_default_na=False`. This prevents Pandas from silently interpreting source strings before the pipeline can classify them. The pipeline reads from `dataset/original/` and writes all transformations to `dataset/processed/` or `outputs/`. It does not modify the source.

## Source Columns

The source fields are `index`, `DATE`, `Months`, `CUSTOMER`, `Style`, `SKU`, `Size`, `PCS`, `RATE`, and `GROSS AMT`. Column labels are stripped, uppercased, and spaces are replaced with underscores. The loader checks the normalized schema and raises an explicit error if it differs.

## Row Classification

Each source row receives a source line number and a row class:

- `transaction_candidate`: date matches a supported transaction layout.
- `valid_transaction`: all required fields for an analytical transaction are present and numeric fields parse.
- `malformed_transaction`: a transaction-shaped row is missing required values or has invalid numeric fields. It is exported separately.
- `repeated_header`: the embedded second-section header is identified and preserved in the classified source output.
- `summary_or_stock`: non-transaction rows that do not match a supported sales layout. These remain in the classified source output and are not included in sales metrics.

The source contains an explicit second-section header mapping: `CUSTOMER`, `DATE`, `Months`, `Style`, `SKU`, `PCS`, `RATE`, `GROSS AMT`, and `Stock`. The pipeline reconstructs its rows using that header: date from the source `Months` column, customer from `DATE`, units from `Size`, rate from `PCS`, gross amount from `RATE`, and stock from `GROSS AMT`. The second block does not contain a separate size field; its normalized `SIZE` is left missing and its stock value is kept separately. These mappings follow the embedded header rather than inferring country, currency, order, or payment fields.

## Type Conversion

- `DATE` is parsed using `%m/%d/%Y`, supported by the observed values and corresponding source month labels.
- `PCS`, `RATE`, `GROSS AMT`, and second-block `STOCK` are converted using numeric coercion.
- Invalid/missing required transaction values cause the row to be exported as malformed, not silently discarded. A missing SKU is not a transaction-blocking error when customer, style, date, units, rate, and gross amount are present; it is retained and flagged.
- The normalized `MONTH` is derived from parsed `DATE`.
- `SOURCE_MONTH_LABEL` is preserved, and its match/mismatch/unrecognized status is recorded.

## Missing Values and Text Normalization

- Blank source cells remain blank in the preserved source output.
- Required transaction dimensions and numeric values are not imputed.
- Customer, style, SKU, and size text is trimmed at the edges; case and internal wording are preserved.
- Second-block `SIZE` remains missing because no size field exists in that block.
- The absence of size in that layout should be considered when interpreting size-demand results.

## Duplicate Handling

Potential duplicates are identified using date, customer, style, SKU, size, units, rate, and gross amount. The source has no order or invoice identifier, so matching rows may represent legitimate separate transactions. Duplicate candidates are flagged in `DUPLICATE_CANDIDATE`; no rows are removed.

## Gross Amount Validation

`EXPECTED_GROSS_AMT = PCS * RATE` and `GROSS_VARIANCE = GROSS_AMT - EXPECTED_GROSS_AMT` are calculated for review only. The source `GROSS_AMT` is retained unchanged. A technical triage tolerance of 1.00 is used to distinguish `within_tolerance` from `review_required`; this is not a business-approved financial rule and must be revisited before production reporting.

## Outlier Handling

The pipeline calculates IQR bounds for `PCS`, `RATE`, and `GROSS_AMT`, and adds boolean outlier flags. Outliers are not removed or capped. IQR flags are review signals only and can include legitimate large transactions.

## Calculated Fields

- `MONTH`: month period derived from parsed transaction date.
- `EXPECTED_GROSS_AMT`: pieces multiplied by rate, for comparison only.
- `GROSS_VARIANCE`: source gross less expected gross.
- `GROSS_VALIDATION`: within-tolerance or review-required.
- `MONTH_LABEL_VALIDATION`: match, mismatch, or unrecognized source label.
- `DUPLICATE_CANDIDATE`: potential exact business-key duplicate.
- `MISSING_SKU`: transaction retained despite absent SKU value.
- `IS_SERVICE_LINE`: style or SKU identifies a shipping/service entry.
- `PRODUCT_PCS`: pieces retained for product-unit metrics; service lines contribute zero product pieces.
- `PCS_IQR_OUTLIER`, `RATE_IQR_OUTLIER`, `GROSS_AMT_IQR_OUTLIER`: non-destructive outlier indicators.

No profit is calculated because cost information is unavailable. No country, currency, order, or payment attributes are invented.

Shipping/service entries are retained in the cleaned transaction dataset and in source gross totals. They are separated from product and size rankings, and are excluded from product-unit counts. This avoids treating a service line as an apparel product without removing its source record or sales amount.

## Outputs

- `dataset/processed/clean_sales.csv`: valid normalized transaction-shaped rows, including source lineage and quality flags.
- `dataset/processed/malformed_transactions.csv`: transaction candidates that failed required-field validation, with `REQUIRED_FIELDS_MISSING` explaining the reason.
- `dataset/processed/classified_source_rows.csv`: all source rows with classification and original source columns.
- `dataset/processed/excluded_records.csv`: non-transaction and malformed rows retained with classification and source fields.
- `outputs/reports/data_quality_report.json`: source coverage, missingness, duplicate candidates, outliers, and numeric summaries.
- `outputs/exports/`: monthly, customer, style, SKU, size, and total sales aggregates in CSV and JSON.
- `outputs/charts/`: static aggregate charts.

## Implementation Modules

| Module | Responsibility |
|---|---|
| `backend/data_loading.py` | Load source as text and validate normalized schema |
| `backend/data_cleaning.py` | Classify source rows, normalize supported transaction layouts, flag duplicate candidates |
| `backend/data_preprocessing.py` | Add derived periods and non-destructive validation flags |
| `backend/exploratory_analysis.py` | Build and write data-quality/EDA summary |
| `backend/sales_analysis.py` | Aggregate monthly and overall sales |
| `backend/customer_analysis.py` | Aggregate customer sales and contribution |
| `backend/product_analysis.py` | Aggregate style, SKU, and size performance |
| `backend/visualization.py` | Generate static charts |
| `backend/main.py` | Run pipeline and write outputs |
