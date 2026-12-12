# Testing Documentation

## Test Framework

The focused backend tests use Python `unittest` and run with the project's Pandas/NumPy environment.

## Command

From the project directory:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Covered Behaviors

- Column-label normalization and source loader schema.
- Classification of original, shifted, summary, and repeated-header layouts.
- Invalid date and numeric records remain in the malformed output.
- Missing SKU transactions remain in the valid dataset and are flagged.
- Duplicate candidates remain present.
- Gross consistency checks do not replace source gross values.
- Shipping rows remain in transactions but are excluded from product rankings.
- Actual CSV row counts and both transaction-layout counts reconcile.
- Weighted average rate excludes shipping/service lines and weights by PCS.
- Monthly growth across missing calendar periods is left undefined rather than filled with invented zero-sales months.
- Business-analysis report sections render from supplied Pandas aggregates.
- Sales analysis and management decision reports use supplied aggregates and include chart links and evidence labels.
- Static chart generation writes all seven report/dashboard views.

## End-to-End Validation

Run:

```powershell
.\.venv\Scripts\python.exe -m backend.main
```

Given the authorized source CSV, the pipeline should classify every source row, normalize supported transaction layouts, and write processed datasets, business-analysis, sales-analysis, management-decision, and quality reports, CSV/JSON aggregates, dashboard JSON, and seven static charts. Generated reports and data outputs are local and excluded from version control.

## Frontend Validation

The dashboard was exercised in a browser against the locally served project:

- Confirmed all seven Chart.js charts were instantiated.
- Confirmed customer filter reduced the row set and customer KPI.
- Confirmed date filter changed the row set.
- Confirmed Reset restores the full row count.
- Confirmed no JavaScript page errors.
- Confirmed a 390px mobile viewport had no horizontal document overflow after layout settled.
- Confirmed the filtered CSV blob has the expected header and includes exactly the filtered transaction rows.

## Source Integrity

The SHA-256 hash of the source file and its `dataset/original/` copy was compared and matched. The processing pipeline reports zero source records removed; non-transaction rows are preserved in classified/excluded output.

## Validation Snapshot

- The final nine-test Python suite passed.
- The full pipeline completed successfully against the authorized source CSV and produced normalized transactions, generated reports, and seven static charts.
- Browser checks passed for all seven charts, customer/date filtering, reset behavior, filtered CSV generation, and mobile overflow.

