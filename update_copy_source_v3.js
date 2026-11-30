const fs = require('fs');
let txt = fs.readFileSync('extract/copy-source.txt', 'utf8');

// 1. Frame 1: Home deliverable preview button
txt = txt.replace('Primary button "Open the sample blueprint"', 'Primary button "Read the sample blueprint"');

// 2. Frame 3: Sourcing Blueprint secondary button
txt = txt.replace('Secondary "Open the sample blueprint"', 'Secondary "Read the sample blueprint"');

// 3. Replace Frame 5 block
const f5Start = txt.indexOf('FRAME 5:');
const f6Start = txt.indexOf('FRAME 6:');
const f6End = txt.indexOf('GLOBAL RULES', f6Start);

const newF5 = `FRAME 5: "Sample Blueprint Gateway - Desktop 1440"
Section A, Hero (white). Breadcrumb "Home / Sample Blueprint". Eyebrow "SAMPLE BLUEPRINT". H1: "See exactly what you receive". Body L: "This is a complete sample Sourcing Blueprint for a fictional client. It has the same structure and level of detail as the one a real client receives after a Sourcing Diagnostic." Link: "See how a blueprint is built in the Sourcing Blueprint". Buttons: Primary "Read the sample blueprint", Secondary "Book a free 30-minute call".
Section B, Document preview (canvas). H2 "Inside the 12-page blueprint". "Kalyan Woodcraft Pvt. Ltd., Saharanpur. Residential furniture maker, 62 staff, about 640 orders a month. Select any page to open it in the full document." Four scaled live previews: Page 1: Cover, Page 3: Executive summary, Page 5: Stage 1 (Hybrid), Page 9: Stage 5 (Hybrid).
Section C, Contents (white). H2 "What is inside". "Twelve pages covering the client's six operational stages, total cost comparisons, a 90-day action plan and revisit triggers." Button "Open full document". List: "1. Cover and document details Page 1", "2. Contents and how to read this document Page 2", "3. Executive summary Page 3", "4. Client snapshot and method Page 4", "5. Stage 1: Component production Page 5", "6. Stage 2: Finishing Page 6", "7. Stage 3: Assembly Page 7", "8. Stage 4: Warehousing Page 8", "9. Stage 5: Delivery and installation Page 9", "10. Stage 6: After-sales service Page 10", "11. First 90 days roadmap Page 11", "12. Assumptions, revisit schedule and sign-off Page 12".
Section D, Legend (canvas). H2 "How to read a blueprint". "Make: do it in-house" "Used when the stage is central to your advantage, or when external supply carries unacceptable quality or control risk."; "Buy: use an external partner" "Used when specialist partners can do the work at lower total cost without putting brand or customer trust at risk."; "Hybrid: split by product, region or volume" "Used when one rule for the whole stage is wrong, such as owning delivery near the factory and partnering far away."
Section E, Verdicts at a glance (white). H2 "Verdicts at a glance". Six rows linking to stage pages: "1. Component production" Hybrid High; "2. Finishing" Make High; "3. Assembly" Make Medium; "4. Warehousing" Buy Low; "5. Delivery and installation" Hybrid Medium; "6. After-sales service" Make High.

`;

const docHtml = fs.readFileSync('sourcewright-prototype/sample-blueprint-document.html', 'utf8');
// Extract all h1-h4 and li text from docHtml for Frame 6 canonical record
const tags = [];
const matches = docHtml.matchAll(/<(h1|h2|h3|h4|li)[^>]*>([\s\S]*?)<\/\1>/gi);
for (const m of matches) {
  const clean = m[2].replace(/<[^>]+>/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
  if (clean) tags.push(`"${clean}"`);
}
const newF6 = `FRAME 6: "Sample Blueprint Document - 12 Pages"
Client-facing 12-page A4 document for Kalyan Woodcraft Pvt. Ltd., Saharanpur (Reference SB-2026-S01, Issued 15 October 2026, Version 1.0).
Key headings and items: ${tags.join('; ')}.
Also includes: "Sample for a fictional client, Kalyan Woodcraft Pvt. Ltd. Figures are illustrative.", "Sourcewright Advisory | Confidential, prepared for the named client only", "Rs 2,900 to 3,600", "Rs 2,200 to 2,900", "Rs 2,400 to 3,000".

`;

txt = txt.slice(0, f5Start) + newF5 + newF6 + txt.slice(f6End);
fs.writeFileSync('extract/copy-source.txt', txt, 'utf8');
console.log('Updated copy-source.txt Frames 1, 3, 5, 6');
