const fs = require('fs');

const files = fs.readdirSync('sourcewright-prototype').filter(f => f.endsWith('.html'));

let totalRequestDiagnosticButtons = 0;
const counts = [];

for (const f of files) {
  const content = fs.readFileSync('sourcewright-prototype/' + f, 'utf8');
  // Match buttons or links styled as buttons
  const buttonMatches = content.match(/<(?:button|a)[^>]*class="[^"]*btn[^"]*"[^>]*>([\s\S]*?)<\/(?:button|a)>/gi) || [];
  
  let pageReqDiagCount = 0;
  let page30MinCount = 0;
  let pageFreeCallCount = 0;

  for (const b of buttonMatches) {
    const text = b.replace(/<[^>]+>/g, '').trim();
    if (text.toLowerCase().includes('request a diagnostic') || text.toLowerCase().includes('request your own diagnostic')) {
      pageReqDiagCount++;
      totalRequestDiagnosticButtons++;
    }
    if (text === 'Book a free 30-minute call') {
      page30MinCount++;
    }
    if (text === 'Book a free call') {
      pageFreeCallCount++;
    }
  }

  // Also check layout.js injections: header button 'Book a free call' and mobile menu 'Book a free call'
  // On all pages except 390 mobile frames if layout.js is loaded
  counts.push({
    file: f,
    req_diagnostic_buttons: pageReqDiagCount,
    book_free_30min_call: page30MinCount,
    book_free_call: pageFreeCallCount
  });
}

// Check layout.js for "Request a diagnostic"
const layoutJs = fs.readFileSync('sourcewright-prototype/js/layout.js', 'utf8');
const layoutReqMatches = (layoutJs.match(/request a diagnostic/gi) || []).length;

console.log('Total "Request a diagnostic" as button label:', totalRequestDiagnosticButtons);
console.log('Layout.js "Request a diagnostic" occurrences:', layoutReqMatches);
console.log('Per page breakdown:');
console.table(counts);

fs.writeFileSync('qa/verification/H2_COUNTS.json', JSON.stringify({
  totalRequestDiagnosticButtons,
  layoutReqMatches,
  counts
}, null, 2), 'utf8');
