document.addEventListener('DOMContentLoaded', () => {
    // 1. Mobile Menu Toggle
    const mobileMenuBtn = document.getElementById('mobile-menu-btn');
    const navLinks = document.querySelector('.nav-links');
    const dropdownItems = document.querySelectorAll('.has-dropdown');

    if (mobileMenuBtn && navLinks) {
        mobileMenuBtn.addEventListener('click', () => {
            navLinks.classList.toggle('active');
            const icon = mobileMenuBtn.querySelector('i');
            if (navLinks.classList.contains('active')) {
                icon.classList.remove('fa-bars');
                icon.classList.add('fa-times');
            } else {
                icon.classList.remove('fa-times');
                icon.classList.add('fa-bars');
            }
        });

        // Close menu when clicking a link (except dropdown toggles)
        const links = navLinks.querySelectorAll('a:not(.has-dropdown > a)');
        links.forEach(link => {
            link.addEventListener('click', () => {
                navLinks.classList.remove('active');
                const icon = mobileMenuBtn.querySelector('i');
                icon.classList.remove('fa-times');
                icon.classList.add('fa-bars');
            });
        });

        // Toggle dropdowns in mobile view
        dropdownItems.forEach(item => {
            const link = item.querySelector('a');
            link.addEventListener('click', (e) => {
                if (window.innerWidth <= 992) {
                    if (!item.classList.contains('open')) {
                        e.preventDefault();
                        item.classList.add('open');
                    }
                }
            });
        });
    }

    // 2. Sticky Navbar Styling on Scroll
    const navbar = document.querySelector('.navbar');
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            navbar.style.boxShadow = '0 4px 20px rgba(0,0,0,0.2)';
            navbar.style.padding = '0';
        } else {
            navbar.style.boxShadow = 'none';
        }
    });

    // 3. Reviews Carousel
    const track = document.getElementById('reviewTrack');
    const prevBtn = document.getElementById('prevBtn');
    const nextBtn = document.getElementById('nextBtn');

    if (track && prevBtn && nextBtn) {
        let currentIndex = 0;
        const slides = document.querySelectorAll('.review-slide');
        const totalSlides = slides.length;

        const updateCarousel = () => {
            track.style.transform = `translateX(-${currentIndex * 100}%)`;
        };

        nextBtn.addEventListener('click', () => {
            currentIndex = (currentIndex + 1) % totalSlides;
            updateCarousel();
        });

        prevBtn.addEventListener('click', () => {
            currentIndex = (currentIndex - 1 + totalSlides) % totalSlides;
            updateCarousel();
        });

        // Optional: Auto play the carousel
        setInterval(() => {
            currentIndex = (currentIndex + 1) % totalSlides;
            updateCarousel();
        }, 8000);
    }

    // 4. FAQ Accordion
    const faqItems = document.querySelectorAll('.faq-item');
    faqItems.forEach(item => {
        const question = item.querySelector('.faq-question');
        question.addEventListener('click', () => {
            const isActive = item.classList.contains('active');

            // Close all
            faqItems.forEach(fa => fa.classList.remove('active'));

            // Open clicked if it wasn't active
            if (!isActive) {
                item.classList.add('active');
            }
        });
    });

    // 5. Check Store Status (Open / Closed)
    const statusDot = document.querySelector('.store-status');
    const statusText = document.getElementById('status-text');

    if (statusDot && statusText) {
        const checkStoreStatus = () => {
            const now = new Date();
            // Local fallback logic assuming server is in Spain timezone for this demo
            // or simply using client timezone since it's targeted for Local SEO and local customers

            const day = now.getDay(); // 0 is Sunday, 1 is Monday... 6 is Saturday
            const hour = now.getHours();
            const minutes = now.getMinutes();

            let isOpen = false;
            let nextStatus = "Apertura: 17:00 (Lunes a Viernes)";

            // Logic: Lunes a Viernes de 17:00 a 20:30
            if (day >= 1 && day <= 5) {
                const currentMins = hour * 60 + minutes;
                const openMins = 17 * 60; // 17:00
                const closeMins = 20 * 60 + 30; // 20:30

                if (currentMins >= openMins && currentMins < closeMins) {
                    isOpen = true;
                    nextStatus = "Cierre: 20:30";
                } else if (currentMins < openMins) {
                    nextStatus = "Apertura hoy a las 17:00";
                } else {
                    nextStatus = day === 5 ? "Apertura: Lunes 17:00" : "Apertura: Mañana 17:00";
                }
            } else if (day === 6 || day === 0) {
                nextStatus = "Apertura: Lunes 17:00";
            }

            if (isOpen) {
                statusDot.classList.remove('closed');
                statusDot.classList.add('open');
                statusText.innerHTML = `<b>Abierto ahora</b> · ${nextStatus}`;
            } else {
                statusDot.classList.remove('open');
                statusDot.classList.add('closed');
                statusText.innerHTML = `<b>Cerrado</b> · ${nextStatus}`;
            }
        };

        checkStoreStatus();
        setInterval(checkStoreStatus, 60000); // Check every minute
    }

    // 6. Store Advanced Category Filtering (for tienda.html)
    const categoryFilter = document.getElementById('category-filter');
    const brandFilter = document.getElementById('brand-filter');
    const inchesFilter = document.getElementById('inches-filter');
    const productCards = document.querySelectorAll('.product-card');
    const shopContainer = document.querySelector('.shop-container');

    if (shopContainer && categoryFilter && brandFilter && inchesFilter && productCards) {
        // State variables for active filters
        let currentCat = 'all';
        let currentBrand = 'all';
        let currentInches = 'all';

        // Check for URL parameter to pre-filter
        const urlParams = new URLSearchParams(window.location.search);
        if (urlParams.has('cat')) currentCat = urlParams.get('cat');
        if (urlParams.has('brand')) currentBrand = urlParams.get('brand');
        if (urlParams.has('inches')) currentInches = urlParams.get('inches');

        const filterProducts = () => {
            productCards.forEach(card => {
                const cardCat = card.getAttribute('data-category') || 'all';
                const cardBrand = card.getAttribute('data-brand') || 'all';
                const cardInches = card.getAttribute('data-inches') || 'all';

                const matchCat = (currentCat === 'all' || cardCat === currentCat);
                const matchBrand = (currentBrand === 'all' || cardBrand === currentBrand);
                const matchInches = (currentInches === 'all' || cardInches === currentInches);

                if (matchCat && matchBrand && matchInches) {
                    card.style.display = 'flex';
                } else {
                    card.style.display = 'none';
                }
            });

            // Update URL without reloading
            const newParams = new URLSearchParams();
            if (currentCat !== 'all') newParams.set('cat', currentCat);
            if (currentBrand !== 'all') newParams.set('brand', currentBrand);
            if (currentInches !== 'all') newParams.set('inches', currentInches);

            const paramString = newParams.toString();
            const newUrl = paramString ? `${window.location.pathname}?${paramString}` : window.location.pathname;
            window.history.pushState({ path: newUrl }, '', newUrl);
        };

        const setupFilterGroup = (listElement, paramName, onFilterUpdate) => {
            const items = listElement.querySelectorAll('li');

            // Set initial active class
            let currentVal = paramName === 'cat' ? currentCat : (paramName === 'brand' ? currentBrand : currentInches);

            items.forEach(li => {
                li.classList.remove('active');
                if (li.getAttribute('data-filter') === currentVal) {
                    li.classList.add('active');
                }
            });

            // Add click listeners
            items.forEach(item => {
                item.addEventListener('click', () => {
                    items.forEach(li => li.classList.remove('active'));
                    item.classList.add('active');
                    onFilterUpdate(item.getAttribute('data-filter'));
                });
            });
        };

        setupFilterGroup(categoryFilter, 'cat', (val) => { currentCat = val; filterProducts(); });
        setupFilterGroup(brandFilter, 'brand', (val) => { currentBrand = val; filterProducts(); });
        setupFilterGroup(inchesFilter, 'inches', (val) => { currentInches = val; filterProducts(); });

        // Initial filter run
        filterProducts();
    }
});
