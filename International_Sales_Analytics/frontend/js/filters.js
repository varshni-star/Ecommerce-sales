const MISSING_VALUE = "__missing__";

const FILTERS = {
  CUSTOMER: "customer-filter",
  STYLE: "style-filter",
  SKU: "sku-filter",
  SIZE: "size-filter",
};

function optionValue(value) {
  return value == null || value === "" ? MISSING_VALUE : String(value);
}

function optionLabel(value, field) {
  if (value === MISSING_VALUE) return field === "SIZE" ? "Not recorded" : "Not available";
  return value;
}

export function populateFilters(records) {
  for (const [field, elementId] of Object.entries(FILTERS)) {
    const select = document.getElementById(elementId);
    const values = new Set(records.map((record) => optionValue(record[field])));
    const sortedValues = [...values].sort((a, b) => {
      if (a === MISSING_VALUE) return 1;
      if (b === MISSING_VALUE) return -1;
      return a.localeCompare(b);
    });

    for (const value of sortedValues) {
      const option = document.createElement("option");
      option.value = value;
      option.textContent = optionLabel(value, field);
      select.append(option);
    }
  }
}

export function readFilters() {
  return {
    fromDate: document.getElementById("from-date").value,
    toDate: document.getElementById("to-date").value,
    CUSTOMER: document.getElementById(FILTERS.CUSTOMER).value,
    STYLE: document.getElementById(FILTERS.STYLE).value,
    SKU: document.getElementById(FILTERS.SKU).value,
    SIZE: document.getElementById(FILTERS.SIZE).value,
  };
}

export function applyFilters(records, filters) {
  return records.filter((record) => {
    const recordDate = String(record.DATE).slice(0, 10);
    if (filters.fromDate && recordDate < filters.fromDate) return false;
    if (filters.toDate && recordDate > filters.toDate) return false;

    for (const field of Object.keys(FILTERS)) {
      const selected = filters[field];
      if (selected === "all") continue;
      if (optionValue(record[field]) !== selected) return false;
    }
    return true;
  });
}

export function resetFilters() {
  document.getElementById("from-date").value = "";
  document.getElementById("to-date").value = "";
  for (const elementId of Object.values(FILTERS)) {
    document.getElementById(elementId).value = "all";
  }
}
