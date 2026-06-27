/* Cart is stored entirely in the browser (localStorage).
   No server-side cart, no payment processing — orders are finalized
   by the customer on WhatsApp, and the shop owner confirms manually. */

const CART_KEY = 'gmc_cart';

function getCart() {
    const raw = localStorage.getItem(CART_KEY);
    return raw ? JSON.parse(raw) : [];
}

function saveCart(cart) {
    localStorage.setItem(CART_KEY, JSON.stringify(cart));
    updateCartCount();
}

function addToCart(product) {
    const cart = getCart();
    const existing = cart.find(item => item.id === product.id);
    if (existing) {
        existing.qty += 1;
    } else {
        cart.push({
            id: product.id,
            name: product.name,
            price: product.price,
            image: product.image,
            qty: 1
        });
    }
    saveCart(cart);
}

function updateQty(id, delta) {
    let cart = getCart();
    const item = cart.find(i => i.id === id);
    if (!item) return;
    item.qty += delta;
    if (item.qty <= 0) {
        cart = cart.filter(i => i.id !== id);
    }
    saveCart(cart);
}

function removeFromCart(id) {
    let cart = getCart();
    cart = cart.filter(i => i.id !== id);
    saveCart(cart);
    if (typeof renderCartPage === 'function') {
        renderCartPage();
    }
}

function clearCart() {
    if (!confirm('Clear all items from your cart?')) return;
    localStorage.removeItem(CART_KEY);
    updateCartCount();
    if (typeof renderCartPage === 'function') {
        renderCartPage();
    }
}

function getCartCount() {
    return getCart().reduce((sum, item) => sum + item.qty, 0);
}

function updateCartCount() {
    const el = document.getElementById('cartCount');
    if (el) {
        el.textContent = getCartCount();
    }
}

function showToast(message) {
    const toast = document.getElementById('toast');
    if (!toast) return;
    toast.textContent = message;
    toast.classList.add('show');
    setTimeout(() => toast.classList.remove('show'), 2000);
}

document.addEventListener('DOMContentLoaded', updateCartCount);
