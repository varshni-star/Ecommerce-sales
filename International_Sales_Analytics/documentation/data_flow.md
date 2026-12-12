# Data Flow

```text
International sale Report.csv
          |
          v
backend.data_loading
  - load as text
  - normalize/validate headers
          |
          v
backend.data_cleaning
  - classify both observed sales layouts
  - retain summary/header rows in classified output
  - normalize valid transaction fields
  - export malformed transaction candidates
          |
          v
backend.data_preprocessing
  - parse and derive date/month fields
  - validate gross and source month label
  - flag duplicates, missing SKU, service rows, and outliers
          |
          +--------------------------+
          |                          |
          v                          v
dataset/processed/              outputs/reports/
  clean_sales.csv                 data_quality_report.json
  classified_source_rows.csv
  excluded_records.csv
  malformed_transactions.csv
          |
          v
sales_analysis / customer_analysis / product_analysis
          |
          +--------------------------+
          |                          |
          v                          v
outputs/exports/                 outputs/charts/
  CSV and JSON aggregates          Matplotlib/Seaborn PNGs
  dashboard_data.json
          |
          v
frontend/index.html
  - fetch dashboard_data.json over local HTTP
  - browser filters recalculate KPIs and Chart.js charts
```

The original CSV is never overwritten. Rows excluded from the cleaned analytical file remain available in classified/excluded outputs.

