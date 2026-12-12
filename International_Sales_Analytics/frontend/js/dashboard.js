import { renderCharts } from "./charts.js";
import { applyFilters, populateFilters, readFilters, resetFilters } from "./filters.js";

const DATA_URL = "../outputs/exports/dashboard_data.json";
const numberFormat = new Intl.NumberFormat(undefined, { maximumFractionDigits: 2 });
let allRecords = [];
let visibleRecords = [];

function showError(message) {
  const banner = document.getElementById("error-banner");
  banner.textContent = message;
  banner.hidden = false;
}

function updateMetrics(records) {
  const grossSales = records.reduce((sum, record) => sum + Number(record.GROSS_AMT || 0), 0);
  const units = records.reduce((sum, record) => sum + Number(record.PRODUCT_PCS || 0), 0);
  const customers = new Set(records.map((record) => record.CUSTOMER).filter(Boolean));
  const styles = new Set(
    records
      .filter((record) => !record.IS_SERVICE_LINE)
      .map((record) => record.STYLE)
      .filter(Boolean),
  );
  const productUnits = records.reduce((sum, record) => sum + Number(record.PRODUCT_PCS || 0), 0);
  const rateTotal = records.reduce(
    (sum, record) => sum + (record.IS_SERVICE_LINE ? 0 : Number(record.RATE || 0) * Number(record.PCS || 0)),
    0,
  );
  const averageRate = productUnits ? rateTotal / productUnits : 0;

  document.getElementById("gross-sales").textContent = numberFormat.format(grossSales);
  document.getElementById("units-sold").textContent = numberFormat.format(units);
  document.getElementById("customer-count").textContent = numberFormat.format(customers.size);
  document.getElementById("style-count").textContent = numberFormat.format(styles.size);
  document.getElementById("average-rate").textContent = numberFormat.format(averageRate);
}

function updateCoverage(records) {
  const dates = records.map((record) => String(record.DATE).slice(0, 10)).sort();
  const period = dates.length
    ? `${dates[0]} — ${dates[dates.length - 1]}`
    : "No dates in selection";
  const missingSku = records.filter((record) => !record.SKU).length;
  const missingSize = records.filter((record) => !record.SIZE).length;
  const serviceRows = records.filter((record) => record.IS_SERVICE_LINE).length;

  document.getElementById("data-period").textContent = period;
  document.getElementById("row-summary").textContent =
    `${numberFormat.format(records.length)} rows · ${numberFormat.format(missingSku)} missing SKU · ` +
    `${numberFormat.format(missingSize)} without recorded size · ${numberFormat.format(serviceRows)} service lines`;
}

function render(records) {
  visibleRecords = records;
  updateMetrics(records);
  updateCoverage(records);
  renderCharts(records);
}

function downloadCsv(records) {
  const columns = [
    "DATE",
    "CUSTOMER",
    "STYLE",
    "SKU",
    "SIZE",
    "PCS",
    "RATE",
    "GROSS_AMT",
    "IS_SERVICE_LINE",
  ];
  const escapeCell = (value) => `"${String(value ?? "").replaceAll('"', '""')}"`;
  const content = [
    columns.map(escapeCell).join(","),
    ...records.map((record) => columns.map((column) => escapeCell(record[column])).join(",")),
  ].join("\r\n");
  const file = new Blob([content], { type: "text/csv;charset=utf-8" });
  const url = URL.createObjectURL(file);
  const link = document.createElement("a");
  link.href = url;
  link.download = `international_sales_${new Date().toISOString().slice(0, 10)}.csv`;
  link.click();
  window.setTimeout(() => URL.revokeObjectURL(url), 0);
}

async function initialize() {
  try {
    const response = await fetch(DATA_URL);
    if (!response.ok) {
      throw new Error(`Could not load dashboard data (${response.status} ${response.statusText}).`);
    }
    allRecords = await response.json();
    if (!Array.isArray(allRecords)) {
      throw new Error("Dashboard data must be a JSON array.");
    }
    if (typeof Chart === "undefined") {
      throw new Error("Chart.js did not load. Check the browser connection and reload.");
    }
    populateFilters(allRecords);
    render(allRecords);

    for (const id of [
      "from-date",
      "to-date",
      "customer-filter",
      "style-filter",
      "sku-filter",
      "size-filter",
    ]) {
      document.getElementById(id).addEventListener("change", () => {
        render(applyFilters(allRecords, readFilters()));
      });
    }
    document.getElementById("reset-filters").addEventListener("click", () => {
      resetFilters();
      render(allRecords);
    });
    document.getElementById("download-report").addEventListener("click", () => {
      downloadCsv(visibleRecords);
    });
  } catch (error) {
    showError(`${error.message} Start the local server from the project root and open /frontend/.`);
  }
}

initialize();
