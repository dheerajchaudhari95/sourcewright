const fs = require('fs');
let txt = fs.readFileSync('extract/copy-source.txt', 'utf8');

// Frame 1
txt = txt.replace('captioned "Sample blueprint overview"', 'captioned "Sample Sourcing Blueprint: Kalyan Woodcraft Pvt. Ltd."');

// Frame 3
txt = txt.replace('Image Placeholder 4:3 "Blueprint overview page"', 'Live Cover Preview "Sample Sourcing Blueprint: Kalyan Woodcraft Pvt. Ltd."');

// Frame 10 and 12
txt = txt.replaceAll('"Open the sample stage detail"', '"See how this stage appears in the sample blueprint"');

// Frame 6
const f6Start = txt.indexOf('FRAME 6:');
const f6End = txt.indexOf('GLOBAL RULES', f6Start);

const docHtml = fs.readFileSync('sourcewright-prototype/sample-blueprint-document.html', 'utf8');
const tags = [];
const matches = docHtml.matchAll(/<(h1|h2|h3|h4|li)\b[^>]*>([\s\S]*?)<\/\1>/gi);
for (const m of matches) {
  const clean = m[2].replace(/<[^>]+>/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
  if (clean) tags.push(`"${clean}"`);
}
const newF6 = `FRAME 6: Sample Blueprint Document (12 Pages)
Client-facing 12-page A4 document for Kalyan Woodcraft Pvt. Ltd., Saharanpur (Reference SB-2026-S01, Issued 15 October 2026, Version 1.0).
Key headings and items: ${tags.join('; ')}.
Also includes: "Sample for a fictional client, Kalyan Woodcraft Pvt. Ltd. Figures are illustrative.", "Sourcewright Advisory | Confidential, prepared for the named client only", "Rs 2,900 to 3,600", "Rs 2,200 to 2,900", "Rs 2,400 to 3,000".

`;

txt = txt.slice(0, f6Start) + newF6 + txt.slice(f6End);
fs.writeFileSync('extract/copy-source.txt', txt, 'utf8');
console.log('Fixed copy-source.txt');
