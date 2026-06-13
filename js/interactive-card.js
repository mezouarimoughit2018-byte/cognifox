
document.addEventListener('DOMContentLoaded', () => {
    const card = document.querySelector('.damn-good-card');
    if (!card) return;

    // --- 1. Spotlight Effect ---
    card.addEventListener('mousemove', (e) => {
        const rect = card.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;

        card.style.setProperty('--mouse-x', `${x}px`);
        card.style.setProperty('--mouse-y', `${y}px`);
    });

    // --- 2. Interaction Logic ---
    const icons = card.querySelectorAll('.icon-btn');
    const particleContainer = card.querySelector('.particle-container');

    icons.forEach(icon => {
        icon.addEventListener('click', (e) => {
            // A. Active State
            icons.forEach(i => i.classList.remove('active'));
            icon.classList.add('active');

            // B. Trigger Beam Scan
            // Reset animation
            icon.classList.remove('scanning');
            void icon.offsetWidth; // Trigger reflow
            icon.classList.add('scanning');

            // C. Trigger Particle Burst (delayed to match beam)
            setTimeout(() => {
                createParticles(e.clientX, e.clientY, particleContainer);
            }, 300); // 300ms matches approx beam travel time
        });
    });

    function createParticles(x, y, container) {
        // Get container relative coords
        const rect = container.getBoundingClientRect();
        const relX = x - rect.left;
        const relY = y - rect.top;

        for (let i = 0; i < 12; i++) {
            const particle = document.createElement('div');
            particle.classList.add('particle');

            // Random direction
            const angle = Math.random() * Math.PI * 2;
            const velocity = 20 + Math.random() * 40;
            const tx = Math.cos(angle) * velocity;
            const ty = Math.sin(angle) * velocity;

            particle.style.left = `${relX}px`;
            particle.style.top = `${relY}px`;
            particle.style.setProperty('--tx', `${tx}px`);
            particle.style.setProperty('--ty', `${ty}px`);

            container.appendChild(particle);

            // Cleanup
            particle.addEventListener('animationend', () => {
                particle.remove();
            });
        }
    }
});
