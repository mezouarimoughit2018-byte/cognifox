/**
 * Shared Form Handler for Cognifox Contact Forms
 * Connects forms with id="contact-form" to Make.com webhook
 */
document.addEventListener('DOMContentLoaded', () => {
    const contactForm = document.getElementById('contact-form');
    if (!contactForm) return;

    contactForm.addEventListener('submit', async (e) => {
        e.preventDefault();

        const submitBtn = contactForm.querySelector('button[type="submit"]');
        const originalBtnText = submitBtn.textContent;

        // Show loading state
        submitBtn.disabled = true;
        submitBtn.textContent = 'Sending...';
        submitBtn.style.opacity = '0.7';

        const formData = new FormData(contactForm);
        const data = Object.fromEntries(formData.entries());

        try {
            const response = await fetch('https://hook.eu1.make.com/p7at1sqa0sedo1bfj2qqx8zqi35pjmkb', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });

            if (response.ok) {
                showSuccessPop();
                contactForm.reset();
            } else {
                alert('Oops! Something went wrong. Please try again later.');
            }
        } catch (error) {
            console.error('Submission error:', error);
            alert('Error sending message. Check your connection and try again.');
        } finally {
            // Restore button state
            submitBtn.disabled = false;
            submitBtn.textContent = originalBtnText;
            submitBtn.style.opacity = '1';
        }
    });

});

// NEWSLETTER FORM HANDLER (Footer) - Event Delegation
document.addEventListener('submit', async (e) => {
    if (e.target && e.target.matches('.newsletter-form')) {
        e.preventDefault();

        const newsletterForm = e.target;
        const submitBtn = newsletterForm.querySelector('button[type="submit"]');
        const originalBtnText = submitBtn.textContent;
        const emailInput = newsletterForm.querySelector('input[name="email"]');

        // Show loading state
        submitBtn.disabled = true;
        submitBtn.textContent = '...';
        submitBtn.style.opacity = '0.7';

        try {
            // Send to same webhook
            const response = await fetch('https://hook.eu1.make.com/p7at1sqa0sedo1bfj2qqx8zqi35pjmkb', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    email: emailInput.value,
                    source: 'footer_newsletter'
                })
            });

            if (response.ok) {
                showSuccessPop();
                newsletterForm.reset();
            } else {
                alert('Oops! Something went wrong. Please try again later.');
            }
        } catch (error) {
            console.error('Submission error:', error);
            alert('Error subscribing. Check your connection and try again.');
        } finally {
            // Restore button state
            submitBtn.disabled = false;
            submitBtn.textContent = originalBtnText;
            submitBtn.style.opacity = '1';
        }
    }
});

function showSuccessPop() {
    // Create container if it doesn't exist
    let container = document.querySelector('.global-notification-container');
    if (!container) {
        container = document.createElement('div');
        container.className = 'global-notification-container';
        container.style.cssText = `
                position: fixed;
                bottom: 30px;
                left: 50%;
                transform: translateX(-50%);
                z-index: 2147483647;
                pointer-events: none;
            `;
        document.body.appendChild(container);
    }

    const card = document.createElement('div');
    card.style.cssText = `
            background: #ffffff;
            color: #000000;
            padding: 16px 32px;
            border-radius: 100px;
            font-weight: 600;
            font-size: 0.95rem;
            box-shadow: 0 10px 30px rgba(0,0,0,0.15);
            opacity: 0;
            transform: translateY(20px);
            transition: all 0.5s cubic-bezier(0.19, 1, 0.22, 1);
            pointer-events: auto;
            text-align: center;
            border: 1px solid rgba(0,0,0,0.05);
            white-space: nowrap;
        `;

    card.textContent = "Thank you! Your message has been sent successfully.";

    container.appendChild(card);

    // Trigger entry animation
    requestAnimationFrame(() => {
        void card.offsetWidth; // Force reflow
        card.style.opacity = '1';
        card.style.transform = 'translateY(0)';
    });

    // Auto-remove after 4 seconds
    setTimeout(() => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(-20px)';
        card.addEventListener('transitionend', () => {
            card.remove();
            if (container.children.length === 0) {
                container.remove();
            }
        });
    }, 4000);
}
