# Data Dictionary

## Source Fields

| Source field | Normalized name | Meaning | Raw type | Notes |
|---|---|---|---|---|
| `index` | `INDEX` / `SOURCE_INDEX` | Source row identifier | Text on load | Preserved as `SOURCE_INDEX` in normalized transactions |
| `DATE` | `DATE` | Transaction date in the original layout | Text on load | Parsed using `%m/%d/%Y` |
| `Months` | `MONTHS` / `SOURCE_MONTH_LABEL` | Source month or shifted-layout date | Text on load | Second layout date is stored in this source column |
| `CUSTOMER` | `CUSTOMER` | Customer name in the original layout | Text | In the second layout, this source column contains the month label |
| `Style` | `STYLE` | Product style | Text | `SHIPPING` identifies a service line |
| `SKU` | `SKU` | Stock-keeping unit label | Text | 1,434 valid transaction rows have no SKU |
| `Size` | `SIZE` | Size label in the original layout | Text | No separate size column exists in the second layout |
| `PCS` | `PCS` | Number of pieces in the original layout | Text on load | In the second layout, `PCS` source column contains rate |
| `RATE` | `RATE` | Rate in the original layout | Text on load | In the second layout, `RATE` source column contains gross amount |
| `GROSS AMT` | `GROSS_AMT` | Source gross amount in the original layout | Text on load | In the second layout, `GROSS AMT` source column contains stock |

## Normalized Transaction Fields

| Field | Type | Nullable | Definition |
|---|---|---:|---|
| `SOURCE_ROW_NUMBER` | Integer | No | Physical CSV line number, including the header line |
| `SOURCE_INDEX` | String | No | Original source `index` value |
| `SOURCE_LAYOUT` | String | No | `original_sales_layout` or `sales_layout_with_stock` |
| `DATE` | Datetime | No for valid transactions | Parsed source transaction date |
| `SOURCE_MONTH_LABEL` | String | Yes | Preserved original month label |
| `CUSTOMER` | String | No for valid transactions | Trimmed customer name; original case preserved |
| `STYLE` | String | No for valid transactions | Trimmed style label |
| `SKU` | String | Yes | Trimmed SKU; missing values are retained and flagged |
| `SIZE` | String | Yes | Trimmed size; missing in the second layout |
| `PCS` | Numeric | No for valid transactions | Units from source layout mapping |
| `RATE` | Numeric | No for valid transactions | Unit rate from source layout mapping |
| `GROSS_AMT` | Numeric | No for valid transactions | Source gross amount from source layout mapping |
| `STOCK` | Numeric | Yes | Stock quantity from the second layout; not used as sales quantity |
| `MONTH` | String (`YYYY-MM`) | No for valid transactions | Month derived from parsed date |
| `RATE` | Numeric | No for valid transactions | Source rate; basis/currency is not specified |
| `EXPECTED_GROSS_AMT` | Numeric | No | `PCS * RATE`; comparison only |
| `GROSS_VARIANCE` | Numeric | No | Source gross minus expected gross |
| `GROSS_VALIDATION` | String | No | `within_tolerance` or `review_required`; 1.00 technical triage tolerance |
| `MONTH_LABEL_VALIDATION` | String | No | `match`, `mismatch`, or `unrecognized_source_label` |
| `IS_SERVICE_LINE` | Boolean | No | True if style or SKU equals `SHIPPING`, case-insensitive |
| `PRODUCT_PCS` | Numeric | No | PCS for product lines; zero for service lines |
| `DUPLICATE_CANDIDATE` | Boolean | No | Matches another normalized business key; never means confirmed duplicate |
| `MISSING_SKU` | Boolean | No | True when SKU is missing |
| `PCS_IQR_OUTLIER` | Boolean | No | Non-destructive 1.5×IQR flag |
| `RATE_IQR_OUTLIER` | Boolean | No | Non-destructive 1.5×IQR flag |
| `GROSS_AMT_IQR_OUTLIER` | Boolean | No | Non-destructive 1.5×IQR flag |

## Aggregate Fields

| Field | Definition |
|---|---|
| `GROSS_SALES` | Sum of source `GROSS_AMT` |
| `UNITS_SOLD` | Sum of product PCS, excluding service lines |
| `WEIGHTED_AVERAGE_RATE` | `sum(RATE * PCS) / sum(PCS)` over non-service lines |
| `REVENUE_SHARE` | Customer gross sales divided by total gross sales |
| `CUMULATIVE_REVENUE_SHARE` | Running sum of customer revenue share in descending gross-sales order |
| `GROSS_SALES_CHANGE` | Current calendar month gross sales minus prior month |
| `GROSS_SALES_GROWTH_PCT` | Gross-sales change divided by prior-month gross sales; undefined if prior month is zero |
| `UNITS_CHANGE` | Current calendar month non-SHIPPING PCS minus prior month |
| `UNITS_GROWTH_PCT` | Unit change divided by prior-month units; undefined if prior month is zero |

## Derived and Excluded Fields

- `EXPECTED_GROSS_AMT` does not replace source gross amount.
- `STOCK` is retained for traceability and is not added to sales units.
- `PRODUCT_PCS` is used for product unit totals to keep service fees from counting as apparel pieces.
- Missing size values are not imputed or parsed from SKU.
- The dataset has no cost or profit fields; no profit metric is calculated.

