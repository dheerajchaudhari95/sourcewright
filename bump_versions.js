const fs = require('fs');
const path = require('path');

const VERSION = '20261201';
const dir = 'sourcewright-prototype';
const htmlFiles = fs.readdirSync(dir).filter(f => f.endsWith('.html'));

for (const f of htmlFiles) {
  const p = path.join(dir, f);
  let txt = fs.readFileSync(p, 'utf8');
  // Replace local css/... and js/... without or with existing ?v=
  txt = txt.replace(/(href="css\/[^"?]+\.css)(?:\?v=[^"]*)?"/g, `$1?v=${VERSION}"`);
  txt = txt.replace(/(src="js\/[^"?]+\.js)(?:\?v=[^"]*)?"/g, `$1?v=${VERSION}"`);
  fs.writeFileSync(p, txt, 'utf8');
}

console.log(`Updated CSS and JS version query strings (?v=${VERSION}) across ${htmlFiles.length} HTML files.`);
