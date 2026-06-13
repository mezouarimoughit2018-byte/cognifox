document.addEventListener('DOMContentLoaded', () => {
    const container = document.getElementById('notification-list');
    if (!container) return; // Exit if element not found (e.g. on other pages)

    const notifications = [
        {
            name: "Payment received",
            description: "Stripe",
            time: "15m ago",
            icon: "💸",
            color: "#ffffffff",
        },
        {
            name: "Lead Qualified",
            description: "High Priority",
            time: "10m ago",
            icon: "👤",
            color: "#FFB800",
        },
        {
            name: "New message",
            description: "Kawtar",
            time: "5m ago",
            icon: "💬",
            color: "#070e07ff",
        },
        {
            name: "Calendar Event",
            description: "Demo Call ",
            time: "2m ago",
            icon: "📅",
            color: "#1E86FF",
        },
    ];

    let currentIndex = 0;

    // Function to create a notification card element
    const createCard = (data) => {
        const card = document.createElement('div');
        card.className = 'notification-card entering'; // Start with 'entering' class for animation

        card.innerHTML = `
            <div class="icon-box" style="background-color: ${data.color}">
                <span class="icon-text">${data.icon}</span>
            </div>
            <div class="card-text">
                <div class="card-header">
                    <span class="card-name">${data.name}</span>
                    <span class="card-dot">·</span>
                    <span class="card-time">${data.time}</span>
                </div>
                <p class="card-desc">${data.description}</p>
            </div>
        `;
        return card;
    };

    const addNotification = () => {
        const data = notifications[currentIndex];
        const card = createCard(data);

        container.insertBefore(card, container.firstChild); // Add to TOP

        // Trigger reflow to enable transition
        // void card.offsetWidth; 

        // Use requestAnimationFrame for smoother entry
        requestAnimationFrame(() => {
            card.classList.remove('entering');
        });

        // Cycle index
        currentIndex = (currentIndex + 1) % notifications.length;

        // Remove oldest if too many
        if (container.children.length > 4) { // Keep top 3-4 visible, removing 5th
            const last = container.lastElementChild;
            if (last) {
                last.classList.add('exiting');
                last.addEventListener('transitionend', () => {
                    last.remove();
                });
                // Fallback removal if transition fails
                setTimeout(() => {
                    if (last.parentNode) last.remove();
                }, 500);
            }
        }
    };

    // Initial fill
    addNotification();
    setTimeout(addNotification, 1000);
    setTimeout(addNotification, 2000);

    // Loop
    setInterval(addNotification, 3000);
});
