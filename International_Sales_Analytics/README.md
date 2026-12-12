# International Sales Analytics

## Dataset privacy

The source dataset and generated transaction-level/analytical outputs are intentionally not included in this repository. Add your authorized `International sale Report.csv` locally at `dataset/original/International sale Report.csv` before running the pipeline. Do not commit customer records, generated exports, reports, or charts to a public repository.

## Backend pipeline

The backend reads `dataset/original/International sale Report.csv`, classifies source rows, normalizes supported transaction layouts, preserves exceptions, and writes processed datasets, analytical exports, quality reports, and static charts.

Run from the project directory:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m backend.main
```

The original CSV is never modified. The pipeline does not delete duplicate candidates or outliers. See `documentation/preprocessing_documentation.md` for the classification, transformation, and validation rules.

## Dashboard

After running the pipeline, serve the project root and open `http://localhost:8000/frontend/`:

```powershell
.\.venv\Scripts\python.exe -m http.server 8000
```

The dashboard loads `outputs/exports/dashboard_data.json` and includes date/customer/style/SKU/size filters, seven charts, dynamic KPIs, and a filtered CSV download. Chart.js is loaded from jsDelivr, so chart rendering requires a browser connection to that CDN.

Run the processing tests with:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Main output locations

- `dataset/processed/clean_sales.csv`
- `dataset/processed/malformed_transactions.csv`
- `dataset/processed/classified_source_rows.csv`
- `dataset/processed/excluded_records.csv`
- `outputs/reports/data_quality_report.json`
- `outputs/reports/business_analysis_report.md`
- `outputs/reports/sales_analysis_report.md`
- `outputs/reports/management_decision_brief.md`
- `outputs/exports/`
- `outputs/charts/` (seven static charts)
- `documentation/final_project_documentation.md` (handoff and document index)

Profit is not calculated because the source has no cost field. Country, currency, orders, and payment details are also unavailable and are not inferred.
