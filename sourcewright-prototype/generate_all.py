"""
SourceWright Static Prototype  -  Full Site Generator
Generates pages 2 through 17, and all page scripts.
"""
import os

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
# 2. services.html (Services)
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

    <!-- Engagements -->
    <section class="section section--bordered">
      <div class="container">
        <div class="grid-3">
          <!-- Sourcing Diagnostic -->
          <div class="content-card" style="display: flex; flex-direction: column; justify-content: space-between; border-top: 4px solid var(--color-forest-700);">
            <div>
              <span class="eyebrow" style="color: var(--color-forest-700);">MOST COMMON</span>
              <h2 class="h3-title" style="margin-bottom: var(--space-8);">Sourcing Diagnostic</h2>
              <p class="caption-text" style="color: var(--color-stone-600); margin-bottom: var(--space-16);">All six stages &bull; 3 weeks &bull; Fixed fee, quoted after scoping call</p>
              <p class="body-text" style="margin-bottom: var(--space-20);">A full Sourcing Blueprint with a verdict, reasoning, cost range, confidence level and revisit triggers for every stage.</p>
              <ul style="list-style: none; display: flex; flex-direction: column; gap: var(--space-8); font-size: var(--font-size-body-sm); color: var(--color-ink-900); margin-bottom: var(--space-24);">
                <li>&check; Scoping call and guided intake</li>
                <li>&check; Six stage verdicts with reasoning</li>
                <li>&check; Cost comparison: make, buy, hybrid</li>
                <li>&check; 90-minute walkthrough session</li>
                <li>&check; 90-day check-in call</li>
              </ul>
            </div>
            <a href="contact.html" class="btn btn--primary btn--full">Request a diagnostic</a>
          </div>

          <!-- Stage Deep-Dive -->
          <div id="deep-dive" class="content-card" style="display: flex; flex-direction: column; justify-content: space-between; border-top: 4px solid var(--color-teak-600);">
            <div>
              <span class="eyebrow" style="color: var(--color-teak-600);">FOCUSED STUDY</span>
              <h2 class="h3-title" style="margin-bottom: var(--space-8);">Stage Deep-Dive</h2>
              <p class="caption-text" style="color: var(--color-stone-600); margin-bottom: var(--space-16);">One stage &bull; 3 to 4 weeks &bull; Fixed fee, quoted after scoping call</p>
              <p class="body-text" style="margin-bottom: var(--space-20);">A detailed study of one stage, such as delivery and installation, with supplier benchmarking guidance and an implementation checklist.</p>
              <ul style="list-style: none; display: flex; flex-direction: column; gap: var(--space-8); font-size: var(--font-size-body-sm); color: var(--color-ink-900); margin-bottom: var(--space-24);">
                <li>&check; Stage-level cost model</li>
                <li>&check; Partner selection criteria (no supplier introductions)</li>
                <li>&check; Risk and contingency plan</li>
                <li>&check; Implementation checklist</li>
                <li>&check; Review call at 60 days</li>
              </ul>
            </div>
            <a href="contact.html" class="btn btn--secondary btn--full">Discuss a deep-dive</a>
          </div>

          <!-- Annual Review -->
          <div id="annual-review" class="content-card" style="display: flex; flex-direction: column; justify-content: space-between; border-top: 4px solid var(--color-stone-600);">
            <div>
              <span class="eyebrow">EXISTING CLIENTS</span>
              <h2 class="h3-title" style="margin-bottom: var(--space-8);">Annual Review</h2>
              <p class="caption-text" style="color: var(--color-stone-600); margin-bottom: var(--space-16);">Existing clients &bull; 1 to 2 weeks &bull; Annual fixed fee</p>
              <p class="body-text" style="margin-bottom: var(--space-20);">A yearly refresh of your blueprint against new volumes, rates and plans, with changes flagged and thresholds reassessed.</p>
              <ul style="list-style: none; display: flex; flex-direction: column; gap: var(--space-8); font-size: var(--font-size-body-sm); color: var(--color-ink-900); margin-bottom: var(--space-24);">
                <li>&check; Updated verdicts and confidence</li>
                <li>&check; Trigger check against last year's thresholds</li>
                <li>&check; Summary of what changed and why</li>
                <li>&check; 60-minute review session</li>
                <li>&check; Updated 90-day priorities</li>
              </ul>
            </div>
            <a href="contact.html" class="btn btn--secondary btn--full">Ask about annual reviews</a>
          </div>
        </div>
      </div>
    </section>

    <!-- Feature Comparison Table -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">COMPARISON</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">What is included in each engagement</h2>
        <div class="table-wrapper">
          <table class="table">
            <thead>
              <tr>
                <th>Feature</th>
                <th>Sourcing Diagnostic</th>
                <th>Stage Deep-Dive</th>
                <th>Annual Review</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td>Scoping call</td>
                <td>&check; Included</td>
                <td>&check; Included</td>
                <td>&check; Included</td>
              </tr>
              <tr>
                <td>Guided intake</td>
                <td>&check; All 6 stages</td>
                <td>&check; Focused on 1 stage</td>
                <td>&check; Updated figures</td>
              </tr>
              <tr>
                <td>Stage verdicts &amp; reasoning</td>
                <td>&check; All six stages</td>
                <td>&check; Single stage deep model</td>
                <td>&check; Reassessed &amp; updated</td>
              </tr>
              <tr>
                <td>Cost comparison (make/buy/hybrid)</td>
                <td>&check; Stage-by-stage ranges</td>
                <td>&check; Detailed line-item model</td>
                <td>&check; Variance check</td>
              </tr>
              <tr>
                <td>Revisit triggers</td>
                <td>&check; Included</td>
                <td>&check; Included</td>
                <td>&check; Threshold check</td>
              </tr>
              <tr>
                <td>Walkthrough session</td>
                <td>90 minutes</td>
                <td>60 minutes</td>
                <td>60 minutes</td>
              </tr>
              <tr>
                <td>Follow-up review call</td>
                <td>90 days</td>
                <td>60 days</td>
                <td>Not included</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- Who We Work With -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">FIT</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">Who we work with</h2>
        <div class="grid-3">
          <div class="content-card">
            <h3>Made-to-order workshops</h3>
            <p>Ten to eighty people, customising for homes and interior designers, deciding how to grow without losing quality.</p>
          </div>
          <div class="content-card">
            <h3>Standard-range brands</h3>
            <p>Selling through dealers and online, managing volume, delivery and finish consistency.</p>
          </div>
          <div class="content-card">
            <h3>Online-first labels</h3>
            <p>Growing quickly, often outsourcing most stages, deciding what to bring in-house.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- FAQ Section -->
    <section class="section section--bordered">
      <div class="container" style="max-width: 800px;">
        <span class="eyebrow">FAQ</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">Questions we hear often</h2>
        <div class="faq-item faq-item--open">
          <button class="faq-item__trigger" aria-expanded="true">
            <span>How long does a diagnostic take?</span>
            <span class="faq-item__icon">&plus;</span>
          </button>
          <div class="faq-item__content">
            About three weeks from the scoping call to the blueprint walkthrough, depending on how quickly we receive your data.
          </div>
        </div>
        <div class="faq-item">
          <button class="faq-item__trigger" aria-expanded="false">
            <span>What do you need from us?</span>
            <span class="faq-item__icon">&plus;</span>
          </button>
          <div class="faq-item__content">
            Basic information on your products, volumes, channels and current costs per stage. If you do not have a figure, we mark the verdict as lower confidence and tell you what would improve it.
          </div>
        </div>
        <div class="faq-item">
          <button class="faq-item__trigger" aria-expanded="false">
            <span>Do you introduce suppliers or logistics partners?</span>
            <span class="faq-item__icon">&plus;</span>
          </button>
          <div class="faq-item__content">
            No. We help you define selection criteria, but we do not recommend named providers or take any fee from them.
          </div>
        </div>
        <div class="faq-item">
          <button class="faq-item__trigger" aria-expanded="false">
            <span>Do you help implement the changes?</span>
            <span class="faq-item__icon">&plus;</span>
          </button>
          <div class="faq-item__content">
            We provide an implementation checklist and a follow-up call. We do not manage implementation, which keeps our advice independent.
          </div>
        </div>
        <div class="faq-item">
          <button class="faq-item__trigger" aria-expanded="false">
            <span>How is the fee set?</span>
            <span class="faq-item__icon">&plus;</span>
          </button>
          <div class="faq-item__content">
            As a fixed fee agreed after the scoping call, paid in stages. There are no success fees or hidden cuts.
          </div>
        </div>
        <div class="faq-item">
          <button class="faq-item__trigger" aria-expanded="false">
            <span>Is our data confidential?</span>
            <span class="faq-item__icon">&plus;</span>
          </button>
          <div class="faq-item__content">
            Yes. Everything you share is covered by a confidentiality agreement signed before the intake begins.
          </div>
        </div>
      </div>
    </section>

    <!-- CTA Band -->
    <section class="cta-band">
      <div class="container">
        <div class="cta-band__content">
          <h2 class="h2-title">Ready to clarify your sourcing strategy?</h2>
          <p>Book an initial 30-minute scoping call to see which engagement fits your workshop.</p>
        </div>
        <a href="contact.html" class="btn btn--inverse">Request a diagnostic</a>
      </div>
    </section>
"""
with open(os.path.join(OUTPUT_DIR, "services.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Services", "Three ways to work with us: Sourcing Diagnostic, Stage Deep-Dive, and Annual Review.", services_content))
print("Created services.html")

# ==============================================================================
# 3. sourcing-blueprint.html (Sourcing Blueprint)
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
        <h1 class="display-title" style="margin-bottom: var(--space-16);">A clear position on every stage of your operation</h1>
        <p class="body-lg" style="max-width: 820px; margin-bottom: var(--space-32);">The Sourcing Blueprint is the output of every diagnostic: a make, buy or hybrid verdict for each of your six stages, with the reasoning, costs and warning signs behind it.</p>
        <div style="display: flex; gap: var(--space-16); flex-wrap: wrap;">
          <a href="sample-blueprint.html" class="btn btn--primary">Open the sample blueprint</a>
          <a href="contact.html" class="btn btn--secondary">Request your diagnostic</a>
        </div>
      </div>
    </section>

    <!-- What You Receive -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">DELIVERABLE</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">What is inside a Sourcing Blueprint</h2>
        <div class="grid-3">
          <div class="content-card">
            <h3>A verdict for each stage</h3>
            <p>Make, buy or hybrid, stated plainly without advisory hedging.</p>
          </div>
          <div class="content-card">
            <h3>The reasoning</h3>
            <p>The two or three factors that drove each verdict, in plain language.</p>
          </div>
          <div class="content-card">
            <h3>A cost comparison</h3>
            <p>Realistic total-cost comparisons accounting for management overhead and scrap.</p>
          </div>
          <div class="content-card">
            <h3>Confidence levels</h3>
            <p>High, Medium, or Low rating showing data completeness and certainty.</p>
          </div>
          <div class="content-card">
            <h3>Warning signs</h3>
            <p>Specific operational warning signs indicating partner or in-house strain.</p>
          </div>
          <div class="content-card">
            <h3>Revisit triggers</h3>
            <p>Volume thresholds, regional expansions, or machine cost shifts that warrant reassessment.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- How the Diagnostic Runs -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">TIMELINE</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">How the diagnostic runs (3 weeks)</h2>
        <div class="grid-4">
          <div class="content-card">
            <span class="eyebrow">WEEK 0</span>
            <h3>Scoping call</h3>
            <p>30 minutes. We learn your products, channels and the decision you are facing. You receive a short checklist of what to prepare.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">WEEK 1</span>
            <h3>Guided intake</h3>
            <p>About 45 minutes. We review volumes, current capacity and stage-by-stage costs together.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">WEEK 2</span>
            <h3>Analysis &amp; modeling</h3>
            <p>We evaluate your make/buy trade-offs against our regional supplier benchmarks and quality standards.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">WEEK 3</span>
            <h3>Blueprint walkthrough</h3>
            <p>90-minute session presenting the full blueprint, cost comparisons, and 90-day action plan.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- How to Read Confidence -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">METHODOLOGY</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-20);">How to read verdict confidence</h2>
        <p class="body-text" style="max-width: 720px; margin-bottom: var(--space-32);">Confidence ratings reflect data availability, supplier availability, and volume predictability.</p>
        <div class="grid-3">
          <div class="content-card">
            <div style="margin-bottom: var(--space-12);">
              <span class="confidence-meter confidence-meter--high">
                <span class="confidence-meter__bars"><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span></span>
                <strong>High confidence</strong>
              </span>
            </div>
            <p>Cost and capability data are confirmed; clear supplier benchmarks exist in your regional cluster.</p>
          </div>
          <div class="content-card">
            <div style="margin-bottom: var(--space-12);">
              <span class="confidence-meter confidence-meter--medium">
                <span class="confidence-meter__bars"><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span></span>
                <strong>Medium confidence</strong>
              </span>
            </div>
            <p>Core metrics are sound, but depends on product mix stability or unverified partner quality.</p>
          </div>
          <div class="content-card">
            <div style="margin-bottom: var(--space-12);">
              <span class="confidence-meter confidence-meter--low">
                <span class="confidence-meter__bars"><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span></span>
                <strong>Low confidence</strong>
              </span>
            </div>
            <p>Current internal costs were unavailable or partner capacity in your cluster is unproven.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA Band -->
    <section class="cta-band">
      <div class="container">
        <div class="cta-band__content">
          <h2 class="h2-title">Explore an actual Sourcing Blueprint</h2>
          <p>Inspect our full deliverable for a 62-person residential furniture maker in Saharanpur.</p>
        </div>
        <a href="sample-blueprint.html" class="btn btn--inverse">Open sample blueprint</a>
      </div>
    </section>
"""
with open(os.path.join(OUTPUT_DIR, "sourcing-blueprint.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Sourcing Blueprint", "The Sourcing Blueprint is the output of every diagnostic: a make, buy or hybrid verdict for each stage.", blueprint_content))
print("Created sourcing-blueprint.html")

# ==============================================================================
# 4. how-we-work.html (How We Work)
# ==============================================================================
how_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">How we work</span>
        </nav>
        <span class="eyebrow">HOW WE WORK</span>
        <h1 class="display-title" style="margin-bottom: var(--space-16);">A structured method, built for furniture makers</h1>
        <p class="body-lg" style="max-width: 800px;">Three checks at every stage, clear evidence, and an honest reading of what to keep and what to share.</p>
      </div>
    </section>

    <!-- Three Checks -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">EVALUATION FRAMEWORK</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">The three checks we apply to every stage</h2>
        <div class="grid-3">
          <div class="content-card">
            <span class="eyebrow">CHECK 01</span>
            <h3>Capability check</h3>
            <p>Does your workshop have the tooling, supervisory skill, and quality control needed for this stage? If not, what would it cost to develop?</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">CHECK 02</span>
            <h3>Cost check</h3>
            <p>True total cost comparison: materials, direct labor, management overhead, transit damage, scrap rate, and holding capital.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">CHECK 03</span>
            <h3>Control check</h3>
            <p>How critical is this stage to your brand promise and customer retention? Stages that create your competitive edge lean toward in-house.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Worked Decision Flow -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">DECISION FLOW</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">How a stage moves from question to verdict</h2>
        <div class="grid-3">
          <div class="content-card">
            <h3>1. Is it brand-critical?</h3>
            <p>If quality variations directly damage your customer reputation (such as fine hand-finishing), keeping control in-house is paramount.</p>
          </div>
          <div class="content-card">
            <h3>2. Is partner capacity reliable?</h3>
            <p>Are there vetted specialists in your manufacturing corridor with capacity, predictable lead times, and acceptable scrap rates?</p>
          </div>
          <div class="content-card">
            <h3>3. Where does hybrid make sense?</h3>
            <p>Often the best answer splits volume: keep standard high-run parts outside while retaining custom, complex work in-house.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Evidence Base & Method Limits -->
    <section class="section section--bordered">
      <div class="container">
        <div class="grid-2">
          <div>
            <span class="eyebrow">EVIDENCE BASE</span>
            <h2 class="h2-title" style="margin-bottom: var(--space-16);">Ground truth, not textbook theory</h2>
            <p class="body-text" style="margin-bottom: var(--space-16);">Our benchmarks come from 46 diagnostics completed across North and West India. We know the realistic capabilities of contract CNC turners in Saharanpur, finishing houses in Panipat, and transport corridors around Delhi NCR.</p>
            <p class="body-text">We test assumptions against real factory constraints: power reliability, skilled joiner turnover, moisture levels during monsoon, and freight handling damage.</p>
          </div>
          <div>
            <span class="eyebrow">LIMITS</span>
            <h2 class="h2-title" style="margin-bottom: var(--space-16);">When our method is not the right fit</h2>
            <p class="body-text" style="margin-bottom: var(--space-16);">Our diagnostic is built specifically for residential furniture makers with 10 to 200 employees. It is not designed for:</p>
            <ul style="list-style: disc; padding-left: 20px; font-size: var(--font-size-body); color: var(--color-stone-600); display: flex; flex-direction: column; gap: 8px;">
              <li>Mass commercial office furniture tenders</li>
              <li>Early-stage prototype ideas with zero production history</li>
              <li>Workshops looking for cheap supplier brokers or kickbacks</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA Band -->
    <section class="cta-band">
      <div class="container">
        <div class="cta-band__content">
          <h2 class="h2-title">See if your business is ready</h2>
          <p>Take our two-minute quick fit check to evaluate your sourcing decision point.</p>
        </div>
        <a href="quick-fit-check.html" class="btn btn--inverse">Take Quick Fit Check</a>
      </div>
    </section>
"""
with open(os.path.join(OUTPUT_DIR, "how-we-work.html"), "w", encoding="utf-8") as f:
    f.write(html_template("How We Work", "Three checks at every stage, clear evidence, and an honest reading of what to keep and what to share.", how_content))
print("Created how-we-work.html")

# ==============================================================================
# 5. sample-blueprint.html (Sample Blueprint Overview)
# ==============================================================================
sample_overview_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">Sample Blueprint</span>
        </nav>
        
        <div class="callout-banner">
          <strong>Illustrative Sample:</strong> Kalyan Woodcraft Pvt. Ltd., Saharanpur. Figures and client details are illustrative.
        </div>

        <span class="eyebrow">SAMPLE SOURCING BLUEPRINT</span>
        <h1 class="display-title" style="margin-bottom: var(--space-8);">Kalyan Woodcraft Pvt. Ltd., Saharanpur</h1>
        <p class="body-lg" style="max-width: 800px; margin-bottom: var(--space-24);">Prepared by Meera Kapoor and Arjun Rao. Diagnostic completed in 3 weeks.</p>
        
        <div style="display: flex; gap: var(--space-16); flex-wrap: wrap;">
          <a href="contact.html" class="btn btn--primary">Request your own diagnostic</a>
          <a href="sample-blueprint-delivery.html" class="btn btn--secondary">Inspect Delivery Stage Detail &rarr;</a>
        </div>
      </div>
    </section>

    <!-- Client Profile -->
    <section class="section--bordered" style="background-color: var(--color-white); padding: var(--space-32) 0;">
      <div class="container">
        <div class="grid-4">
          <div class="stat-block">
            <span class="eyebrow">BUSINESS</span>
            <div style="font-weight: 600; font-size: 18px; color: var(--color-ink-900);">Residential furniture maker</div>
            <div class="stat-block__label">62 workshop &amp; assembly staff</div>
          </div>
          <div class="stat-block">
            <span class="eyebrow">PRODUCT RANGE</span>
            <div style="font-weight: 600; font-size: 18px; color: var(--color-ink-900);">70% standard catalog</div>
            <div class="stat-block__label">30% made-to-order custom</div>
          </div>
          <div class="stat-block">
            <span class="eyebrow">CHANNELS</span>
            <div style="font-weight: 600; font-size: 18px; color: var(--color-ink-900);">120 retail dealers</div>
            <div class="stat-block__label">18% direct online sales</div>
          </div>
          <div class="stat-block">
            <span class="eyebrow">MONTHLY VOLUME</span>
            <div style="font-weight: 600; font-size: 18px; color: var(--color-ink-900);">About 640 orders/mo</div>
            <div class="stat-block__label">Peak volume: 820 orders/mo</div>
          </div>
        </div>
      </div>
    </section>

    <!-- Executive Summary & Priorities -->
    <section class="section section--bordered">
      <div class="container">
        <div class="grid-2">
          <div>
            <span class="eyebrow">EXECUTIVE SUMMARY</span>
            <h2 class="h3-title" style="margin-bottom: var(--space-16);">Finishing and after-sales stay in-house; restructure delivery</h2>
            <p class="body-text" style="margin-bottom: var(--space-12);">Kalyan Woodcraft's finishing and after-sales are its strengths and should stay in-house. Delivery is the weakest link: it is the largest source of damage and customer complaints.</p>
            <p class="body-text">A hybrid model, using its own crews around Delhi NCR and a vetted partner beyond, gives the best balance of cost and quality. Warehousing is the least certain verdict because current storage costs were not available.</p>
          </div>
          <div>
            <span class="eyebrow">NEXT 90 DAYS</span>
            <h2 class="h3-title" style="margin-bottom: var(--space-16);">Implementation Priorities</h2>
            <div style="display: flex; flex-direction: column; gap: var(--space-12);">
              <div class="content-card" style="padding: var(--space-16);">
                <strong>1. Restructure delivery and installation</strong>
                <p class="caption-text">Transition outer-region shipments (>60 km) to specialist white-glove partner with transit damage SLAs.</p>
              </div>
              <div class="content-card" style="padding: var(--space-16);">
                <strong>2. Source costing for outer-region storage</strong>
                <p class="caption-text">Gather rate cards from 3PLs near Kundli / Sonipat to evaluate regional buffer depot.</p>
              </div>
              <div class="content-card" style="padding: var(--space-16);">
                <strong>3. Standardise assembly checks</strong>
                <p class="caption-text">Implement pre-dispatch fit checklists for custom made-to-order line.</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Stage-by-Stage Verdict Scorecard -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">VERDICT SCORECARD</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">Stage-by-stage sourcing verdicts</h2>
        <div class="grid-3">
          <!-- 1. Component production -->
          <div class="stage-card">
            <div>
              <div class="stage-card__header">
                <span class="stage-card__number">Stage 01</span>
                <span class="verdict-chip verdict-chip--hybrid"><span class="verdict-chip__icon"></span>Hybrid</span>
              </div>
              <h3 class="stage-card__title">Component production</h3>
              <p class="stage-card__desc">Buy standard turned and machined parts. Keep signature carved pieces in-house.</p>
            </div>
            <div class="stage-card__footer">
              <span class="confidence-meter confidence-meter--high">
                <span class="confidence-meter__bars"><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span></span>
                High confidence
              </span>
              <a href="#" title="Coming in a later version">Stage info</a>
            </div>
          </div>

          <!-- 2. Finishing -->
          <div class="stage-card">
            <div>
              <div class="stage-card__header">
                <span class="stage-card__number">Stage 02</span>
                <span class="verdict-chip verdict-chip--make"><span class="verdict-chip__icon"></span>Make</span>
              </div>
              <h3 class="stage-card__title">Finishing</h3>
              <p class="stage-card__desc">Finish quality is the brand's strongest signal. Keep control in workshop.</p>
            </div>
            <div class="stage-card__footer">
              <span class="confidence-meter confidence-meter--high">
                <span class="confidence-meter__bars"><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span></span>
                High confidence
              </span>
              <a href="#" title="Coming in a later version">Stage info</a>
            </div>
          </div>

          <!-- 3. Assembly -->
          <div class="stage-card">
            <div>
              <div class="stage-card__header">
                <span class="stage-card__number">Stage 03</span>
                <span class="verdict-chip verdict-chip--make"><span class="verdict-chip__icon"></span>Make</span>
              </div>
              <h3 class="stage-card__title">Assembly</h3>
              <p class="stage-card__desc">Made-to-order share makes outside assembly risky. Revisit if range standardises.</p>
            </div>
            <div class="stage-card__footer">
              <span class="confidence-meter confidence-meter--medium">
                <span class="confidence-meter__bars"><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span></span>
                Medium confidence
              </span>
              <a href="#" title="Coming in a later version">Stage info</a>
            </div>
          </div>

          <!-- 4. Warehousing -->
          <div class="stage-card">
            <div>
              <div class="stage-card__header">
                <span class="stage-card__number">Stage 04</span>
                <span class="verdict-chip verdict-chip--buy"><span class="verdict-chip__icon"></span>Buy</span>
              </div>
              <h3 class="stage-card__title">Warehousing</h3>
              <p class="stage-card__desc">Third-party storage near Delhi likely cheaper, but current costs were not provided.</p>
            </div>
            <div class="stage-card__footer">
              <span class="confidence-meter confidence-meter--low">
                <span class="confidence-meter__bars"><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span></span>
                Low confidence
              </span>
              <a href="#" title="Coming in a later version">Stage info</a>
            </div>
          </div>

          <!-- 5. Delivery and installation (CLICKABLE) -->
          <div class="stage-card" style="border: 2px solid var(--color-teak-600);">
            <div>
              <div class="stage-card__header">
                <span class="stage-card__number">Stage 05 &bull; Specimen</span>
                <span class="verdict-chip verdict-chip--hybrid"><span class="verdict-chip__icon"></span>Hybrid</span>
              </div>
              <h3 class="stage-card__title">Delivery and installation</h3>
              <p class="stage-card__desc">Own crews within 60 km of Delhi NCR. Vetted partners beyond.</p>
            </div>
            <div class="stage-card__footer">
              <span class="confidence-meter confidence-meter--medium">
                <span class="confidence-meter__bars"><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span></span>
                Medium confidence
              </span>
              <a href="sample-blueprint-delivery.html" style="font-weight: 600;">Read full reasoning &rarr;</a>
            </div>
          </div>

          <!-- 6. After-sales service -->
          <div class="stage-card">
            <div>
              <div class="stage-card__header">
                <span class="stage-card__number">Stage 06</span>
                <span class="verdict-chip verdict-chip--make"><span class="verdict-chip__icon"></span>Make</span>
              </div>
              <h3 class="stage-card__title">After-sales service</h3>
              <p class="stage-card__desc">Repairs protect dealer trust. Keep the team and spare stock in-house.</p>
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

    <!-- Legend -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">HOW TO READ THIS BLUEPRINT</span>
        <div class="grid-3" style="margin-top: var(--space-16);">
          <div class="content-card">
            <span class="verdict-chip verdict-chip--make" style="margin-bottom: var(--space-8);"><span class="verdict-chip__icon"></span>Make</span>
            <p class="caption-text">Do it in-house. Critical to brand distinction, quality control, or IP.</p>
          </div>
          <div class="content-card">
            <span class="verdict-chip verdict-chip--buy" style="margin-bottom: var(--space-8);"><span class="verdict-chip__icon"></span>Buy</span>
            <p class="caption-text">Outsource this stage. Specialist partner scale offers significant total-cost or flexibility advantage.</p>
          </div>
          <div class="content-card">
            <span class="verdict-chip verdict-chip--hybrid" style="margin-bottom: var(--space-8);"><span class="verdict-chip__icon"></span>Hybrid</span>
            <p class="caption-text">Split responsibility. Keep high-value / local volume in-house; leverage partners for scale.</p>
          </div>
        </div>
      </div>
    </section>
"""
with open(os.path.join(OUTPUT_DIR, "sample-blueprint.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Sample Blueprint Overview", "Sample Sourcing Blueprint for Kalyan Woodcraft Pvt. Ltd., Saharanpur.", sample_overview_content))
print("Created sample-blueprint.html")

# ==============================================================================
# 6. sample-blueprint-delivery.html (Sample Blueprint Stage Detail)
# ==============================================================================
delivery_detail_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <a href="sample-blueprint.html">Sample Blueprint</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">Delivery and installation</span>
        </nav>
        
        <div class="callout-banner">
          <strong>Sample for a fictional client:</strong> Kalyan Woodcraft Pvt. Ltd. Figures are illustrative.
        </div>

        <span class="eyebrow">STAGE 05 OF 06 &bull; DETAIL VIEW</span>
        <h1 class="display-title" style="margin-bottom: var(--space-12);">Stage 05  -  Delivery and installation</h1>
        <p class="body-lg" style="max-width: 800px; margin-bottom: var(--space-24);">Getting furniture to homes, assembled. Getting furniture from the workshop or hub into customer living rooms without transit scuffs.</p>
        
        <!-- Verdict Banner -->
        <div class="content-card" style="background-color: var(--color-white); border-left: 4px solid var(--color-teak-600); display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: var(--space-16);">
          <div>
            <div style="display: flex; align-items: center; gap: var(--space-12); margin-bottom: var(--space-8);">
              <span class="verdict-chip verdict-chip--hybrid"><span class="verdict-chip__icon"></span>Hybrid</span>
              <span class="confidence-meter confidence-meter--medium">
                <span class="confidence-meter__bars"><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span></span>
                Medium confidence
              </span>
            </div>
            <div style="font-size: 18px; font-weight: 600; color: var(--color-ink-900);">Own crews within 60 km of Delhi NCR. Vetted partners beyond.</div>
          </div>
          <a href="contact.html" class="btn btn--primary">Discuss your delivery setup</a>
        </div>
      </div>
    </section>

    <!-- Context & Reasoning -->
    <section class="section section--bordered">
      <div class="container">
        <div class="grid-2">
          <div>
            <span class="eyebrow">CLIENT CONTEXT</span>
            <h2 class="h3-title" style="margin-bottom: var(--space-16);">The Current Bottleneck</h2>
            <p class="body-text" style="margin-bottom: var(--space-12);">Kalyan Woodcraft currently operates 3 dedicated trucks from its Saharanpur factory to handle deliveries across Delhi NCR, Haryana, and Western UP. The team consists of 6 delivery carpenters.</p>
            <p class="body-text" style="margin-bottom: var(--space-12);">Transit damage on hauls exceeding 60 km currently stands at <strong>4.2%</strong> of order value, generating 65% of all negative dealer feedback. Drivers are rushing assembly on long multi-drop routes.</p>
          </div>
          <div>
            <span class="eyebrow">THE REASONING</span>
            <h2 class="h3-title" style="margin-bottom: var(--space-16);">Why Hybrid Wins Over Pure In-House</h2>
            <p class="body-text" style="margin-bottom: var(--space-12);">Within 60 km of Delhi NCR, own crews achieve an 88% first-time installation success rate and deliver high brand warmth.</p>
            <p class="body-text">Beyond 60 km, running dedicated return trips with under-loaded vehicles inflates freight cost to 14.8% of order value. Specialist white-glove logistics partners consolidate runs, provide hydraulic tailgates, and absorb transit damage risk through contractual liability.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Cost Breakdown Table -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">COST BENCHMARK</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">Cost comparison: Make vs. Buy vs. Hybrid</h2>
        <div class="table-wrapper">
          <table class="table">
            <thead>
              <tr>
                <th>Model</th>
                <th>Cost per Delivery (Local &lt;60km)</th>
                <th>Cost per Delivery (Outer &gt;60km)</th>
                <th>Transit Damage Rate</th>
                <th>Overall Annual Run Rate</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><strong>100% In-house Fleet</strong></td>
                <td>&dollar;1,450</td>
                <td>&dollar;4,800</td>
                <td>4.2%</td>
                <td>&dollar;34.2 Lakhs</td>
              </tr>
              <tr>
                <td><strong>100% Third-party 3PL</strong></td>
                <td>&dollar;2,100</td>
                <td>&dollar;3,200</td>
                <td>2.8%</td>
                <td>&dollar;31.8 Lakhs</td>
              </tr>
              <tr style="background-color: var(--color-forest-50); font-weight: 600;">
                <td><strong>Recommended Hybrid</strong></td>
                <td>&dollar;1,450</td>
                <td>&dollar;3,200</td>
                <td>1.6%</td>
                <td>&dollar;26.4 Lakhs (Save 23%)</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- Warning Signs & Revisit Triggers -->
    <section class="section section--bordered">
      <div class="container">
        <div class="grid-2">
          <div class="content-card">
            <span class="eyebrow" style="color: var(--color-alert-600);">WARNING SIGNS</span>
            <h3>Signals that this stage is failing</h3>
            <ul style="list-style: disc; padding-left: 20px; font-size: var(--font-size-body); color: var(--color-stone-600); display: flex; flex-direction: column; gap: 8px;">
              <li>Delivery carpenters spending more than 2 hours per day waiting for warehouse loading.</li>
              <li>Damage claims taking longer than 48 hours to resolve with dealers.</li>
              <li>Vehicle utilization dropping below 65% on weekday runs.</li>
            </ul>
          </div>
          <div class="content-card">
            <span class="eyebrow" style="color: var(--color-forest-700);">REVISIT TRIGGERS</span>
            <h3>When to reassess this decision</h3>
            <ul style="list-style: disc; padding-left: 20px; font-size: var(--font-size-body); color: var(--color-stone-600); display: flex; flex-direction: column; gap: 8px;">
              <li>Outer region volume exceeds 150 orders/month (justifies opening a second dedicated satellite hub).</li>
              <li>Partner transit damage exceeds 2.5% for two consecutive months.</li>
              <li>Customer direct online share grows from 18% to over 35%.</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- Previous / Next Stage Navigation -->
    <section class="section section--bordered">
      <div class="container">
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: var(--space-16);">
          <a href="sample-blueprint.html" class="btn btn--secondary">&larr; Previous: Stage 04 Warehousing</a>
          <a href="sample-blueprint.html" class="btn btn--secondary">Next: Stage 06 After-sales service &rarr;</a>
        </div>
      </div>
    </section>
"""
with open(os.path.join(OUTPUT_DIR, "sample-blueprint-delivery.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Delivery Stage Detail", "Sample Sourcing Blueprint detail for Stage 05: Delivery and installation.", delivery_detail_content))
print("Created sample-blueprint-delivery.html")

print("Generator script part 1 complete.")
