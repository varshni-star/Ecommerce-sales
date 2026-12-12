const chartInstances = new Map();
const PALETTE = ["#7658e8", "#4386ee", "#2eae86", "#eaa44f", "#e56e83", "#4db2c5", "#9d75df", "#91b954"];

function groupSum(records, key, valueKey) {
  const grouped = new Map();
  for (const record of records) {
    const label = record[key] || "Not recorded";
    grouped.set(label, (grouped.get(label) || 0) + Number(record[valueKey] || 0));
  }
  return [...grouped.entries()];
}

function replaceChart(canvasId, config) {
  const existing = chartInstances.get(canvasId);
  if (existing) existing.destroy();
  const chart = new Chart(document.getElementById(canvasId), config);
  chartInstances.set(canvasId, chart);
}

function commonOptions(horizontal = false) {
  return {
    responsive: true,
    maintainAspectRatio: false,
    indexAxis: horizontal ? "y" : "x",
    plugins: {
      legend: { display: false },
      tooltip: {
        backgroundColor: "#17233c",
        padding: 10,
        callbacks: { label: (context) => ` ${Number(context.raw).toLocaleString()}` },
      },
    },
    scales: {
      x: {
        grid: { display: !horizontal, color: "#f0f2f7" },
        ticks: { color: "#8791a5", font: { family: "DM Sans", size: 9 }, maxRotation: 0 },
        border: { display: false },
      },
      y: {
        grid: { display: horizontal, color: "#f0f2f7" },
        ticks: { color: "#8791a5", font: { family: "DM Sans", size: 9 } },
        border: { display: false },
      },
    },
  };
}

function topEntries(entries, limit = 10) {
  return entries.sort((a, b) => b[1] - a[1]).slice(0, limit).reverse();
}

function chartColors(count) {
  return Array.from({length: count}, (_, index) => PALETTE[index % PALETTE.length]);
}

export function renderCharts(records) {
  const monthly = groupSum(records, "MONTH", "GROSS_AMT").sort((a, b) => a[0].localeCompare(b[0]));
  const monthlyUnits = groupSum(records, "MONTH", "PRODUCT_PCS").sort((a, b) => a[0].localeCompare(b[0]));
  replaceChart("monthly-chart", {
    type: "line",
    data: {
      labels: monthly.map(([month]) => month),
      datasets: [{
        data: monthly.map(([, value]) => value),
        borderColor: "#7658e8",
        backgroundColor: "rgba(118, 88, 232, .11)",
        fill: true,
        tension: .32,
        pointRadius: 3,
        pointHoverRadius: 5,
        pointBackgroundColor: "#fff",
        pointBorderWidth: 2,
      }],
    },
    options: {
      ...commonOptions(),
      scales: {
        ...commonOptions().scales,
        y: {
          ...commonOptions().scales.y,
          ticks: {
            ...commonOptions().scales.y.ticks,
            callback: (value) => Number(value).toLocaleString(),
          },
        },
      },
    },
  });

  const customers = topEntries(groupSum(records, "CUSTOMER", "GROSS_AMT"));
  replaceChart("customer-chart", {
    type: "bar",
    data: {
      labels: customers.map(([label]) => label),
      datasets: [{ data: customers.map(([, value]) => value), backgroundColor: chartColors(customers.length), borderRadius: 4, barThickness: 13 }],
    },
    options: {
      ...commonOptions(true),
      scales: {
        ...commonOptions(true).scales,
        x: {
          ...commonOptions(true).scales.x,
          ticks: { ...commonOptions(true).scales.x.ticks, callback: (value) => Number(value).toLocaleString() },
        },
      },
    },
  });

  const productRecords = records.filter((record) => !record.IS_SERVICE_LINE);
  const styles = topEntries(groupSum(productRecords, "STYLE", "GROSS_AMT"));
  replaceChart("style-chart", {
    type: "bar",
    data: {
      labels: styles.map(([label]) => label),
      datasets: [{ data: styles.map(([, value]) => value), backgroundColor: chartColors(styles.length), borderRadius: 4, barThickness: 13 }],
    },
    options: {
      ...commonOptions(true),
      scales: {
        ...commonOptions(true).scales,
        x: {
          ...commonOptions(true).scales.x,
          ticks: { ...commonOptions(true).scales.x.ticks, callback: (value) => Number(value).toLocaleString() },
        },
      },
    },
  });

  const skus = topEntries(groupSum(
    productRecords.filter((record) => record.SKU != null && record.SKU !== ""),
    "SKU",
    "GROSS_AMT",
  ));
  replaceChart("sku-chart", {
    type: "bar",
    data: {
      labels: skus.map(([label]) => label),
      datasets: [{ data: skus.map(([, value]) => value), backgroundColor: chartColors(skus.length), borderRadius: 4, barThickness: 13 }],
    },
    options: {
      ...commonOptions(true),
      scales: {
        ...commonOptions(true).scales,
        x: {
          ...commonOptions(true).scales.x,
          ticks: { ...commonOptions(true).scales.x.ticks, callback: (value) => Number(value).toLocaleString() },
        },
      },
    },
  });

  const customerTotals = groupSum(records, "CUSTOMER", "GROSS_AMT")
    .sort((a, b) => b[1] - a[1]);
  const contributionTop = customerTotals.slice(0, 10);
  const otherContribution = customerTotals
    .slice(10)
    .reduce((sum, [, value]) => sum + value, 0);
  const contributionLabels = contributionTop.map(([label]) => label);
  const contributionValues = contributionTop.map(([, value]) => value);
  if (otherContribution > 0) {
    contributionLabels.push("Other customers");
    contributionValues.push(otherContribution);
  }
  replaceChart("contribution-chart", {
    type: "doughnut",
    data: {
      labels: contributionLabels,
      datasets: [{
        data: contributionValues,
        backgroundColor: chartColors(contributionValues.length),
        borderColor: "#ffffff",
        borderWidth: 2,
      }],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      cutout: "62%",
      plugins: {
        legend: {
          display: true,
          position: "bottom",
          labels: { color: "#748099", boxWidth: 9, boxHeight: 9, padding: 9, font: { family: "DM Sans", size: 8 } },
        },
        tooltip: {
          backgroundColor: "#17233c",
          callbacks: { label: (context) => ` ${Number(context.raw).toLocaleString()}` },
        },
      },
    },
  });

  const sizes = topEntries(groupSum(productRecords, "SIZE", "PRODUCT_PCS"), 10);
  replaceChart("size-chart", {
    type: "bar",
    data: {
      labels: sizes.map(([label]) => label),
      datasets: [{ data: sizes.map(([, value]) => value), backgroundColor: chartColors(sizes.length), borderRadius: 4, barThickness: 13 }],
    },
    options: commonOptions(true),
  });

  replaceChart("monthly-quantity-chart", {
    type: "line",
    data: {
      labels: monthlyUnits.map(([month]) => month),
      datasets: [{
        data: monthlyUnits.map(([, value]) => value),
        borderColor: "#2eae86",
        backgroundColor: "rgba(46, 174, 134, .12)",
        fill: true,
        tension: .32,
        pointRadius: 3,
      }],
    },
    options: commonOptions(),
  });
}
