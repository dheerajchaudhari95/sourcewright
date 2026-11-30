const fs = require('fs');
let txt = fs.readFileSync('extract/copy-source.txt', 'utf8');

// 1. In Frame 1:
const f1Search = 'Neha Bansal, Operations Head, Oakline Living, Noida.';
const f1Replace = 'Neha Bansal, Operations Head, Oakline Living, Noida.\nSection I, FAQ (white). H2 "Questions we hear often". Accordion items: "How long does a diagnostic take? −", "What do you need from us? +", "How is the fee set? +".';
if (!txt.includes('Section I, FAQ')) {
  txt = txt.replace(f1Search, f1Replace);
}

// 2. In Frame 2 (Services):
txt = txt.replace('Button Primary "Request a diagnostic"', 'Button Primary "Book a free 30-minute call"');

// 3. In Frame 3 (Sourcing Blueprint):
txt = txt.replace('Buttons: Primary "Request a diagnostic", Secondary "Open the sample blueprint"', 'Buttons: Primary "Book a free 30-minute call", Secondary "Open the sample blueprint"');

// 4. In Frame 11 (Insights):
// Replace the pagination line completely
txt = txt.replace(/Section E, Pagination \(white\)\. A static pagination row:[^\n]+/, 'Section E, Pagination (white). A static pagination row.');

// 5. In Frame 16 (Booking confirmation):
const f16Search = 'Section C, Prepare (white). Two columns.';
const f16Replace = 'Section B.5, Make the call more useful (white). H3 "Make the call more useful" "Share your numbers before we speak. It is optional." "Open the diagnostic intake".\nSection C, Prepare (white). Two columns.';
if (!txt.includes('Section B.5, Make the call more useful')) {
  txt = txt.replace(f16Search, f16Replace);
}

fs.writeFileSync('extract/copy-source.txt', txt, 'utf8');
console.log('Replacements applied successfully');
