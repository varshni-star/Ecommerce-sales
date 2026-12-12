# Frontend Function Documentation

The dashboard modules are ES modules loaded by `frontend/index.html`. They require the page's documented element IDs, the backend-generated `outputs/exports/dashboard_data.json`, and Chart.js 4.x.

## `frontend/js/filters.js`

### Constants

- `MISSING_VALUE`: filter sentinel (`"__missing__"`) used to distinguish blank values from the `"all"` option.
- `FILTERS`: maps `CUSTOMER`, `STYLE`, `SKU`, and `SIZE` to their corresponding select element IDs.

### `optionValue(value)`

- **Purpose:** Convert a nullable dimension into a stable filter option value.
- **Inputs:** Any source dimension value.
- **Output:** `"__missing__"` for null/empty values; otherwise a string.
- **Processing:** Uses the sentinel for missing values and `String(value)` for populated values.
- **Dependencies:** `MISSING_VALUE`.
- **Example:** `optionValue(null)` returns `"__missing__"`.

### `optionLabel(value, field)`

- **Purpose:** Show a readable label for the missing-value sentinel.
- **Inputs:** Option value and source field name.
- **Output:** `"Not recorded"` for missing SIZE; `"Not available"` for other missing fields; otherwise the original label.
- **Processing:** Resolves the sentinel for display without changing row data.
- **Dependencies:** `MISSING_VALUE`.
- **Example:** `optionLabel("__missing__", "SIZE")` returns `"Not recorded"`.

### `populateFilters(records)`

- **Purpose:** Populate customer, style, SKU, and size selects from loaded backend rows.
- **Inputs:** `records: Array<Object>` from dashboard JSON.
- **Output:** `undefined`; appends sorted options to the page selects.
- **Processing:** Builds unique values for each configured field, sorts missing last, creates `<option>` elements, and uses `optionLabel` for display.
- **Dependencies:** `FILTERS`, `optionValue`, `optionLabel`, DOM elements in `index.html`.
- **Example:** `populateFilters(allRecords)`.

### `readFilters()`

- **Purpose:** Read current date and dimension filter selections.
- **Inputs:** None.
- **Output:** Object with `fromDate`, `toDate`, `CUSTOMER`, `STYLE`, `SKU`, and `SIZE` properties.
- **Processing:** Reads input values from the date controls and select elements.
- **Dependencies:** DOM elements `from-date`, `to-date`, and IDs in `FILTERS`.
- **Example:** `const filters = readFilters();`.

### `applyFilters(records, filters)`

- **Purpose:** Return rows matching all active filters.
- **Inputs:** Backend row array; filter object returned by `readFilters`.
- **Output:** New filtered array; input array is not mutated.
- **Processing:** Compares ISO date strings to inclusive date bounds, then applies each selected customer/style/SKU/size value. Missing values use the sentinel comparison.
- **Dependencies:** `FILTERS`, `optionValue`.
- **Example:** `const visible = applyFilters(allRecords, readFilters());`.

### `resetFilters()`

- **Purpose:** Clear all date and dimension constraints.
- **Inputs:** None.
- **Output:** `undefined`; updates the page controls.
- **Processing:** Clears both date inputs and selects `"all"` in each dimension filter.
- **Dependencies:** DOM elements used by `readFilters`.
- **Example:** `resetFilters(); render(allRecords);`.

## `frontend/js/charts.js`

### Constants

- `chartInstances`: `Map` of canvas IDs to Chart.js instances, enabling replacement without leaking old charts.
- `PALETTE`: reusable chart color sequence.

### `groupSum(records, key, valueKey)`

- **Purpose:** Aggregate a numeric field by a dimension for chart display.
- **Inputs:** Row array, grouping field name, and numeric measure field name.
- **Output:** Array of `[label, total]` pairs.
- **Processing:** Uses `"Not recorded"` for empty labels and adds numeric values with a zero fallback.
- **Dependencies:** JavaScript `Map`, numeric conversion.
- **Example:** `groupSum(records, "MONTH", "GROSS_AMT")`.

### `replaceChart(canvasId, config)`

- **Purpose:** Replace the Chart.js instance associated with a canvas.
- **Inputs:** Canvas DOM ID and Chart.js configuration object.
- **Output:** `undefined`; stores the newly created chart in `chartInstances`.
- **Processing:** Destroys the previous instance when present, constructs a new `Chart`, and saves it.
- **Dependencies:** Chart.js global, DOM canvas, `chartInstances`.
- **Example:** `replaceChart("monthly-chart", { type: "line", data, options });`.

### `commonOptions(horizontal = false)`

- **Purpose:** Provide shared responsive Chart.js layout, tooltip, and axis styling.
- **Inputs:** Optional Boolean indicating horizontal bars.
- **Output:** Chart.js options object.
- **Processing:** Sets responsive sizing, index axis, tooltips, grid lines, and tick styles.
- **Dependencies:** Chart.js configuration conventions.
- **Example:** `const options = commonOptions(true);`.

### `topEntries(entries, limit = 10)`

- **Purpose:** Select chart leaders while reversing order for horizontal-bar presentation.
- **Inputs:** Array of `[label, value]` pairs; optional maximum count.
- **Output:** Sorted, limited, reversed array of pairs.
- **Processing:** Sorts descending by numeric value, slices to `limit`, and reverses the selected subset.
- **Dependencies:** JavaScript `Array.sort`, `slice`, and `reverse`.
- **Example:** `const leaders = topEntries(groupSum(records, "STYLE", "GROSS_AMT"), 10);`.

### `chartColors(count)`

- **Purpose:** Produce one palette color per displayed category.
- **Inputs:** Number of categories.
- **Output:** Array of color strings, repeating `PALETTE` as needed.
- **Processing:** Maps category indices to palette positions with modulo.
- **Dependencies:** `PALETTE`.
- **Example:** `chartColors(4)`.

### `renderCharts(records)`

- **Purpose:** Render/re-render all seven dashboard charts from the currently filtered rows.
- **Inputs:** Filtered row array.
- **Output:** `undefined`; creates/updates Chart.js instances.
- **Processing:** Groups monthly gross/PCS, customers, styles, recorded SKUs, customer contribution, and recorded size demand; excludes `IS_SERVICE_LINE` rows from product-oriented charts and rows without a SKU from the SKU ranking; delegates chart lifecycle to `replaceChart`.
- **Dependencies:** Chart.js, DOM canvas IDs, `groupSum`, `topEntries`, `chartColors`, `commonOptions`.
- **Example:** `renderCharts(visibleRecords)`.

## `frontend/js/dashboard.js`

### Constants and state

- `DATA_URL`: relative URL of backend-produced `dashboard_data.json`.
- `numberFormat`: locale-aware number formatter with up to two decimals.
- `allRecords`: complete loaded backend rows.
- `visibleRecords`: most recently rendered filtered rows; used by CSV download.

### `showError(message)`

- **Purpose:** Present a dashboard loading/rendering error in the visible error banner.
- **Inputs:** Human-readable message string.
- **Output:** `undefined`; reveals the banner.
- **Processing:** Sets banner text and clears its hidden state.
- **Dependencies:** `error-banner` element.
- **Example:** `showError("Dashboard data could not be loaded.");`.

### `updateMetrics(records)`

- **Purpose:** Recalculate the five KPI cards from selected rows.
- **Inputs:** Current row array.
- **Output:** `undefined`; updates page text.
- **Processing:** Sums source gross and product PCS; counts unique customers and non-service styles; computes PCS-weighted RATE excluding service rows.
- **Dependencies:** `numberFormat`, DOM KPI IDs, source payload fields.
- **Example:** `updateMetrics(visibleRecords)`.

### `updateCoverage(records)`

- **Purpose:** Show selected date coverage and data completeness counts.
- **Inputs:** Current row array.
- **Output:** `undefined`; updates period and row summary text.
- **Processing:** Sorts ISO dates and counts missing SKU, missing size, and service rows.
- **Dependencies:** `numberFormat`, `data-period` and `row-summary` elements.
- **Example:** `updateCoverage(visibleRecords)`.

### `render(records)`

- **Purpose:** Coordinate visible dashboard updates for the current selection.
- **Inputs:** Row array to display.
- **Output:** `undefined`; sets `visibleRecords`, refreshes KPIs/coverage, and renders charts.
- **Processing:** Calls `updateMetrics`, `updateCoverage`, and `renderCharts` with the same records.
- **Dependencies:** Dashboard helpers and chart module.
- **Example:** `render(applyFilters(allRecords, readFilters()))`.

### `downloadCsv(records)`

- **Purpose:** Download the currently selected transaction rows as CSV.
- **Inputs:** Row array to export.
- **Output:** `undefined`; triggers browser download named with the current UTC date.
- **Processing:** Selects the declared CSV columns, escapes quotes, creates a Blob/object URL, clicks a temporary anchor, then revokes the URL.
- **Dependencies:** Browser `Blob`, `URL`, DOM, `Date`.
- **Example:** `downloadCsv(visibleRecords)`.

### `initialize()`

- **Purpose:** Load dashboard data and wire the controls.
- **Inputs:** None.
- **Output:** Promise resolving to `undefined`; successful setup renders the initial view and registers event listeners.
- **Processing:** Fetches JSON; validates HTTP response, array payload, and Chart.js availability; populates filters; renders rows; wires filter changes, reset, and download. Failures are caught and presented with `showError`.
- **Dependencies:** Fetch API, `DATA_URL`, `Chart`, `populateFilters`, `render`, filter helpers, DOM IDs.
- **Example:** Invoked once by the module with `initialize();`.
