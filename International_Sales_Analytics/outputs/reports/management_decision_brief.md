# International Sales: Management Decision Brief

## Decision standard

- **Data-backed** means a descriptive value computed from the current processed dataset.
- **Recommended business action** is a proposal, not a proven causal improvement.
- **Additional information / approval required** lists dependencies that prevent a stronger claim.
- Gross amounts have no currency label; PCS excludes only rows labelled `SHIPPING`. Other ambiguous lines, including `TAG PRINTING`, remain until classified.
- No profit, inventory availability, country performance, payment behavior, or forecast is asserted.

### 1. Which products should receive more attention?

- **Data-backed:** SET268 leads style gross amount at 370,188.00; TAG PRINTING leads recorded non-SHIPPING PCS at 1,000. TAG PRINTING accounts for the highest PCS style group in one row and needs classification review.
- **Recommended business action:** Prioritize a merchandising/account review of high-gross styles (starting with SET268 in this dataset); validate product status, availability, and the TAG PRINTING line before changing buys.
- **Additional information / approval required:** Active catalog status, margin, current stock, sell-through, and product lifecycle are required for assortment investment decisions.

### 2. Which customers should the business focus on?

- **Data-backed:** MULBERRIES BOUTIQUE is largest at 4,030,145.50 (12.22%); top ten account for 39.39% of observed gross amount.
- **Recommended business action:** Have account owners review retention and cross-sell plans for the leading accounts while setting a broader development plan.
- **Additional information / approval required:** Margin, service cost, payment history, customer status, and retention/churn history are absent.

### 3. Which products need sales improvement?

- **Data-backed:** The lowest ten observed styles include btm008, pJNE2100, pJNE3404; the lowest is 350.00 gross amount over 1 row(s).
- **Recommended business action:** Investigate the low-activity list with merchandising; do not discontinue or discount based on ranking alone.
- **Additional information / approval required:** Catalog exposure dates, product availability, promotion history, margin, and an agreed low-performance threshold are needed.

### 4. How can monthly sales be increased?

- **Data-backed:** 2021-10 is the highest observed month at 6,254,536.00; 2022-05 is partial through May 11, 2022 in the source.
- **Recommended business action:** Review what campaigns, customer orders, and product availability coincided with the October 2021 and February 2022 peaks; test any campaign or account actions and compare against complete periods.
- **Additional information / approval required:** Campaign, price, order, stock, and multi-year calendar data are needed to attribute peaks or forecast uplift.

### 5. How can customer retention be improved?

- **Data-backed:** The largest customer represents 12.22% of gross amount; the top ten represent 39.39%.
- **Recommended business action:** Schedule account-owner reviews for major contributors and track repeat purchase intervals using a future order-level dataset.
- **Additional information / approval required:** Customer contact, order IDs, service issues, tenure, cancellations, and retention outcomes are not present.

### 6. How should inventory planning be approached?

- **Data-backed:** Size L leads among recorded sizes at 4,734 PCS; 17,756 normalized rows have no size. TAG PRINTING leads style PCS at 1,000 across 1 row(s).
- **Recommended business action:** Use historical demand only as a review input. Reconcile SKU/style labels, current stock, lead times, and size completeness before setting reorder quantities.
- **Additional information / approval required:** Current inventory snapshot date, stock status, supplier lead time, open purchase orders, returns, and full size data are required.

### 7. What additional data should the company collect?

- **Data-backed:** Existing fields omit currency, cost, orders, region, channel, discount, returns, and sales ownership.
- **Recommended business action:** Add authoritative order/invoice ID, currency, unit cost, transaction status, return quantity, destination country, channel, discounts, normalized product category, sales owner, and timestamped inventory snapshots.
- **Additional information / approval required:** Confirm source-system ownership, definitions, and privacy/access rules for each new field.

### 8. What future business opportunities exist?

- **Data-backed:** The current extract enables customer and product rankings; gross amount totals 32,981,637.19, but there is no profit or currency field.
- **Recommended business action:** Once data gaps are closed, evaluate margin-led assortment, inventory-aware replenishment, customer-product cross-sell, geography, and campaign effectiveness.
- **Additional information / approval required:** Profitability, geography, order, promotion, and inventory data are required before quantifying these opportunities.

### 9. What should management decide immediately?

- **Data-backed:** 508 SHIPPING rows are in gross-sales totals; there are 24,356 duplicate candidates, and 15,440 gross comparisons are flagged for technical review. These are review counts, not confirmed errors.
- **Recommended business action:** Approve service-line treatment, gross amount reconciliation tolerance, second-layout mapping, ambiguous item classification, and an authoritative duplicate key before baselining KPIs.
- **Additional information / approval required:** Sales, finance, and data owners must sign off on the data definitions and source-system corrections.

### 10. What is the next three-month business strategy?

- **Data-backed:** Historical leaders and data-quality flags provide a baseline; they do not prove future growth or causal impacts.
- **Recommended business action:** Month 1: approve metric rules, resolve data definitions, and validate customer/product leaders. Month 2: pilot account retention/cross-sell and merchandising reviews for selected validated leaders. Month 3: compare complete-period gross amount, non-SHIPPING PCS, and approved account-activity metrics against the baseline; use repeat-purchase measures only after order IDs and definitions are available, and continue only evidence-supported actions.
- **Additional information / approval required:** Agree owners, target accounts/styles, action logs, a complete-period comparison window, and follow-up data capture before launch.
