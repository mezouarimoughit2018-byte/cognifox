/**
 * World Map Animation
 * Renders curved SVG paths between points on a map image.
 * Ported logic to Vanilla JS/SVG.
 */
class WorldMapAnimation {
    constructor(container, options = {}) {
        this.container = container;
        this.dots = options.dots || [];
        this.lineColor = options.lineColor || "#0ea5e9";

        // Configuration matching the React component's logic
        this.mapWidth = 800;
        this.mapHeight = 400;

        this.init();
    }

    init() {
        // Create SVG Element
        this.svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
        this.svg.setAttribute("viewBox", `0 0 ${this.mapWidth} ${this.mapHeight}`);
        this.svg.classList.add("world-map-svg");

        // Define Gradient
        const defs = document.createElementNS("http://www.w3.org/2000/svg", "defs");
        const gradient = document.createElementNS("http://www.w3.org/2000/svg", "linearGradient");
        gradient.id = "path-gradient";
        gradient.setAttribute("x1", "0%");
        gradient.setAttribute("y1", "0%");
        gradient.setAttribute("x2", "100%");
        gradient.setAttribute("y2", "0%");

        gradient.innerHTML = `
            <stop offset="0%" stop-color="white" stop-opacity="0" />
            <stop offset="5%" stop-color="${this.lineColor}" stop-opacity="1" />
            <stop offset="95%" stop-color="${this.lineColor}" stop-opacity="1" />
            <stop offset="100%" stop-color="white" stop-opacity="0" />
        `;
        defs.appendChild(gradient);
        this.svg.appendChild(defs);

        // Render Paths and Dots
        this.dots.forEach((dot, i) => {
            const start = this.projectPoint(dot.start.lat, dot.start.lng);
            const end = this.projectPoint(dot.end.lat, dot.end.lng);

            // 1. Draw Curved Path (Disabled)


            // 2. Draw Start/End Dots (Base + Pulsing)
            this.createDotGroup(start.x, start.y, i);
            this.createDotGroup(end.x, end.y, i);
        });

        this.container.appendChild(this.svg);
    }

    // Convert Lat/Lng to X/Y relative to the SVG viewBox
    projectPoint(lat, lng) {
        // Simple Equirectangular projection approximation matching the React component
        const x = (lng + 180) * (this.mapWidth / 360);
        const y = (90 - lat) * (this.mapHeight / 180);
        return { x, y };
    }

    createCurvedPath(start, end) {
        const midX = (start.x + end.x) / 2;
        // Curve upwards (y is smaller at top)
        const midY = Math.min(start.y, end.y) - 50;
        return `M ${start.x} ${start.y} Q ${midX} ${midY} ${end.x} ${end.y}`;
    }

    createDotGroup(cx, cy, index) {
        const group = document.createElementNS("http://www.w3.org/2000/svg", "g");

        // Static center dot
        const dot = document.createElementNS("http://www.w3.org/2000/svg", "circle");
        dot.setAttribute("cx", cx);
        dot.setAttribute("cy", cy);
        dot.setAttribute("r", "2");
        dot.setAttribute("fill", this.lineColor);

        // Pulsing outer dot
        const pulse = document.createElementNS("http://www.w3.org/2000/svg", "circle");
        pulse.setAttribute("cx", cx);
        pulse.setAttribute("cy", cy);
        pulse.setAttribute("r", "2");
        pulse.setAttribute("fill", this.lineColor);
        pulse.setAttribute("opacity", "0.5");

        // SMIL Animations for pulsing
        const animR = document.createElementNS("http://www.w3.org/2000/svg", "animate");
        animR.setAttribute("attributeName", "r");
        animR.setAttribute("from", "2");
        animR.setAttribute("to", "8");
        animR.setAttribute("dur", "1.5s");
        animR.setAttribute("repeatCount", "indefinite");

        const animOp = document.createElementNS("http://www.w3.org/2000/svg", "animate");
        animOp.setAttribute("attributeName", "opacity");
        animOp.setAttribute("from", "0.5");
        animOp.setAttribute("to", "0");
        animOp.setAttribute("dur", "1.5s");
        animOp.setAttribute("repeatCount", "indefinite");

        pulse.appendChild(animR);
        pulse.appendChild(animOp);

        group.appendChild(dot);
        group.appendChild(pulse);
        this.svg.appendChild(group);
    }
}
