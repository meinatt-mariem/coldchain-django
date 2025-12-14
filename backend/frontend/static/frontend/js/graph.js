let chartInstance = null;

function toLabel(iso) {
  try {
    const d = new Date(iso);
    return d.toLocaleString();
  } catch {
    return iso;
  }
}

// هذا كيتسنى API كيرجع لائحة measurements فيها dt/temp/hum
async function fetchMeasurements(days) {
  // إذا عندك endpoint مختلف بدليه هنا
  // مثال: /api/measurements/?days=30
  const res = await fetch(`/api/measurements/?days=${days}`);
  if (!res.ok) throw new Error("API error " + res.status);
  return await res.json();
}

function buildChart(labels, temps, hums) {
  const ctx = document.getElementById("chart");

  if (chartInstance) chartInstance.destroy();

  chartInstance = new Chart(ctx, {
    type: "line",
    data: {
      labels,
      datasets: [
        { label: "Temp (°C)", data: temps, tension: 0.25 },
        { label: "Hum (%)", data: hums, tension: 0.25 },
      ],
    },
    options: {
      responsive: true,
      plugins: { legend: { display: true } },
      scales: {
        x: { ticks: { maxTicksLimit: 8 } },
      },
    },
  });
}

async function refresh() {
  const days = document.getElementById("daysSelect").value;
  const status = document.getElementById("status");
  const csvLink = document.getElementById("csvLink");

  status.textContent = "Chargement...";
  csvLink.href = `/graph/csv/?days=${days}`;

  try {
    const data = await fetchMeasurements(days);

    // نتوقع data = [{dt, temp, hum}, ...]
    const labels = data.map(x => toLabel(x.dt));
    const temps = data.map(x => x.temp);
    const hums  = data.map(x => x.hum);

    buildChart(labels, temps, hums);
    status.textContent = "OK ✅";
  } catch (e) {
    status.textContent = "Erreur: " + e.message;
  }
}

document.getElementById("refreshBtn").addEventListener("click", refresh);
document.getElementById("daysSelect").addEventListener("change", refresh);
refresh();
