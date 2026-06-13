/**
 * Zoom Section Logic (Optimized for immediate playback)
 */
document.addEventListener('DOMContentLoaded', () => {
    const section = document.querySelector('.zoom-section');
    const wrapper = document.querySelector('.zoom-wrapper');
    const zoomVideo = document.getElementById('zoomVideo');
    const soundBtn = document.querySelector('.sound-btn');

    if (!section || !wrapper || !zoomVideo) return;

    // FORCE LOAD - Browsers sometimes wait for scroll before starting video
    // This forces it to start decoding and playing instantly
    zoomVideo.play().catch(e => {
        // Fallback: try again on first interaction
        document.addEventListener('touchstart', () => zoomVideo.play(), { once: true });
        document.addEventListener('click', () => zoomVideo.play(), { once: true });
    });

    const isMobile = () => window.innerWidth <= 768;

    if (isMobile()) {
        // MOBILE SPECIFIC:
        // 1. Enable Native Controls
        zoomVideo.controls = true;

        // 2. Remove Custom Overlays (Handled in CSS too, but safety here)
        // We let CSS handle hiding .sound-btn and .fullscreen-btn

        // 3. Reset Styles to let CSS handle layout
        wrapper.style.width = '';
        wrapper.style.height = '';
        wrapper.style.borderRadius = '';

        return; // EXIT - Do not run zoom logic
    }

    // DESKTOP LOGIC BELOW
    const updateZoom = () => {
        const sectionRect = section.getBoundingClientRect();
        const windowHeight = window.innerHeight;

        // 1. Calculate Raw Progress
        let rawProgress = (windowHeight - sectionRect.top) / windowHeight;

        // 2. DELAY START: Video stays small for first 20% of scroll
        // We subtract 0.2 so it starts negative (clamped to 0)
        let progress = rawProgress - 0.2;

        // 3. Speed Multiplier (More gradual zoom)
        // Increased to 1.2 to reduce scroll distance needed
        progress = progress * 1.2;

        // 4. Clamp
        progress = Math.max(0, Math.min(progress, 1));

        const width = 55 + (45 * progress);
        const height = 55 + (45 * progress);
        const radius = 40 - (40 * progress);

        wrapper.style.width = `${width}%`;
        wrapper.style.height = `${height}vh`;
        wrapper.style.borderRadius = `${radius}px`;
    };

    window.addEventListener('scroll', updateZoom);
    updateZoom();

    // Sound toggle...
    if (soundBtn) {
        soundBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            zoomVideo.muted = !zoomVideo.muted;
            soundBtn.innerHTML = zoomVideo.muted ? '🔊 Enable Sound' : '🔇 Mute Sound';
            soundBtn.classList.toggle('sound-on', !zoomVideo.muted);
            if (!zoomVideo.muted) zoomVideo.play();
        });
    }

    // Fullscreen toggle (Added for Mobile/iOS Support)
    const fullscreenBtn = document.getElementById('fullscreen-btn');
    if (fullscreenBtn) {
        fullscreenBtn.addEventListener('click', (e) => {
            e.stopPropagation(); // Prevent ensuring video play from interfering
            if (zoomVideo.requestFullscreen) {
                zoomVideo.requestFullscreen();
            } else if (zoomVideo.webkitRequestFullscreen) { /* Safari */
                zoomVideo.webkitRequestFullscreen();
            } else if (zoomVideo.webkitEnterFullscreen) { /* iOS Safari */
                zoomVideo.webkitEnterFullscreen();
            } else if (zoomVideo.msRequestFullscreen) { /* IE11 */
                zoomVideo.msRequestFullscreen();
            }
        });
    }
});
