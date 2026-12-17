const subsidiaries = [
    { city: "Madrid", revenue: 2000, ebitda: 300, debt: 600, share: 0.5 },
    { city: "Barcelona", revenue: 1000, ebitda: 150, debt: 600, share: 0.25 },
    { city: "Valencia", revenue: 500, ebitda: 100, debt: 100, share: 0.125 },
    { city: "Sevilla", revenue: 500, ebitda: -50, debt: 300, share: 0.125 },
    { city: "Bilbao", revenue: 800, ebitda: 160, debt: 200, share: 0.1 }
];

const container = document.getElementById("cards");

for (const sub of subsidiaries) {
    const isRisky = sub.share >= 0.4
        || (sub.ebitda > 0 && sub.debt / sub.ebitda > 3)
        || (sub.ebitda <= 0 && sub.debt > 0);

    const riskClass = isRisky ? "red-flag" : "healthy";

    container.innerHTML += `
        <article class="card ${riskClass}">
            <h3>${sub.city}</h3>
            <p>Revenue: ${sub.revenue}</p>
            <p>EBITDA: ${sub.ebitda}</p>
        </article>`;
}