# Business Requirements

## Primary Requirements

1. Provide a reliable analytics dataset derived from `International sale Report.csv`.
2. Keep original source data unchanged.
3. Separate and document valid sales, stock/summary, repeated-header, and malformed records.
4. Support customer, style/SKU, month, and size analysis.
5. Calculate sales KPIs with clearly documented aggregation rules.
6. Export dashboard-ready data in CSV and JSON formats.
7. Provide an HTML/CSS/JavaScript dashboard with Chart.js visualizations.
8. Record data-quality exceptions without silently changing values.
9. Maintain a testable and reproducible Python pipeline.

## Data Requirements

| Requirement | Source |
|---|---|
| Transaction date | `DATE`, cross-checked with `Months` |
| Month | Derived from approved parsed date |
| Customer | `CUSTOMER` |
| Product style | `Style` |
| Product SKU | `SKU` |
| Size | `Size` |
| Units sold | `PCS` |
| Unit rate | `RATE` |
| Gross sales | `GROSS AMT` |
| Source identity | `index` |

## Business Data Gaps

The following fields would be needed for additional analysis but are not assumed to exist in the source:

- Country or destination region
- Order or invoice ID
- Sales representative
- Sales channel
- Unit cost or profit
- Discounts or promotional flags
- Currency
- Returns or cancellations
- Product category
- Customer segment
- Stock as of a validated date

