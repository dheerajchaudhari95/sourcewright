const fs = require('fs');
let html = fs.readFileSync('sourcewright-prototype/insights.html', 'utf8');

// 1. Remove pagination row
html = html.replace(/<!-- Section E: Pagination -->[\s\S]*?<\/div>\s*<\/div>/, '</div>');

// 2. Add visible Coming soon badge to the 5 stub cards
const stubBadge = '<span class="badge" style="display: inline-block; background-color: var(--color-stone-200); color: var(--color-stone-700); font-size: 11px; font-weight: 600; padding: 2px 8px; border-radius: var(--radius-sm); margin-left: 8px; vertical-align: middle;">Coming soon</span>';

for (let i = 2; i <= 6; i++) {
  const target = '<!-- Article ' + i + ' -->';
  const nextTarget = '<!-- Article ' + i + ' -->\n          <div class="article-card" data-category=';
  // Let's replace the eyebrow line inside Article i
  const regex = new RegExp('(<!-- Article ' + i + ' -->[\\s\\S]*?<span class="eyebrow">)([A-Z]+)(<\\/span>)');
  html = html.replace(regex, '$1$2$3 ' + stubBadge);
}

// Also add to featured article if not already present
if (!html.includes('featured-article-block content-card') || !html.includes('Coming soon')) {
  html = html.replace(/(<span class="eyebrow" style="color: var\(--color-forest-700\);\">DELIVERY<\/span>)/, '$1 ' + stubBadge);
}

fs.writeFileSync('sourcewright-prototype/insights.html', html, 'utf8');
console.log('insights.html updated successfully');
