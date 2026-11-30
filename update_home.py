import os

OUTPUT_DIR = r"d:\DPM\sourcewright-prototype"
JS_PAGES_DIR = os.path.join(OUTPUT_DIR, "js", "pages")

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

# ==============================================================================
# FRAME 1: index.html (Home)
# ==============================================================================
home_content = """
    <!-- Section A: Hero -->
    <section class="section section--hero">
      <div class="container">
        <div class="grid-12">
          <!-- Left Col (7/12) -->
          <div style="grid-column: span 7;">
            <span class="eyebrow">INDEPENDENT SOURCING ADVISORY</span>
            <h1 class="display-title" style="margin-bottom: var(--space-20);">Know what to make, what to buy, and what to share. Stage by stage.</h1>
            <p class="body-lg" style="margin-bottom: var(--space-28); max-width: 620px;">Sourcewright helps residential furniture makers in India decide, for each stage of their operation, whether to produce in-house, partner with specialists, or run a considered hybrid. We take no commissions from suppliers, so our advice stays yours.</p>
            <div style="display: flex; gap: var(--space-16); flex-wrap: wrap; margin-bottom: var(--space-20);">
              <a href="contact.html" class="btn btn--primary">Request a diagnostic</a>
              <a href="sample-blueprint.html" class="btn btn--secondary">See a sample blueprint</a>
            </div>
            <p class="caption-text" style="color: var(--color-stone-600);">Trusted by furniture makers across Uttar Pradesh, Haryana, Punjab, Delhi NCR and Rajasthan.</p>
          </div>

          <!-- Right Col (5/12) -->
          <div style="grid-column: span 5;">
            <div class="content-card" style="box-shadow: 0 4px 20px rgba(0,0,0,0.06); padding: var(--space-24);">
              <h2 class="h4-title" style="margin-bottom: var(--space-16); font-size: 18px;">Six stages, six decisions</h2>
              <div style="display: flex; flex-direction: column; gap: var(--space-12);">
                <div style="display: flex; align-items: center; justify-content: space-between; border-bottom: 1px solid var(--color-forest-50); padding-bottom: 8px;">
                  <span class="body-sm"><strong>1</strong> Component production</span>
                  <div style="display: flex; gap: 6px; align-items: center;">
                    <span class="chip chip--hybrid">Hybrid</span>
                    <span class="meter meter--high" title="High confidence">High</span>
                  </div>
                </div>
                <div style="display: flex; align-items: center; justify-content: space-between; border-bottom: 1px solid var(--color-forest-50); padding-bottom: 8px;">
                  <span class="body-sm"><strong>2</strong> Finishing</span>
                  <div style="display: flex; gap: 6px; align-items: center;">
                    <span class="chip chip--make">Make</span>
                    <span class="meter meter--high" title="High confidence">High</span>
                  </div>
                </div>
                <div style="display: flex; align-items: center; justify-content: space-between; border-bottom: 1px solid var(--color-forest-50); padding-bottom: 8px;">
                  <span class="body-sm"><strong>3</strong> Assembly</span>
                  <div style="display: flex; gap: 6px; align-items: center;">
                    <span class="chip chip--make">Make</span>
                    <span class="meter meter--medium" title="Medium confidence">Medium</span>
                  </div>
                </div>
                <div style="display: flex; align-items: center; justify-content: space-between; border-bottom: 1px solid var(--color-forest-50); padding-bottom: 8px;">
                  <span class="body-sm"><strong>4</strong> Warehousing</span>
                  <div style="display: flex; gap: 6px; align-items: center;">
                    <span class="chip chip--buy">Buy</span>
                    <span class="meter meter--low" title="Low confidence">Low</span>
                  </div>
                </div>
                <div style="display: flex; align-items: center; justify-content: space-between; border-bottom: 1px solid var(--color-forest-50); padding-bottom: 8px;">
                  <span class="body-sm"><strong>5</strong> Delivery and installation</span>
                  <div style="display: flex; gap: 6px; align-items: center;">
                    <span class="chip chip--hybrid">Hybrid</span>
                    <span class="meter meter--medium" title="Medium confidence">Medium</span>
                  </div>
                </div>
                <div style="display: flex; align-items: center; justify-content: space-between;">
                  <span class="body-sm"><strong>6</strong> After-sales service</span>
                  <div style="display: flex; gap: 6px; align-items: center;">
                    <span class="chip chip--make">Make</span>
                    <span class="meter meter--high" title="High confidence">High</span>
                  </div>
                </div>
              </div>
              <div class="caption-text" style="color: var(--color-stone-600); margin-top: var(--space-16); border-top: 1px solid var(--color-stone-300); padding-top: 8px;">
                Illustrative sample, fictional client.
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Section B: Proof strip -->
    <section style="background-color: var(--color-forest-700); color: var(--color-white); padding: var(--space-48) 0;">
      <div class="container">
        <div class="grid-4">
          <div class="stat-block">
            <span class="stat-block__number" style="color: var(--color-white);">46</span>
            <span class="stat-block__label" style="color: var(--color-forest-50);">diagnostics completed since 2022</span>
          </div>
          <div class="stat-block">
            <span class="stat-block__number" style="color: var(--color-white);">9</span>
            <span class="stat-block__label" style="color: var(--color-forest-50);">states where our clients operate</span>
          </div>
          <div class="stat-block">
            <span class="stat-block__number" style="color: var(--color-white);">0</span>
            <span class="stat-block__label" style="color: var(--color-forest-50);">commissions taken from suppliers or logistics partners</span>
          </div>
          <div class="stat-block">
            <span class="stat-block__number" style="color: var(--color-white);">3 weeks</span>
            <span class="stat-block__label" style="color: var(--color-forest-50);">average time from scoping call to blueprint</span>
          </div>
        </div>
      </div>
    </section>

    <!-- Section C: The problem -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">THE REAL QUESTION</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-12);">The question is rarely 'should we outsource?'</h2>
        <p class="body-lg" style="max-width: 800px; margin-bottom: var(--space-32);">Most furniture makers do some things best in-house and others better with a partner. The mistake is deciding for the whole business at once.</p>
        <div class="grid-3">
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Different stages, different answers</h3>
            <p class="body-text">Finishing may be your signature. Delivery may not be. One policy for everything leaves money and quality on the table.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Cost per unit is not total cost</h3>
            <p class="body-text">A cheaper quote can hide damage, rework, delays and management time. We compare total cost, not the headline rate.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Decisions go stale</h3>
            <p class="body-text">Volumes, channels and supplier rates change. Every recommendation we give comes with the signals that tell you when to revisit it.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section D: The six-stage chain -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container">
        <span class="eyebrow">HOW WE LOOK AT YOUR BUSINESS</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">Six stages. One clear position for each.</h2>
        <div class="grid-3">
          <div class="stage-card">
            <div class="stage-card__number">1</div>
            <h3 class="stage-card__title">Component production</h3>
            <p class="stage-card__desc">Cutting, turning and machining of parts.</p>
          </div>
          <div class="stage-card">
            <div class="stage-card__number">2</div>
            <h3 class="stage-card__title">Finishing</h3>
            <p class="stage-card__desc">Staining, polishing and surface quality.</p>
          </div>
          <div class="stage-card">
            <div class="stage-card__number">3</div>
            <h3 class="stage-card__title">Assembly</h3>
            <p class="stage-card__desc">Putting components into finished pieces.</p>
          </div>
          <div class="stage-card">
            <div class="stage-card__number">4</div>
            <h3 class="stage-card__title">Warehousing</h3>
            <p class="stage-card__desc">Storing parts and finished goods.</p>
          </div>
          <div class="stage-card">
            <div class="stage-card__number">5</div>
            <h3 class="stage-card__title">Delivery and installation</h3>
            <p class="stage-card__desc">Getting furniture to homes, assembled.</p>
          </div>
          <div class="stage-card">
            <div class="stage-card__number">6</div>
            <h3 class="stage-card__title">After-sales service</h3>
            <p class="stage-card__desc">Repairs, replacements and warranty.</p>
          </div>
        </div>
        <div style="margin-top: var(--space-32);">
          <a href="how-we-work.html" class="btn btn--secondary">Read how we decide &rarr;</a>
        </div>
      </div>
    </section>

    <!-- Section E: How it works -->
    <section class="section section--bordered">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">From first call to a decision you can act on</h2>
        <div class="grid-4">
          <div class="content-card">
            <span class="eyebrow">STEP 1</span>
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Scoping call</h3>
            <p class="body-text">A 30-minute conversation about your products, channels and plans.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">STEP 2</span>
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Guided intake</h3>
            <p class="body-text">About 45 minutes with our help. Unknown answers are fine and lower confidence rather than block progress.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">STEP 3</span>
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Analysis and review</h3>
            <p class="body-text">We compare make, buy and hybrid for each stage. A partner reviews every verdict.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">STEP 4</span>
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Blueprint walkthrough</h3>
            <p class="body-text">A 90-minute session covering verdicts, reasoning, costs and revisit triggers.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section F: Sample teaser -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container">
        <div class="grid-2" style="align-items: center;">
          <div>
            <span class="eyebrow">SEE THE OUTPUT</span>
            <h2 class="h2-title" style="margin-bottom: var(--space-16);">A blueprint you can read, challenge and act on</h2>
            <p class="body-text" style="margin-bottom: var(--space-24);">Every verdict shows its reasons, a cost range, a confidence level and what would change the answer. Here is a sample for a fictional client.</p>
            <a href="sample-blueprint.html" class="btn btn--primary">Open the sample blueprint</a>
          </div>
          <div>
            <div style="background-color: var(--color-canvas); border: 1px solid var(--color-stone-300); border-radius: var(--radius-md); padding: var(--space-48); text-align: center;">
              <div style="font-family: var(--font-serif); font-size: 20px; font-weight: 600; color: var(--color-forest-700); margin-bottom: 8px;">Sample blueprint overview</div>
              <p class="caption-text" style="color: var(--color-stone-600);">Kalyan Woodcraft Pvt. Ltd., Saharanpur</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Section G: Independence band -->
    <section class="section" style="background-color: var(--color-forest-50);">
      <div class="container">
        <div class="grid-2" style="align-items: center;">
          <div>
            <span class="eyebrow">INDEPENDENCE</span>
            <h2 class="h2-title" style="margin-bottom: var(--space-16);">Advice with no one else's interests in it</h2>
            <p class="body-text" style="margin-bottom: var(--space-20);">We do not sell suppliers, logistics services or implementation. Our fee is fixed and agreed before we begin.</p>
            <a href="independence.html" class="btn btn--secondary">How we are paid &rarr;</a>
          </div>
          <div style="display: flex; flex-direction: column; gap: var(--space-12);">
            <div style="display: flex; gap: var(--space-12); align-items: center; background-color: var(--color-white); padding: var(--space-16); border-radius: var(--radius-sm); border: 1px solid var(--color-stone-300);">
              <span style="color: var(--color-forest-700); font-weight: 700;">&check;</span>
              <strong>No supplier or partner commissions</strong>
            </div>
            <div style="display: flex; gap: var(--space-12); align-items: center; background-color: var(--color-white); padding: var(--space-16); border-radius: var(--radius-sm); border: 1px solid var(--color-stone-300);">
              <span style="color: var(--color-forest-700); font-weight: 700;">&check;</span>
              <strong>No implementation upsell</strong>
            </div>
            <div style="display: flex; gap: var(--space-12); align-items: center; background-color: var(--color-white); padding: var(--space-16); border-radius: var(--radius-sm); border: 1px solid var(--color-stone-300);">
              <span style="color: var(--color-forest-700); font-weight: 700;">&check;</span>
              <strong>Fixed fee, agreed upfront</strong>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Section H: Testimonials -->
    <section class="section section--bordered">
      <div class="container">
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
    <div class="cta-band">
      <div class="container">
        <div class="cta-band__content">
          <div>
            <h2 class="cta-band__title">Ready to clarify your sourcing positions?</h2>
            <p class="cta-band__desc">Book an initial scoping call to assess whether a diagnostic is right for your workshop.</p>
          </div>
          <div class="cta-band__actions">
            <a href="contact.html" class="btn btn--primary">Request a scoping call</a>
          </div>
        </div>
      </div>
    </div>
"""

with open(os.path.join(OUTPUT_DIR, "index.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Home", "Know what to make, what to buy, and what to share. Stage by stage.", home_content))
print("Wrote index.html")
