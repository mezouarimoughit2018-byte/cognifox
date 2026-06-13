/* =========================================
   DYNAMIC NAVBAR LOADER
   ========================================= */
async function loadNavbar() {
    const navbarPlaceholder = document.getElementById('navbar');
    if (!navbarPlaceholder) return;

    // Optimization: If navbar is already inlined in HTML, don't fetch it
    if (navbarPlaceholder.children.length > 0) {
        // Re-initialize logic immediately
        initScrollLogic();
        initMobileMenu();
        return;
    }

    try {
        const response = await fetch('navbar-component.html');
        if (!response.ok) throw new Error('Failed to load navbar-component.html');

        const content = await response.text();

        // Extract only the <header> part if necessary, or inject everything
        // Since we updated navbar-component.html to only contain the <header>, we can inject directly
        navbarPlaceholder.outerHTML = content;

        // Re-initialize logic after injection
        initScrollLogic();
        initMobileMenu();
    } catch (error) {
        console.error('Navbar error:', error);
    }
}

async function loadFooter() {
    const footerPlaceholder = document.getElementById('global-footer') || document.getElementById('footer');
    if (!footerPlaceholder) return;

    try {
        const response = await fetch('footer-component.html');
        if (!response.ok) throw new Error('Failed to load footer-component.html');

        const content = await response.text();
        footerPlaceholder.innerHTML = content;
        initializeIcons();
    } catch (error) {
        console.error('Footer error:', error);
    }
}

function initializeIcons() {
    if (typeof lucide !== 'undefined') {
        lucide.createIcons();
    } else {
        // Fallback: If Lucide isn't loaded yet, try again after a short delay
        // or just wait for the main initialization at the bottom
        setTimeout(() => {
            if (typeof lucide !== 'undefined') lucide.createIcons();
        }, 1000);
    }
}

function initMobileMenu() {
    const menuBtn = document.getElementById('mobile-menu-btn');
    const mobileMenu = document.getElementById('mobile-menu');
    const iconMenu = document.getElementById('icon-menu');
    const iconClose = document.getElementById('icon-close');
    const mobileLinks = document.querySelectorAll('.mobile-link');
    const closeBtn = document.querySelector('.mobile-menu-close');

    if (!menuBtn || !mobileMenu) return;

    let isMenuOpen = false;

    function openMenu() {
        isMenuOpen = true;
        mobileMenu.classList.add('active');
        if (iconMenu) iconMenu.classList.add('hidden');
        if (iconClose) iconClose.classList.remove('hidden');
        document.body.style.overflow = 'hidden';
    }

    function closeMenu() {
        isMenuOpen = false;
        mobileMenu.classList.remove('active');
        if (iconMenu) iconMenu.classList.remove('hidden');
        if (iconClose) iconClose.classList.add('hidden');
        document.body.style.overflow = 'auto';
    }

    function toggleMenu() {
        if (isMenuOpen) {
            closeMenu();
        } else {
            openMenu();
        }
    }

    menuBtn.addEventListener('click', toggleMenu);

    // Close button inside overlay
    if (closeBtn) {
        closeBtn.addEventListener('click', closeMenu);
    }

    // Close on link click
    mobileLinks.forEach(link => {
        link.addEventListener('click', () => {
            if (isMenuOpen) closeMenu();
        });
    });
}

/* =========================================
   PROCESS STEPS OBSERVER
   ========================================= */
document.addEventListener("DOMContentLoaded", function () {
    // Load Navbar if the placeholder exists
    if (document.getElementById('navbar')) {
        loadNavbar();
    }
    if (document.getElementById('global-footer') || document.getElementById('footer')) {
        loadFooter();
    }

    // Fallback if it's already in the HTML (static)
    initScrollLogic();
    initMobileMenu();

    // Process Steps Observer
    const steps = document.querySelectorAll(".process-item");

    if (steps.length === 0) return;

    // 2. Set up the observer (The "Camera")
    const observer = new IntersectionObserver((entries, observer) => {
        entries.forEach((entry) => {
            // If the step enters the screen
            if (entry.isIntersecting) {
                // Add the visible class to trigger CSS animation
                entry.target.classList.add("visible-step");
                entry.target.classList.remove("hidden-step");

                // Optional: Stop observing once it's visible (so it doesn't fade out again)
                observer.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.2, // Trigger when 20% of the item is visible
        rootMargin: "0px 0px -50px 0px" // Triggers slightly before the bottom
    });

    // 3. Attach the observer to each step
    steps.forEach((step) => {
        step.classList.add("hidden-step"); // Ensure they are hidden initially
        observer.observe(step);
    });
});

/* =========================================
   SMART SCROLL HEADER (DIRECTIONAL)
   ========================================= */
function initScrollLogic() {
    const header = document.querySelector("#navbar"); // Target ID for more precision
    if (!header) return;

    let lastScrollTop = 0;

    window.addEventListener("scroll", function () {
        let scrollTop = window.pageYOffset || document.documentElement.scrollTop;

        // 1. LIMIT: Stop bouncing at top
        if (scrollTop <= 20) {
            header.classList.remove("header-hidden");
            header.classList.add("bg-transparent", "py-6");
            header.classList.remove("bg-black/80", "backdrop-blur-md", "border-b", "border-white/10", "py-4");

            // Clean up inline styles
            header.style.background = '';
            header.style.backdropFilter = '';
            header.style.borderBottom = '';

            lastScrollTop = 0;
            return;
        }

        // 2. DIRECTIONAL LOGIC
        if (scrollTop > lastScrollTop) {
            // SCROLLING DOWN -> Hide & Prepare Glass
            header.classList.add("header-hidden");

            header.style.background = '';
            header.style.backdropFilter = '';
            header.style.borderBottom = '';

            header.classList.add("bg-black/80", "backdrop-blur-md", "border-b", "border-white/10", "py-4");
            header.classList.remove("bg-transparent", "py-6");

        } else {
            // SCROLLING UP -> Show & Force Transparent (User Request)
            header.classList.remove("header-hidden");

            // Force transparency using inline styles to override any class issues
            header.style.background = 'transparent';
            header.style.backdropFilter = 'none';
            header.style.borderBottom = 'none';

            header.classList.add("bg-transparent", "py-6");
            header.classList.remove("bg-black/80", "backdrop-blur-md", "border-b", "border-white/10", "py-4");
        }

        // 3. UPDATE POSITION
        lastScrollTop = scrollTop;
    });
}

/* =========================================
   MODERN AI LOGIC
   ========================================= */
document.addEventListener('DOMContentLoaded', () => {

    const micBtn = document.getElementById('modern-mic-btn');
    const ringContainer = document.querySelector('.ring-container');
    const aiText = document.getElementById('ai-text');

    if (!micBtn || !ringContainer || !aiText) return;

    const responses = [
        'I can help you scale your operations.',
        'Here is the data on your latest campaign.',
        'Scheduling a meeting with the design team.',
        'Optimizing server load for Q4 traffic.'
    ];

    let isActive = false;

    micBtn.addEventListener('click', () => {
        if (isActive) return;

        // 1. START LISTENING
        isActive = true;
        ringContainer.classList.add('listening'); // Ring spins fast
        micBtn.classList.add('listening'); // Button turns orange

        // Update text
        updateText('Listening...');

        // 2. SIMULATE THINKING (After 2 seconds)
        setTimeout(() => {
            updateText('Processing...');
        }, 2000);

        // 3. SHOW RESULT (After 3.5 seconds)
        setTimeout(() => {
            const randomResponse = responses[Math.floor(Math.random() * responses.length)];
            updateText(randomResponse);

            // Reset UI
            ringContainer.classList.remove('listening');
            micBtn.classList.remove('listening');
            isActive = false;
        }, 3500);
    });

    function updateText(newText) {
        aiText.style.opacity = 0;
        aiText.style.transform = 'translateY(10px)';

        setTimeout(() => {
            aiText.innerText = newText;
            aiText.style.opacity = 1;
            aiText.style.transform = 'translateY(0)';
        }, 300);
    }
});

/* =========================================
   COUNTER ANIMATION LOGIC
   ========================================= */
function initCounters() {
    const counters = document.querySelectorAll('.counter, .metric-value');

    const counterObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const target = entry.target;
                const endValue = parseFloat(target.getAttribute('data-target'));
                const duration = 2000; // 2 seconds
                const startValue = parseFloat(target.getAttribute('data-start')) || 0;
                const prefix = target.getAttribute('data-prefix') || "";
                const suffix = target.getAttribute('data-suffix') || "";

                let startTime = null;

                const animate = (currentTime) => {
                    if (!startTime) startTime = currentTime;
                    const elapsed = currentTime - startTime;
                    const progress = Math.min(elapsed / duration, 1);

                    // Easing: easeOutExpo
                    const easeProgress = progress === 1 ? 1 : 1 - Math.pow(2, -10 * progress);

                    const currentValue = startValue + (endValue - startValue) * easeProgress;

                    // Determine decimals
                    const decimals = endValue % 1 !== 0 ? 2 : 0;

                    // Format large numbers with commas
                    const formattedValue = currentValue.toLocaleString(undefined, {
                        minimumFractionDigits: decimals,
                        maximumFractionDigits: decimals
                    });

                    target.innerText = prefix + formattedValue + suffix;

                    if (progress < 1) {
                        requestAnimationFrame(animate);
                    }
                };

                requestAnimationFrame(animate);
                observer.unobserve(target);
            }
        });
    }, { threshold: 0.5 });

    counters.forEach(c => counterObserver.observe(c));
}

// Observe for header injection
const observer = new MutationObserver((mutations) => {
    if (document.querySelector('.navbar')) {
        initScrollLogic();
        observer.disconnect();
    }
});
observer.observe(document.body, { childList: true, subtree: true });

document.addEventListener("DOMContentLoaded", function () {
    // Ensure scroll logic runs immediately if navbar exists
    initScrollLogic();

    initCounters();
    // We use specific names (contactObserver) to avoid breaking your other animations
    const contactObserverOptions = {
        root: null,
        rootMargin: '0px',
        threshold: 0.1
    };

    const contactObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('is-visible');
                observer.unobserve(entry.target);
            }
        });
    }, contactObserverOptions);

    // Safely find elements only within the contact section to be sure
    const contactElements = document.querySelectorAll('.animate-on-scroll');

    if (contactElements.length > 0) {
        contactElements.forEach((el) => {
            contactObserver.observe(el);
        });
    }

    // HERO FADE-OUT ON SCROLL (Updated for HackerRank style)
    const heroTitle = document.querySelector('.hr-title');
    const heroSubtext = document.querySelector('.hr-subtext');
    const heroCta = document.querySelector('.hr-cta-button');

    if (heroTitle) {
        window.addEventListener('scroll', () => {
            const scrollPos = window.scrollY;
            const fadeEnd = 600;

            if (scrollPos <= fadeEnd) {
                const opacity = 1 - (scrollPos / fadeEnd);
                const transformY = -(scrollPos * 0.15); // Subtle parallax

                heroTitle.style.opacity = opacity;
                heroTitle.style.transform = `translateY(${transformY}px)`;

                if (heroSubtext) {
                    heroSubtext.style.opacity = opacity;
                    heroSubtext.style.transform = `translateY(${transformY * 0.8}px)`;
                }
                if (heroCta) {
                    heroCta.style.opacity = opacity;
                    heroCta.style.transform = `translateY(${transformY * 0.6}px)`;
                }
            }
        });
    }

    // Initialize Lucide Icons
    if (typeof lucide !== 'undefined') {
        lucide.createIcons();
    }
});
