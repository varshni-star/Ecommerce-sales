# International Sales Analytics: Project Handoff

## Project status

The project provides an end-to-end local pipeline from the unchanged source CSV to processed data, data-quality findings, sales analyses, static charts, and an interactive dashboard. The implementation and outputs are for stakeholder review; metric rules that depend on business definitions remain clearly identified for approval.

## Documentation index

| Requirement | Project document |
|---|---|
| Business Requirements Document | [BRD.md](./BRD.md) and `../business/business_requirements.md` |
| Business problems and solutions | `../business/business_problems.md`, `../business/business_questions.md`, and `../business/business_solutions.md` |
| Functional Requirements Document | [FRD.md](./FRD.md) |
| Project milestones | [project_milestone_plan.md](./project_milestone_plan.md) |
| Data dictionary | [data_dictionary.md](./data_dictionary.md) |
| Data preprocessing | [preprocessing_documentation.md](./preprocessing_documentation.md) |
| Python function-level documentation | [function_documentation.md](./function_documentation.md) |
| Frontend function-level documentation | [frontend_function_documentation.md](./frontend_function_documentation.md) |
| Data connectivity | [data_connectivity.md](./data_connectivity.md) |
| Data flow | [data_flow.md](./data_flow.md) |
| System architecture | [system_architecture.md](./system_architecture.md) |
| Testing | [testing_documentation.md](./testing_documentation.md) |
| Final project report | Generated locally after processing the authorized dataset; not committed because it contains dataset-derived results. |
| Sales analysis report | Generated locally at `../outputs/reports/sales_analysis_report.md`; not committed because it contains customer-level results. |
| Management decision brief | Generated locally at `../outputs/reports/management_decision_brief.md`; not committed because it contains customer-level results. |

## Run and refresh

From the project root:

```powershell
.\.venv\Scripts\python.exe -m backend.main
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m http.server 8000
```

Open `http://localhost:8000/frontend/` while the server is running. Running the pipeline refreshes the processed CSVs, analytical CSV/JSON exports, dashboard payload, reports, and chart images. The original source is read-only from the pipeline's perspective.

## Output map

- `dataset/processed/`: normalized transactions, malformed candidates, classified source rows, and excluded non-transaction rows.
- `outputs/exports/`: aggregate CSV/JSON files and dashboard row data.
- `outputs/charts/`: static PNG charts linked from the generated sales analysis report.
- `outputs/reports/data_quality_report.json`: machine-readable EDA and quality summary.
- `outputs/reports/business_analysis_report.md`: question/code/output/interpretation/recommendation analysis.
- `outputs/reports/sales_analysis_report.md`: executive analysis and chart-by-chart explanations.
- `outputs/reports/management_decision_brief.md`: ten management questions and proposed three-month strategy.

## Interpretation and governance limits

- Gross amounts and RATE have no currency or rate-basis metadata.
- Gross totals include lines labeled SHIPPING; product PCS/rankings exclude only those lines.
- Ambiguous non-SHIPPING labels remain classified as supplied until an owner approves recoding.
- Duplicate and outlier records are review candidates, not confirmed errors, and are not removed.
- The second layout has no size field; sizes are not inferred.
- The source does not support profit, country, order, payment, stock-availability, or causal campaign analysis.

Sales, finance, merchandising, and data owners should approve source layout mappings, service-line treatment, the gross comparison tolerance, product classifications, and any future metric definitions before operational or financial decisions are made.
