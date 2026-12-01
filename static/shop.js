// A small local demo bag; it never modifies the inventory database.
const bagKey = 'campus-supply-bag-v1';
let bag = [];
try {
    const saved = JSON.parse(localStorage.getItem(bagKey) || '[]');
    if (Array.isArray(saved)) bag = saved.filter(item => item && Number.isInteger(item.id) && item.id > 0 && typeof item.name === 'string' && Number.isFinite(item.price) && item.price >= 0 && Number.isInteger(item.stock) && Number.isInteger(item.quantity) && item.quantity > 0 && item.quantity <= item.stock);
} catch (_) { bag = []; }
const dialog = document.getElementById('bag-dialog');
const items = document.getElementById('bag-items');
const money = n => '$' + n.toFixed(2);
const shopRoot = document.querySelector('.brand').getAttribute('href');
const staticRoot = document.querySelector('script[src$="shop.js"]').getAttribute('src').replace(/shop\.js$/, '');
function element(tag, text, className) {
    const node = document.createElement(tag);
    if (text !== undefined) node.textContent = text;
    if (className) node.className = className;
    return node;
}
function renderBag() {
    document.getElementById('bag-count').textContent = bag.reduce((n, item) => n + item.quantity, 0);
    document.getElementById('bag-subtotal').textContent = money(bag.reduce((n, item) => n + item.price * item.quantity, 0));
    items.replaceChildren();
    if (!bag.length) items.append(element('p', 'Your bag is empty.'));
    bag.forEach(item => {
        const row = element('div', undefined, 'bag-line');
        const photo = element('div');
        if (item.id <= 12) {
            const image = element('img'); image.src = staticRoot + 'assets/images/product-' + item.id + '.jpg'; image.alt = ''; photo.append(image);
        }
        const info = element('div');
        const link = element('a', item.name); link.href = shopRoot.replace(/\/$/, '') + '/product/' + item.id;
        info.append(link, element('p', money(item.price * item.quantity)));
        const controls = element('div');
        const minus = element('button', '−'); minus.type = 'button'; minus.setAttribute('aria-label', 'Decrease quantity of ' + item.name);
        const plus = element('button', '+'); plus.type = 'button'; plus.setAttribute('aria-label', 'Increase quantity of ' + item.name); plus.disabled = item.quantity >= item.stock;
        minus.onclick = () => { item.quantity--; if (!item.quantity) bag = bag.filter(p => p.id !== item.id); saveBag(); };
        plus.onclick = () => { if (item.quantity < item.stock) item.quantity++; saveBag(); };
        controls.append(minus, element('span', ' ' + item.quantity + ' '), plus); info.append(controls);
        const remove = element('button', 'Remove'); remove.type = 'button'; remove.onclick = () => { bag = bag.filter(p => p.id !== item.id); saveBag(); };
        row.append(photo, info, remove); items.append(row);
    });
}
function saveBag() {
    try { localStorage.setItem(bagKey, JSON.stringify(bag)); } catch (_) {}
    renderBag();
}
document.getElementById('open-bag').onclick = () => dialog.showModal();
document.getElementById('close-bag').onclick = () => dialog.close();
document.getElementById('continue-shopping').onclick = () => dialog.close();
const add = document.querySelector('.add-to-bag');
if (add) {
    const stock = Number(add.dataset.stock);
    const id = Number(add.dataset.productId);
    const existing = bag.find(p => p.id === id);
    if (existing) {
        existing.stock = stock; existing.price = Number(add.dataset.price); existing.name = add.dataset.name;
        existing.quantity = Math.min(existing.quantity, stock); bag = bag.filter(p => p.quantity > 0); saveBag();
    }
    add.onclick = () => {
        const quantity = Number(document.getElementById('quantity').value);
        const feedback = document.getElementById('add-feedback');
        const current = bag.find(p => p.id === id);
        if (!Number.isInteger(quantity) || quantity < 1 || quantity + (current?.quantity || 0) > stock) { feedback.textContent = 'Please choose a quantity within the available stock.'; return; }
        if (current) current.quantity += quantity;
        else bag.push({id, name: add.dataset.name, price: Number(add.dataset.price), stock, quantity});
        saveBag(); feedback.textContent = 'Added to your bag.'; dialog.showModal();
    };
}
renderBag();
