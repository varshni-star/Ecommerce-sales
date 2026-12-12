# Functional Requirements Document (FRD)

## 1. Purpose

This document specifies backend, data-export, and dashboard behavior for the International Sales Analytics project.

## 2. Users

- Sales and account teams
- Merchandising and product teams
- Finance and operations
- Executives reviewing sales performance

## 3. Functional Requirements

| ID | Requirement |
|---|---|
| FR-01 | Load the configured original CSV as text and validate the ten expected columns. |
| FR-02 | Normalize column labels to uppercase with spaces replaced by underscores. |
| FR-03 | Classify all source rows as valid transaction, malformed transaction, summary/stock, or repeated header. |
| FR-04 | Normalize both the original sales layout and the explicitly labeled sales-with-stock layout. |
| FR-05 | Preserve missing values and malformed records in separate outputs; do not silently impute them. |
| FR-06 | Parse dates using the source-observed month/day/year format and derive a reporting month. |
| FR-07 | Convert PCS, RATE, GROSS AMT, and second-layout stock to numeric values. |
| FR-08 | Flag candidate duplicates, outliers, missing SKUs, month-label mismatches, and gross calculation differences without deleting records. |
| FR-09 | Generate customer, monthly, style, SKU, size, and service-line aggregates. |
| FR-10 | Export aggregate tables to CSV and JSON and create a row-level dashboard JSON payload. |
| FR-11 | Generate seven static monthly, customer, style, SKU, size, and customer-contribution charts with Matplotlib/Seaborn. |
| FR-12 | Provide an interactive dashboard with date, customer, style, SKU, and size filters. |
| FR-13 | Recalculate dashboard KPIs and charts after any filter change. |
| FR-14 | Provide a reset action that restores all rows and metrics. |
| FR-15 | Display source coverage, missing SKU/size counts, service-line counts, and explicit currency limitations. |
| FR-16 | Display an actionable error if dashboard JSON or Chart.js cannot be loaded. |
| FR-17 | Show a PCS-weighted average of source RATE for non-service product lines without a currency symbol. |
| FR-18 | Show top-10 customer/style/SKU views, customer contribution, recorded size demand, and monthly product-unit trend. |
| FR-19 | Download the currently filtered transaction rows as CSV. |
| FR-20 | Generate a sales analysis report with an insight, interpretation, and recommended action for each chart. |
| FR-21 | Generate a management decision brief answering ten business questions and a three-month strategy, with evidence separated from conditional recommendations. |

## 4. Dashboard KPI Definitions

- **Gross sales:** Sum of source `GROSS_AMT` for filtered valid transaction rows; service lines remain included.
- **Quantity sold (PCS):** Sum of `PRODUCT_PCS`, which excludes rows explicitly labeled `SHIPPING`; other non-product labels are not reclassified without business approval.
- **Customers:** Count of unique, nonblank `CUSTOMER` values in filtered rows.
- **Styles:** Count of unique styles among non-service rows.
- **Average selling rate:** `sum(RATE * PCS) / sum(PCS)` outside rows labeled `SHIPPING`; displayed without a currency symbol and without an assumed rate basis.
- **Monthly sales chart:** Sum of `GROSS_AMT` grouped by normalized `MONTH`.
- **Customer chart:** Sum of `GROSS_AMT` grouped by customer.
- **Style chart:** Sum of `GROSS_AMT` for non-service rows grouped by style.
- **SKU chart:** Sum of `GROSS_AMT` for non-service rows grouped by SKU.
- **Customer contribution chart:** Top ten customer gross amounts plus remaining customers as an `Other customers` slice.
- **Size chart:** Sum of product pieces by nonblank recorded size; second-layout records do not have a recorded size.
- **Monthly quantity chart:** Sum of PCS outside rows labeled `SHIPPING`, grouped by normalized month.

Amounts are displayed without a currency sign because the source contains no currency field.

## 5. Error and Exception Handling

- A missing source file raises `FileNotFoundError`.
- Unexpected source columns raise `ValueError`.
- Transaction-shaped rows with invalid required fields are written to `malformed_transactions.csv`.
- Missing SKU is allowed for otherwise valid transactions and remains flagged.
- Duplicate candidates and outliers remain in output for review.
- Dashboard fetch or Chart.js load failures display a visible error banner.

## 6. Constraints

- No profit, country, currency, order, payment, channel, or cost analysis is supported by available columns.
- The source second layout has no separate size column.
- The dashboard is static and reads a generated JSON export; it is not connected to a live database.
- Chart.js is retrieved from jsDelivr at runtime.

