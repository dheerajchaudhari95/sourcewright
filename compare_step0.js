const fs = require('fs');
const baseline = JSON.parse(fs.readFileSync('qa/verification/STEP0_BASELINE.json', 'utf8'));

// Now compute current state
const layoutJs = fs.readFileSync('sourcewright-prototype/js/layout.js', 'utf8');
const indexHtml = fs.readFileSync('sourcewright-prototype/index.html', 'utf8');

// Utility bar
const uMatch = layoutJs.match(/<div class="utility-bar__inner">([\s\S]*?)<\/div>/);
const utilityText = uMatch ? uMatch[1].replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim() : '';

// Hero buttons
const heroButtons = [];
const heroBlock = indexHtml.match(/<section class="[^"]*section--hero[^"]*">([\s\S]*?)<\/section>/);
if (heroBlock) {
  const btnMatches = heroBlock[0].matchAll(/<a[^>]+class="[^"]*btn[^"]*"[^>]*href="([^"]*)"[^>]*>([\s\S]*?)<\/a>/g);
  for (const m of btnMatches) {
    heroButtons.push({ text: m[2].replace(/<[^>]+>/g, '').trim(), href: m[1] });
  }
}

// Section order H2s
const h2s = [];
const h2Matches = indexHtml.matchAll(/<h2[^>]*>([\s\S]*?)<\/h2>/g);
for (const m of h2Matches) {
  h2s.push(m[1].replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim());
}

// Desktop nav
const navItems = [];
const navBlock = layoutJs.match(/<nav class="header__nav"[^>]*>([\s\S]*?)<\/nav>/);
if (navBlock) {
  const linkMatches = navBlock[0].matchAll(/<a[^>]*class="nav-item[^"]*"[^>]*href="([^"]*)"[^>]*>([\s\S]*?)<\/a>/g);
  for (const m of linkMatches) {
    navItems.push({ text: m[2].replace(/<[^>]+>/g, '').trim(), href: m[1] });
  }
}

// Mobile menu
const mobileItems = [];
const mobileBlock = layoutJs.match(/<div class="mobile-menu"[^>]*>([\s\S]*?)<\/div>\s*<\/header>/);
if (mobileBlock) {
  const linkMatches = mobileBlock[0].matchAll(/<a[^>]*href="([^"]*)"[^>]*>([\s\S]*?)<\/a>/g);
  for (const m of linkMatches) {
    mobileItems.push({ text: m[2].replace(/<[^>]+>/g, '').trim(), href: m[1] });
  }
}

// Footer links
const footerLinks = [];
const footerBlock = layoutJs.match(/<footer class="footer">([\s\S]*?)<\/footer>/);
if (footerBlock) {
  const linkMatches = footerBlock[0].matchAll(/<a[^>]*href="([^"]*)"[^>]*>([\s\S]*?)<\/a>/g);
  for (const m of linkMatches) {
    footerLinks.push({ text: m[2].replace(/<[^>]+>/g, '').trim(), href: m[1] });
  }
}

const current = {
  utilityBarText: utilityText,
  heroButtons: heroButtons,
  homeSectionOrderH2: h2s,
  desktopNavItems: navItems,
  mobileMenuItems: mobileItems,
  footerLinks: footerLinks
};

fs.writeFileSync('qa/verification/STEP0_COMPARISON.json', JSON.stringify({ baseline, current }, null, 2), 'utf8');
console.log('STEP0_COMPARISON.json written');
console.log(JSON.stringify({ baseline, current }, null, 2));
