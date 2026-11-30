const fs = require('fs');
const files = fs.readdirSync('sourcewright-prototype').filter(f => f.endsWith('.html'));
for (const f of files) {
  if (['index.html', 'contact-390.html', 'home-390.html', 'menu-390.html', 'sample-blueprint-390.html', 'styleguide.html'].includes(f)) continue;
  const content = fs.readFileSync('sourcewright-prototype/' + f, 'utf8');
  const hasBreadcrumb = content.includes('breadcrumb');
  console.log(f + ': ' + (hasBreadcrumb ? 'YES' : 'NO'));
  if (f === 'insight-article.html') {
    const idx = content.indexOf('breadcrumb');
    console.log('--- insight-article.html snippet ---');
    console.log(content.slice(idx - 12, idx + 350));
    console.log('------------------------------------');
  }
}
