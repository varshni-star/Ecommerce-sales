# International Sales Analytics: Final Project Report

## Executive Summary

The project implements a local end-to-end sales analytics pipeline for `International sale Report.csv`, including source preservation, dual-layout transaction normalization, data-quality reporting, customer/product/sales analysis, a generated business analysis report, seven static charts, an interactive dashboard, a chart-by-chart sales report, and a management decision brief.

No profit, currency, country, order, or payment information is inferred because those fields are not present in the source.

## Source and Processing Results

- Source: 37,432 rows and 10 columns.
- Valid normalized transactions: 36,391.
- Original sales layout: 18,635 rows.
- Sales-with-stock layout, mapped using its embedded header: 17,756 rows.
- Summary/stock rows: 1,040.
- Repeated header rows: 1.
- Malformed transaction rows after required-field checks: 0.
- Source rows removed: 0.
- Date coverage: 2021-06-05 through 2022-05-11.

The two layouts do not have identical dimensions. The second layout has a separate stock field and no size field; its `SIZE` remains missing rather than being inferred from SKU.

## Verified Quality Findings

- 1,434 valid transaction rows have a missing SKU; they are retained and flagged.
- 17,756 normalized rows have no recorded size because the second source layout has no size column.
- 508 lines have `SHIPPING` as style or SKU. They remain in gross-sales totals and are excluded from product, size, and non-SHIPPING PCS rankings.
- 24,356 rows are duplicate candidates based on matching available transaction fields. There is no order/invoice ID to prove that these are duplicate sales, so none were removed.
- IQR outlier flags identify 4,997 PCS, 1,564 RATE, and 2,495 GROSS_AMT values. These remain in the output.
- 15,440 gross comparisons are flagged for review using a 1.00 technical tolerance. The source `GROSS_AMT` is retained; the tolerance is not a business-approved correction rule.

## Analytical Outputs

The run produced monthly sales, customer rankings and contribution, style/SKU performance, size demand where size is recorded, service-line aggregates, data-quality metrics, and chart-ready dashboard data. Amounts are shown without a currency symbol because currency is unavailable.

The current dashboard aggregates 32,981,637.19 in source gross amount, 48,736 PCS outside lines labeled SHIPPING, 157 unique customers, and 1,063 product styles across its 36,391 normalized rows. These are descriptive dataset totals only and do not establish profit, causal effects, or future sales.

The PCS-weighted source RATE outside lines labeled SHIPPING is 633.92 rate units per piece; the dataset does not identify currency or rate basis. The top observed customer is MULBERRIES BOUTIQUE with 4,030,145.50 gross amount (12.22% of observed gross sales); the top ten customers contribute 39.39%. SET268 leads styles by gross amount (370,188.00). The largest recorded size group is L with 4,734 pieces, but 17,756 second-layout transactions have no size field. October 2021 is the highest recorded month by gross amount (6,254,536.00) and non-SHIPPING PCS (9,244); May 2022 is partial through May 11.

The single largest style group by non-SHIPPING PCS is TAG PRINTING (1,000 pieces in one transaction). Because the source does not identify whether this is apparel, an accessory, or a service/packing entry, confirm its classification before using the raw PCS ranking for apparel demand.

## Deliverables

- Python backend modules under `backend/`
- Original and processed CSVs under `dataset/`
- Data-quality report under `outputs/reports/`
- CSV/JSON aggregates and dashboard data under `outputs/exports/`
- Detailed question/code/output/interpretation/recommendation report at `outputs/reports/business_analysis_report.md`
- Chart-by-chart sales report at `outputs/reports/sales_analysis_report.md`
- Ten-question management decision brief at `outputs/reports/management_decision_brief.md`
- Seven static charts under `outputs/charts/`
- Interactive dashboard under `frontend/`
- Business and technical documentation under `business/` and `documentation/`
- Handoff/document index at `documentation/final_project_documentation.md`
- Focused processing tests under `tests/`

## Running the Project

```powershell
.\.venv\Scripts\python.exe -m backend.main
.\.venv\Scripts\python.exe -m http.server 8000
```

Open `http://localhost:8000/frontend/` while the server is running.

## Limitations and Decisions for Business Owners

1. Confirm that the second sales layout should be included as reconstructed from its embedded header.
2. Approve gross amount mismatch tolerance and any finance-led reconciliation rule.
3. Confirm whether shipping/service gross amount belongs in reported total sales.
4. Decide if duplicate candidates can be validated against an invoice/order key in a future source extract.
5. Define approved size mappings and minimum history thresholds for product trend/decline analysis.
6. Add country, currency, cost, order, channel, discount, and returns fields only from authoritative sources if those analyses are required.

## Completion Status

Business understanding, business questions/solutions, project planning, backend processing, business analysis, dashboard, connectivity, documentation, reporting, and decision recommendations are complete. The final nine-test Python suite passed, the pipeline completed end-to-end, and browser validation covered all seven interactive charts, filters, reset, filtered CSV generation, and mobile overflow. The project is ready for stakeholder review and metric-rule refinement.

