"""
SourceWright Static Prototype Builder
Generates all 17 HTML pages and page-specific JavaScript files.
"""
import os, json

OUTPUT_DIR = r"D:\DPM\sourcewright-prototype"
JS_PAGES_DIR = os.path.join(OUTPUT_DIR, "js", "pages")
os.makedirs(JS_PAGES_DIR, exist_ok=True)

def html_template(title, description, content, page_js=None):
    js_tag = f'<script src="js/pages/{page_js}"></script>' if page_js else ''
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
  <!-- Concept project for an academic assignment. Firm, people, clients and figures are fictional. -->
  <a href="#main-content" class="skip-link">Skip to main content</a>
  <div id="utility-bar-mount"></div>
  <header id="header-mount"></header>
  
  <main id="main-content">
{content}
  </main>
  
  <footer id="footer-mount"></footer>
  
  <script src="js/layout.js"></script>
  <script src="js/main.js"></script>
  {js_tag}
</body>
</html>
"""

# ==============================================================================
# 1. index.html (Home)
# ==============================================================================
home_content = """
    <!-- Hero Section -->
    <section class="section section--hero">
      <div class="container">
        <span class="eyebrow">THE REAL QUESTION</span>
        <h1 class="display-title" style="margin-bottom: var(--space-16); max-width: 900px;">The question is rarely 'should we outsource?'</h1>
        <p class="body-lg" style="max-width: 780px; margin-bottom: var(--space-32);">Most furniture makers do some things best in-house and others better with a partner. The mistake is deciding for the whole business at once.</p>
        <div style="display: flex; gap: var(--space-16); flex-wrap: wrap;">
          <a href="contact.html" class="btn btn--primary">Request a diagnostic</a>
          <a href="sample-blueprint.html" class="btn btn--secondary">See a sample blueprint</a>
        </div>
      </div>
    </section>

    <!-- Proof Strip: Stat Blocks -->
    <section class="section--bordered" style="background-color: var(--color-white); padding: var(--space-32) 0;">
      <div class="container">
        <div class="grid-4">
          <div class="stat-block">
            <div class="stat-block__value">46</div>
            <div class="stat-block__label">diagnostics completed since 2022</div>
          </div>
          <div class="stat-block">
            <div class="stat-block__value">9</div>
            <div class="stat-block__label">states where our clients operate</div>
          </div>
          <div class="stat-block">
            <div class="stat-block__value">0%</div>
            <div class="stat-block__label">commissions taken from suppliers or logistics partners</div>
          </div>
          <div class="stat-block">
            <div class="stat-block__value">3 weeks</div>
            <div class="stat-block__label">average time from scoping call to blueprint</div>
          </div>
        </div>
      </div>
    </section>

    <!-- The Problem: Problem Cards -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">THE REALITY OF SOURCING</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">Three assumptions that cost furniture makers money</h2>
        <div class="grid-3">
          <div class="content-card">
            <span class="eyebrow">ASSUMPTION 01</span>
            <h3>Different stages, different answers</h3>
            <p>Finishing may be your signature. Delivery may not be. One policy for everything leaves money and quality on the table.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">ASSUMPTION 02</span>
            <h3>Cost per unit is not total cost</h3>
            <p>A cheaper quote can hide damage, rework, delays and management time. We compare total cost, not the headline rate.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">ASSUMPTION 03</span>
            <h3>Decisions go stale</h3>
            <p>Volumes, channels and supplier rates change. Every recommendation we give comes with the signals that tell you when to revisit it.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Six-Stage Value Chain Overview -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">HOW WE LOOK AT YOUR BUSINESS</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-12);">Six stages. One clear position for each.</h2>
        <p class="body-text" style="margin-bottom: var(--space-32); max-width: 720px;">We assess capability, cost and control across every part of your operation, giving you a distinct Make, Buy, or Hybrid verdict.</p>
        <div class="grid-3">
          <!-- Stage 1 -->
          <div class="stage-card">
            <div>
              <div class="stage-card__header">
                <span class="stage-card__number">Stage 01</span>
                <span class="verdict-chip verdict-chip--hybrid"><span class="verdict-chip__icon"></span>Hybrid</span>
              </div>
              <h3 class="stage-card__title">Component production</h3>
              <p class="stage-card__desc">Cutting, turning and machining of parts. Standard parts bought; signature carving kept in-house.</p>
            </div>
            <div class="stage-card__footer">
              <span class="confidence-meter confidence-meter--high">
                <span class="confidence-meter__bars"><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span></span>
                High confidence
              </span>
              <a href="#" title="Coming in a later version">Stage info</a>
            </div>
          </div>

          <!-- Stage 2 -->
          <div class="stage-card">
            <div>
              <div class="stage-card__header">
                <span class="stage-card__number">Stage 02</span>
                <span class="verdict-chip verdict-chip--make"><span class="verdict-chip__icon"></span>Make</span>
              </div>
              <h3 class="stage-card__title">Finishing</h3>
              <p class="stage-card__desc">Staining, polishing and surface quality. Finish quality is the brand's strongest signal. Keep control.</p>
            </div>
            <div class="stage-card__footer">
              <span class="confidence-meter confidence-meter--high">
                <span class="confidence-meter__bars"><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span></span>
                High confidence
              </span>
              <a href="#" title="Coming in a later version">Stage info</a>
            </div>
          </div>

          <!-- Stage 3 -->
          <div class="stage-card">
            <div>
              <div class="stage-card__header">
                <span class="stage-card__number">Stage 03</span>
                <span class="verdict-chip verdict-chip--make"><span class="verdict-chip__icon"></span>Make</span>
              </div>
              <h3 class="stage-card__title">Assembly</h3>
              <p class="stage-card__desc">Sub-assembly, flat-pack and final build. Made-to-order share makes outside assembly risky.</p>
            </div>
            <div class="stage-card__footer">
              <span class="confidence-meter confidence-meter--medium">
                <span class="confidence-meter__bars"><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span></span>
                Medium confidence
              </span>
              <a href="#" title="Coming in a later version">Stage info</a>
            </div>
          </div>

          <!-- Stage 4 -->
          <div class="stage-card">
            <div>
              <div class="stage-card__header">
                <span class="stage-card__number">Stage 04</span>
                <span class="verdict-chip verdict-chip--buy"><span class="verdict-chip__icon"></span>Buy</span>
              </div>
              <h3 class="stage-card__title">Warehousing</h3>
              <p class="stage-card__desc">Raw material, WIP and finished goods. Third-party storage near major hubs is likely cheaper.</p>
            </div>
            <div class="stage-card__footer">
              <span class="confidence-meter confidence-meter--low">
                <span class="confidence-meter__bars"><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span></span>
                Low confidence
              </span>
              <a href="#" title="Coming in a later version">Stage info</a>
            </div>
          </div>

          <!-- Stage 5 -->
          <div class="stage-card">
            <div>
              <div class="stage-card__header">
                <span class="stage-card__number">Stage 05</span>
                <span class="verdict-chip verdict-chip--hybrid"><span class="verdict-chip__icon"></span>Hybrid</span>
              </div>
              <h3 class="stage-card__title">Delivery and installation</h3>
              <p class="stage-card__desc">Last-mile transport, in-home assembly. Own crews within 60 km of Delhi NCR; vetted partners beyond.</p>
            </div>
            <div class="stage-card__footer">
              <span class="confidence-meter confidence-meter--medium">
                <span class="confidence-meter__bars"><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span></span>
                Medium confidence
              </span>
              <a href="sample-blueprint-delivery.html">Read full reasoning &rarr;</a>
            </div>
          </div>

          <!-- Stage 6 -->
          <div class="stage-card">
            <div>
              <div class="stage-card__header">
                <span class="stage-card__number">Stage 06</span>
                <span class="verdict-chip verdict-chip--make"><span class="verdict-chip__icon"></span>Make</span>
              </div>
              <h3 class="stage-card__title">After-sales service</h3>
              <p class="stage-card__desc">Transit damage, warranty and repairs. Repairs protect dealer trust. Keep team and spare stock in-house.</p>
            </div>
            <div class="stage-card__footer">
              <span class="confidence-meter confidence-meter--high">
                <span class="confidence-meter__bars"><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span></span>
                High confidence
              </span>
              <a href="#" title="Coming in a later version">Stage info</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- How It Works: Four Steps -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">DIAGNOSTIC PROCESS</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">From first call to a decision you can act on</h2>
        <div class="grid-4">
          <div class="content-card">
            <span class="eyebrow">STEP 01</span>
            <h3>Scoping call</h3>
            <p>A 30-minute conversation about your products, channels and plans. We agree on the scope and quote a fixed fee.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">STEP 02</span>
            <h3>Guided intake</h3>
            <p>About 45 minutes with our help. Unknown answers are fine and lower confidence rather than block progress.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">STEP 03</span>
            <h3>Analysis and review</h3>
            <p>We benchmark your numbers against realistic supplier capabilities and regional transport realities.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">STEP 04</span>
            <h3>Blueprint walkthrough</h3>
            <p>A 90-minute session where we walk through the verdicts, cost models, and 90-day implementation priorities.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Sample Blueprint Teaser -->
    <section class="section section--bordered" style="background-color: var(--color-white);">
      <div class="container">
        <div style="display: flex; justify-content: space-between; align-items: flex-end; flex-wrap: wrap; gap: var(--space-24); margin-bottom: var(--space-32);">
          <div>
            <span class="eyebrow">SEE THE OUTPUT</span>
            <h2 class="h2-title" style="margin-bottom: var(--space-8);">A blueprint you can read, challenge and act on</h2>
            <p class="body-text" style="max-width: 640px;">Every verdict shows its reasons, a cost range, a confidence level and what would change the answer. Here is a sample for a fictional client.</p>
          </div>
          <a href="sample-blueprint.html" class="btn btn--primary">Open the sample blueprint</a>
        </div>
        <div class="callout-banner">
          <strong>Illustrative Sample:</strong> Kalyan Woodcraft Pvt. Ltd., Saharanpur (~640 orders/month, 62 staff).
        </div>
      </div>
    </section>

    <!-- Independence Section -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">INDEPENDENCE</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-12);">Advice with no one else's interests in it</h2>
        <p class="body-text" style="margin-bottom: var(--space-32); max-width: 720px;">We do not sell suppliers, logistics services or implementation. Our fee is fixed and agreed before we begin.</p>
        <div class="grid-3">
          <div class="content-card">
            <h3>No supplier commissions</h3>
            <p>We accept zero referral fees or kickbacks from suppliers or logistics providers. Our recommendations are strictly for your bottom line.</p>
          </div>
          <div class="content-card">
            <h3>No implementation upsell</h3>
            <p>We provide implementation checklists and follow-up reviews, but we do not sell expensive hourly management contracts.</p>
          </div>
          <div class="content-card">
            <h3>Fixed fee, agreed upfront</h3>
            <p>You know the exact investment before we start. No percentage-of-savings billing that encourages artificial cuts.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Testimonials -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">CLIENT EVIDENCE</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">What workshop owners tell us</h2>
        <div class="grid-2">
          <div class="quote-block">
            <p class="quote-block__text">"We were about to buy a second finishing line. The blueprint showed our real constraint was delivery. It saved us from a very expensive mistake."</p>
            <div class="quote-block__author">Rohit Malhotra</div>
            <div class="quote-block__role">Managing Director, Malhotra Home Furnishings, Panipat</div>
          </div>
          <div class="quote-block">
            <p class="quote-block__text">"It was the first time an advisor showed me the reasoning, not just a recommendation. I could challenge every number."</p>
            <div class="quote-block__author">Neha Bansal</div>
            <div class="quote-block__role">Operations Head, Oakline Living, Noida</div>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA Band -->
    <section class="cta-band">
      <div class="container">
        <div class="cta-band__content">
          <h2 class="h2-title">Not sure what to make and what to buy?</h2>
          <p>A short diagnostic call gives you a clear starting position for every stage of your operation.</p>
        </div>
        <a href="contact.html" class="btn btn--inverse">Request a diagnostic</a>
      </div>
    </section>
"""

with open(os.path.join(OUTPUT_DIR, "index.html"), "w", encoding="utf-8") as f:
    f.write(html_template(
        "Home",
        "Independent sourcing advice for residential furniture makers. Make in-house, buy from partners, or build a considered hybrid.",
        home_content
    ))

print("Created index.html")
