# Business Problem and Solution Document

This document defines how each business problem should be investigated using Python and the available dataset.

## Solution Definitions

- **Verified finding:** Supported directly by source profiling.
- **Investigation required:** A result that depends on approved cleaning, section reconstruction, or a cleaned analytical dataset.
- **Proposed insight:** A possible output to calculate, not a claim about actual results.

## Summary Solution Table

| Business Problem | Business Question | Analysis Method | Expected Insight | Business Solution | Next Action |
|---|---|---|---|---|---|
| BP-01: Customer sales | Which customers generate the highest valid sales? | Group valid rows by standardized `CUSTOMER`; sum `GROSS AMT` and `PCS`; rank descending | Customer revenue and unit rankings | Focus account planning on the largest and fastest-growing accounts | Approve customer cleansing and ranking rules |
| BP-02: Product performance | Which styles/SKUs perform best? | Group by `Style` and `SKU`; sum gross amount and units; rank by both metrics | Top styles, SKUs, and high-volume products | Direct assortment and sales attention to validated leaders | Build style/SKU leaderboards |
| BP-03: Low performance | Which products have low sales? | Group by style/SKU; apply minimum coverage and activity thresholds | Low-volume and low-revenue products with data context | Review weak products for promotion or rationalization | Define low-performance thresholds |
| BP-04: Monthly sales | Which months have the strongest revenue? | Parse `DATE`, derive month, validate against `Months`, and sum gross amount | Monthly revenue ranking and trend | Time campaigns and planning around validated peaks | Approve month derivation and period coverage |
| BP-05: Size demand | Which sizes have the highest demand? | Normalize safe size variants and sum `PCS` and `GROSS AMT` | Overall and product-level size demand | Adjust assortment and replenishment planning | Approve size normalization rules |
| BP-06: Revenue concentration | Which customers drive most revenue? | Sum and rank customer revenue; calculate share and cumulative contribution | Concentration and customer dependency | Use differentiated retention and growth plans | Review concentration thresholds with management |
| BP-07: Commercial attention | Which products merit more attention? | Combine revenue, units, coverage, and trend signals in a product matrix | Priority product segments | Allocate selling and merchandising resources | Validate priority dimensions and thresholds |
| BP-08: Declining products | Which products show decline? | Compare monthly or period totals for products with sufficient coverage | Trend-direction list with limitations | Investigate weak trends and launch targeted action | Set minimum comparable periods |
| BP-09: Customer improvement | How can account performance improve? | Profile customer revenue, unit volume, product breadth, size mix, and trend | Account opportunity segments | Prioritize retention and cross-selling actions | Review opportunities with sales owners |
| BP-10: Overall growth | How can overall sales increase? | Combine customer, product, month, size, units, and revenue analyses | Prioritized growth opportunities | Execute coordinated account and product actions | Track KPI movement after action |
| BP-11: Gross reliability | Is gross amount reliable? | Convert numeric fields and compare `GROSS AMT` with `PCS × RATE` | Mismatch counts, differences, and approved exception treatment | Prevent unreliable values from distorting reports | Approve tolerance and reporting rule |
| BP-12: Data coverage | How much source data is usable? | Classify and count rows, dates, missing values, duplicates, and numeric exceptions | Transaction coverage and exclusion impact | Limit decisions to validated reportable data | Approve cleaning and publication rules |

## Detailed Problem and Solution Plans

### BP-01: Customer sales

1. **Problem:** Management cannot yet identify reliable customer rankings because the source has embedded non-sales rows and inconsistent text types.
2. **Why it occurs or needs investigation:** Section reconstruction, customer-name normalization, date validation, and gross-amount review are required before ranking.
3. **Management questions:** Who leads by sales and units? What share does each major customer contribute? Are gains concentrated in a few accounts?
4. **Required columns:** `CUSTOMER`, `GROSS AMT`, `PCS`, `DATE`
5. **Python solution:** Load cleaned data with Pandas, convert numerics, trim customer names, group by customer, and rank results.
6. **Required analysis:** Revenue, units, transaction count, average value, and revenue share per customer.
7. **Generated insights:** Top customer ranking, lower-tier accounts, concentration, and exceptions. Final rankings are not yet reported.
8. **Business decisions:** Select accounts for retention, cross-selling, and commercial follow-up.
9. **Business improvement:** Assign account owners and compare later-period performance.
10. **Next decision:** Approve the customer cleansing and valid-transaction rules.

### BP-02: Product performance

1. **Problem:** Style/SKU performance cannot be reported until malformed and summary records are removed.
2. **Why it needs investigation:** Some source values use `SHIPPING` as style/SKU, and the second section has shifted fields.
3. **Management questions:** Which products lead by revenue and units? Which products have meaningful but low activity?
4. **Required columns:** `Style`, `SKU`, `GROSS AMT`, `PCS`, `DATE`
5. **Python solution:** Aggregate gross sales and units at style and SKU levels; calculate ranks and trend metrics.
6. **Required analysis:** Revenue rank, unit rank, transaction count, period coverage, and revenue share.
7. **Generated insights:** Leading products, weak products, and products requiring coverage checks.
8. **Business decisions:** Promote successful products and investigate underused assortment.
9. **Business improvement:** Improve merchandising and account-level product selling.
10. **Next decision:** Confirm whether shipping/service entries should be excluded from product KPIs.

### BP-03: Low-performing products

1. **Problem:** Products with low observed totals may be genuinely weak or inadequately represented.
2. **Why it needs investigation:** The source can include outliers, summary rows, and uneven period coverage.
3. **Management questions:** What threshold defines low performance? Is low sales persistent or time-limited?
4. **Required columns:** `Style`, `SKU`, `GROSS AMT`, `PCS`, `DATE`
5. **Python solution:** Filter to valid products, aggregate totals, measure first/last activity, and rank after coverage checks.
6. **Required analysis:** Low-revenue and low-unit lists with period coverage and minimum activity.
7. **Generated insights:** Qualified weak products and products excluded due to insufficient observations.
8. **Business decisions:** Promotion, replacement, assortment reduction, or no action pending investigation.
9. **Business improvement:** Use evidence-based catalog rationalization.
10. **Next decision:** Approve low-performance thresholds and period-coverage minimums.

### BP-04: Monthly sales

1. **Problem:** The source includes a month text field and a date field that can contain inconsistent formats.
2. **Why it needs investigation:** The reporting month must not be derived by mixing incompatible date formats.
3. **Management questions:** Which months lead in sales? Are peaks repeatable across periods?
4. **Required columns:** `DATE`, `Months`, `GROSS AMT`
5. **Python solution:** Parse `DATE`, derive a month key, compare to `Months`, and aggregate sales.
6. **Required analysis:** Monthly gross sales, units, customer activity, and month-over-month changes where comparable.
7. **Generated insights:** Monthly trend, peak periods, and invalid or conflicting date counts.
8. **Business decisions:** Align sales campaigns and product availability.
9. **Business improvement:** Build a repeatable monthly close and campaign calendar.
10. **Next decision:** Approve parsed date as authoritative or define conflict handling.

### BP-05: Size demand

1. **Problem:** Size labels are inconsistent and not all values represent apparel sizes.
2. **Why it needs investigation:** Numeric sizes, compound labels, free-size labels, and capitalization variations can distort demand.
3. **Management questions:** Which sizes lead in unit demand? Which sizes lead for each product?
4. **Required columns:** `Size`, `PCS`, `GROSS AMT`, `Style`, `SKU`
5. **Python solution:** Trim strings, map only approved variants, and aggregate units and gross sales.
6. **Required analysis:** Size distribution overall and by style/SKU.
7. **Generated insights:** Normalized size rankings and unmapped variants.
8. **Business decisions:** Adjust assortment and production mix.
9. **Business improvement:** Standardize size capture and replenishment rules.
10. **Next decision:** Approve a size mapping table and treatment for compound labels.

### BP-06: Revenue concentration

1. **Problem:** Management cannot safely assess account concentration until valid customer sales are established.
2. **Why it needs investigation:** Duplicates, summaries, missing customers, and service rows can overstate or distort concentration.
3. **Management questions:** What share comes from the top 10 accounts? How concentrated is the customer base?
4. **Required columns:** `CUSTOMER`, `GROSS AMT`
5. **Python solution:** Aggregate customer revenue and calculate share and cumulative share.
6. **Required analysis:** Top-N share and customer tier concentration.
7. **Generated insights:** Revenue concentration percentages and exception impact.
8. **Business decisions:** Diversify acquisition or protect critical accounts.
9. **Business improvement:** Balance retention and new-account development.
10. **Next decision:** Approve concentration bands and account tiers.

### BP-07: Commercial attention

1. **Problem:** Products and accounts compete for limited sales attention without a consistent priority method.
2. **Why it needs investigation:** Revenue alone may not identify growth or trend potential.
3. **Management questions:** Which products combine meaningful sales with sufficient coverage?
4. **Required columns:** `Style`, `SKU`, `CUSTOMER`, `GROSS AMT`, `PCS`, `DATE`
5. **Python solution:** Build an analytical matrix using total sales, units, period coverage, and comparable trend.
6. **Required analysis:** Revenue-unit matrix and product/customer opportunity groups.
7. **Generated insights:** Priority, maintain, investigate, and de-prioritize segments.
8. **Business decisions:** Allocate sales calls, marketing, and merchandising resources.
9. **Business improvement:** Review priority lists monthly.
10. **Next decision:** Approve scoring weights and operating thresholds.

### BP-08: Declining products

1. **Problem:** Declines cannot be inferred from partial or noncomparable periods.
2. **Why it needs investigation:** The available date coverage and source block structure remain to be validated.
3. **Management questions:** Which products decline between comparable periods?
4. **Required columns:** `Style`, `SKU`, `GROSS AMT`, `PCS`, `DATE`
5. **Python solution:** Create monthly pivot tables, require minimum observations, and calculate period-over-period change.
6. **Required analysis:** Trend, absolute change, percentage change, and coverage quality.
7. **Generated insights:** Qualified improvement/decline flags and insufficient-history labels.
8. **Business decisions:** Investigate decline, change pricing or promotion, or replace products.
9. **Business improvement:** Establish regular product trend reviews.
10. **Next decision:** Set the minimum comparable history and change threshold.

### BP-09: Customer improvement

1. **Problem:** Sales teams lack a consistent basis for targeting customer growth actions.
2. **Why it needs investigation:** Customer, product breadth, size mix, and trend require one validated dataset.
3. **Management questions:** Which accounts have narrow assortments or weak trends?
4. **Required columns:** `CUSTOMER`, `GROSS AMT`, `PCS`, `Style`, `SKU`, `Size`, `DATE`
5. **Python solution:** Aggregate account metrics, count active styles/SKUs, calculate size mix, and compare periods.
6. **Required analysis:** Account value, breadth, volume, trend, and product mix.
7. **Generated insights:** Account opportunities, weak accounts, and cross-selling candidates.
8. **Business decisions:** Assign focused retention and cross-selling actions.
9. **Business improvement:** Maintain account-level scorecards.
10. **Next decision:** Approve account segmentation criteria.

### BP-10: Overall sales growth

1. **Problem:** Growth actions require a synthesis of customer, product, size, and time patterns.
2. **Why it needs investigation:** Individual rankings cannot establish causality or predict demand.
3. **Management questions:** Which validated combinations offer the strongest opportunity?
4. **Required columns:** `CUSTOMER`, `Style`, `SKU`, `Size`, `PCS`, `GROSS AMT`, `DATE`
5. **Python solution:** Integrate validated aggregates and create an evidence-based priority report.
6. **Required analysis:** Opportunity matrix, concentration, demand, and trend.
7. **Generated insights:** Highest-priority account, product, size, and timing actions.
8. **Business decisions:** Allocate resources and launch controlled sales initiatives.
9. **Business improvement:** Track sales changes after actions and refine priorities.
10. **Next decision:** Approve growth initiatives and KPI tracking.

### BP-11: Gross amount reliability

1. **Problem:** Source gross amount is one of the key sales measures but has not been reconciled.
2. **Why it needs investigation:** Initial profiling found text types, extreme values, and potential rounding differences.
3. **Management questions:** Does gross equal pieces multiplied by rate? Which differences are material?
4. **Required columns:** `PCS`, `RATE`, `GROSS AMT`
5. **Python solution:** Convert values safely, calculate expected amount, difference, and mismatch category.
6. **Required analysis:** Reconciliation count, absolute and percentage mismatch, and top exceptions.
7. **Generated insights:** A data-quality exception report; final mismatch count requires cleaning.
8. **Business decisions:** Approve gross source or recalculated gross for reporting.
9. **Business improvement:** Introduce source validation and exception review.
10. **Next decision:** Approve mismatch tolerance and correction ownership.

### BP-12: Data coverage

1. **Problem:** The source contains records that are not transactionally comparable.
2. **Why it needs investigation:** Sales, summary, stock, headers, malformed rows, and a possible second section are mixed.
3. **Management questions:** How much of the source can be used for reporting? What is excluded?
4. **Required columns:** all 10 source columns
5. **Python solution:** Classify every row, generate source-to-output counts, and preserve the original dataset.
6. **Required analysis:** Missing values, duplicate rates, malformed dates/numbers, section counts, and excluded sales impact.
7. **Generated insights:** A complete source coverage statement and reconciled output count.
8. **Business decisions:** Approve or reject processed data for management reporting.
9. **Business improvement:** Establish validated source exports and a repeatable pipeline.
10. **Next decision:** Sign off on the cleaning specification before implementation.
