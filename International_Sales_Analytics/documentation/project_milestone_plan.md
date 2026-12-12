# International Sales Analytics: Project Milestone Plan

## 1. Plan Summary

The project follows the requested ten business milestones. The nine implementation work packages below break backend, EDA, analysis, dashboard, and handoff work into smaller auditable steps.

The source file is `International sale Report.csv`. The implementation will begin with source profiling and data quality rules rather than business findings. No dashboard or sales conclusion will be published before the processed dataset is validated.

## 2. Ten-Milestone Plan

| Milestone | Tasks and subtasks | Deliverables and expected output | Technologies | Dependencies | Completion criteria |
|---|---|---|---|---|---|
| M1: Business Understanding | Profile actual source fields; define stakeholders, scope, objectives, 12 business problems, and success measures. | BRD, business requirements/problems documents, verified source profile. | Python, Pandas, Markdown | Source CSV | BRD covers scope and stakeholders; facts are separated from assumptions. |
| M2: Business Questions and Solutions | Translate each problem into questions, required source columns, Python analysis, solutions, and next actions. | Questions/solutions documents and a problem-to-analysis table. | Python, Pandas, Markdown | M1 | All problems have a traceable method; unavailable fields are not assumed. |
| M3: Project Planning | Define work breakdown, dependencies, deliverables, technologies, outputs, gates, and acceptance criteria. | This milestone plan and implementation roadmap. | Markdown | M1-M2 | Every milestone has outputs and measurable completion criteria. |
| M4: Backend Development | Preserve source; classify both observed layouts; normalize, validate, flag missingness/duplicates/outliers; export processed data and EDA. | Python backend, processed datasets, quality JSON, tested data transformations. | Python, Pandas, NumPy | M3 and source rules | Source reconciliation passes; source is unchanged; exceptions are retained and documented. |
| M5: Business Analysis | Aggregate sales, customer, style, SKU, size, growth, and contribution using supported fields; interpret with caveats. | Reproducible CSV/JSON analyses and business analysis report. | Python, Pandas, NumPy | M4 | Report values reconcile to processed data; unsupported profit/currency claims are absent. |
| M6: Frontend Dashboard | Build responsive dashboard, KPIs, seven interactive charts, filters, reset, and filtered CSV download. | HTML/CSS/JavaScript dashboard and browser-usable visualizations. | HTML, CSS, JavaScript, Chart.js | M5 | Charts/KPIs update under filters; reset/download work; desktop/mobile layout is usable. |
| M7: Data Connectivity | Export backend JSON and document fetch path, row schema, filtering, updates, and errors. | Dashboard JSON contract and connectivity/data-flow documentation. | Python, JSON, JavaScript, HTTP | M4-M6 | Dashboard reads generated data; no analytical results are hardcoded. |
| M8: Documentation | Complete business, functional, data, preprocessing, Python/frontend function, architecture, connectivity, flow, and testing docs. | Complete documentation set plus final handoff index. | Markdown | M1-M7 | Documents match current source behavior and link to generated deliverables. |
| M9: Reporting and Visualization | Generate executive sales report and seven static charts; attach question, visualization, insight, interpretation, and action for every chart. | Sales analysis report with embedded report-ready chart images. | Python, Pandas, Matplotlib, Seaborn, Markdown | M4-M7 | Every chart has all required commentary; figures come from current backend aggregates. |
| M10: Final Business Decisions | Answer ten management questions; label data-backed observations versus conditional recommendations; define a 3-month plan. | Management decision brief and prioritized next actions/data requirements. | Python, Pandas, Markdown | M5-M9 | Decisions cite current evidence, avoid causal claims, and list required data/approvals. |

## 3. Implementation Work Package Map

| Milestone | Name | Primary Outcome | Main Dependency |
|---|---|---|---|
| M1 | Business Understanding | Approved BRD and scope | Source data |
| M2 | Business Questions and Solutions | Approved analytical questions and proposed decisions | M1 |
| M3 | Project Planning | Approved roadmap and deliverables | M1-M2 |
| M4 | Project Structure and Data Setup | Professional folders and original/processed datasets | M3 |
| M5 | Data Loading and Cleaning | Traceable cleaned transaction dataset | M4 |
| M6 | EDA and Data Quality Reporting | Validated EDA and quality exceptions | M5 |
| M7 | Sales, Customer, and Product Analysis | Reproducible analytical outputs | M6 |
| M8 | Visualization and Dashboard | Interactive dashboard and chart exports | M7 |
| M9 | Testing, Documentation, and Final Report | Complete, verifiable project package | M8 |

---

## M1: Business Understanding

### Tasks

1. Profile the source dataset.
2. Identify confirmed and unavailable data fields.
3. Define stakeholders and business objectives.
4. Define scope, exclusions, and success metrics.
5. Document at least 10 business problems.

### Subtasks

- Verify shape and column names.
- Measure missing values and duplicates.
- Identify mixed types and embedded sections.
- Separate source facts from assumptions.
- Prepare and approve the BRD.

### Deliverables

- `documentation/BRD.md`
- `business/business_requirements.md`
- `business/business_problems.md`
- Dataset profile evidence

### Technologies

- Python
- Pandas
- NumPy
- Markdown

### Dependencies

- Access to `International sale Report.csv`

### Expected Output

- A scoped, evidence-based business and analytical requirement.
- 12 documented business problems.

### Completion Criteria

- BRD contains all requested sections.
- No unverified business finding is presented as fact.
- Scope gaps and data-quality issues are identified.
- Milestone 1 is approved before implementation.

---

## M2: Business Questions and Solutions

### Tasks

1. Convert each business problem into management questions.
2. Define analysis methods and required columns.
3. Separate verified findings from pending investigations.
4. Define business solutions and next actions.

### Subtasks

- Define question-specific Python operations.
- Add a summary table for all 12 problems.
- Define each problem in a 10-part structure.
- Record unresolved business decisions.

### Deliverables

- `business/business_questions.md`
- `business/business_solutions.md`

### Technologies

- Pandas
- Markdown
- Analytical methodology

### Dependencies

- M1 BRD
- Dataset profile

### Expected Output

- Management questions and actionable solution approaches.
- A traceable link from business need to analysis method.

### Completion Criteria

- Every M1 problem has a matching question and solution.
- Required columns are restricted to source fields.
- Investigation-required outputs are not presented as findings.
- Milestone 2 is approved.

---

## M3: Project Planning

### Tasks

1. Create the implementation roadmap.
2. Define milestone dependencies.
3. Define deliverables and acceptance criteria.
4. Define implementation order for backend, frontend, exports, and tests.

### Subtasks

- Break each milestone into tasks and subtasks.
- Identify required modules and documents.
- Define technology choices.
- Record stop points for approval.

### Deliverables

- `documentation/project_milestone_plan.md`
- Folder and module implementation sequence

### Technologies

- Markdown
- Python project conventions
- HTML/CSS/JavaScript planning

### Dependencies

- M1 and M2 approvals

### Expected Output

- Step-by-step implementation roadmap.
- Clear criteria for moving between milestones.

### Completion Criteria

- Every delivery step has a named deliverable.
- Every milestone has dependencies and completion criteria.
- No milestone changes scope without documented approval.

---

## M4: Project Structure and Data Setup

### Tasks

1. Create the professional folder structure.
2. Place the original CSV in `dataset/original/`.
3. Create backend, frontend, output, documentation, and test folders.
4. Create package and environment manifests.

### Subtasks

- Keep the source file unchanged.
- Create empty/generated output directories.
- Create `requirements.txt`.
- Define module responsibilities.
- Define file naming and data lineage conventions.

### Deliverables

- Complete project folder structure
- Original dataset copy
- Project `requirements.txt`
- Initial `README.md`
- Backend module placeholders

### Technologies

- Python
- CSV
- HTML/CSS/JavaScript
- Markdown

### Dependencies

- M3 approval
- Verified source CSV

### Expected Output

- A reproducible project workspace.
- Clearly separated source, code, outputs, documentation, and tests.

### Completion Criteria

- Every planned top-level directory exists.
- Original source remains unchanged.
- No placeholder module contains fabricated analysis.
- The source copy can be loaded successfully.

---

## M5: Data Loading and Cleaning

### Tasks

1. Implement source loading.
2. Classify transaction, summary, stock, header, and malformed rows.
3. Reconstruct the second sales block under an approved rule.
4. Convert date and numeric fields.
5. Normalize safe text and size values.
6. Produce cleaned and exception datasets.

### Subtasks

- Implement `data_loading.py`.
- Implement `data_cleaning.py`.
- Implement `data_preprocessing.py`.
- Preserve original values alongside cleaned values where useful.
- Add cleaning flags and row classifications.
- Generate a source-to-processed reconciliation report.

### Deliverables

- `backend/data_loading.py`
- `backend/data_cleaning.py`
- `backend/data_preprocessing.py`
- `dataset/processed/clean_sales.csv`
- `dataset/processed/data_quality_report.csv`
- `dataset/processed/excluded_records.csv`

### Technologies

- Python
- Pandas
- NumPy
- CSV

### Dependencies

- M4
- Approved cleaning decisions

### Expected Output

- A traceable cleaned sales dataset.
- Explicit counts for excluded and malformed records.

### Completion Criteria

- All source rows are classified.
- Date and numeric conversion rules pass tests.
- Cleaning decisions are documented.
- Processed data contains only approved valid fields.
- Source and output reconciliation is reproducible.

---

## M6: EDA and Data Quality Reporting

### Tasks

1. Implement complete exploratory analysis.
2. Measure missing values and duplicates.
3. Inspect distributions and outliers.
4. Analyze column relationships.
5. Generate EDA reports and charts.

### Subtasks

- Implement `exploratory_analysis.py`.
- Validate numeric type conversions.
- Calculate IQR and robust outlier statistics.
- Compare gross amount with PCS multiplied by rate.
- Profile customer, style, SKU, size, month, and date distributions.
- Separate shipping/service records from product analysis.

### Deliverables

- `backend/exploratory_analysis.py`
- EDA summary report
- Data-quality report
- Initial EDA charts
- `outputs/reports/`

### Technologies

- Pandas
- NumPy
- Matplotlib
- Seaborn
- CSV/Markdown

### Dependencies

- M5 cleaned dataset
- Approved analytical thresholds

### Expected Output

- Reproducible descriptive statistics.
- Distribution and relationship charts.
- Documented exception counts.

### Completion Criteria

- EDA covers all available source dimensions.
- Outlier rules are documented.
- No result bypasses processed-data flags.
- EDA findings distinguish verified facts from interpretations.

---

## M7: Sales, Customer, and Product Analysis

### Tasks

1. Implement sales trend analysis.
2. Implement customer ranking and concentration analysis.
3. Implement style/SKU and size-demand analysis.
4. Generate chart-ready exports.

### Subtasks

- Implement `sales_analysis.py`.
- Implement `customer_analysis.py`.
- Implement `product_analysis.py`.
- Calculate gross sales and units.
- Calculate shares and rankings.
- Create monthly trend tables.
- Prepare low-performance and decline views after coverage rules are approved.

### Deliverables

- `backend/sales_analysis.py`
- `backend/customer_analysis.py`
- `backend/product_analysis.py`
- Aggregated CSV exports
- Chart-ready JSON exports
- Analytical summary report

### Technologies

- Python
- Pandas
- NumPy
- CSV
- JSON

### Dependencies

- M6 approved EDA
- Cleaning and threshold decisions

### Expected Output

- Reproducible KPI tables and rankings.
- Dashboard-ready aggregates.
- Business interpretations based on validated values.

### Completion Criteria

- KPI definitions match the BRD.
- Every aggregate can be reproduced from processed data.
- Ranking outputs exclude or separately identify shipping/service entries.
- Minimum-period rules are enforced for trend analysis.

---

## M8: Visualization and Dashboard

### Tasks

1. Implement reusable chart generation.
2. Create dashboard HTML and CSS.
3. Implement JavaScript data loading and filters.
4. Build Chart.js visualizations.

### Subtasks

- Implement `backend/visualization.py`.
- Implement `frontend/dashboard.js`.
- Implement `frontend/charts.js`.
- Implement `frontend/filters.js`.
- Add date, customer, style, SKU, and size filters.
- Show data coverage and excluded-record indicators.

### Deliverables

- `backend/visualization.py`
- `frontend/index.html`
- `frontend/css/style.css`
- `frontend/js/dashboard.js`
- `frontend/js/charts.js`
- `frontend/js/filters.js`
- Dashboard-ready JSON/CSV exports
- Static chart outputs

### Technologies

- Matplotlib
- Seaborn
- HTML
- CSS
- JavaScript
- Chart.js
- JSON/CSV

### Dependencies

- M7 processed analytical exports
- Approved dashboard scope

### Expected Output

- Interactive web dashboard.
- KPI cards and sales, customer, product, month, and size views.
- Exported chart assets.

### Completion Criteria

- Dashboard loads locally without missing data files.
- Required filters update relevant charts.
- Charts match underlying aggregated exports.
- Invalid or excluded records are not silently presented as valid sales.
- Browser layout works at desktop resolutions.

---

## M9: Testing, Documentation, and Final Report

### Tasks

1. Add automated tests.
2. Review all technical and business documents.
3. Run end-to-end pipeline validation.
4. Prepare the final project report.

### Subtasks

- Implement `tests/test_data_processing.py`.
- Test loading, cleaning, date parsing, numeric conversion, duplicate handling, and aggregation.
- Verify module outputs.
- Review README and setup instructions.
- Create BRD, FRD, data dictionary, architecture, data-flow, testing, and final report documents.

### Deliverables

- `tests/test_data_processing.py`
- `README.md`
- `documentation/FRD.md`
- `documentation/data_dictionary.md`
- `documentation/preprocessing_documentation.md`
- `documentation/function_documentation.md`
- `documentation/data_connectivity.md`
- `documentation/data_flow.md`
- `documentation/system_architecture.md`
- `documentation/testing_documentation.md`
- `documentation/final_project_report.md`

### Technologies

- Pytest
- Python
- Markdown
- HTML/CSS/JavaScript

### Dependencies

- M8 completed dashboard
- All prior milestone outputs

### Expected Output

- Complete end-to-end project package.
- Reproducible test and reporting evidence.
- Handoff-ready technical documentation.

### Completion Criteria

- Targeted tests pass.
- Pipeline runs end-to-end from original CSV.
- All KPI and dashboard data can be traced to processed data.
- Documentation matches the implemented behavior.
- Final report clearly labels confirmed findings and assumptions.

## 3. Step-by-Step Implementation Roadmap

1. Approve the BRD and resolved scope.
2. Copy the original CSV without modification.
3. Create the project structure and environment manifest.
4. Implement source loading and row classification.
5. Implement cleaning and numeric/date conversion.
6. Reconcile source rows to processed, excluded, and exception records.
7. Run and approve complete EDA.
8. Implement sales, customer, and product aggregates.
9. Export CSV and JSON datasets.
10. Generate static charts.
11. Build the interactive dashboard.
12. Add and run focused tests.
13. Update technical and business documentation.
14. Produce the final report and stakeholder handoff.

## 4. Cross-Milestone Dependencies

| Output | Required By |
|---|---|
| Approved BRD | Questions, scope, cleaning, and dashboard |
| Approved cleaning rules | Processed data and all KPI analysis |
| Processed sales dataset | EDA, sales analysis, customer analysis, product analysis |
| Analytical exports | Static charts and dashboard |
| Documentation | Testing, handoff, and maintenance |

## 5. Stop and Approval Gates

- Gate A: approve Milestone 1 findings and scope.
- Gate B: approve the business question and solution plan.
- Gate C: approve this implementation roadmap.
- Gate D: approve data section reconstruction and cleaning rules.
- Gate E: approve EDA and data-quality exceptions.
- Gate F: approve analytical metric definitions.
- Gate G: approve dashboard scope and visual outputs.
- Gate H: approve final test and documentation package.

## 6. Important Implementation Guardrails

- Do not infer missing source fields.
- Do not overwrite or modify the original CSV.
- Do not present raw mixed-format values as clean metrics.
- Do not label products declining or growing without comparable coverage.
- Do not include shipping/service rows in product sales unless approved.
- Do not silently remove duplicate or outlier records.
- Preserve source lineage and classification for every processed row.
