const fs = require('fs');
let txt = fs.readFileSync('extract/copy-source.txt', 'utf8');

// Frame 1: index.html
txt = txt.replace('Buttons: Primary "Request a diagnostic"', 'Buttons: Primary "Book a free 30-minute call"');
txt = txt.replace('H2: "The question is rarely \'should we outsource?\'"', 'H2: "Is this for you?" H2: "The question is rarely \'should we outsource?\'"');
const f1End = 'Quote 2: "It was the first time an advisor showed me the reasoning, not just a recommendation. I could challenge every number." Neha Bansal, Operations Head, Oakline Living, Noida.';
if (!txt.includes('Questions we hear often')) {
  txt = txt.replace(f1End, f1End + '\nSection I, FAQ (white). H2 "Questions we hear often". Accordion items: "How long does a diagnostic take? −", "What do you need from us? +", "How is the fee set? +".');
}

// Frame 2: services.html
txt = txt.replace('Primary button "Request a diagnostic"', 'Primary button "Book a free 30-minute call"');

// Frame 3: sourcing-blueprint.html
txt = txt.replace('Primary button "Request a diagnostic"', 'Primary button "Book a free 30-minute call"');

// Frame 5: sample-blueprint.html
txt = txt.replace('Secondary button "Request your own diagnostic"', 'Secondary button "Book a free 30-minute call"');

// Frame 8: contact.html
txt = txt.replace('white form card titled "Request a scoping call"', 'white form card titled "Book your free 30-minute scoping call"');
txt = txt.replace('Primary button "Request a scoping call"', 'Primary button "Book a free 30-minute call"');
txt = txt.replace('"I agree to be contacted about my request and to the Privacy policy."', '"I agree that Sourcewright may contact me about this request. See the privacy policy."');

// Frame 11: insights.html
txt = txt.replace('"Previous"', '"(Previous)"');
txt = txt.replace('"Next"', '"(Next)"');

// Frame 12: insight-article.html
txt = txt.replace('"Home / Insights / Delivery"', '"Home / Insights / The 60 km question: when to own your delivery crews"');

// Frame 14: quick-fit-check.html
txt = txt.replace('Below that, Primary button "Request a diagnostic"', 'Below that, Primary button "Book a free 30-minute call"');

// Frame 16: booking-confirmation.html
if (!txt.includes('Make the call more useful')) {
  txt = txt.replace('Section C, Prepare (white). Two columns.', 'Section B.5, Make the call more useful (white). H3 "Make the call more useful". "Share your numbers before we speak. It is optional." Button "Open the diagnostic intake".\nSection C, Prepare (white). Two columns.');
}

fs.writeFileSync('extract/copy-source.txt', txt, 'utf8');
console.log('extract/copy-source.txt updated successfully');
