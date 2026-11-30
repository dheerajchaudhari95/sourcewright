const fs = require('fs');
const path = require('path');

function scan(dir, regex, label) {
  const hits = [];
  function walk(d) {
    for (const f of fs.readdirSync(d)) {
      if (f === 'node_modules' || f === '.git') continue;
      const p = path.join(d, f);
      if (fs.statSync(p).isDirectory()) walk(p);
      else if (/\.(html|js|css|md|txt)$/i.test(f)) {
        const lines = fs.readFileSync(p, 'utf8').split('\n');
        lines.forEach((l, i) => {
          if (regex.test(l)) hits.push(`${p}:${i + 1}: ${l.trim().slice(0, 120)}`);
        });
      }
    }
  }
  walk(dir);
  console.log(`\n=== ${label} (${hits.length}) ===`);
  hits.forEach(h => console.log(h));
}

scan('sourcewright-prototype', /sample-blueprint-delivery\.html|Request a blueprint for your business/i, 'delivery/request-blueprint');
scan('sourcewright-prototype', /\b(pdf|download)/i, 'pdf/download in prototype');
scan('extract', /\b(pdf|download)/i, 'pdf/download in extract');
