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
# FRAME 2: services.html
# ==============================================================================
services_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">Services</span>
        </nav>
        <span class="eyebrow">SERVICES</span>
        <h1 class="display-title" style="margin-bottom: var(--space-16);">Three ways to work with us</h1>
        <p class="body-lg" style="max-width: 800px;">Start with a diagnostic across all six stages. Go deeper on one stage when it matters. Return once a year to check the answers still hold.</p>
      </div>
    </section>

    <!-- Section B: Three engagement cards -->
    <section class="section section--bordered">
      <div class="container">
        <div class="grid-3">
          <!-- Card 1 -->
          <div class="content-card" style="border: 2px solid var(--color-forest-700); position: relative;">
            <div style="position: absolute; top: -12px; right: var(--space-20); background-color: var(--color-forest-700); color: var(--color-white); font-size: 11px; font-weight: 700; padding: 2px 8px; border-radius: var(--radius-sm); letter-spacing: 0.05em;">MOST COMMON</div>
            <h2 class="h3-title" style="margin-bottom: var(--space-4);">Sourcing Diagnostic</h2>
            <div style="color: var(--color-stone-600); font-size: var(--font-size-body-sm); margin-bottom: var(--space-12);">All six stages &bull; 3 weeks &bull; Fixed fee, quoted after a scoping call</div>
            <p class="body-text" style="margin-bottom: var(--space-16);">A full Sourcing Blueprint with a verdict, reasoning, cost range, confidence level and revisit triggers for every stage.</p>
            <ul style="list-style: disc; padding-left: 20px; font-size: var(--font-size-body-sm); display: flex; flex-direction: column; gap: 8px; margin-bottom: var(--space-24);">
              <li>Scoping call and guided intake</li>
              <li>Six stage verdicts with reasoning</li>
              <li>Cost comparison: make, buy, hybrid</li>
              <li>90-minute walkthrough</li>
              <li>90-day check-in call</li>
            </ul>
            <a href="contact.html" class="btn btn--primary btn--full">Request a diagnostic</a>
          </div>

          <!-- Card 2 -->
          <div class="content-card">
            <h2 class="h3-title" style="margin-bottom: var(--space-4);">Stage Deep-Dive</h2>
            <div style="color: var(--color-stone-600); font-size: var(--font-size-body-sm); margin-bottom: var(--space-12);">One stage &bull; 3 to 4 weeks &bull; Fixed fee, quoted after a scoping call</div>
            <p class="body-text" style="margin-bottom: var(--space-16);">A detailed study of one stage, such as delivery and installation, with supplier benchmarking guidance and an implementation checklist.</p>
            <ul style="list-style: disc; padding-left: 20px; font-size: var(--font-size-body-sm); display: flex; flex-direction: column; gap: 8px; margin-bottom: var(--space-24);">
              <li>Stage-level cost model</li>
              <li>Partner selection criteria (no supplier introductions)</li>
              <li>Risk and contingency plan</li>
              <li>Implementation checklist</li>
              <li>Review call at 60 days</li>
            </ul>
            <a href="contact.html" class="btn btn--secondary btn--full">Discuss a deep-dive</a>
          </div>

          <!-- Card 3 -->
          <div class="content-card">
            <h2 class="h3-title" style="margin-bottom: var(--space-4);">Annual Review</h2>
            <div style="color: var(--color-stone-600); font-size: var(--font-size-body-sm); margin-bottom: var(--space-12);">Existing clients &bull; 1 to 2 weeks &bull; Annual fixed fee</div>
            <p class="body-text" style="margin-bottom: var(--space-16);">A yearly refresh of your blueprint against new volumes, rates and plans, with changes flagged.</p>
            <ul style="list-style: disc; padding-left: 20px; font-size: var(--font-size-body-sm); display: flex; flex-direction: column; gap: 8px; margin-bottom: var(--space-24);">
              <li>Updated verdicts and confidence</li>
              <li>Trigger check against last year's thresholds</li>
              <li>Summary of what changed and why</li>
              <li>60-minute review session</li>
            </ul>
            <a href="contact.html" class="btn btn--secondary btn--full">Ask about annual reviews</a>
          </div>
        </div>
      </div>
    </section>

    <!-- Section C: Comparison table -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-24);">What is included</h2>
        <div style="overflow-x: auto;">
          <table class="table" style="width: 100%; border-collapse: collapse;">
            <thead>
              <tr style="border-bottom: 2px solid var(--color-stone-300); text-align: left;">
                <th style="padding: var(--space-12); font-weight: 600;">Feature</th>
                <th style="padding: var(--space-12); font-weight: 600;">Sourcing Diagnostic</th>
                <th style="padding: var(--space-12); font-weight: 600;">Stage Deep-Dive</th>
                <th style="padding: var(--space-12); font-weight: 600;">Annual Review</th>
              </tr>
            </thead>
            <tbody>
              <tr style="border-bottom: 1px solid var(--color-stone-300);">
                <td style="padding: var(--space-12);">Scoping call</td>
                <td style="padding: var(--space-12);">&check;</td>
                <td style="padding: var(--space-12);">&check;</td>
                <td style="padding: var(--space-12);">&check;</td>
              </tr>
              <tr style="border-bottom: 1px solid var(--color-stone-300);">
                <td style="padding: var(--space-12);">Guided intake</td>
                <td style="padding: var(--space-12);">&check;</td>
                <td style="padding: var(--space-12);">&check;</td>
                <td style="padding: var(--space-12);">Updated</td>
              </tr>
              <tr style="border-bottom: 1px solid var(--color-stone-300);">
                <td style="padding: var(--space-12);">All six stage verdicts</td>
                <td style="padding: var(--space-12);">&check;</td>
                <td style="padding: var(--space-12);">-</td>
                <td style="padding: var(--space-12);">&check;</td>
              </tr>
              <tr style="border-bottom: 1px solid var(--color-stone-300);">
                <td style="padding: var(--space-12);">Single-stage deep model</td>
                <td style="padding: var(--space-12);">-</td>
                <td style="padding: var(--space-12);">&check;</td>
                <td style="padding: var(--space-12);">-</td>
              </tr>
              <tr style="border-bottom: 1px solid var(--color-stone-300);">
                <td style="padding: var(--space-12);">Revisit triggers</td>
                <td style="padding: var(--space-12);">&check;</td>
                <td style="padding: var(--space-12);">&check;</td>
                <td style="padding: var(--space-12);">&check;</td>
              </tr>
              <tr style="border-bottom: 1px solid var(--color-stone-300);">
                <td style="padding: var(--space-12);">Walkthrough session</td>
                <td style="padding: var(--space-12);">90-minute session</td>
                <td style="padding: var(--space-12);">90-minute session</td>
                <td style="padding: var(--space-12);">60-minute review session</td>
              </tr>
              <tr style="border-bottom: 1px solid var(--color-stone-300);">
                <td style="padding: var(--space-12);">Follow-up call</td>
                <td style="padding: var(--space-12);">90 days</td>
                <td style="padding: var(--space-12);">60 days</td>
                <td style="padding: var(--space-12);">Not included</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- Section D: Who we work with -->
    <section class="section section--bordered">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">Who we work with</h2>
        <div class="grid-3">
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Made-to-order workshops</h3>
            <p class="body-text">Ten to eighty people, customising for homes and interior designers, deciding how to grow without losing quality.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Standard-range brands</h3>
            <p class="body-text">Selling through dealers and online, managing volume, delivery and finish consistency.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Online-first labels</h3>
            <p class="body-text">Growing quickly, often outsourcing most stages, deciding what to bring in-house.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section E: Questions we hear often -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container" style="max-width: 840px;">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">Questions we hear often</h2>
        <div class="accordion">
          <div class="accordion-item accordion-item--open">
            <button class="accordion-header" aria-expanded="true">
              <span>How long does a diagnostic take?</span>
              <span class="accordion-icon">&minus;</span>
            </button>
            <div class="accordion-content">
              <p>About three weeks from the scoping call to the blueprint walkthrough, depending on how quickly we receive your data.</p>
            </div>
          </div>
          <div class="accordion-item">
            <button class="accordion-header" aria-expanded="false">
              <span>What do you need from us?</span>
              <span class="accordion-icon">+</span>
            </button>
            <div class="accordion-content">
              <p>Basic information on your products, volumes, channels and current costs per stage. If you do not have a figure, we mark the verdict as lower confidence and tell you what would improve it.</p>
            </div>
          </div>
          <div class="accordion-item">
            <button class="accordion-header" aria-expanded="false">
              <span>Do you introduce suppliers or logistics partners?</span>
              <span class="accordion-icon">+</span>
            </button>
            <div class="accordion-content">
              <p>No. We help you define selection criteria, but we do not recommend named providers or take any fee from them.</p>
            </div>
          </div>
          <div class="accordion-item">
            <button class="accordion-header" aria-expanded="false">
              <span>Do you help implement the changes?</span>
              <span class="accordion-icon">+</span>
            </button>
            <div class="accordion-content">
              <p>We provide an implementation checklist and a follow-up call. We do not manage implementation, which keeps our advice independent.</p>
            </div>
          </div>
          <div class="accordion-item">
            <button class="accordion-header" aria-expanded="false">
              <span>How is the fee set?</span>
              <span class="accordion-icon">+</span>
            </button>
            <div class="accordion-content">
              <p>As a fixed fee agreed after the scoping call, paid in stages. There are no success fees.</p>
            </div>
          </div>
          <div class="accordion-item">
            <button class="accordion-header" aria-expanded="false">
              <span>Is our data confidential?</span>
              <span class="accordion-icon">+</span>
            </button>
            <div class="accordion-content">
              <p>Yes. Everything you share is covered by a confidentiality agreement signed before the intake begins.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA Band -->
    <div class="cta-band">
      <div class="container">
        <div class="cta-band__content">
          <div>
            <h2 class="cta-band__title">Ready to evaluate your stages?</h2>
            <p class="cta-band__desc">Book an initial scoping call to agree on the right engagement for your business.</p>
          </div>
          <div class="cta-band__actions">
            <a href="contact.html" class="btn btn--primary">Request a scoping call</a>
          </div>
        </div>
      </div>
    </div>
"""

with open(os.path.join(OUTPUT_DIR, "services.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Services", "Start with a diagnostic across all six stages. Three ways to work with us.", services_content))
print("Wrote services.html")

# ==============================================================================
# FRAME 3: sourcing-blueprint.html
# ==============================================================================
blueprint_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <a href="services.html">Services</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">Sourcing Blueprint</span>
        </nav>
        <span class="eyebrow">THE SOURCING BLUEPRINT</span>
        <div class="grid-2" style="align-items: center; margin-top: var(--space-12);">
          <div>
            <h1 class="display-title" style="margin-bottom: var(--space-16);">A clear position on every stage of your operation</h1>
            <p class="body-lg" style="margin-bottom: var(--space-24);">The Sourcing Blueprint is the output of every diagnostic: a make, buy or hybrid verdict for each of your six stages, with the reasoning, costs and warning signs behind it.</p>
            <div style="display: flex; gap: var(--space-16); flex-wrap: wrap;">
              <a href="contact.html" class="btn btn--primary">Request a diagnostic</a>
              <a href="sample-blueprint.html" class="btn btn--secondary">Open the sample blueprint</a>
            </div>
          </div>
          <div>
            <div style="background-color: var(--color-canvas); border: 1px solid var(--color-stone-300); border-radius: var(--radius-md); padding: var(--space-48); text-align: center;">
              <div style="font-family: var(--font-serif); font-size: 20px; font-weight: 600; color: var(--color-forest-700); margin-bottom: 8px;">Blueprint overview page</div>
              <p class="caption-text" style="color: var(--color-stone-600);">Structured deliverable with verdicts and cost models</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Section B: What is inside -->
    <section class="section section--bordered">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">What is inside</h2>
        <div class="grid-3">
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">A verdict for each stage</h3>
            <p class="body-text">Make, buy or hybrid, stated plainly.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">The reasoning</h3>
            <p class="body-text">The two or three factors that drove each verdict, in plain language.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">A cost comparison</h3>
            <p class="body-text">Ranges for make, buy and hybrid, with assumptions listed.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">A confidence level</h3>
            <p class="body-text">High, medium or low, tied to how much data you could provide.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Revisit triggers</h3>
            <p class="body-text">The specific signals that mean it is time to re-decide.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">A first step</h3>
            <p class="body-text">One sensible action per stage, plus the main risk to manage.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section C: How the diagnostic runs -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container" style="max-width: 900px;">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">How the diagnostic runs</h2>
        <div style="display: flex; flex-direction: column; gap: var(--space-24);">
          <div style="display: flex; gap: var(--space-20); border-bottom: 1px solid var(--color-stone-300); padding-bottom: var(--space-20);">
            <div style="width: 240px; font-weight: 600; color: var(--color-forest-700); flex-shrink: 0;">Week 0 / Scoping call (30 minutes)</div>
            <div class="body-text">We learn your products, channels and the decision you are facing. You receive a short checklist of what to prepare.</div>
          </div>
          <div style="display: flex; gap: var(--space-20); border-bottom: 1px solid var(--color-stone-300); padding-bottom: var(--space-20);">
            <div style="width: 240px; font-weight: 600; color: var(--color-forest-700); flex-shrink: 0;">Week 1 / Guided intake (about 45 minutes)</div>
            <div class="body-text">We walk through six groups of questions together: business profile, volume pattern, capability and capacity, capital and risk, quality and brand, current costs.</div>
          </div>
          <div style="display: flex; gap: var(--space-20); border-bottom: 1px solid var(--color-stone-300); padding-bottom: var(--space-20);">
            <div style="width: 240px; font-weight: 600; color: var(--color-forest-700); flex-shrink: 0;">Weeks 1 and 2 / Analysis</div>
            <div class="body-text">We compare make, buy and hybrid for each stage against strategic fit, total cost and risk.</div>
          </div>
          <div style="display: flex; gap: var(--space-20); border-bottom: 1px solid var(--color-stone-300); padding-bottom: var(--space-20);">
            <div style="width: 240px; font-weight: 600; color: var(--color-forest-700); flex-shrink: 0;">Week 3 / Partner review and walkthrough</div>
            <div class="body-text">A partner reviews every verdict. We then take you through the blueprint in a 90-minute session.</div>
          </div>
          <div style="display: flex; gap: var(--space-20);">
            <div style="width: 240px; font-weight: 600; color: var(--color-forest-700); flex-shrink: 0;">Day 90 / Check-in</div>
            <div class="body-text">A 45-minute call to see what you have acted on and whether any trigger has fired.</div>
          </div>
        </div>
      </div>
    </section>

    <!-- Section D: What to have ready -->
    <section class="section section--bordered">
      <div class="container">
        <div class="grid-2" style="align-items: start;">
          <div>
            <h2 class="h2-title" style="margin-bottom: var(--space-20);">What to have ready</h2>
            <ul style="list-style: disc; padding-left: 20px; font-size: var(--font-size-body); display: flex; flex-direction: column; gap: var(--space-12);">
              <li>Product mix: share of standard versus made-to-order</li>
              <li>Monthly order volumes and seasonality</li>
              <li>Sales channels and delivery geography</li>
              <li>Current cost per stage (rough figures are fine)</li>
              <li>Existing supplier or partner quotes, if any</li>
              <li>Your growth plans for the next two years</li>
            </ul>
          </div>
          <div>
            <div class="callout" style="background-color: var(--color-teak-50); border-left: 4px solid var(--color-teak-600); padding: var(--space-24); border-radius: var(--radius-sm);">
              <h3 class="h4-title" style="margin-bottom: var(--space-8); color: var(--color-teak-600);">No figure? No problem.</h3>
              <p class="body-text">No figure? No problem. Tell us you do not know. We will mark that verdict as lower confidence and show what data would raise it.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Section E: How to read confidence -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">How to read confidence</h2>
        <div class="grid-3">
          <div class="content-card">
            <div style="margin-bottom: var(--space-12);"><span class="meter meter--high">High</span></div>
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">High</h3>
            <p class="body-text">Based on figures you supplied and checked against our benchmarks. Act with confidence.</p>
          </div>
          <div class="content-card">
            <div style="margin-bottom: var(--space-12);"><span class="meter meter--medium">Medium</span></div>
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Medium</h3>
            <p class="body-text">Some figures estimated. Act, and plan to confirm key assumptions.</p>
          </div>
          <div class="content-card">
            <div style="margin-bottom: var(--space-12);"><span class="meter meter--low">Low</span></div>
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Low</h3>
            <p class="body-text">Key data missing. Treat as a starting position and gather the data we list.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section F: FAQ -->
    <section class="section section--bordered">
      <div class="container" style="max-width: 840px;">
        <h2 class="h2-title" style="margin-bottom: var(--space-24);">Frequently asked questions</h2>
        <div class="accordion">
          <div class="accordion-item accordion-item--open">
            <button class="accordion-header" aria-expanded="true">
              <span>Is the blueprint a report or a presentation?</span>
              <span class="accordion-icon">&minus;</span>
            </button>
            <div class="accordion-content">
              <p>It is a structured document with a walkthrough session. You keep the document.</p>
            </div>
          </div>
          <div class="accordion-item">
            <button class="accordion-header" aria-expanded="false">
              <span>Who reviews the verdicts?</span>
              <span class="accordion-icon">+</span>
            </button>
            <div class="accordion-content">
              <p>Every verdict is reviewed by a partner, Meera Kapoor or Arjun Rao, before it reaches you.</p>
            </div>
          </div>
          <div class="accordion-item">
            <button class="accordion-header" aria-expanded="false">
              <span>Can we share the blueprint with our bank or investors?</span>
              <span class="accordion-icon">+</span>
            </button>
            <div class="accordion-content">
              <p>Yes. It belongs to you. We ask only that it is shared in full, not in excerpts that change its meaning.</p>
            </div>
          </div>
          <div class="accordion-item">
            <button class="accordion-header" aria-expanded="false">
              <span>What if the answer is to change nothing?</span>
              <span class="accordion-icon">+</span>
            </button>
            <div class="accordion-content">
              <p>That is a valid result. We tell you where the current setup is already right.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA Band -->
    <div class="cta-band">
      <div class="container">
        <div class="cta-band__content">
          <div>
            <h2 class="cta-band__title">Get a Sourcing Blueprint for your workshop</h2>
            <p class="cta-band__desc">Begin with a 30-minute scoping call to outline your products and decisions.</p>
          </div>
          <div class="cta-band__actions">
            <a href="contact.html" class="btn btn--primary">Request a scoping call</a>
          </div>
        </div>
      </div>
    </div>
"""

with open(os.path.join(OUTPUT_DIR, "sourcing-blueprint.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Sourcing Blueprint", "A clear position on every stage of your operation. The Sourcing Blueprint.", blueprint_content))
print("Wrote sourcing-blueprint.html")
