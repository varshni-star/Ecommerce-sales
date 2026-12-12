# Business Questions

This document separates validated observations from questions that require cleaned data or management decisions.

## Verified Source Observations

These statements are supported by direct CSV profiling and must not be confused with final sales findings.

- The source schema contains the ten fields documented in the data dictionary.
- Numeric columns are loaded as text before explicit parsing and validation.
- The file includes repeated/header-like and summary/stock sections that require classification.
- A second embedded sales block uses shifted column meanings and needs explicit reconstruction.
- Missing values, duplicate candidates, and outliers require non-destructive review.
- Size labels and date representations require consistency checks.

## Questions Requiring Further Investigation

1. Which valid sales section should be included in the reporting dataset?
2. Should the second embedded block be added after reconstructing its shifted fields?
3. How should summary, stock, header, and malformed rows be treated?
4. Should shipping/service rows be excluded from product-sales KPIs?
5. What gross amount rule should be used for rounding or mismatch cases?
6. Which size variants should be standardized, and which should remain separate?
7. What is the minimum coverage required to label a product declining or improving?
8. Are rows duplicated by source value but valid as separate product transactions?
9. What calendar period is authoritative when `DATE` and `Months` differ?
10. What threshold separates normal outliers from incorrect data?

## Management Questions by Business Problem

### BP-01: Customer Sales

- Which customers generate the greatest valid gross sales?
- Which customers contribute the largest share of total revenue?
- Which accounts have declining or growing unit sales?
- How concentrated is revenue among the largest customers?

### BP-02: Product Performance

- Which styles and SKUs generate the highest sales?
- Which products generate the highest units?
- Are high-revenue products also high-volume products?
- Which products have low activity relative to the catalog?

### BP-03: Low-Performing Products

- What minimum sales or coverage threshold defines low performance?
- Are low totals caused by low demand or insufficient time coverage?
- Which weak products should be promoted, replaced, or retained?

### BP-04: Monthly Sales

- Which calendar months generate the strongest and weakest sales?
- Is the apparent seasonality stable across available periods?
- Are month labels consistent with parsed dates?

### BP-05: Size Demand

- Which sizes generate the largest quantity demand?
- Does size demand vary by style or SKU?
- Which variants are genuine sizes and which are labels requiring normalization?

### BP-06: Revenue Concentration

- What percentage of sales comes from the largest customers?
- How many customers are required to reach 50%, 80%, or 90% of sales?
- Would a loss of a major account create material concentration risk?

### BP-07: Commercial Priorities

- Which products combine strong sales with sufficient sales coverage?
- Which customers and products should receive coordinated attention?
- What evidence separates a priority opportunity from a low-activity product?

### BP-08: Product Decline

- Which products show a declining trend in comparable periods?
- Is the decline caused by the product or by incomplete source coverage?
- What intervention threshold should trigger review?

### BP-09: Customer Improvement

- Which accounts have broad or narrow product assortments?
- Which accounts have strong unit growth but weak revenue?
- Which accounts are candidates for retention or cross-selling?

### BP-10: Overall Sales Growth

- Which customer-product combinations show growth potential?
- Which size and product combinations should receive greater focus?
- How will management measure whether growth actions succeed?

### BP-11: Gross Amount Reliability

- Does gross amount equal PCS multiplied by RATE within an approved tolerance?
- How many differences are due to rounding versus material mismatches?
- Should reported sales use source gross amount or recalculated amount?

### BP-12: Data Coverage

- How many source rows are valid transactions?
- How many rows are summary, stock, header, or malformed?
- What percentage of gross sales and units is affected by exclusions?

