import os

PROTOTYPE_DIR = r"d:\DPM\sourcewright-prototype"

def html_template(title, description, body_content, extra_js=None):
    js_tag = f'<script src="js/pages/{extra_js}"></script>' if extra_js else ''
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} | Sourcewright Advisory</title>
  <meta name="description" content="{description}">
  <link rel="stylesheet" href="css/tokens.css">
  <link rel="stylesheet" href="css/base.css">
  <link rel="stylesheet" href="css/components.css">
</head>
<body>
  <div id="utility-bar-mount"></div>
  <div id="header-mount"></div>

  <main id="main-content">
{body_content}
  </main>

  <div id="footer-mount"></div>

  <script src="js/layout.js"></script>
  <script src="js/main.js"></script>
  {js_tag}
</body>
</html>"""

stage_content = """
    <!-- Section A: Hero (white) -->
    <section class="section section--hero" style="background-color: var(--color-white);">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <a href="how-we-work.html">How we work</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">Delivery and installation</span>
        </nav>
        <span class="eyebrow">STAGE 5 OF 6</span>
        <div class="grid-12" style="align-items: start; margin-top: var(--space-12);">
          <div style="grid-column: span 7;">
            <h1 class="display-title" style="margin-bottom: var(--space-16);">Delivery and installation: make, buy or hybrid?</h1>
            <p class="body-lg" style="margin-bottom: var(--space-24);">For many furniture makers, this is where cost, damage and customer trust meet. Here is how to think about it before you decide.</p>
            <div class="caption-text" style="color: var(--color-stone-600);">
              Reviewed by Arjun Rao, Partner, Supply Chain. Updated 8 October 2026.
            </div>
          </div>
          <div style="grid-column: span 5;">
            <div class="content-card" style="background-color: var(--color-white); border: 1px solid var(--color-stone-300); padding: var(--space-24); border-radius: var(--radius-md);">
              <div style="font-weight: 600; font-family: var(--font-serif); font-size: 18px; margin-bottom: var(--space-16); color: var(--color-forest-700);">At a glance</div>
              <div style="display: flex; flex-direction: column; gap: var(--space-12); font-size: var(--font-size-body-sm);">
                <div style="border-bottom: 1px solid var(--color-stone-300); padding-bottom: 8px;">Often in-house when: orders are dense near your workshop</div>
                <div style="border-bottom: 1px solid var(--color-stone-300); padding-bottom: 8px;">Often a partner when: orders are spread over long distances</div>
                <div>Often hybrid when: both situations exist</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Section B: What the stage covers (canvas) -->
    <section class="section section--bordered" style="background-color: var(--color-canvas);">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">What this stage covers</h2>
        <div class="grid-3" style="gap: var(--space-20);">
          <div class="content-card" style="padding: var(--space-20); background-color: var(--color-white);">
            <div style="font-weight: 600; font-size: 16px; color: var(--color-forest-700);">Loading and dispatch</div>
          </div>
          <div class="content-card" style="padding: var(--space-20); background-color: var(--color-white);">
            <div style="font-weight: 600; font-size: 16px; color: var(--color-forest-700);">Transport to the customer</div>
          </div>
          <div class="content-card" style="padding: var(--space-20); background-color: var(--color-white);">
            <div style="font-weight: 600; font-size: 16px; color: var(--color-forest-700);">Unloading and placement</div>
          </div>
          <div class="content-card" style="padding: var(--space-20); background-color: var(--color-white);">
            <div style="font-weight: 600; font-size: 16px; color: var(--color-forest-700);">Assembly at site</div>
          </div>
          <div class="content-card" style="padding: var(--space-20); background-color: var(--color-white);">
            <div style="font-weight: 600; font-size: 16px; color: var(--color-forest-700);">Damage handling and claims</div>
          </div>
          <div class="content-card" style="padding: var(--space-20); background-color: var(--color-white);">
            <div style="font-weight: 600; font-size: 16px; color: var(--color-forest-700);">Customer scheduling and updates</div>
          </div>
        </div>
      </div>
    </section>

    <!-- Section C: Why it is hard (white) -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-24);">Why this decision is hard</h2>
        <div class="grid-2" style="gap: var(--space-32);">
          <p class="body-lg" style="margin: 0;">Delivery looks like a pure cost, so it is often the first stage to be outsourced. But it is also the moment the customer sees your product, so mistakes are expensive and visible. A cheaper delivery quote can lose money through damage, rework and complaints.</p>
          <p class="body-lg" style="margin: 0;">On the other side, building your own crews carries fixed cost. In regions where orders are thin, crews sit idle. The right answer usually differs by region, not by business.</p>
        </div>
      </div>
    </section>

    <!-- Section D: Signals (canvas) -->
    <section class="section section--bordered" style="background-color: var(--color-canvas);">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">What points which way</h2>
        <div class="grid-3" style="gap: var(--space-24);">
          <!-- Make Column -->
          <div class="content-card" style="background-color: var(--color-white); padding: var(--space-24);">
            <div style="margin-bottom: var(--space-16);">
              <span class="verdict-chip verdict-chip--make">Make</span>
            </div>
            <ul style="padding-left: 20px; display: flex; flex-direction: column; gap: var(--space-12); font-size: var(--font-size-body); margin: 0;">
              <li>Dense orders within 60 km</li>
              <li>Frequent made-to-order installs</li>
              <li>High damage rates with partners</li>
              <li>Delivery is a selling point</li>
            </ul>
          </div>

          <!-- Buy Column -->
          <div class="content-card" style="background-color: var(--color-white); padding: var(--space-24);">
            <div style="margin-bottom: var(--space-16);">
              <span class="verdict-chip verdict-chip--buy">Buy</span>
            </div>
            <ul style="padding-left: 20px; display: flex; flex-direction: column; gap: var(--space-12); font-size: var(--font-size-body); margin: 0;">
              <li>Orders spread over many regions</li>
              <li>Mostly flat-pack products</li>
              <li>Volume is low or seasonal</li>
              <li>Partners already meet your damage standard</li>
            </ul>
          </div>

          <!-- Hybrid Column -->
          <div class="content-card" style="background-color: var(--color-white); padding: var(--space-24);">
            <div style="margin-bottom: var(--space-16);">
              <span class="verdict-chip verdict-chip--hybrid">Hybrid</span>
            </div>
            <ul style="padding-left: 20px; display: flex; flex-direction: column; gap: var(--space-12); font-size: var(--font-size-body); margin: 0;">
              <li>A core metro area plus outer regions</li>
              <li>Mix of assembled and flat-pack products</li>
              <li>Volume growing in new regions</li>
              <li>You want to test partners before committing</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- Section E: Questions to ask (white) -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container" style="max-width: 840px;">
        <h2 class="h2-title" style="margin-bottom: var(--space-24);">Questions to answer before you decide</h2>
        <ul style="display: flex; flex-direction: column; gap: var(--space-16); padding-left: 24px; font-size: var(--font-size-body-lg);">
          <li>What share of orders is within 60 km of the workshop?</li>
          <li>What is the damage and rework rate today, by region?</li>
          <li>How busy would own crews be in each region?</li>
          <li>What does each failed delivery cost, including the customer's goodwill?</li>
          <li>How reversible is each option if you are wrong?</li>
          <li>Do partners quote on the same service standard you provide?</li>
          <li>What would make you revisit this decision?</li>
        </ul>
      </div>
    </section>

    <!-- Section F: Common mistakes (canvas) -->
    <section class="section section--bordered" style="background-color: var(--color-canvas);">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">Common mistakes</h2>
        <div class="grid-2" style="gap: var(--space-24);">
          <div class="content-card" style="background-color: var(--color-white); padding: var(--space-24);">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Comparing freight only</h3>
            <p class="body-text" style="margin: 0;">Looking at the delivery quote and ignoring damage, rework and complaints.</p>
          </div>
          <div class="content-card" style="background-color: var(--color-white); padding: var(--space-24);">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Deciding for the whole country</h3>
            <p class="body-text" style="margin: 0;">Using one model everywhere instead of by region or product.</p>
          </div>
          <div class="content-card" style="background-color: var(--color-white); padding: var(--space-24);">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Skipping a pilot</h3>
            <p class="body-text" style="margin: 0;">Moving all volume to a partner before testing quality in one or two regions.</p>
          </div>
          <div class="content-card" style="background-color: var(--color-white); padding: var(--space-24);">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Never revisiting</h3>
            <p class="body-text" style="margin: 0;">Leaving the decision untouched while volumes and rates change.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section G: Related (white) -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container">
        <div class="grid-12" style="gap: var(--space-32); align-items: start;">
          <div style="grid-column: span 7;">
            <div class="callout" style="background-color: var(--color-teak-50); border: 1px solid var(--color-stone-300); border-left: 4px solid var(--color-teak-600); padding: var(--space-24); border-radius: var(--radius-sm);">
              <h3 class="h4-title" style="margin-bottom: var(--space-8);">See this stage in a sample blueprint</h3>
              <p class="body-text" style="margin-bottom: var(--space-16);">Read how a fictional client's delivery decision was reasoned, costed and given revisit triggers.</p>
              <a href="sample-blueprint-delivery.html" class="btn btn--secondary">Open the sample stage detail</a>
            </div>
          </div>
          <div style="grid-column: span 5;">
            <div class="content-card" style="background-color: var(--color-white); border: 1px solid var(--color-stone-300); padding: var(--space-24); border-radius: var(--radius-md);">
              <div style="font-weight: 600; font-family: var(--font-serif); font-size: 18px; margin-bottom: var(--space-16); color: var(--color-forest-700);">Other stages</div>
              <ul style="list-style: none; padding-left: 0; display: flex; flex-direction: column; gap: var(--space-12); font-size: var(--font-size-body);">
                <li><a href="how-we-work.html#stage-1" style="color: var(--color-forest-700); text-decoration: none; font-weight: 500;">Component production</a></li>
                <li><a href="how-we-work.html#stage-2" style="color: var(--color-forest-700); text-decoration: none; font-weight: 500;">Finishing</a></li>
                <li><a href="how-we-work.html#stage-3" style="color: var(--color-forest-700); text-decoration: none; font-weight: 500;">Assembly</a></li>
                <li><a href="how-we-work.html#stage-4" style="color: var(--color-forest-700); text-decoration: none; font-weight: 500;">Warehousing</a></li>
                <li style="font-weight: 600; color: var(--color-ink-900); background-color: var(--color-forest-50); padding: 4px 8px; border-radius: var(--radius-sm);">Delivery and installation (current, marked)</li>
                <li><a href="how-we-work.html#stage-6" style="color: var(--color-forest-700); text-decoration: none; font-weight: 500;">After-sales service</a></li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Section H: FAQ (canvas) -->
    <section class="section section--bordered" style="background-color: var(--color-canvas);">
      <div class="container" style="max-width: 840px;">
        <div class="faq-list" style="display: flex; flex-direction: column; gap: var(--space-16);">
          <!-- Item 1 -->
          <div class="faq-item" style="background-color: var(--color-white); border: 1px solid var(--color-stone-300); border-radius: var(--radius-md); padding: var(--space-20);">
            <div style="font-weight: 600; font-size: 16px; margin-bottom: 8px; color: var(--color-forest-700);">Is outsourcing delivery always cheaper?</div>
            <p class="body-text" style="margin: 0;">Not always. Freight may be cheaper, but damage, rework and complaints can erase the saving. Compare total cost.</p>
          </div>
          <!-- Item 2 -->
          <div class="faq-item" style="background-color: var(--color-white); border: 1px solid var(--color-stone-300); border-radius: var(--radius-md); padding: var(--space-20);">
            <div style="font-weight: 600; font-size: 16px; margin-bottom: 8px; color: var(--color-forest-700);">How many orders justify our own crews?</div>
            <p class="body-text" style="margin: 0;">There is no single number. It depends on distance, density and how busy a crew would be. Our diagnostic measures this for your business.</p>
          </div>
          <!-- Item 3 -->
          <div class="faq-item" style="background-color: var(--color-white); border: 1px solid var(--color-stone-300); border-radius: var(--radius-md); padding: var(--space-20);">
            <div style="font-weight: 600; font-size: 16px; margin-bottom: 8px; color: var(--color-forest-700);">Should we pilot a delivery partner?</div>
            <p class="body-text" style="margin: 0;">Usually yes. Test one or two regions for a set period and track damage rate and on-time delivery before expanding.</p>
          </div>
          <!-- Item 4 -->
          <div class="faq-item" style="background-color: var(--color-white); border: 1px solid var(--color-stone-300); border-radius: var(--radius-md); padding: var(--space-20);">
            <div style="font-weight: 600; font-size: 16px; margin-bottom: 8px; color: var(--color-forest-700);">Can we keep installation in-house and outsource transport?</div>
            <p class="body-text" style="margin: 0;">Yes. Many makers split transport and installation. This is one of the hybrid options we assess.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA Band -->
    <div class="cta-band">
      <div class="container">
        <div class="cta-band__content">
          <div>
            <h2 class="cta-band__title">Ready to work with an independent advisor?</h2>
            <p class="cta-band__desc">Book an initial scoping call with Meera or Arjun to assess your options.</p>
          </div>
          <div class="cta-band__actions">
            <a href="contact.html" class="btn btn--primary">Request a scoping call</a>
          </div>
        </div>
      </div>
    </div>
"""

with open(os.path.join(PROTOTYPE_DIR, "stage-delivery-installation.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Delivery and installation: make, buy or hybrid?", "For many furniture makers, this is where cost, damage and customer trust meet.", stage_content))
print("Wrote stage-delivery-installation.html")
