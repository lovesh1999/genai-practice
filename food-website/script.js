document.addEventListener('DOMContentLoaded', () => {
    console.log('Gourmet Eats loaded');

    // --- Scroll & Reveal Animations ---
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
            }
        });
    }, { threshold: 0.1 });

    const fadeElements = document.querySelectorAll('.fade-in');
    fadeElements.forEach(el => observer.observe(el));

    // Header scroll effect
    const header = document.getElementById('main-header');
    if (header) {
        window.addEventListener('scroll', () => {
            if (window.scrollY > 50) {
                header.style.boxShadow = '0 4px 20px rgba(0,0,0,0.5)';
            } else {
                header.style.boxShadow = 'none';
            }
        });
    }

    // --- Menu Filtering ---
    const filterBtns = document.querySelectorAll('.filter-btn');
    const menuItems = document.querySelectorAll('.menu-card');

    if (filterBtns.length > 0) {
        filterBtns.forEach(btn => {
            btn.addEventListener('click', () => {
                // Remove active class from all
                filterBtns.forEach(b => b.classList.remove('active'));
                // Add active to clicked
                btn.classList.add('active');

                const filter = btn.getAttribute('data-filter');

                menuItems.forEach(item => {
                    const category = item.getAttribute('data-category');
                    if (filter === 'all' || category === filter) {
                        item.style.display = 'block';
                    } else {
                        item.style.display = 'none';
                    }
                });
            });
        });
    }

    // --- Shopping Cart Logic ---
    const cartBtn = document.getElementById('cart-btn');
    const cartSidebar = document.getElementById('cart-sidebar');
    const closeCart = document.getElementById('close-cart');
    const cartItemsContainer = document.getElementById('cart-items');
    const cartTotalEl = document.getElementById('cart-total');
    const cartCountEl = document.getElementById('cart-count');

    // Load Cart from LocalStorage
    let cart = JSON.parse(localStorage.getItem('gourmetCart')) || [];

    // Initialize UI
    updateCartUI();

    // Toggle Sidebar
    if (cartBtn && cartSidebar) {
        cartBtn.addEventListener('click', () => {
            cartSidebar.classList.add('open');
        });

        closeCart.addEventListener('click', () => {
            cartSidebar.classList.remove('open');
        });
    }

    // Global toggle function
    window.addToCart = (name, price) => {
        cart.push({ name, price });
        saveCart();
        updateCartUI();
        if (cartSidebar) cartSidebar.classList.add('open');
    };

    window.removeFromCart = (index) => {
        cart.splice(index, 1);
        saveCart();
        updateCartUI();
    };

    function saveCart() {
        localStorage.setItem('gourmetCart', JSON.stringify(cart));
    }

    function updateCartUI() {
        if (!cartCountEl || !cartTotalEl || !cartItemsContainer) return;

        cartCountEl.textContent = cart.length;

        // Calculate Total
        const total = cart.reduce((sum, item) => sum + item.price, 0);
        cartTotalEl.textContent = total;

        // Render Items
        cartItemsContainer.innerHTML = '';
        if (cart.length === 0) {
            cartItemsContainer.innerHTML = '<p class="empty-cart-msg">Your cart is empty.</p>';
            return;
        }

        cart.forEach((item, index) => {
            const div = document.createElement('div');
            div.classList.add('cart-item');
            div.innerHTML = `
                <div>${item.name}</div>
                <div>
                    $${item.price} 
                    <span class="remove-item" onclick="removeFromCart(${index})">&times;</span>
                </div>
            `;
            cartItemsContainer.appendChild(div);
        });
    }

    // --- Theme Toggle ---
    const themeToggle = document.getElementById('theme-toggle');
    const body = document.body;

    // Load Theme
    const savedTheme = localStorage.getItem('gourmetTheme');
    if (savedTheme === 'light') {
        body.classList.add('light-mode');
        if (themeToggle) themeToggle.textContent = '☀️';
    }

    if (themeToggle) {
        themeToggle.addEventListener('click', () => {
            body.classList.toggle('light-mode');
            if (body.classList.contains('light-mode')) {
                themeToggle.textContent = '☀️';
                localStorage.setItem('gourmetTheme', 'light');
            } else {
                themeToggle.textContent = '🌙';
                localStorage.setItem('gourmetTheme', 'dark');
            }
        });
    }

    // --- Reservation Form ---
    window.handleReservation = (e) => {
        e.preventDefault();
        alert('Reservation Request Sent! We will confirm shortly via email.');
        // e.target.reset(); // e.target might be null if called inline sometimes, strictly via listener is safer but this is fine for mock
        document.querySelector('.reservation-form').reset();
    };
});
