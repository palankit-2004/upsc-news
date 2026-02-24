async function loadNews() {

    const today = new Date().toISOString().split("T")[0];
    const response = await fetch(`../data/${today}.json`);
    const data = await response.json();

    const container = document.getElementById("articles");

    data.forEach(article => {

        const div = document.createElement("div");
        div.className = "card";

        div.innerHTML = `
            <h2>${article.title}</h2>
            <pre>${article.notes}</pre>
            <a href="${article.link}" target="_blank">Read Source</a>
        `;

        container.appendChild(div);
    });
}

loadNews();