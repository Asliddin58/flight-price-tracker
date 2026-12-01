async function loadTrend() {
    const response = await fetch("/api/price-trend");
    const data = await response.json();

    const labels =  data.map(item => item.day);
    const prices =  data.map(item => item.cheapest);

    new Chart(document.getElementById("trendChart"), {
        type: "line",
        data: {
            labels: labels,
            datasets: [{ label: "Cheapest price ($)", data: prices }]
        }
    });
}

loadTrend();