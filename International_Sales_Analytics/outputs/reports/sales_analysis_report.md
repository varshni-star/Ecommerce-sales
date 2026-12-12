# International Sales Analysis Report

## Executive Summary

The processed source contains **36,391 valid transaction rows** and reports **32,981,637.19** in source gross amount. The source does not identify currency. **48,736 PCS** remain after excluding rows labeled `SHIPPING`; this total still includes ambiguous labels such as `TAG PRINTING`, so it is not yet a certified apparel-unit measure. The PCS-weighted source RATE outside SHIPPING rows is 633.92, with currency and rate basis unverified.

The largest customer is MULBERRIES BOUTIQUE; the top ten customers account for 39.39% of observed gross amount. The leading style by gross amount is SET268. 2021-10 is the highest month by gross amount; May 2022 is partial through 2022-05-11.

## Business Objectives

- Establish reliable customer, style, SKU, monthly, and recorded-size performance views.
- Identify concentration, product demand, and timing patterns for management review.
- Provide traceable analysis from source records to processed exports and charts.
- Avoid unsupported profit, currency, country, or future-sales claims.

## Dataset Overview

- **Source file:** `International sale Report.csv`
- **Raw shape:** 37,432 rows × 10 columns
- **Available fields:** INDEX, DATE, MONTHS, CUSTOMER, STYLE, SKU, SIZE, PCS, RATE, GROSS_AMT
- **Transaction dates:** 2021-06-05 to 2022-05-11
- **Valid processed rows:** 36,391
- **Unique customers:** 157
- **Observed product styles:** 1,063 excluding rows labeled SHIPPING

## Data Quality Findings

| Measure | Value |
| --- | --- |
| Source rows | 37,432 |
| Source columns | 10 |
| Valid transactions | 36,391 |
| Malformed transaction candidates | 0 |
| Summary/stock rows | 1,040 |
| Repeated headers | 1 |
| Missing SKU in valid transactions | 1,434 |
| Missing size in valid transactions | 17,756 |
| Duplicate candidates (not removed) | 24,356 |
| Gross amount review flags | 15,440 |
| PCS outlier flags (IQR) | 4,997 |
| RATE outlier flags (IQR) | 1,564 |
| GROSS_AMT outlier flags (IQR) | 2,495 |

No source rows were deleted. Duplicate candidates and outliers are retained/flagged, not treated as confirmed errors. The shifted sales-with-stock section has no size field. Gross validation uses a technical review tolerance, not an approved finance correction rule.

## Sales KPIs

| GROSS_SALES | UNITS_SOLD | TRANSACTION_ROWS | SERVICE_LINES | WEIGHTED_AVERAGE_RATE |
| --- | --- | --- | --- | --- |
| 32,981,637.19 | 48,736 | 36,391 | 508 | 633.92 |

Gross sales use source `GROSS_AMT` including SHIPPING lines. Quantity excludes SHIPPING labels only. The average RATE is weighted by PCS and is not currency-denominated.

## Monthly Sales Analysis

| MONTH | GROSS_SALES | UNITS_SOLD | GROSS_SALES_CHANGE | GROSS_SALES_GROWTH_PCT | UNITS_CHANGE | UNITS_GROWTH_PCT |
| --- | --- | --- | --- | --- | --- | --- |
| 2021-06 | 2,176,036.00 | 4,466 | Not available | Not available | Not available | Not available |
| 2021-07 | 1,794,997.00 | 2,657 | -381,039.00 | -17.51% | -1,809.00 | -40.51% |
| 2021-08 | 2,459,679.00 | 4,479 | 664,682.00 | 37.03% | 1,822.00 | 68.57% |
| 2021-09 | 2,827,891.00 | 3,612 | 368,212.00 | 14.97% | -867.00 | -19.36% |
| 2021-10 | 6,254,536.00 | 9,244 | 3,426,645.00 | 121.17% | 5,632.00 | 155.92% |
| 2021-11 | 3,084,612.00 | 4,044 | -3,169,924.00 | -50.68% | -5,200.00 | -56.25% |
| 2021-12 | 1,761,878.00 | 2,124 | -1,322,734.00 | -42.88% | -1,920.00 | -47.48% |
| 2022-01 | 2,042,338.00 | 2,544 | 280,460.00 | 15.92% | 420.00 | 19.77% |
| 2022-02 | 5,304,418.00 | 8,284 | 3,262,080.00 | 159.72% | 5,740.00 | 225.63% |
| 2022-03 | 3,864,678.00 | 5,676 | -1,439,740.00 | -27.14% | -2,608.00 | -31.48% |
| 2022-04 | 1,186,090.75 | 1,308 | -2,678,587.25 | -69.31% | -4,368.00 | -76.96% |
| 2022-05 | 224,483.44 | 298 | -961,607.31 | -81.07% | -1,010.00 | -77.22% |

May 2022 is partial through 2022-05-11. Period changes across missing calendar months are left unavailable rather than assuming zero sales.

## Customer Analysis

| CUSTOMER | GROSS_SALES | UNITS_SOLD | REVENUE_SHARE | CUMULATIVE_REVENUE_SHARE |
| --- | --- | --- | --- | --- |
| MULBERRIES BOUTIQUE | 4,030,145.50 | 4,093 | 12.22% | 12.22% |
| AMANI CONCEPT TRADING LLC (KAPDA) | 2,034,416.00 | 5,280 | 6.17% | 18.39% |
| VAHARSHA BOUTIQUE | 1,290,440.00 | 1,912 | 3.91% | 22.30% |
| RIVAAN LLC | 986,084.00 | 1,335 | 2.99% | 25.29% |
| GALAXY GROUP OF COMPANIES PVT. LTD | 890,116.00 | 1,256 | 2.70% | 27.99% |
| BHANU SALEINE NAUNITHAM | 859,195.00 | 1,742 | 2.61% | 30.59% |
| SURE FASHIONS LLC | 815,265.00 | 2,095 | 2.47% | 33.07% |
| COTTON CLOSET LTD | 700,600.00 | 1,315 | 2.12% | 35.19% |
| NIRUSAH TAILORING | 692,640.00 | 1,136 | 2.10% | 37.29% |
| VISHA DEVAN | 692,446.00 | 948 | 2.10% | 39.39% |

Customer shares are shares of observed source gross amount, not customer profitability.

## Product Analysis

### Styles by gross amount

| STYLE | GROSS_SALES | UNITS_SOLD | TRANSACTION_ROWS |
| --- | --- | --- | --- |
| SET268 | 370,188.00 | 406 | 284 |
| J0277 | 310,216.00 | 181 | 117 |
| J0242 | 240,515.50 | 182 | 161 |
| CMB5 | 236,743.00 | 740 | 132 |
| SET110 | 196,380.00 | 230 | 144 |
| SET252 | 189,971.00 | 223 | 186 |
| SET098 | 181,070.00 | 227 | 168 |
| J0012 | 180,189.43 | 131 | 116 |
| J0094 | 176,092.00 | 218 | 152 |
| J0284 | 166,860.00 | 104 | 72 |

### Lowest observed styles

| STYLE | GROSS_SALES | UNITS_SOLD | TRANSACTION_ROWS |
| --- | --- | --- | --- |
| btm008 | 350.00 | 1 | 1 |
| pJNE2100 | 500.00 | 1 | 1 |
| pJNE3404 | 500.00 | 1 | 1 |
| sEt291 | 505.00 | 1 | 1 |
| AN209 | 562.00 | 2 | 2 |
| AN204 | 562.00 | 2 | 2 |
| sEt286 | 567.00 | 1 | 1 |
| BL011 | 570.00 | 2 | 2 |
| BL014 | 570.00 | 2 | 2 |
| BL013 | 570.00 | 2 | 2 |

The lowest list is the ten lowest styles with observed transactions. The dataset has no active catalog, availability, cost, or product-launch dates, so low totals do not prove underperformance.

## SKU Analysis

| SKU | GROSS_SALES | UNITS_SOLD | STYLE_COUNT |
| --- | --- | --- | --- |
| SET268-KR-NP-L | 101,236.00 | 110 | 1 |
| J0277-SKD-S | 85,262.00 | 50 | 1 |
| J0277-SKD-M | 75,266.00 | 44 | 1 |
| SET268-KR-NP-M | 67,732.00 | 74 | 1 |
| SET268-KR-NP-XL | 58,498.00 | 64 | 1 |
| SET268-KR-NP-S | 51,010.00 | 56 | 1 |
| SET252-KR-PP-S. | 49,822.00 | 58 | 1 |
| SET110-KR-PP-S | 48,886.00 | 56 | 1 |
| SET110-KR-PP-M | 48,856.00 | 58 | 1 |
| J0277-SKD-L | 47,642.00 | 28 | 1 |

Missing SKU rows are flagged in the data-quality outputs. SKU names should be reconciled to an authoritative product master before stock decisions.

## Size Analysis

| SIZE | UNITS_SOLD | GROSS_SALES | TRANSACTION_ROWS |
| --- | --- | --- | --- |
| L | 4,734 | 3,156,592.27 | 3,638 |
| M | 4,333 | 2,981,744.25 | 3,360 |
| XL | 4,183 | 2,675,070.78 | 3,256 |
| XXL | 3,232 | 2,081,481.00 | 2,684 |
| S | 3,118 | 2,165,733.39 | 2,555 |
| XXXL | 2,080 | 1,342,625.50 | 1,653 |
| XS | 960 | 708,311.50 | 879 |
| Free | 869 | 318,244.00 | 241 |
| 5XL | 119 | 70,943.50 | 117 |
| 6XL | 111 | 66,540.00 | 109 |

Size analysis covers recorded values only. 17,756 normalized transactions have no size value because the second source layout contains no size field. No size was inferred from SKU.

## Data Visualizations

### Monthly Gross Sales

- **Business question:** How does reported gross amount change by transaction month?
- **Visualization:** ![Monthly Gross Sales](../charts/monthly_gross_sales.png)
- **Key insight:** 2021-10 is the highest month at 6,254,536.00.
- **Business interpretation:** Gross amount is descriptive source value, includes SHIPPING lines, and has no currency metadata. The latest month is partial through 2022-05-11.
- **Recommended action:** Use the pattern for review and planning only after checking period completeness and confirming currency.

### Top 10 Customers

- **Business question:** Which customers generate the highest gross amount?
- **Visualization:** ![Top Customers](../charts/top_customers.png)
- **Key insight:** MULBERRIES BOUTIQUE leads at 4,030,145.50.
- **Business interpretation:** Rank is based on source gross amount; it is not profit or customer lifetime value.
- **Recommended action:** Review the leading accounts for retention and cross-sell opportunities with the account owners.

### Top 10 Styles

- **Business question:** Which recorded styles lead by gross amount?
- **Visualization:** ![Top Styles](../charts/top_styles.png)
- **Key insight:** SET268 leads at 370,188.00.
- **Business interpretation:** SHIPPING rows are excluded; other ambiguous style labels remain until classified.
- **Recommended action:** Validate the leading styles with merchandising before adjusting assortment or buying plans.

### Top 10 SKUs

- **Business question:** Which recorded SKU labels lead by gross amount?
- **Visualization:** ![Top Skus](../charts/top_skus.png)
- **Key insight:** SKU SET268-KR-NP-L leads aggregated SKU gross amount at 101,236.00.
- **Business interpretation:** This groups source SKU labels; 1,434 transaction rows lack a SKU and are shown separately in quality outputs.
- **Recommended action:** Validate leaders against the product master and repair SKU completeness before replenishment decisions.

### Customer Contribution

- **Business question:** How concentrated is gross amount across customers?
- **Visualization:** ![Customer Contribution](../charts/customer_contribution.png)
- **Key insight:** The top ten customers contribute 39.39% of observed gross amount.
- **Business interpretation:** Contribution uses source gross amount and is not a measure of margin or risk-adjusted account value.
- **Recommended action:** Review retention exposure and set an approved account-concentration threshold.

### Size Demand

- **Business question:** Which recorded sizes have the greatest observed PCS demand?
- **Visualization:** ![Size Demand](../charts/size_demand.png)
- **Key insight:** Size L leads recorded sizes at 4,734 PCS.
- **Business interpretation:** 17,756 second-layout transactions have no size field, so this is not complete size coverage.
- **Recommended action:** Use as a limited historical signal; request consistent size data before full size-curve planning.

### Monthly Quantity Trend

- **Business question:** Which transaction month has the greatest non-SHIPPING PCS?
- **Visualization:** ![Monthly Quantity](../charts/monthly_quantity.png)
- **Key insight:** 2021-10 leads at 9,244 PCS.
- **Business interpretation:** PCS excludes rows labeled SHIPPING. TAG PRINTING contributes 1,000 PCS in one row and requires business classification review.
- **Recommended action:** Confirm transaction line types before translating this chart into apparel inventory or production quantities.


## Key Findings and Business Insights

- Gross amount and source RATE have no currency or rate-basis metadata.
- Customer revenue concentration is material enough to review: top ten contribute 39.39%; this is a descriptive share, not a risk score.
- TAG PRINTING is the highest non-SHIPPING style by PCS at 1,000 on one transaction row. Confirm whether it is merchandise or a service/packing entry.
- Recorded size demand is incomplete because the second source layout lacks size.
- Gross amount, RATE, and PCS outliers are review flags only; no outliers are removed.

## Business Recommendations

1. Validate source layout reconstruction, service/packing labels, and financial gross rules with sales and finance owners.
2. Focus account reviews on leading customers while monitoring wider customer development.
3. Validate high-gross styles/SKUs against product availability and product master before buying decisions.
4. Treat the size report as partial and seek complete size data for future extracts.
5. Compare complete periods only; avoid interpreting a partial latest month as a monthly decline signal.

## Future Opportunities

- Add order/invoice IDs, currency, country, cost, channel, discount, returns, product category, and stock snapshot dates from authoritative systems.
- Build inventory-aware demand and margin analysis after those fields are verified.
- Add comparable multi-year periods before seasonality, growth, or forecasting decisions.

## Conclusion

The report establishes an auditable baseline and meaningful descriptive patterns from available fields. Business execution decisions that depend on profitability, currency, inventory position, or product classification require additional data and owner approval.
