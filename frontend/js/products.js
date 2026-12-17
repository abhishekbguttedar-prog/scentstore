
function productCard(p) {
    return `
        <article class="product-card">
            <a href="/product-details.html?id=${p.id}">
                <div class="product-art">
                    <img src="${p.image_url || '/images/no-image.jpg'}"
                         alt="${escapeHtml(p.name)}"
                         class="perfume-image">
                </div>
                <h3>${escapeHtml(p.name)}</h3>
            </a>
            <p class="muted">${escapeHtml(p.brand)} · ${escapeHtml(p.category)}</p>
            <p class="price">${money(p.price)}</p>
            <button class="button" onclick="addToCart(${p.id})">ADD TO CART</button>
        </article>
    `;
}

function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, c => ({
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#39;'
    }[c]));
}

async function loadProducts() {
    try {
        const data = await api('/products');
        const featured = document.getElementById('featured-products');
        const list = document.getElementById('product-list');

        if (featured) {
            featured.innerHTML = data.products.slice(0, 4).map(productCard).join('');
        }

        if (list) renderList(data.products);

        const search = document.getElementById('search');
        const category = document.getElementById('category');

        if (search) search.addEventListener('input', filter);
        if (category) category.addEventListener('change', filter);

        function filter() {
            const q = search.value.toLowerCase();
            const c = category.value;

            renderList(data.products.filter(p =>
                (p.name + ' ' + p.brand).toLowerCase().includes(q) &&
                (!c || p.category === c)
            ));
        }
    } catch (e) {
        const el = document.getElementById('product-list') ||
                   document.getElementById('featured-products');
        if (el) el.textContent = e.message;
    }
}

function renderList(items) {
    const el = document.getElementById('product-list');
    if (el) {
        el.innerHTML = items.length
            ? items.map(productCard).join('')
            : '<p>No matching perfumes found.</p>';
    }
}

async function loadProductDetail() {
    const el = document.getElementById('product-detail');
    if (!el) return;

    try {
        const id = new URLSearchParams(location.search).get('id');
        const { product: p } = await api(`/products/${id}`);

        el.innerHTML = `
            <div class="detail">
                <div class="product-art">
                    <img src="${p.image_url || '/images/no-image.jpg'}"
                         alt="${escapeHtml(p.name)}"
                         class="perfume-image">
                </div>
                <div>
                    <p class="eyebrow">${escapeHtml(p.category)}</p>
                    <h1>${escapeHtml(p.name)}</h1>
                    <p>${escapeHtml(p.brand)}</p>
                    <p>${escapeHtml(p.description || 'A distinctive fragrance selected by ScentStore.')}</p>
                    <h2>${money(p.price)}</h2>
                    <p class="muted">${p.stock_quantity} available</p>
                    <button class="button" onclick="addToCart(${p.id})">ADD TO CART</button>
                </div>
            </div>
        `;
    } catch (e) {
        el.textContent = e.message;
    }
}

document.addEventListener('DOMContentLoaded', () => {
    loadProducts();
    loadProductDetail();
});
