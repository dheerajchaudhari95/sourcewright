import os

OUTPUT_DIR = r"d:\DPM\sourcewright-prototype"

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
# FRAME 4: how-we-work.html
# ==============================================================================
how_we_work_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">How we work</span>
        </nav>
        <span class="eyebrow">OUR METHOD</span>
        <h1 class="display-title" style="margin-bottom: var(--space-16);">How we decide, and how you can check our work</h1>
        <p class="body-lg" style="max-width: 800px;">Every verdict follows the same three checks, applied to each of the six stages separately. You see the reasoning, so you can challenge it.</p>
      </div>
    </section>

    <!-- Section B: The six stages -->
    <section class="section section--bordered">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">Six stages, assessed separately</h2>
        <div class="grid-3">
          <div class="stage-card">
            <div class="stage-card__number">1</div>
            <h3 class="stage-card__title">Component production</h3>
            <p class="stage-card__desc">Often easiest to buy for standard parts, hardest to buy for signature ones.</p>
          </div>
          <div class="stage-card">
            <div class="stage-card__number">2</div>
            <h3 class="stage-card__title">Finishing</h3>
            <p class="stage-card__desc">Where quality is most visible to customers, and control matters most.</p>
          </div>
          <div class="stage-card">
            <div class="stage-card__number">3</div>
            <h3 class="stage-card__title">Assembly</h3>
            <p class="stage-card__desc">Depends heavily on how customised your range is.</p>
          </div>
          <div class="stage-card">
            <div class="stage-card__number">4</div>
            <h3 class="stage-card__title">Warehousing</h3>
            <p class="stage-card__desc">Pays off in-house only at steady volumes.</p>
          </div>
          <div class="stage-card">
            <div class="stage-card__number">5</div>
            <h3 class="stage-card__title">Delivery and installation</h3>
            <p class="stage-card__desc">Where damage, reputation and cost meet.</p>
          </div>
          <div class="stage-card">
            <div class="stage-card__number">6</div>
            <h3 class="stage-card__title">After-sales service</h3>
            <p class="stage-card__desc">Where the customer relationship is won or lost.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section C: Three checks for every stage -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">Three checks for every stage</h2>
        <div class="grid-3">
          <div class="content-card">
            <span class="eyebrow">CHECK 01</span>
            <h3 class="h3-title" style="margin-bottom: var(--space-12);">1 Strategic fit</h3>
            <p class="body-text">Is this stage part of what customers pay you for, or part of your brand promise? Stages that create your advantage lean toward in-house.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">CHECK 02</span>
            <h3 class="h3-title" style="margin-bottom: var(--space-12);">2 Total cost of ownership</h3>
            <p class="body-text">We compare make, buy and hybrid on full cost: labour, equipment, capital tied up, freight, rework, supplier management time. Not just the quote.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">CHECK 03</span>
            <h3 class="h3-title" style="margin-bottom: var(--space-12);">3 Risk and flexibility</h3>
            <p class="body-text">Capacity, quality control, dependence on one supplier, intellectual property, and how easily the decision can be reversed.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section D: How a verdict is reached -->
    <section class="section section--bordered">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-12);">How a verdict is reached</h2>
        <p class="body-lg" style="margin-bottom: var(--space-32);">A simplified view of how the three checks combine for one stage.</p>
        <div style="background-color: var(--color-white); border: 1px solid var(--color-stone-300); border-radius: var(--radius-md); padding: var(--space-32); text-align: center;">
          <div style="display: flex; justify-content: space-around; flex-wrap: wrap; gap: var(--space-20); margin-bottom: var(--space-24);">
            <div style="padding: var(--space-16); border: 1px solid var(--color-stone-300); border-radius: var(--radius-sm); min-width: 140px;">
              <strong>Strategic fit</strong>
            </div>
            <div style="padding: var(--space-16); border: 1px solid var(--color-stone-300); border-radius: var(--radius-sm); min-width: 140px;">
              <strong>Total cost</strong>
            </div>
            <div style="padding: var(--space-16); border: 1px solid var(--color-stone-300); border-radius: var(--radius-sm); min-width: 140px;">
              <strong>Risk and flexibility</strong>
            </div>
          </div>
          <div style="font-size: 24px; color: var(--color-forest-700); margin-bottom: var(--space-20);">&darr;</div>
          <div style="display: flex; justify-content: center; gap: var(--space-16); flex-wrap: wrap; margin-bottom: var(--space-20);">
            <span class="chip chip--make">Make</span>
            <span class="chip chip--buy">Buy</span>
            <span class="chip chip--hybrid">Hybrid</span>
          </div>
          <div style="font-size: var(--font-size-body-sm); color: var(--color-stone-600); border-top: 1px solid var(--color-stone-300); padding-top: var(--space-16);">
            Each verdict is accompanied by <strong>Revisit triggers</strong>.<br>
            <span class="caption-text">Illustrative flow for one stage.</span>
          </div>
        </div>
      </div>
    </section>

    <!-- Section E: What our method rests on -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">What our method rests on</h2>
        <div class="grid-3">
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Make-or-buy practice</h3>
            <p class="body-text">Established procurement and operations guidance on comparing in-house and external supply on total cost, capability and risk.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Transaction cost thinking</h3>
            <p class="body-text">Academic work on when markets or in-house production govern a transaction better, based on uncertainty, frequency and specificity.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Furniture supply chain research</h3>
            <p class="body-text">Studies of how furniture makers have balanced outsourcing and control across production and logistics.</p>
          </div>
        </div>
        <div class="callout" style="background-color: var(--color-forest-50); border-left: 4px solid var(--color-forest-700); padding: var(--space-20); border-radius: var(--radius-sm); margin-top: var(--space-32);">
          <p class="body-text">We publish the reasoning behind each verdict. We do not publish client names or data.</p>
        </div>
      </div>
    </section>

    <!-- Section F: What the method cannot do -->
    <section class="section section--bordered">
      <div class="container" style="max-width: 840px;">
        <h2 class="h2-title" style="margin-bottom: var(--space-24);">What the method cannot do</h2>
        <ul style="list-style: disc; padding-left: 20px; font-size: var(--font-size-body); display: flex; flex-direction: column; gap: var(--space-12); margin-bottom: var(--space-32);">
          <li>It cannot replace your knowledge of your customers and workshop.</li>
          <li>It cannot see data you have not shared. We say so in the confidence level.</li>
          <li>It cannot predict supplier behaviour. We give triggers instead.</li>
          <li>It is not a guarantee of savings. It is a structured, reviewed starting position.</li>
        </ul>
        <div>
          <a href="sample-blueprint.html" class="btn btn--secondary">Review our sample blueprint &rarr;</a>
          <span class="caption-text" style="display: block; margin-top: 8px; color: var(--color-stone-600);">Sample for a fictional client, Kalyan Woodcraft Pvt. Ltd. Figures are illustrative.</span>
        </div>
      </div>
    </section>

    <!-- CTA Band -->
    <div class="cta-band">
      <div class="container">
        <div class="cta-band__content">
          <div>
            <h2 class="cta-band__title">Check our work on your own business</h2>
            <p class="cta-band__desc">Every diagnostic walkthrough gives you the full models and reasoning to challenge.</p>
          </div>
          <div class="cta-band__actions">
            <a href="contact.html" class="btn btn--primary">Request a scoping call</a>
          </div>
        </div>
      </div>
    </div>
"""

with open(os.path.join(OUTPUT_DIR, "how-we-work.html"), "w", encoding="utf-8") as f:
    f.write(html_template("How We Work", "How we decide, and how you can check our work.", how_we_work_content))
print("Wrote how-we-work.html")

# ==============================================================================
# FRAME 5: sample-blueprint.html
# ==============================================================================
sample_bp_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">Sample Blueprint</span>
        </nav>
        <span class="eyebrow">SAMPLE SOURCING BLUEPRINT</span>
        <div style="display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap; gap: var(--space-16); margin-top: var(--space-12);">
          <div>
            <h1 class="display-title" style="margin-bottom: var(--space-8);">Kalyan Woodcraft Pvt. Ltd., Saharanpur</h1>
            <p class="body-lg" style="color: var(--color-stone-600);">Prepared by Meera Kapoor and Arjun Rao. Diagnostic completed in 3 weeks.</p>
          </div>
          <div>
            <a href="contact.html" class="btn btn--secondary">Request your own diagnostic</a>
          </div>
        </div>
      </div>
    </section>

    <!-- Section B: Client profile -->
    <section class="section section--bordered">
      <div class="container">
        <div class="content-card" style="padding: var(--space-24);">
          <div class="grid-4">
            <div>
              <span class="caption-text" style="color: var(--color-stone-600); display: block; margin-bottom: 4px;">Business</span>
              <strong>Residential furniture maker, 62 staff</strong>
            </div>
            <div>
              <span class="caption-text" style="color: var(--color-stone-600); display: block; margin-bottom: 4px;">Range</span>
              <strong>70% standard, 30% made-to-order</strong>
            </div>
            <div>
              <span class="caption-text" style="color: var(--color-stone-600); display: block; margin-bottom: 4px;">Channels</span>
              <strong>120 dealers, 18% online</strong>
            </div>
            <div>
              <span class="caption-text" style="color: var(--color-stone-600); display: block; margin-bottom: 4px;">Volume</span>
              <strong>About 640 orders a month</strong>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Section C: Summary -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-16);">Summary</h2>
        <div class="grid-12" style="align-items: start;">
          <div style="grid-column: span 8;">
            <p class="body-lg" style="margin-bottom: var(--space-24);">Kalyan Woodcraft's finishing and after-sales are its strengths and should stay in-house. Delivery is the weakest link: it is the largest source of damage and customer complaints. A hybrid model, using its own crews around Delhi NCR and a vetted partner beyond, gives the best balance of cost and quality. Warehousing is the least certain verdict because current storage costs were not available.</p>
          </div>
          <div style="grid-column: span 4;">
            <div class="content-card" style="border-left: 4px solid var(--color-forest-700);">
              <h3 class="h4-title" style="margin-bottom: var(--space-12);">Priorities for the next 90 days</h3>
              <ol style="padding-left: 20px; display: flex; flex-direction: column; gap: var(--space-8); font-size: var(--font-size-body-sm);">
                <li>1 Restructure delivery and installation</li>
                <li>2 Source costing for outer-region storage</li>
                <li>3 Standardise assembly checks</li>
              </ol>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Section D: Six verdicts -->
    <section class="section section--bordered">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">Verdict by stage</h2>
        <div class="grid-3">
          <!-- Stage 1 -->
          <div class="stage-card">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: var(--space-8);">
              <span class="caption-text">STAGE 01</span>
              <div style="display: flex; gap: 6px;">
                <span class="chip chip--hybrid">Hybrid</span>
                <span class="meter meter--high">High</span>
              </div>
            </div>
            <h3 class="stage-card__title">Component production</h3>
            <p class="stage-card__desc">Buy standard turned and machined parts. Keep signature carved pieces in-house.</p>
          </div>

          <!-- Stage 2 -->
          <div class="stage-card">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: var(--space-8);">
              <span class="caption-text">STAGE 02</span>
              <div style="display: flex; gap: 6px;">
                <span class="chip chip--make">Make</span>
                <span class="meter meter--high">High</span>
              </div>
            </div>
            <h3 class="stage-card__title">Finishing</h3>
            <p class="stage-card__desc">Finish quality is the brand's strongest signal. Keep control.</p>
          </div>

          <!-- Stage 3 -->
          <div class="stage-card">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: var(--space-8);">
              <span class="caption-text">STAGE 03</span>
              <div style="display: flex; gap: 6px;">
                <span class="chip chip--make">Make</span>
                <span class="meter meter--medium">Medium</span>
              </div>
            </div>
            <h3 class="stage-card__title">Assembly</h3>
            <p class="stage-card__desc">Made-to-order share makes outside assembly risky. Revisit if range standardises.</p>
          </div>

          <!-- Stage 4 -->
          <div class="stage-card">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: var(--space-8);">
              <span class="caption-text">STAGE 04</span>
              <div style="display: flex; gap: 6px;">
                <span class="chip chip--buy">Buy</span>
                <span class="meter meter--low">Low</span>
              </div>
            </div>
            <h3 class="stage-card__title">Warehousing</h3>
            <p class="stage-card__desc">Third-party storage near Delhi likely cheaper, but current costs were not provided.</p>
          </div>

          <!-- Stage 5 -->
          <div class="stage-card" style="border: 2px solid var(--color-forest-700);">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: var(--space-8);">
              <span class="caption-text">STAGE 05</span>
              <div style="display: flex; gap: 6px;">
                <span class="chip chip--hybrid">Hybrid</span>
                <span class="meter meter--medium">Medium</span>
              </div>
            </div>
            <h3 class="stage-card__title">Delivery and installation</h3>
            <p class="stage-card__desc">Own crews within 60 km of Delhi NCR. Vetted partners beyond.</p>
            <div style="margin-top: var(--space-12);">
              <a href="sample-blueprint-delivery.html" class="body-sm" style="color: var(--color-forest-700); font-weight: 600;">Read the full reasoning &rarr;</a>
            </div>
          </div>

          <!-- Stage 6 -->
          <div class="stage-card">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: var(--space-8);">
              <span class="caption-text">STAGE 06</span>
              <div style="display: flex; gap: 6px;">
                <span class="chip chip--make">Make</span>
                <span class="meter meter--high">High</span>
              </div>
            </div>
            <h3 class="stage-card__title">After-sales service</h3>
            <p class="stage-card__desc">Repairs protect dealer trust. Keep the team and spare stock in-house.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section E: Legend -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">How to read this blueprint</h2>
        <div class="grid-3">
          <div class="content-card">
            <div style="margin-bottom: var(--space-12);"><span class="chip chip--make">Make</span></div>
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Make: do it in-house</h3>
            <p class="body-text">Used when the stage is central to your advantage, or when external supply carries unacceptable quality or control risk.</p>
          </div>
          <div class="content-card">
            <div style="margin-bottom: var(--space-12);"><span class="chip chip--buy">Buy</span></div>
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Buy: use an external partner</h3>
            <p class="body-text">Used when specialist partners can do the work at lower total cost without putting brand or customer trust at risk.</p>
          </div>
          <div class="content-card">
            <div style="margin-bottom: var(--space-12);"><span class="chip chip--hybrid">Hybrid</span></div>
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Hybrid: split by product, region or volume</h3>
            <p class="body-text">Used when one rule for the whole stage is wrong, such as owning delivery near the factory and partnering far away.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section F: Signals to watch -->
    <section class="section section--bordered" style="background-color: var(--color-forest-50);">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-24);">Signals to watch</h2>
        <div style="overflow-x: auto;">
          <table class="table" style="width: 100%; border-collapse: collapse; background-color: var(--color-white); border-radius: var(--radius-sm);">
            <thead>
              <tr style="border-bottom: 2px solid var(--color-stone-300); text-align: left;">
                <th style="padding: var(--space-12); font-weight: 600;">Signal</th>
                <th style="padding: var(--space-12); font-weight: 600;">Threshold</th>
                <th style="padding: var(--space-12); font-weight: 600;">Affects</th>
              </tr>
            </thead>
            <tbody>
              <tr style="border-bottom: 1px solid var(--color-stone-300);">
                <td style="padding: var(--space-12);">Orders outside own-crew zone</td>
                <td style="padding: var(--space-12);">Above 35% of monthly volume</td>
                <td style="padding: var(--space-12);">Delivery and installation</td>
              </tr>
              <tr style="border-bottom: 1px solid var(--color-stone-300);">
                <td style="padding: var(--space-12);">Damage rate on deliveries</td>
                <td style="padding: var(--space-12);">Above 3% for two months</td>
                <td style="padding: var(--space-12);">Delivery and installation</td>
              </tr>
              <tr style="border-bottom: 1px solid var(--color-stone-300);">
                <td style="padding: var(--space-12);">Online share of orders</td>
                <td style="padding: var(--space-12);">Above 30%</td>
                <td style="padding: var(--space-12);">Warehousing</td>
              </tr>
              <tr style="border-bottom: 1px solid var(--color-stone-300);">
                <td style="padding: var(--space-12);">Share of made-to-order products</td>
                <td style="padding: var(--space-12);">Below 20%</td>
                <td style="padding: var(--space-12);">Assembly</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- CTA Band -->
    <div class="cta-band">
      <div class="container">
        <div class="cta-band__content">
          <div>
            <h2 class="cta-band__title">Request a blueprint for your business</h2>
            <p class="cta-band__desc">We assess all six stages and give you clear verdicts, costs and revisit signals.</p>
          </div>
          <div class="cta-band__actions">
            <a href="contact.html" class="btn btn--primary">Request a scoping call</a>
          </div>
        </div>
      </div>
    </div>
"""

with open(os.path.join(OUTPUT_DIR, "sample-blueprint.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Sample Blueprint", "Kalyan Woodcraft Pvt. Ltd., Saharanpur. Sample Sourcing Blueprint.", sample_bp_content))
print("Wrote sample-blueprint.html")
