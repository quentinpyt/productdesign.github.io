let articlesData = [];
function formatCityName(city) {
    const map = {
        saintlouis: "Saint-Louis",
        saintdenis: "Saint-Denis",
        saintpaul: "Saint-Paul"
    };

    return map[city.toLowerCase()] || city;
}

function formatArticleContent(text) {

    let normalized = text
        .replace(/([.!?])([A-ZÉÈÀ])/g, '$1\n$2')
        .replace(/([a-zéèà])([A-ZÉÈÀ])/g, '$1\n$2');

    normalized = normalized.replace(
        /(Du \d{1,2}|Samedi|Dimanche|Mercredi|Jeudi|Vendredi|Lundi)/g,
        '\n$1'
    );

    const lines = normalized.split('\n');
    let html = '';

    lines.forEach(line => {
        const l = line.trim();
        if (!l) return;

        if (l === l.toUpperCase() && l.length > 15) {
            html += `<h6>${l}</h6>`;
        }

        else if (/\d{1,2}\s(septembre|octobre|novembre)/i.test(l)) {
            html += `<div class="event">${l}</div>`;
        }
        else {
            html += `<p>${l}</p>`;
        }
    });

    return html;
}

fetch('articles.json')
    .then(response => response.json())
    .then(data => {
        articlesData = data;

        populateCityFilter(data);
        renderArticles(data);
    });

function populateCityFilter(data) {
    const select = document.getElementById('cityFilter');
    const cities = [...new Set(data.map(item => item.City))];

    cities.forEach(city => {
        const option = document.createElement('option');
        option.value = city;
        option.textContent = formatCityName(city);
        select.appendChild(option);
    });

    select.addEventListener('change', () => {
        filterArticles(select.value);
    });
}
function openModal(article) {
    document.getElementById('modalTitle').innerText = article.Title;
    document.getElementById('modalContent').innerHTML = formatArticleContent(article.Article);
    document.getElementById('modalCity').innerText = formatCityName(article.City);
    document.getElementById('modalFooter').innerHTML = `<a href="${article.Url}">Source</a>`

    const modal = new bootstrap.Modal(
        document.getElementById('articleModal')
    );
    modal.show();
}
function renderArticles(data) {
    const container = document.getElementById('articles-container');
    container.innerHTML = '';

    data.forEach((item, index) => {
        const article = document.createElement('article');
        article.className = 'news-card w-75 mx-auto';

        article.innerHTML = `
            <h5>${item.Title}</h5>
            <p>${item.Article.substring(0, 300)}...</p>
            <div class="d-flex justify-content-between align-items-center">
                <span class="city">${formatCityName(item.City)}</span>
                <button class="btn btn-sm read-more-btn">
                    Lire plus
                </button>
            </div>
        `;

        article.querySelector('.read-more-btn')
            .addEventListener('click', () => openModal(item));

        container.appendChild(article);
    });
}

function filterArticles(city) {
    if (city === 'all') {
        renderArticles(articlesData);
    } else {
        const filtered = articlesData.filter(item => item.City === city);
        renderArticles(filtered);
    }
}

