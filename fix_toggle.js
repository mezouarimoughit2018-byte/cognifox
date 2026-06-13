const fs = require('fs');
const path = require('path');

const baseDir = __dirname;

const en_html = `
            <!-- Language Switcher -->
            <div
                class="flex items-center gap-2 bg-white/5 border border-white/10 rounded-full px-2 py-1 backdrop-blur-sm mr-2">
                <a href="{en_link}"
                    class="text-[10px] font-bold tracking-tighter text-white bg-white/10 rounded-full px-2 py-1">EN</a>
                <a href="{fr_link}"
                    class="text-[10px] font-medium tracking-tighter text-white/50 hover:text-white transition-colors px-2 py-1">FR</a>
            </div>`;

const fr_html = `
            <!-- Language Switcher -->
            <div
                class="flex items-center gap-2 bg-white/5 border border-white/10 rounded-full px-2 py-1 backdrop-blur-sm mr-2">
                <a href="{en_link}"
                    class="text-[10px] font-medium tracking-tighter text-white/50 hover:text-white transition-colors px-2 py-1">EN</a>
                <a href="{fr_link}"
                    class="text-[10px] font-bold tracking-tighter text-white bg-white/10 rounded-full px-2 py-1">FR</a>
            </div>`;

function processFile(filepath, isFr, isComponent) {
    let content = fs.readFileSync(filepath, 'utf8');
    const basename = path.basename(filepath);

    const targetStr = 'class="flex items-center gap-4 z-50 nav-right-alignment"';
    if (!content.includes(targetStr)) return;
    if (content.includes('Language Switcher')) return;

    console.log(`Modifying ${filepath}`);

    let en_link, fr_link, htmlToInsert;

    if (isFr) {
        if (isComponent) {
            en_link = "../index.html";
            fr_link = "index.html";
        } else {
            en_link = `../${basename}`;
            fr_link = `${basename}`;
        }
        htmlToInsert = fr_html.replace('{en_link}', en_link).replace('{fr_link}', fr_link);
    } else {
        if (isComponent) {
            en_link = "index.html";
            fr_link = "fr/index.html";
        } else {
            en_link = `${basename}`;
            fr_link = `fr/${basename}`;
        }
        htmlToInsert = en_html.replace('{en_link}', en_link).replace('{fr_link}', fr_link);
    }

    const idx = content.indexOf(targetStr);
    const insertIdx = content.indexOf('>', idx) + 1;

    const newContent = content.slice(0, insertIdx) + "\n" + htmlToInsert + content.slice(insertIdx);
    fs.writeFileSync(filepath, newContent, 'utf8');
}

const dirsToScan = ['.', 'fr'];
dirsToScan.forEach(dir => {
    const isFr = (dir === 'fr');
    const fullDir = path.join(baseDir, dir);
    if (!fs.existsSync(fullDir)) return;

    fs.readdirSync(fullDir).forEach(file => {
        if (file.endsWith('.html')) {
            const filepath = path.join(fullDir, file);
            if (fs.statSync(filepath).isFile()) {
                const isComponent = file.includes('component');
                processFile(filepath, isFr, isComponent);
            }
        }
    });
});

console.log('Done');
