const fs = require('fs');
const path = require('path');

const SITE_URL = 'https://SITE_URL';
const WEB_DIR = path.resolve(__dirname, '..', 'web');
const EXCLUDE = new Set([
  'styleguide.html',
  'booking-confirmation.html',
  'sample-blueprint-delivery.html',
  '404.html'
]);

const pages = fs.readdirSync(WEB_DIR)
  .filter(f => f.endsWith('.html') && !EXCLUDE.has(f))
  .sort();

const urls = pages.map(p => {
  const loc = p === 'index.html' ? `${SITE_URL}/` : `${SITE_URL}/${p}`;
  return `  <url>\n    <loc>${loc}</loc>\n  </url>`;
}).join('\n');

const xml = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls}\n</urlset>\n`;

fs.writeFileSync(path.join(WEB_DIR, 'sitemap.xml'), xml, 'utf8');
console.log(`Generated web/sitemap.xml with ${pages.length} public URLs.`);
