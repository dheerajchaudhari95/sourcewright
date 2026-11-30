const fs = require('fs');

const layoutJs = fs.readFileSync('sourcewright-prototype/js/layout.js', 'utf8');
const indexHtml = fs.readFileSync('sourcewright-prototype/index.html', 'utf8');

// Utility bar
const uMatch = layoutJs.match(/<span class="utility-bar__tagline">([\s\S]*?)<\/span>/);
const utilityText = uMatch ? uMatch[1].trim() : '';

// Hero buttons
const heroButtons = [];
const heroBtnMatches = indexHtml.match(/<div class="flex gap-16 mb-16" style="flex-wrap: wrap">([\s\S]*?)<\/div>/);
if (heroBtnMatches) {
  const matches = heroBtnMatches[0].matchAll(/<a[^>]+href="([^"]+)"[^>]*>([\s\S]*?)<\/a>/g);
  for (const m of matches) {
    heroButtons.push({ text: m[2].replace(/<[^>]+>/g, '').trim(), href: m[1] });
  }
}

// Home section H2s
const h2s = [];
const h2Matches = indexHtml.matchAll(/<h2[^>]*>([\s\S]*?)<\/h2>/g);
for (const m of h2Matches) {
  h2s.push(m[1].replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim());
}

// Nav items
const navItems = [];
const navMatches = layoutJs.matchAll(/<a href="([^"]+)" class="nav__link[^"]*">([\s\S]*?)<\/a>/g);
for (const m of navMatches) {
  navItems.push({ text: m[2].trim(), href: m[1] });
}

// Mobile menu items
const mobileItems = [];
const mobileMatches = layoutJs.matchAll(/<a href="([^"]+)" class="mobile-menu__link[^"]*">([\s\S]*?)<\/a>/g);
for (const m of mobileMatches) {
  mobileItems.push({ text: m[2].trim(), href: m[1] });
}

// Footer links
const footerLinks = [];
const footerMatches = layoutJs.matchAll(/<a href="([^"]+)" class="footer__link">([\s\S]*?)<\/a>/g);
for (const m of footerMatches) {
  footerLinks.push({ text: m[2].trim(), href: m[1] });
}

const baseline = JSON.parse(fs.readFileSync('qa/verification/STEP0_BASELINE.json', 'utf8'));
const current = {
  utility_bar: utilityText,
  home_hero_buttons: heroButtons,
  home_section_order_h2: h2s,
  desktop_nav_items: navItems.map(i => i.text),
  mobile_menu_items: mobileItems.map(i => i.text),
  footer_links: footerLinks
};

fs.writeFileSync('qa/verification/STEP0_COMPARISON.json', JSON.stringify({ baseline, current }, null, 2), 'utf8');
console.log('STEP0_COMPARISON.json generated successfully');
console.log(JSON.stringify({ baseline, current }, null, 2));
