const fs = require('fs');
const path = require('path');

const baseDir = __dirname;

const styleCssPath = path.join(baseDir, 'style.css');

const aboutCssAddition = `
/* Language Switcher Dark Override for about-modern-page */
.about-modern-page .nav-right-alignment .flex.items-center.gap-2.bg-white\\/5 {
    background: rgba(0, 0, 0, 0.05) !important;
    border-color: rgba(0, 0, 0, 0.1) !important;
}
.about-modern-page .nav-right-alignment .flex.items-center.gap-2.bg-white\\/5 a.text-white {
    color: #fff !important;
    background: rgba(0, 0, 0, 0.8) !important;
}
.about-modern-page .nav-right-alignment .flex.items-center.gap-2.bg-white\\/5 a.text-white\\/50 {
    color: #333 !important;
}
.about-modern-page .nav-right-alignment .flex.items-center.gap-2.bg-white\\/5 a.text-white\\/50:hover {
    color: #000 !important;
}
`;

// Update style.css
if (fs.existsSync(styleCssPath)) {
    let styleContent = fs.readFileSync(styleCssPath, 'utf8');
    if (!styleContent.includes('Language Switcher Dark Override for about-modern-page')) {
        styleContent += aboutCssAddition;
        fs.writeFileSync(styleCssPath, styleContent, 'utf8');
        console.log('Updated style.css');
    }
}

const inlineCssAddition = `
        /* Language Switcher Dark Override */
        .nav-right-alignment .flex.items-center.gap-2.bg-white\\/5 {
            background: rgba(0, 0, 0, 0.05) !important;
            border-color: rgba(0, 0, 0, 0.1) !important;
        }
        .nav-right-alignment .flex.items-center.gap-2.bg-white\\/5 a.text-white {
            color: #fff !important;
            background: rgba(0, 0, 0, 0.8) !important;
        }
        .nav-right-alignment .flex.items-center.gap-2.bg-white\\/5 a.text-white\\/50 {
            color: #333 !important;
        }
        .nav-right-alignment .flex.items-center.gap-2.bg-white\\/5 a.text-white\\/50:hover {
            color: #000 !important;
        }
`;

function processHtmlFile(filepath) {
    let content = fs.readFileSync(filepath, 'utf8');

    if (content.includes('Language Switcher Dark Override')) return; // Already done

    const isLightPage = content.includes('White Navbar Theme') || content.includes('SYNCED NAVBAR THEME');

    if (isLightPage && content.includes('</style>')) {
        console.log(`Modifying ${filepath}`);
        content = content.replace('</style>', inlineCssAddition + '</style>');
        fs.writeFileSync(filepath, content, 'utf8');
    }
}

const dirsToScan = ['.', 'fr'];
dirsToScan.forEach(dir => {
    const fullDir = path.join(baseDir, dir);
    if (!fs.existsSync(fullDir)) return;

    fs.readdirSync(fullDir).forEach(file => {
        if (file.endsWith('.html')) {
            const filepath = path.join(fullDir, file);
            if (fs.statSync(filepath).isFile()) {
                processHtmlFile(filepath);
            }
        }
    });
});

console.log('Done');
