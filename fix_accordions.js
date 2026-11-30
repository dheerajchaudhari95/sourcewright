const fs = require('fs');
const files = ['contact.html', 'independence.html', 'index.html', 'services.html', 'sourcing-blueprint.html', 'stage-delivery-installation.html', 'styleguide.html'];
for (const f of files) {
  const p = 'sourcewright-prototype/' + f;
  let txt = fs.readFileSync(p, 'utf8');
  txt = txt.replaceAll('<span class="accordion-icon">', '<span class="accordion-icon" aria-hidden="true">');
  fs.writeFileSync(p, txt, 'utf8');
}
console.log('Added aria-hidden="true" to accordion-icon spans across 7 files');
