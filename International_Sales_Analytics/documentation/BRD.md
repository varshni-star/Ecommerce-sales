# Business Requirements Document (BRD)

## 1. Project Overview

**Project Name:** International Sales Report  
**Domain:** E-commerce / International Sales Analytics  
**Document Type:** Business Requirements Document  
**Source Dataset:** `International sale Report.csv`

The project will analyze historical international sales transactions to help commercial, sales, finance, and merchandising stakeholders understand customer performance, product performance, sales trends, and size-level demand. The final solution will provide cleaned data, analysis outputs, visual reports, and an interactive dashboard.

The source file contains the documented sales fields and embedded summary/header-like sections that must be separated during data preparation; these issues are documented as requirements, not as assumed or corrected business facts.

## 2. Business Background

The organization sells apparel and related products through named international customers. Sales records include transaction date, month label, customer, style, SKU, size, pieces sold, rate, and gross amount. Management needs a consistent and reliable view of sales performance to identify priority customers and products, monitor revenue trends, and evaluate size demand.

The current source file is not suitable for direct reporting because it mixes transaction rows with non-transactional sections and contains fields stored in inconsistent formats. A prepared analytical dataset is therefore required before producing management reports.

## 3. Business Objectives

1. Establish a trustworthy view of customer, product, and monthly sales performance.
2. Identify customers contributing the largest sales value.
3. Identify top-performing, underperforming, and declining styles and SKUs.
4. Measure product demand by size.
5. Identify sales trends and seasonal patterns.
6. Separate genuine transaction records from summary, stock, and repeated-header records.
7. Provide decision-ready charts, reports, and dashboard filters.
8. Standardize data types and naming rules for recurring reporting.
9. Create a reusable and auditable analytical pipeline.
10. Improve sales planning and commercial decision-making.

## 4. Business Requirements

| ID | Requirement |
|---|---|
| BR-01 | Load and retain the original sales file without overwriting source data. |
| BR-02 | Identify and separate valid sales transactions from embedded summary or stock sections. |
| BR-03 | Convert dates and numeric fields to validated analytical types. |
| BR-04 | Preserve original values and provide a traceable cleaned dataset. |
| BR-05 | Standardize whitespace and size values where technically justified. |
| BR-06 | Calculate total gross sales, units, average unit rate, and average transaction value. |
| BR-07 | Provide customer-level sales analysis. |
| BR-08 | Provide style/SKU-level sales analysis. |
| BR-09 | Provide monthly and date-level sales trend analysis. |
| BR-10 | Provide size-demand analysis. |
| BR-11 | Produce comparative rankings and chart-ready exports. |
| BR-12 | Flag, rather than silently remove, data-quality exceptions. |
| BR-13 | Provide reproducible reports suitable for business review. |
| BR-14 | Build a dashboard with date, customer, style, SKU, and size filters. |
| BR-15 | Define and document assumptions used in cleaning and aggregation. |

## 5. Stakeholder Identification

| Stakeholder | Interest / Responsibility |
|---|---|
| Sales Director | Revenue, customer performance, and growth priorities |
| Sales Team | Account-level opportunities and customer follow-up |
| Merchandising Team | Product, style, and size-level demand |
| Finance Team | Revenue controls, gross amount consistency, and reporting integrity |
| Operations Team | Production and replenishment planning |
| Data/BI Team | Pipeline maintenance, data quality, and dashboard delivery |
| Executive Management | Strategic performance and priority decisions |
| Project Sponsor | Scope, budget, approvals, and business value |

## 6. Project Scope

### 6.1 In Scope

- Profiling the provided CSV
- Defining cleaning rules and data-quality exceptions
- Building Python data-loading and cleaning modules
- Creating exploratory and commercial analyses
- Generating charts and CSV/JSON exports
- Developing an interactive HTML, CSS, JavaScript, and Chart.js dashboard
- Creating business and technical documentation
- Testing core data-processing behavior

### 6.2 Out of Scope, Unless Approved Later

- Forecasting future sales
- Customer churn modeling
- Profit and margin analysis, because cost and profit fields are absent
- Region, channel, payment, and tax analysis, because the dataset does not contain those fields
- Discount and campaign analysis, because campaign fields are absent
- Inventory replenishment decisions without validated stock data
- Live ERP or CRM integration
- Production-grade authentication and role management

### 6.3 Confirmed Dataset Fields

The project will use only the available fields:

`index`, `DATE`, `Months`, `CUSTOMER`, `Style`, `SKU`, `Size`, `PCS`, `RATE`, `GROSS AMT`

No profit, cost, quantity-return, order ID, invoice ID, country, region, or channel fields are assumed.

## 7. Functional Requirements

| ID | Functional Requirement |
|---|---|
| FR-01 | The system shall load the CSV and report row count and column count. |
| FR-02 | The system shall detect missing values, duplicates, malformed dates, and invalid numeric values. |
| FR-03 | The system shall classify transaction, summary, stock, and repeated-header records. |
| FR-04 | The system shall create a processed dataset with documented field types. |
| FR-05 | The system shall calculate gross sales by customer, style, SKU, month, date, and size. |
| FR-06 | The system shall calculate units sold and ranking metrics. |
| FR-07 | The system shall identify the top and bottom contributors where records are sufficient. |
| FR-08 | The system shall compare month-over-month and year-over-year periods only when sufficient comparable data exists. |
| FR-09 | The system shall export chart-ready JSON and aggregated CSV files. |
| FR-10 | The system shall allow filtering from the dashboard. |
| FR-11 | The system shall show data coverage and excluded-record counts. |
| FR-12 | The system shall identify zero-gross shipping or service entries and exclude them from product sales unless the business approves alternate treatment. |

## 8. Non-Functional Requirements

- **Accuracy:** Cleaning rules must be reproducible and auditable.
- **Usability:** Dashboard labels and filters must be understandable to nontechnical stakeholders.
- **Performance:** Analysis should process the complete authorized source with practical response time.
- **Maintainability:** Data, analysis, visualization, documentation, and tests must remain separated by module.
- **Reliability:** Invalid source records must be flagged rather than silently converted or dropped.
- **Portability:** The solution should run on a standard Python environment.
- **Data lineage:** Original, processed, and export datasets must remain distinguishable.
- **Documentation:** Data types, cleaning decisions, assumptions, and report definitions must be documented.
- **Testing:** Numeric conversions, date parsing, duplicate handling, and aggregate calculations require automated tests.
- **Security:** Source files must not contain or expose secrets in reports or logs.

## 9. Confirmed Data-Quality Findings

These findings are based on direct profiling of the source file:

- The source follows the ten-column schema described in the data dictionary.
- All 10 specified column names are present.
- `PCS`, `RATE`, and `GROSS AMT` are stored as text.
- `DATE`, `Months`, `PCS`, `RATE`, and `GROSS AMT` require type or structure review.
- Missing values exist in transaction and product identifier fields and require profiling during each run.
- Exact duplicate rows and duplicate candidates require review using a stable transaction identifier.
- Duplicate candidates exist when the source index is excluded; they cannot be confirmed without an order or invoice identifier.
- The CSV includes repeated-header and summary-like records and a second sales block.
- The second sales block appears to use shifted column meanings and should not be parsed as the original 10-column transaction layout without explicit rebuilding rules.
- Gross-amount boundary values and numeric outliers require validation.
- Size values require normalization and consistency review before size-level reporting.

These findings require approved cleaning rules during implementation.

## 10. Business Problems and Analytical Requirements

For every problem below, no historical finding is presented as fact until the cleaning rules are implemented and the processed dataset is validated.

### BP-01: Which customers generate the highest sales?

- **Why it matters:** Concentrated revenue can reveal priority accounts and relationship risks.
- **Required data:** `CUSTOMER`, `GROSS AMT`, `PCS`, `DATE`
- **Analysis approach:** Aggregate valid gross amount and units by standardized customer name, rank descending, and calculate contribution percentage.
- **Expected outcome:** A prioritized customer ranking and top-customer contribution view.
- **Recommended decision:** Review the top accounts for retention, cross-selling, and service planning.

### BP-02: Which styles or SKUs perform best?

- **Why it matters:** Product performance should guide assortment, promotion, and purchasing priorities.
- **Required data:** `Style`, `SKU`, `GROSS AMT`, `PCS`
- **Analysis approach:** Aggregate gross sales and units at style and SKU levels; calculate gross sales rank and units rank.
- **Expected outcome:** A ranked view of leading and lagging products.
- **Recommended decision:** Increase attention to validated high performers and investigate low performers.

### BP-03: Which products have low sales performance?

- **Why it matters:** Weak styles and SKUs may consume assortment or operational attention without sufficient demand.
- **Required data:** `Style`, `SKU`, `GROSS AMT`, `PCS`, `DATE`
- **Analysis approach:** Apply a minimum record and activity threshold, rank results from lowest to highest, and inspect time coverage.
- **Expected outcome:** A manageable low-performance list with context on volume and period coverage.
- **Recommended decision:** Review pricing, promotion, discontinuation, or rationalization only after confirming current relevance.

### BP-04: Which months generate the highest revenue?

- **Why it matters:** Month-level patterns support planning and campaign timing.
- **Required data:** `DATE`, `Months`, `GROSS AMT`
- **Analysis approach:** Create a parsed month key and aggregate valid gross sales; avoid combining unlike calendar and text labels.
- **Expected outcome:** Monthly revenue rankings and trend chart.
- **Recommended decision:** Align commercial activity with validated high-demand periods and investigate low periods.

### BP-05: Which sizes have the highest demand?

- **Why it matters:** Size demand influences stocking and production decisions.
- **Required data:** `Size`, `PCS`, `GROSS AMT`, `Style`, `SKU`
- **Analysis approach:** Normalize safe size variants, aggregate units and gross sales, and compare by style/SKU where feasible.
- **Expected outcome:** Overall and product-level size-demand rankings.
- **Recommended decision:** Adjust assortment planning and demand forecasts after validating normalized size labels.

### BP-06: Which customers contribute most to total sales?

- **Why it matters:** Revenue concentration affects risk, negotiation, and account strategy.
- **Required data:** `CUSTOMER`, `GROSS AMT`
- **Analysis approach:** Calculate customer revenue and percentage contribution; use cumulative contribution to identify concentration tiers.
- **Expected outcome:** Customer contribution and concentration analysis.
- **Recommended decision:** Establish differentiated account plans for major contributors and growth accounts.

### BP-07: Which products should receive more commercial attention?

- **Why it matters:** Management should allocate sales and merchandising effort based on demand and growth potential.
- **Required data:** `Style`, `SKU`, `GROSS AMT`, `PCS`, `DATE`
- **Analysis approach:** Compare product sales volume and trend direction; avoid ranking products with insufficient comparable periods.
- **Expected outcome:** A priority matrix of product performance and trend.
- **Recommended decision:** Direct promotions, account selling, and assortment investment toward qualified priorities.

### BP-08: Which products show declining sales?

- **Why it matters:** Declining products may require intervention before revenue impact worsens.
- **Required data:** `Style`, `SKU`, `GROSS AMT`, `DATE`
- **Analysis approach:** Compare overlapping periods or monthly sales for styles/SKUs with enough observations; document minimum coverage.
- **Expected outcome:** A list of products with declining or improving trend indicators.
- **Recommended decision:** Investigate demand changes and determine whether pricing, promotion, or replacement is appropriate.

### BP-09: How can customer sales performance be improved?

- **Why it matters:** Account-level patterns can reveal growth opportunities and underdeveloped relationships.
- **Required data:** `CUSTOMER`, `GROSS AMT`, `PCS`, `Style`, `SKU`, `DATE`
- **Analysis approach:** Compare customer value, product breadth, size mix, and trend; classify rather than make external market assumptions.
- **Expected outcome:** Account opportunity segments based on available behavioral signals.
- **Recommended decision:** Prioritize cross-selling and retention actions for accounts with relevant signals.

### BP-10: How can the business increase overall sales?

- **Why it matters:** Sales growth requires a synthesis of customer, product, size, and time patterns.
- **Required data:** `CUSTOMER`, `Style`, `SKU`, `Size`, `PCS`, `GROSS AMT`, `DATE`
- **Analysis approach:** Combine validated customer concentration, product performance, monthly trend, and size-demand analysis.
- **Expected outcome:** A prioritized, evidence-based set of growth initiatives.
- **Recommended decision:** Allocate follow-up effort across accounts and products, and track resulting sales in later periods.

### BP-11: How reliable is the reported gross amount?

- **Why it matters:** Financial and management decisions depend on trusted sales values.
- **Required data:** `PCS`, `RATE`, `GROSS AMT`
- **Analysis approach:** Compare gross amount with quantity multiplied by rate; classify rounding differences and material mismatches.
- **Expected outcome:** A documented validation report with exception counts and rates.
- **Recommended decision:** Use an approved gross-amount rule and route material mismatches for source review.

### BP-12: How much of the source is usable for sales reporting?

- **Why it matters:** Stakeholders need to know where gaps or embedded sections reduce coverage.
- **Required data:** all source fields and row-level classification
- **Analysis approach:** Report transaction, summary, stock, header, malformed, duplicate, and missing counts.
- **Expected outcome:** A data-quality coverage report and exclusion statement.
- **Recommended decision:** Approve the processed dataset only after coverage and exception thresholds are accepted.

## 11. Business Opportunities

1. Create consistent customer sales rankings.
2. Prioritize high-value and underdeveloped accounts.
3. Improve assortment and size planning.
4. Identify seasonal sales windows.
5. Improve reporting cycle time.
6. Detect unreliable or unusual sales records earlier.
7. Reduce manual spreadsheet reconciliation.
8. Establish a reusable foundation for future forecasting or CRM integration.

## 12. Success Metrics

| Metric | Target |
|---|---|
| Source rows accounted for | 100% classified as transaction, summary, stock, header, or malformed |
| Valid transaction coverage | Agreed after cleansing; target 95% or higher for recognized sales sections |
| Duplicate handling | 100% of duplicate decisions documented |
| Invalid date records | Reported by count and excluded or corrected through approved rules |
| Invalid numeric records | Reported by count and excluded or corrected through approved rules |
| KPI reproducibility | Same result for repeated pipeline runs |
| Test pass rate | 100% for approved core data-processing tests |
| Dashboard filter usability | All required filters functional in browser testing |
| Stakeholder review | BRD and metric definitions approved before dashboard build |

## 13. Data and Reporting Definitions

Subject to approval during data preprocessing:

- **Gross Sales:** Sum of valid `GROSS AMT` values.
- **Units Sold:** Sum of valid `PCS` values.
- **Average Unit Rate:** Gross sales divided by units sold only where units are positive and one value does not include freight or service charges.
- **Customer Revenue:** Gross sales attributed to a standardized customer.
- **Style/SKU Revenue:** Gross sales attributed to each style or SKU.
- **Shipping and service entries:** Entries identified as `Style = SHIPPING` or `SKU = SHIPPING` will be reported separately until business treatment is approved.

## 14. Required Decisions Before Implementation

1. Should the second embedded sales section be included, and if so, how should it be restructured?
2. Which summary, stock, header, and blank records should be excluded?
3. What is the approved rule for shipping/service rows?
4. Which zero-gross rows should remain as transactions?
5. How should size variants be standardized?
6. What gross amount rule should be used if `GROSS AMT` differs materially from `PCS × RATE`?
7. What minimum period coverage qualifies a style/SKU for decline or growth analysis?
8. Which date field should be the system of record: parsed `DATE` or month label?
9. Are duplicate business transactions allowed, or does each source row represent a unique transaction?

## 15. Expected Outcomes

- A professional, reproducible E-commerce analytics project
- A cleaned, documented sales dataset
- Validated customer, product, month, and size metrics
- Data-quality exception reports
- Chart and dashboard-ready exports
- Business-ready recommendations based only on verified results
- Technical documentation for maintenance and reuse

