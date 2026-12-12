# Business Analysis Report

## Metric and evidence notes

- Results are generated from the current `dataset/processed/clean_sales.csv` during each backend run.
- Gross sales sum the source `GROSS_AMT`; no currency is present, and no currency symbol is implied.
- Product units and product rankings exclude lines where style or SKU is `SHIPPING`.
- Weighted average selling rate is calculated as `sum(RATE * PCS) / sum(PCS)` over non-service lines. It should not be presented as a currency-denominated price until rate currency/basis is confirmed.
- Bottom styles are the ten lowest observed styles with transactions, not proof of poor performance. Catalog history, availability, margin, and promotion data are not available.
- Recommendations and next decisions are proposals for management review, not causal findings.

## Verified business insights

- Processed source gross sales total **32,981,637.19** across 36,391 valid transaction rows; no currency field is available.
- Non-shipping quantity totals **48,736.00 PCS** after excluding 508 SHIPPING lines. Other labels have not been reclassified.
- The PCS-weighted source RATE outside SHIPPING lines is **633.92**; its currency and basis remain unverified.
- **MULBERRIES BOUTIQUE** is the largest customer by gross sales at 4,030,145.50 (12.22% of observed gross sales).
- The top ten customers account for **39.39%** of observed gross sales.
- **SET268** leads styles by gross sales at 370,188.00; **TAG PRINTING** has the highest recorded non-SHIPPING PCS at 1000.
- **2021-10** is the highest recorded month by gross sales (6,254,536.00) and non-SHIPPING PCS (9244).
- Among transactions with a recorded size, **L** has the highest observed non-SHIPPING PCS (4734). The second layout has no size field, so this is a partial size view.
- TAG PRINTING is the highest PCS style group (1,000 PCS in one row); confirm whether this is apparel, an accessory, or a service/packing entry before using it as apparel demand.
- May 2022 ends on May 11 in the source and is a partial month; do not compare its total directly with complete months.

## Reproducible context

```python
import pandas as pd

from backend.customer_analysis import analyze_customers
from backend.product_analysis import analyze_products
from backend.sales_analysis import analyze_sales

processed = pd.read_csv(
    "dataset/processed/clean_sales.csv",
    parse_dates=["DATE"],
)
sales = analyze_sales(processed)
monthly_sales = sales["monthly_sales"]
customer_sales = analyze_customers(processed)
product_analysis = analyze_products(processed)
style_sales = product_analysis["style_sales"]
sku_sales = product_analysis["sku_sales"]
size_sales = product_analysis["size_sales"]
product_size_sales = product_analysis["product_size_sales"]
```

### Total sales amount

- **Business question:** What is the total source gross amount for the processed transactions?
- **Python code:**

  ```python
  processed["GROSS_AMT"].sum()
  ```

- **Output:** **32,981,637.19** across 36,391 transaction rows.
- **Interpretation:** This is the sum of source gross amounts and includes lines labeled SHIPPING. Currency is not supplied.
- **Business recommendation:** Use this as the source gross-sales baseline only after finance confirms how service-line gross amounts should be reported.
- **Next decision:** Approve whether service-line gross belongs in the management sales KPI.

### Total quantity sold

- **Business question:** How many PCS are represented by valid non-SHIPPING transactions?
- **Python code:**

  ```python
  processed.loc[~processed["IS_SERVICE_LINE"], "PCS"].sum()
  ```

- **Output:** **48,736.00** PCS after excluding 508 SHIPPING rows.
- **Interpretation:** This is the sum of PCS outside rows labeled SHIPPING. Other labels such as TAG PRINTING have not been reclassified.
- **Business recommendation:** Review non-apparel/service labels before using the total for apparel demand or inventory planning.
- **Next decision:** Confirm which style/SKU labels should be classified as non-product quantities.

### Monthly sales performance

- **Business question:** How does source gross amount vary by calendar month?
- **Python code:**

  ```python
  monthly_sales[["MONTH", "GROSS_SALES", "UNITS_SOLD"]]
  ```

- **Output:** | MONTH | GROSS_SALES | UNITS_SOLD |
| --- | --- | --- |
| 2021-06 | 2,176,036.00 | 4,466 |
| 2021-07 | 1,794,997.00 | 2,657 |
| 2021-08 | 2,459,679.00 | 4,479 |
| 2021-09 | 2,827,891.00 | 3,612 |
| 2021-10 | 6,254,536.00 | 9,244 |
| 2021-11 | 3,084,612.00 | 4,044 |
| 2021-12 | 1,761,878.00 | 2,124 |
| 2022-01 | 2,042,338.00 | 2,544 |
| 2022-02 | 5,304,418.00 | 8,284 |
| 2022-03 | 3,864,678.00 | 5,676 |
| 2022-04 | 1,186,090.75 | 1,308 |
| 2022-05 | 224,483.44 | 298 |
- **Interpretation:** The table reflects recorded transactions by parsed transaction date; it is descriptive, not a forecast.
- **Business recommendation:** Use monthly patterns to guide review of seasonality and planning windows, subject to complete-period checks.
- **Next decision:** Confirm whether the available period is sufficient for seasonal planning.

### Customer-wise sales

- **Business question:** Which customers have the largest observed gross sales?
- **Python code:**

  ```python
  customer_sales[["CUSTOMER", "GROSS_SALES", "UNITS_SOLD"]].head(10)
  ```

- **Output:** | CUSTOMER | GROSS_SALES | UNITS_SOLD |
| --- | --- | --- |
| MULBERRIES BOUTIQUE | 4,030,145.50 | 4,093 |
| AMANI CONCEPT TRADING LLC (KAPDA) | 2,034,416.00 | 5,280 |
| VAHARSHA BOUTIQUE | 1,290,440.00 | 1,912 |
| RIVAAN LLC | 986,084.00 | 1,335 |
| GALAXY GROUP OF COMPANIES PVT. LTD | 890,116.00 | 1,256 |
| BHANU SALEINE NAUNITHAM | 859,195.00 | 1,742 |
| SURE FASHIONS LLC | 815,265.00 | 2,095 |
| COTTON CLOSET LTD | 700,600.00 | 1,315 |
| NIRUSAH TAILORING | 692,640.00 | 1,136 |
| VISHA DEVAN | 692,446.00 | 948 |
- **Interpretation:** Rankings use source gross amount; PCS counts exclude rows labeled SHIPPING. Other labels have not been reclassified.
- **Business recommendation:** Review the leading accounts for retention and cross-sell opportunities; the dataset alone does not establish cause or future value.
- **Next decision:** Assign account owners to validate opportunities and agree follow-up KPIs.

### Style-wise sales

- **Business question:** Which observed product styles lead by gross amount?
- **Python code:**

  ```python
  style_sales[["STYLE", "GROSS_SALES", "UNITS_SOLD"]].head(10)
  ```

- **Output:** | STYLE | GROSS_SALES | UNITS_SOLD |
| --- | --- | --- |
| SET268 | 370,188.00 | 406 |
| J0277 | 310,216.00 | 181 |
| J0242 | 240,515.50 | 182 |
| CMB5 | 236,743.00 | 740 |
| SET110 | 196,380.00 | 230 |
| SET252 | 189,971.00 | 223 |
| SET098 | 181,070.00 | 227 |
| J0012 | 180,189.43 | 131 |
| J0094 | 176,092.00 | 218 |
| J0284 | 166,860.00 | 104 |
- **Interpretation:** Rows labeled SHIPPING are excluded from style ranking. Only styles with observed transactions can appear; other non-apparel labels are not automatically excluded.
- **Business recommendation:** Review leading styles for continued assortment availability and customer fit.
- **Next decision:** Confirm whether product managers want a threshold for material performance.

### SKU-wise sales

- **Business question:** Which observed SKU groups have the largest gross amount?
- **Python code:**

  ```python
  sku_sales[["STYLE", "SKU", "GROSS_SALES", "UNITS_SOLD"]].head(10)
  ```

- **Output:** | STYLE | SKU | GROSS_SALES | UNITS_SOLD |
| --- | --- | --- | --- |
| SET268 | SET268-KR-NP-L | 101,236.00 | 110 |
| J0277 | J0277-SKD-S | 85,262.00 | 50 |
| J0277 | J0277-SKD-M | 75,266.00 | 44 |
| SET268 | SET268-KR-NP-M | 67,732.00 | 74 |
| SET268 | SET268-KR-NP-XL | 58,498.00 | 64 |
| SET268 | SET268-KR-NP-S | 51,010.00 | 56 |
| SET252 | SET252-KR-PP-S. | 49,822.00 | 58 |
| SET110 | SET110-KR-PP-S | 48,886.00 | 56 |
| SET110 | SET110-KR-PP-M | 48,856.00 | 58 |
| J0277 | J0277-SKD-L | 47,642.00 | 28 |
- **Interpretation:** Missing SKU values are retained as an unavailable group; second-layout records use the embedded header mapping.
- **Business recommendation:** Validate SKU leaders against the product master before using them for replenishment.
- **Next decision:** Decide whether a product master or SKU completeness target will be added to future extracts.

### Size-wise sales distribution

- **Business question:** Which recorded sizes have the largest piece demand?
- **Python code:**

  ```python
  size_sales[["SIZE", "UNITS_SOLD", "GROSS_SALES"]]
  ```

- **Output:** | SIZE | UNITS_SOLD | GROSS_SALES |
| --- | --- | --- |
| L | 4,734 | 3,156,592.27 |
| M | 4,333 | 2,981,744.25 |
| XL | 4,183 | 2,675,070.78 |
| XXL | 3,232 | 2,081,481.00 |
| S | 3,118 | 2,165,733.39 |
| XXXL | 2,080 | 1,342,625.50 |
| XS | 960 | 708,311.50 |
| Free | 869 | 318,244.00 |
| 5XL | 119 | 70,943.50 |
| 6XL | 111 | 66,540.00 |
- **Interpretation:** 17,756 second-layout transactions have no size field and are excluded from size grouping; no size is inferred from SKU.
- **Business recommendation:** Use this as partial observed size demand, not a complete size curve.
- **Next decision:** Request a source extract with an explicit size field before making full assortment decisions.

### Weighted average selling rate

- **Business question:** What is the piece-weighted average of the recorded RATE outside SHIPPING lines?
- **Python code:**

  ```python
  sum(processed.loc[~processed["IS_SERVICE_LINE"], "RATE"] * processed.loc[~processed["IS_SERVICE_LINE"], "PCS"]) / sum(processed.loc[~processed["IS_SERVICE_LINE"], "PCS"])
  ```

- **Output:** **633.92** rate units per PCS (weighted by PCS; SHIPPING excluded).
- **Interpretation:** The metric uses source RATE and PCS. Currency and rate-unit metadata are unavailable; unclassified labels such as TAG PRINTING remain included.
- **Business recommendation:** Use only for relative rate comparison after confirming that rates share a consistent currency and basis.
- **Next decision:** Confirm rate currency/basis with finance before presenting this as a monetary price KPI.

### Top 10 customers

- **Business question:** Which ten customers rank highest by gross sales?
- **Python code:**

  ```python
  customer_sales.nlargest(10, "GROSS_SALES")
  ```

- **Output:** | CUSTOMER | GROSS_SALES | REVENUE_SHARE |
| --- | --- | --- |
| MULBERRIES BOUTIQUE | 4,030,145.50 | 12.22% |
| AMANI CONCEPT TRADING LLC (KAPDA) | 2,034,416.00 | 6.17% |
| VAHARSHA BOUTIQUE | 1,290,440.00 | 3.91% |
| RIVAAN LLC | 986,084.00 | 2.99% |
| GALAXY GROUP OF COMPANIES PVT. LTD | 890,116.00 | 2.70% |
| BHANU SALEINE NAUNITHAM | 859,195.00 | 2.61% |
| SURE FASHIONS LLC | 815,265.00 | 2.47% |
| COTTON CLOSET LTD | 700,600.00 | 2.12% |
| NIRUSAH TAILORING | 692,640.00 | 2.10% |
| VISHA DEVAN | 692,446.00 | 2.10% |
- **Interpretation:** Revenue share is computed against all processed gross sales, including service-line gross values.
- **Business recommendation:** Use the ranking to prioritize account reviews, not as a substitute for margin or account profitability.
- **Next decision:** Confirm account segmentation and retention ownership.

### Top 10 selling styles

- **Business question:** Which ten observed styles lead by source gross amount?
- **Python code:**

  ```python
  style_sales.nlargest(10, "GROSS_SALES")
  ```

- **Output:** | STYLE | GROSS_SALES | UNITS_SOLD |
| --- | --- | --- |
| SET268 | 370,188.00 | 406 |
| J0277 | 310,216.00 | 181 |
| J0242 | 240,515.50 | 182 |
| CMB5 | 236,743.00 | 740 |
| SET110 | 196,380.00 | 230 |
| SET252 | 189,971.00 | 223 |
| SET098 | 181,070.00 | 227 |
| J0012 | 180,189.43 | 131 |
| J0094 | 176,092.00 | 218 |
| J0284 | 166,860.00 | 104 |
- **Interpretation:** This ranks observed product sales only; it does not include inactive catalog products.
- **Business recommendation:** Prioritize review of leading styles for assortment continuity and customer cross-selling.
- **Next decision:** Validate the top styles with merchandising before changing purchase plans.

### Lowest observed styles

- **Business question:** Which observed styles have the lowest gross amount in this dataset?
- **Python code:**

  ```python
  style_sales.nsmallest(10, "GROSS_SALES")
  ```

- **Output:** | STYLE | GROSS_SALES | UNITS_SOLD | TRANSACTION_ROWS |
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
- **Interpretation:** These are the lowest observed styles among styles with transactions, not confirmed underperformers; exposure duration and inventory availability are unavailable.
- **Business recommendation:** Investigate product age, availability, and sales coverage before promotion or discontinuation decisions.
- **Next decision:** Agree minimum activity/history thresholds before labeling a style low-performing.

### Monthly growth trends

- **Business question:** How did gross sales and product units change from the prior calendar month?
- **Python code:**

  ```python
  monthly_sales[["MONTH", "GROSS_SALES_CHANGE", "GROSS_SALES_GROWTH_PCT", "UNITS_CHANGE", "UNITS_GROWTH_PCT"]]
  ```

- **Output:** | MONTH | GROSS_SALES_CHANGE | GROSS_SALES_GROWTH_PCT | UNITS_CHANGE | UNITS_GROWTH_PCT |
| --- | --- | --- | --- | --- |
| 2021-06 | Not available | Not available | Not available | Not available |
| 2021-07 | -381,039.00 | -17.51% | -1,809.00 | -40.51% |
| 2021-08 | 664,682.00 | 37.03% | 1,822.00 | 68.57% |
| 2021-09 | 368,212.00 | 14.97% | -867.00 | -19.36% |
| 2021-10 | 3,426,645.00 | 121.17% | 5,632.00 | 155.92% |
| 2021-11 | -3,169,924.00 | -50.68% | -5,200.00 | -56.25% |
| 2021-12 | -1,322,734.00 | -42.88% | -1,920.00 | -47.48% |
| 2022-01 | 280,460.00 | 15.92% | 420.00 | 19.77% |
| 2022-02 | 3,262,080.00 | 159.72% | 5,740.00 | 225.63% |
| 2022-03 | -1,439,740.00 | -27.14% | -2,608.00 | -31.48% |
| 2022-04 | -2,678,587.25 | -69.31% | -4,368.00 | -76.96% |
| 2022-05 | -961,607.31 | -81.07% | -1,010.00 | -77.22% |
- **Interpretation:** Growth compares adjacent calendar months. The first month and zero-base percentages are unavailable. May 2022 is partial through May 11 and should not be compared directly with complete months.
- **Business recommendation:** Review large changes with sales owners and source coverage before acting.
- **Next decision:** Set a minimum comparable-period rule for formal trend alerts.

### Customer contribution

- **Business question:** How much gross sales and cumulative contribution are attributable to each customer?
- **Python code:**

  ```python
  customer_sales[["CUSTOMER", "GROSS_SALES", "REVENUE_SHARE", "CUMULATIVE_REVENUE_SHARE"]].head(10)
  ```

- **Output:** | CUSTOMER | GROSS_SALES | REVENUE_SHARE | CUMULATIVE_REVENUE_SHARE |
| --- | --- | --- | --- |
| MULBERRIES BOUTIQUE | 4,030,145.50 | 12.22% | 12.22% |
| AMANI CONCEPT TRADING LLC (KAPDA) | 2,034,416.00 | 6.17% | 18.39% |
| VAHARSHA BOUTIQUE | 1,290,440.00 | 3.91% | 22.30% |
| RIVAAN LLC | 986,084.00 | 2.99% | 25.29% |
| GALAXY GROUP OF COMPANIES PVT. LTD | 890,116.00 | 2.70% | 27.99% |
| BHANU SALEINE NAUNITHAM | 859,195.00 | 2.61% | 30.59% |
| SURE FASHIONS LLC | 815,265.00 | 2.47% | 33.07% |
| COTTON CLOSET LTD | 700,600.00 | 2.12% | 35.19% |
| NIRUSAH TAILORING | 692,640.00 | 2.10% | 37.29% |
| VISHA DEVAN | 692,446.00 | 2.10% | 39.39% |
- **Interpretation:** Contribution is a share of observed gross sales; it is not profit or customer lifetime value.
- **Business recommendation:** Balance retention plans for large contributors with broader customer development.
- **Next decision:** Have management approve concentration bands and escalation thresholds.

### Product demand patterns

- **Business question:** Which product-style and recorded-size combinations have the highest unit demand?
- **Python code:**

  ```python
  product_size_sales.nlargest(10, "UNITS_SOLD")
  ```

- **Output:** | STYLE | SIZE | UNITS_SOLD | GROSS_SALES |
| --- | --- | --- | --- |
| JNE3849 | Free | 70 | 20,705.00 |
| JNE3853 | Free | 70 | 20,930.00 |
| SET268 | L | 55 | 50,618.00 |
| JNE3840 | Free | 45 | 16,548.00 |
| JNE3839 | Free | 45 | 16,548.00 |
| JNE3848 | Free | 45 | 13,230.00 |
| JNE3828 | Free | 45 | 13,455.00 |
| JNE3640 | XL | 42 | 17,647.00 |
| JNE3640 | L | 41 | 17,136.00 |
| JNE3844 | Free | 40 | 14,678.00 |
- **Interpretation:** Demand is calculated from recorded product lines. Rows without a source size are not assigned to a size.
- **Business recommendation:** Use the pattern as an exploratory input to product assortment discussions, with source-size coverage disclosed.
- **Next decision:** Validate size coverage and product availability before adjusting size-level planning.
