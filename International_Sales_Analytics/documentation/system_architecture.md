# System Architecture

## Overview

The project is a local, batch-oriented analytics application. Python/Pandas processes the immutable CSV source into normalized transaction rows, exception reports, aggregates, and dashboard JSON. The frontend is a static HTML/CSS/JavaScript client served from the project root.

## Components

| Layer | Components | Responsibility |
|---|---|---|
| Source | `dataset/original/International sale Report.csv` | Immutable input |
| Ingestion | `backend/data_loading.py` | Read CSV as text and validate schema |
| Preparation | `backend/data_cleaning.py`, `backend/data_preprocessing.py` | Row classification, layout mapping, parsing, calculated flags |
| Analysis | EDA, sales, customer, product modules | Descriptive statistics and grouped KPIs |
| Visualization | `backend/visualization.py` | Static PNG reports |
| Persistence | `dataset/processed/`, `outputs/` | Processed CSV, exceptions, JSON/CSV aggregates, charts |
| User interface | `frontend/` | Browser filters, KPIs, Chart.js visualizations |

## Runtime

1. Install project dependencies in `.venv`.
2. Run `python -m backend.main` from the project root.
3. Run `python -m http.server 8000` from the project root.
4. Open `http://localhost:8000/frontend/`.

The dashboard is not a server-side application and has no database dependency. Chart.js is loaded from jsDelivr, requiring external browser connectivity.

## Data Integrity

- Raw values are loaded as text before explicit conversion.
- Original file is not mutated.
- Every source row receives a classification.
- Candidate duplicates and statistical outliers are flagged but not removed.
- Missing SKU and absent second-layout size are preserved and visible.
- No profit, currency, country, order, or payment fields are fabricated.

