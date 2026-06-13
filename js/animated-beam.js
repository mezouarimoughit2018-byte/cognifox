'use strict';

class AnimatedBeam {
    constructor(containerId, connections) {
        this.container = document.getElementById(containerId);
        if (!this.container) return;

        this.connections = connections;
        this.beams = [];
        this.t = 0;

        this.init();
    }

    init() {
        this.svgLayer = this.createSVGLayer();

        this.connections.forEach((conn, i) => {
            const gradId = `grad-${this.container.id}-${i}`;
            const gradient = this.createGradient(gradId);
            const { pathBg, pathAnim } = this.createPaths(gradId, i);

            const fromEl = document.getElementById(conn.from);
            const toEl = document.getElementById(conn.to);

            if (fromEl && toEl) {
                this.beams.push({
                    bg: pathBg,
                    anim: pathAnim,
                    grad: gradient,
                    from: fromEl,
                    to: toEl,
                    conf: conn
                });
            }
        });

        // Resize Observer
        const ro = new ResizeObserver(() => this.update());
        ro.observe(this.container);

        // Start Loop
        setTimeout(() => this.update(), 100);
        this.animate();
    }

    createSVGLayer() {
        const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
        svg.classList.add('beam-svg-layer');
        svg.style.position = 'absolute';
        svg.style.inset = '0';
        svg.style.width = '100%';
        svg.style.height = '100%';
        svg.style.pointerEvents = 'none';
        svg.style.zIndex = '1';
        this.container.appendChild(svg);
        return svg;
    }

    createGradient(id) {
        const defs = document.createElementNS("http://www.w3.org/2000/svg", "defs");
        const gradient = document.createElementNS("http://www.w3.org/2000/svg", "linearGradient");
        gradient.setAttribute("id", id);
        gradient.setAttribute("gradientUnits", "userSpaceOnUse");
        gradient.innerHTML = `
            <stop offset="0%" stop-color="#6366f1" stop-opacity="0.2"></stop>
            <stop offset="20%" stop-color="#6366f1"></stop>
            <stop offset="80%" stop-color="#a855f7"></stop>
            <stop offset="100%" stop-color="#a855f7" stop-opacity="0.2"></stop>
        `;
        defs.appendChild(gradient);
        this.svgLayer.appendChild(defs);
        return gradient;
    }

    createPaths(gradId, i) {
        const pathBg = document.createElementNS("http://www.w3.org/2000/svg", "path");
        pathBg.setAttribute("stroke", "rgba(255, 255, 255, 0.1)");
        pathBg.setAttribute("stroke-width", "1.5");
        pathBg.setAttribute("fill", "none");
        pathBg.setAttribute("stroke-linecap", "round");

        const pathAnim = document.createElementNS("http://www.w3.org/2000/svg", "path");
        pathAnim.setAttribute("stroke", `url(#${gradId})`);
        pathAnim.setAttribute("stroke-width", "1.5");
        pathAnim.setAttribute("fill", "none");
        pathAnim.setAttribute("stroke-linecap", "round");
        pathAnim.style.opacity = "0.6";

        this.svgLayer.appendChild(pathBg);
        this.svgLayer.appendChild(pathAnim);

        return { pathBg, pathAnim };
    }

    update() {
        if (!this.container) return;
        const containerRect = this.container.getBoundingClientRect();

        this.beams.forEach(beam => {
            const rA = beam.from.getBoundingClientRect();
            const rB = beam.to.getBoundingClientRect();

            const x1 = rA.left - containerRect.left + rA.width / 2;
            const y1 = rA.top - containerRect.top + rA.height / 2;
            const x2 = rB.left - containerRect.left + rB.width / 2;
            const y2 = rB.top - containerRect.top + rB.height / 2;

            const midX = (x1 + x2) / 2;
            const midY = (y1 + y2) / 2 + (beam.conf.curvature || 0);

            const d = `M ${x1},${y1} Q ${midX},${midY} ${x2},${y2}`;

            beam.bg.setAttribute('d', d);
            beam.anim.setAttribute('d', d);

            beam.grad.setAttribute('x1', x1);
            beam.grad.setAttribute('y1', y1);
            beam.grad.setAttribute('x2', x2);
            beam.grad.setAttribute('y2', y2);
        });
    }

    animate() {
        this.update(); // Keep positions in sync during animations/scroll
        this.t += 0.01;
        const dur = 3;
        const progress = (this.t % dur) / dur;

        this.beams.forEach(beam => {
            const len = beam.anim.getTotalLength();
            const visaLen = 80;
            beam.anim.style.strokeDasharray = `${visaLen} ${len}`;
            const offset = len - (progress * (len + visaLen));
            beam.anim.style.strokeDashoffset = offset;
        });
        requestAnimationFrame(() => this.animate());
    }
}

document.addEventListener('DOMContentLoaded', () => {
    // 1. Feature Card Instance (Existing in automation.html and hero.html)
    new AnimatedBeam('beam-container', [
        { from: 'node-source', to: 'node-connected', curvature: 0 },
        { from: 'node-connected', to: 'node-notion', curvature: -50 },
        { from: 'node-connected', to: 'node-slack', curvature: 0 },
        { from: 'node-connected', to: 'node-linear', curvature: 50 },
        { from: 'node-notion', to: 'node-supabase', curvature: 0 },
        { from: 'node-slack', to: 'node-openai', curvature: 0 }
    ]);

    // 2. Automation Hero Instance (The one on the top left)
    new AnimatedBeam('automation-beam-container', [
        // Source to Brain
        { from: 'auto-node-source', to: 'auto-node-connected', curvature: 0 },

        // Brain to Middle Layer
        { from: 'auto-node-connected', to: 'auto-node-salesforce', curvature: -80 },
        { from: 'auto-node-connected', to: 'auto-node-zoom', curvature: -40 },
        { from: 'auto-node-connected', to: 'auto-node-slack', curvature: 0 },
        { from: 'auto-node-connected', to: 'auto-node-hubspot', curvature: 40 },
        { from: 'auto-node-connected', to: 'auto-node-whatsapp', curvature: 80 },

        // Middle Layer to Leaves
        { from: 'auto-node-salesforce', to: 'auto-node-drive', curvature: 0 },
        { from: 'auto-node-zoom', to: 'auto-node-gmail', curvature: 0 },
        { from: 'auto-node-slack', to: 'auto-node-human', curvature: 0 },
        { from: 'auto-node-hubspot', to: 'auto-node-pipedrive', curvature: 0 }
    ]);
});
