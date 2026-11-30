const fs = require('fs');
const v2Text = `

=== V2 CHANGES ===
The following customer-experience revisions update the prototype to streamline the customer journey for furniture workshop owners:

1. GLOBAL CTA AND FUNNEL:
- Primary CTA updated across all pages to 'Book a free 30-minute call' (linking to contact.html).
- Header CTA updated to 'Book a free call' (linking to contact.html).
- Utility bar prepended with 'Free 30-minute first call. '.
- Mobile sticky bar added at <= 768px with 'Call' and 'Book a free call' (excluding contact, diagnostic intake, and booking confirmation).

2. HOME PAGE (FRAME 1 / index.html):
- Restructured section flow: Hero with trust line ('Why you can trust our advice' -> independence.html), Stat blocks with 'Led by' strip ('Meera Kapoor, Founding Partner' and 'Arjun Rao, Partner, Supply Chain' -> about.html), 'Is this for you?' strip with 4 profile chips ('Standard catalogue', 'Custom & project-based', 'Growing beyond workshop', 'Weighing automation') linking to who-we-serve.html and Quick fit check, Problem cards ('The question is rarely "should we outsource?"'), Six stages linking to sample-blueprint.html and stage-delivery-installation.html, Deliverable preview ('A blueprint you can read, challenge and act on'), How it works ('From first call to a decision you can act on'), Testimonials ('Rohit Malhotra' and 'Neha Bansal'), Independence ('Advice with no one else\'s interests in it'), Short FAQ ('Questions we hear often': 'How long does a diagnostic take?', 'What do you need from us?', 'How is the fee set?'), and CTA band.
- Hero buttons: Primary 'Book a free 30-minute call' -> contact.html; Secondary 'Take the 6-question fit check' -> quick-fit-check.html; Tertiary 'See a sample blueprint' -> sample-blueprint.html.

3. CONTACT PAGE (FRAME 8 / contact.html):
- Form title: 'Book your free 30-minute scoping call' with subtext 'No cost, no obligation.'
- Submit button: 'Book a free 30-minute call'.
- Direct contact links made tappable (tel:, mailto:, wa.me).
- 'Your role' and 'City and state' made optional.

4. QUICK FIT CHECK (FRAME 14 / quick-fit-check.html):
- Updated results CTAs: 'A good fit', 'Possibly a fit, scope first', and 'A conversation first' link to 'Book a free 30-minute call' -> contact.html.
- 'Probably not the right fit' links to 'Contact us' -> contact.html.

5. BOOKING CONFIRMATION (FRAME 16 / booking-confirmation.html):
- Added optional diagnostic intake card: 'Make the call more useful' ('Share your numbers before we speak. It is optional.') with button 'Open the diagnostic intake' -> diagnostic-intake.html.

6. SAMPLE BLUEPRINT & SOURCING BLUEPRINT:
- Added cross-links: 'See a real example in the Sample Blueprint' -> sample-blueprint.html and 'See how a blueprint is built in the Sourcing Blueprint' -> sourcing-blueprint.html.
- Stage cards 1, 2, 3, 4, 6 on sample-blueprint.html given anchor IDs stage-1 to stage-6 with 'Full reasoning coming soon'.

7. INSIGHTS HUB (FRAME 11 / insights.html):
- Listed built article 'The 60 km question: when to own your delivery crews' first.
- Visible 'Coming soon' badges added to stub cards and featured card.
- Static pagination row removed.

8. INSIGHT ARTICLE (FRAME 12 / insight-article.html):
- Fixed editorial layout: 700px reading column, 240px sidebar, 64px gap from 1024px to 1920px; 100% stacked below 1024px.
- Breadcrumb last item updated to article title 'The 60 km question: when to own your delivery crews'.
`;

let current = fs.readFileSync('extract/copy-source.txt', 'utf8');
if (!current.includes('=== V2 CHANGES ===')) {
  fs.writeFileSync('extract/copy-source.txt', current + v2Text, 'utf8');
  console.log('Appended V2 CHANGES successfully');
} else {
  console.log('V2 CHANGES already present');
}
