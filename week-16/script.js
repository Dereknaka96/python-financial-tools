const button = document.getElementById("calculate-button");

button.addEventListener("click", function () {
    const revenue = Number(document.getElementById("revenue").value);
    const costs = Number(document.getElementById("costs").value);

    const ebitda = revenue - costs;
    const margin = ebitda / revenue;

    if (revenue === 0) {
        document.getElementById("result").textContent = 
        `EBITDA: ${ebitda} | Margin: N/A`;
    } else {
        document.getElementById("result").textContent = 
        `EBITDA: ${ebitda} | Margin: ${(margin * 100).toFixed(1)}%`;
    }
})