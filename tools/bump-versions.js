const fs = require('fs');
const path = require('path');

const VERSION = process.argv[2] || '20261201';
const dir = path.join(__dirname, '..', 'web');
const htmlFiles = fs.readdirSync(dir).filter(f => f.endsWith('.html'));

for (const f of htmlFiles) {
  const p = path.join(dir, f);
  let txt = fs.readFileSync(p, 'utf8');
  txt = txt.replace(/(href="assets\/css\/[^"?]+\.css)(?:\?v=[^"]*)?"/g, `$1?v=${VERSION}"`);
  txt = txt.replace(/(src="assets\/js\/[^"?]+\.js)(?:\?v=[^"]*)?"/g, `$1?v=${VERSION}"`);
  fs.writeFileSync(p, txt, 'utf8');
}

console.log(`Updated CSS and JS version query strings (?v=${VERSION}) across ${htmlFiles.length} HTML files.`);
