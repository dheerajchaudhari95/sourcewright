import os
import re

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
# FIX 1: independence.html
# ==============================================================================
independence_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">Independence</span>
        </nav>
        <span class="eyebrow">INDEPENDENCE</span>
        <h1 class="display-title" style="margin-bottom: var(--space-16);">Advice with no one else's interests in it</h1>
        <p class="body-lg" style="max-width: 820px;">We do not sell suppliers, logistics services or implementation. Our fee is fixed and agreed before we begin.</p>
      </div>
    </section>

    <!-- FIVE Commitments -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">OUR FIVE COMMITMENTS</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">How we keep our advice pure</h2>
        <div class="grid-3">
          <div class="content-card">
            <span class="eyebrow">COMMITMENT 01</span>
            <h3>No supplier or partner commissions</h3>
            <p>Traditional brokers make money when you sign with their preferred factory or logistics carrier. We refuse all kickbacks, referral commissions, and listing fees.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">COMMITMENT 02</span>
            <h3>No implementation upsell</h3>
            <p>We do not offer contract manufacturing, logistics brokerage, or software integration. We have no commercial interest in steering you toward an expensive transition.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">COMMITMENT 03</span>
            <h3>Fixed fee, agreed first</h3>
            <p>Every diagnostic has a fixed rupee price agreed in our initial scoping call. No hourly rates, no scope creep, and no unexpected invoices.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">COMMITMENT 04</span>
            <h3>Show the reasoning</h3>
            <p>Every verdict in your Sourcing Blueprint includes the full quantitative cost model, operational assumptions, and testable signals to re-decide.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">COMMITMENT 05</span>
            <h3>Say when the answer is 'change nothing'</h3>
            <p>If your in-house team is already performing a stage at optimal cost and quality, we say so plainly without inventing reasons to outsource.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section 1: How we are paid -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">TERMS</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-20);">How we are paid</h2>
        <p class="body-text" style="max-width: 780px; margin-bottom: var(--space-32);">Our fee structure is transparent, milestone-based, and agreed upfront:</p>
        <div class="grid-3">
          <div class="content-card">
            <span class="eyebrow">MILESTONE 01</span>
            <div style="font-size: 20px; font-weight: 700; color: var(--color-forest-700); margin-bottom: var(--space-8);">40% on starting the intake</div>
            <p class="body-text">40% on starting the intake to initiate data collection, interview scheduling, and benchmark modeling.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">MILESTONE 02</span>
            <div style="font-size: 20px; font-weight: 700; color: var(--color-forest-700); margin-bottom: var(--space-8);">40% on delivering the blueprint</div>
            <p class="body-text">40% on delivering the blueprint with verdicts and comparative cost models across all six stages.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">MILESTONE 03</span>
            <div style="font-size: 20px; font-weight: 700; color: var(--color-forest-700); margin-bottom: var(--space-8);">20% after the walkthrough session</div>
            <p class="body-text">20% after the walkthrough session, once your leadership team has questioned every assumption.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section 2: Conflicts of interest policy -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">GOVERNANCE</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-20);">Conflicts of interest policy</h2>
        <div class="grid-2">
          <div>
            <h3 class="h4-title" style="margin-bottom: var(--space-12);">Zero Vendor Representation</h3>
            <p class="body-text" style="margin-bottom: var(--space-12);">Sourcewright Advisory Pvt. Ltd. does not represent, sell services for, or receive payments from any manufacturing supplier, machinery vendor, or logistics carrier.</p>
            <p class="body-text">Partners and analysts are strictly barred from holding equity or advisory positions in contract manufacturers operating in the Indian furniture sector.</p>
          </div>
          <div>
            <h3 class="h4-title" style="margin-bottom: var(--space-12);">Bilateral NDA Protection</h3>
            <p class="body-text" style="margin-bottom: var(--space-12);">All financial and operational data shared during our diagnostics is held under a strict bilateral non-disclosure agreement.</p>
            <p class="body-text">Client names, internal piece costs, and production volumes are never published or shared with other manufacturers.</p>
          </div>
        </div>
      </div>
    </section>

    <div class="cta-band">
      <div class="container">
        <div class="cta-band__content">
          <div>
            <h2 class="cta-band__title">Ready for independent sourcing advice?</h2>
            <p class="cta-band__desc">Book an initial scoping call to assess whether a diagnostic is right for your workshop.</p>
          </div>
          <div class="cta-band__actions">
            <a href="contact.html" class="btn btn--primary">Request a scoping call</a>
          </div>
        </div>
      </div>
    </div>
"""
with open(os.path.join(OUTPUT_DIR, "independence.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Independence", "Our independence commitments, payment terms, and conflicts of interest policy.", independence_content))
print("Fixed independence.html")

# ==============================================================================
# FIX 2: insight-article.html
# ==============================================================================
article_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <a href="insights.html">Insights</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">The 60 km question</span>
        </nav>
        <span class="eyebrow">INSIGHTS</span>
        <h1 class="display-title" style="margin-bottom: var(--space-16); max-width: 900px;">The 60 km question: when to own your delivery crews</h1>
        <p class="body-lg" style="max-width: 800px; margin-bottom: var(--space-20);">Why furniture transport economics reverse beyond a two-hour drive, and how hybrid fleet agreements protect margins.</p>
        <div style="display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: var(--space-16); border-top: 1px solid var(--color-stone-300); padding-top: var(--space-16);">
          <div class="caption-text">
            By Arjun Rao, Partner, Supply Chain &bull; 8 October 2026 &bull; 6 min read
          </div>
          <div style="display: flex; gap: var(--space-8);">
            <button id="copy-link-btn" class="btn btn--secondary" style="font-size: 12px; padding: 6px 12px;">Copy link</button>
            <span class="btn btn--ghost" style="font-size: 12px; pointer-events: none; opacity: 0.6;">Share</span>
          </div>
        </div>
      </div>
    </section>

    <!-- Article Content & TOC -->
    <section class="section section--bordered">
      <div class="container">
        <div class="grid-12">
          <!-- Sidebar TOC (4 cols) -->
          <div style="grid-column: span 4;">
            <div style="position: sticky; top: 100px; background-color: var(--color-white); border: 1px solid var(--color-stone-300); border-radius: var(--radius-md); padding: var(--space-20);">
              <h3 class="h4-title" style="margin-bottom: var(--space-12);">On this page</h3>
              <ul style="list-style: none; display: flex; flex-direction: column; gap: var(--space-8); font-size: var(--font-size-body-sm); padding-left: 0;">
                <li><a href="#section-1" class="toc-link" style="text-decoration: none;">1. Why distance matters more than volume</a></li>
                <li><a href="#section-2" class="toc-link" style="text-decoration: none;">2. What a delivery crew really costs</a></li>
                <li><a href="#section-3" class="toc-link" style="text-decoration: none;">3. Finding your own radius</a></li>
                <li><a href="#section-4" class="toc-link" style="text-decoration: none;">4. When to revisit</a></li>
              </ul>
            </div>
          </div>

          <!-- Body (8 cols) -->
          <div style="grid-column: span 8; line-height: 1.8; font-size: 16px; color: var(--color-ink-900);">
            <h2 id="section-1" class="h2-title" style="margin-bottom: var(--space-16);">Why distance matters more than volume</h2>
            <p style="margin-bottom: var(--space-16);">Most workshop founders assume that owning vehicles is a pure function of monthly orders: ship 200 orders, buy a truck; ship 500 orders, buy three. In practice, vehicle economics are governed by round-trip distance, not order volume.</p>
            <p style="margin-bottom: var(--space-24);">Within an immediate cluster (typically up to 60 km), a single delivery vehicle can complete four to six residential installations in an eight-hour shift. The crew returns to the factory nightly, vehicles are loaded under direct supervisor oversight, and transit vibration is minimal.</p>

            <h2 id="section-2" class="h2-title" style="margin-top: var(--space-32); margin-bottom: var(--space-16);">What a delivery crew really costs</h2>
            <p style="margin-bottom: var(--space-16);">Beyond 60 km, the math breaks down. A single drop in a neighbouring city burns an entire day for a two-man carpentry team. The true cost includes:</p>
            <ul style="margin-left: 20px; display: flex; flex-direction: column; gap: var(--space-8); margin-bottom: var(--space-24);">
              <li>Empty return fuel and toll charges across state borders.</li>
              <li>Carpenter driver overtime and overnight lodging allowances.</li>
              <li>Transit damage caused by driver fatigue rushing the second and third drops of the day.</li>
            </ul>

            <h2 id="section-3" class="h2-title" style="margin-top: var(--space-32); margin-bottom: var(--space-16);">Finding your own radius</h2>
            <p style="margin-bottom: var(--space-16);">To determine your break-even boundary, calculate the fully loaded cost of your dedicated vehicle versus 3PL rates per drop across three tiers: local cluster (0 to 60 km), regional corridor (60 to 180 km), and distant deliveries (180+ km).</p>
            <p style="margin-bottom: var(--space-24);">In almost every regional manufacturer we have modeled, owning dedicated vehicles inside the 60 km boundary and partnering with dedicated white-glove carriers outside it cuts delivery cost per piece by 18 to 26 percent while keeping customer satisfaction high.</p>

            <h2 id="section-4" class="h2-title" style="margin-top: var(--space-32); margin-bottom: var(--space-16);">When to revisit</h2>
            <p style="margin-bottom: var(--space-16);">Re-examine this policy whenever your regional volume in a neighbouring city exceeds 35 drops per month continuously for two quarters. At that point, stationing a satellite crew or opening a cross-dock becomes viable.</p>

            <!-- Callout -->
            <div class="callout" style="margin-top: var(--space-32);">
              <div class="callout__title">Looking at your own delivery economics?</div>
              <p class="callout__text">Delivery is stage 5 in our standard Sourcing Diagnostic. We compare your vehicle run sheets against current regional 3PL logistics rates to establish an exact km threshold.</p>
              <div style="margin-top: var(--space-16);">
                <a href="sample-blueprint-delivery.html" class="btn btn--secondary">Read delivery stage worked example &rarr;</a>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Author Bio Card -->
    <section class="section section--bordered">
      <div class="container" style="max-width: 820px;">
        <div class="team-card" style="display: flex; gap: var(--space-24); align-items: center;">
          <div style="width: 80px; height: 80px; border-radius: 50%; background-color: var(--color-forest-700); color: var(--color-forest-50); display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 24px; flex-shrink: 0;">AR</div>
          <div>
            <h3 style="margin-bottom: 4px;">Arjun Rao</h3>
            <div class="caption-text" style="color: var(--color-teak-600); font-weight: 600; margin-bottom: 8px;">Partner, Supply Chain</div>
            <p class="body-text">Arjun leads supply chain analytics and logistics modeling at Sourcewright Advisory. Prior to co-founding Sourcewright, he spent a decade optimizing freight and supply corridors across North India.</p>
          </div>
        </div>
      </div>
    </section>
"""
with open(os.path.join(OUTPUT_DIR, "insight-article.html"), "w", encoding="utf-8") as f:
    f.write(html_template("The 60 km question: when to own your delivery crews", "Why furniture transport economics reverse beyond a two-hour drive.", article_content, "insight-article.js"))
print("Fixed insight-article.html")

# ==============================================================================
# FIX 3: quick-fit-check.html
# ==============================================================================
fit_check_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">Quick fit check</span>
        </nav>
        <span class="eyebrow">QUICK FIT CHECK</span>
        <h1 class="display-title" style="margin-bottom: var(--space-16);">Is a diagnostic right for you?</h1>
        <p class="body-lg" style="max-width: 800px;">Six questions, about two minutes. We will give you an immediate honest verdict on whether our Sourcing Diagnostic is worth your investment.</p>
      </div>
    </section>

    <section class="section section--bordered">
      <div class="container" style="max-width: 840px;">
        <form id="fit-check-form" novalidate>
          <!-- Q1 -->
          <div class="content-card" style="margin-bottom: var(--space-20);">
            <label class="form-label">1. What type of furniture do you make? <span class="required">*</span></label>
            <div class="form-radio-group">
              <label class="form-radio-label"><input type="radio" name="q1" value="Solid-wood or upholstered residential" required checked> Solid-wood or upholstered residential</label>
              <label class="form-radio-label"><input type="radio" name="q1" value="Office or hospitality furniture"> Office or hospitality furniture</label>
              <label class="form-radio-label"><input type="radio" name="q1" value="Something else"> Something else</label>
            </div>
          </div>

          <!-- Q2 -->
          <div class="content-card" style="margin-bottom: var(--space-20);">
            <label class="form-label">2. How many orders do you typically fulfil per month? <span class="required">*</span></label>
            <div class="form-radio-group">
              <label class="form-radio-label"><input type="radio" name="q2" value="Under 10" required> Under 10</label>
              <label class="form-radio-label"><input type="radio" name="q2" value="10 to 50" checked> 10 to 50</label>
              <label class="form-radio-label"><input type="radio" name="q2" value="50 to 200"> 50 to 200</label>
              <label class="form-radio-label"><input type="radio" name="q2" value="Over 200"> Over 200</label>
            </div>
          </div>

          <!-- Q3 -->
          <div class="content-card" style="margin-bottom: var(--space-20);">
            <label class="form-label">3. What is your primary operational focus right now? <span class="required">*</span></label>
            <div class="form-radio-group">
              <label class="form-radio-label"><input type="radio" name="q3" value="Adding capacity" required checked> Adding capacity</label>
              <label class="form-radio-label"><input type="radio" name="q3" value="Reducing cost"> Reducing cost</label>
              <label class="form-radio-label"><input type="radio" name="q3" value="Quality or delivery delays"> Quality or delivery delays</label>
              <label class="form-radio-label"><input type="radio" name="q3" value="Preparing to scale"> Preparing to scale</label>
            </div>
          </div>

          <!-- Q4 -->
          <div class="content-card" style="margin-bottom: var(--space-20);">
            <label class="form-label">4. Where are you in your decision process? <span class="required">*</span></label>
            <div class="form-radio-group">
              <label class="form-radio-label"><input type="radio" name="q4" value="Just exploring" required> Just exploring</label>
              <label class="form-radio-label"><input type="radio" name="q4" value="Ready to act, need a framework" checked> Ready to act, need a framework</label>
              <label class="form-radio-label"><input type="radio" name="q4" value="Already changed something, checking if it worked"> Already changed something, checking if it worked</label>
            </div>
          </div>

          <!-- Q5 -->
          <div class="content-card" style="margin-bottom: var(--space-20);">
            <label class="form-label">5. Do you currently have a dedicated operations or supply-chain manager? <span class="required">*</span></label>
            <div class="form-radio-group">
              <label class="form-radio-label"><input type="radio" name="q5" value="Yes, full-time" required checked> Yes, full-time</label>
              <label class="form-radio-label"><input type="radio" name="q5" value="Yes, part-time or shared"> Yes, part-time or shared</label>
              <label class="form-radio-label"><input type="radio" name="q5" value="No"> No</label>
            </div>
          </div>

          <!-- Q6 -->
          <div class="content-card" style="margin-bottom: var(--space-24);">
            <label class="form-label">6. Are you a pure trading firm or retail aggregator with zero manufacturing assets? <span class="required">*</span></label>
            <div class="form-radio-group">
              <label class="form-radio-label"><input type="radio" name="q6" value="Yes" required> Yes</label>
              <label class="form-radio-label"><input type="radio" name="q6" value="No" checked> No</label>
            </div>
          </div>

          <button type="submit" class="btn btn--primary btn--full" style="padding: 14px; font-size: 16px;">See my result</button>
        </form>

        <!-- Result Card -->
        <div id="fit-result-card" class="content-card" style="display: none; margin-top: var(--space-32); border: 2px solid var(--color-forest-700); background-color: var(--color-white); padding: var(--space-32);">
          <span class="eyebrow" id="result-eyebrow">RESULT</span>
          <h2 id="result-headline" class="h2-title" style="margin-bottom: var(--space-12);">A good fit</h2>
          <p id="result-reason" class="body-text" style="margin-bottom: var(--space-20);"></p>
          
          <div style="background-color: var(--color-forest-50); padding: var(--space-16); border-radius: var(--radius-sm); margin-bottom: var(--space-24);">
            <strong style="color: var(--color-forest-700); display: block; margin-bottom: 6px;">Relevant stages to review first:</strong>
            <ul id="result-stages" style="list-style: disc; padding-left: 20px; font-size: var(--font-size-body-sm); color: var(--color-ink-900);"></ul>
          </div>

          <a href="contact.html" class="btn btn--primary">Request a scoping call</a>
        </div>

        <!-- Evaluation Rules Reference Guide -->
        <div style="margin-top: var(--space-48); padding: var(--space-24); background-color: var(--color-white); border: 1px solid var(--color-stone-300); border-radius: var(--radius-md);">
          <h3 class="h4-title" style="margin-bottom: var(--space-12);">How our evaluation works</h3>
          <p class="body-sm" style="margin-bottom: var(--space-12);">Our fit assessment falls into one of four clear positions:</p>
          <ul class="body-sm" style="list-style: disc; padding-left: 20px; display: flex; flex-direction: column; gap: 8px;">
            <li><strong>A good fit</strong>: Established residential furniture makers facing make-or-buy decisions across production, warehousing, and delivery.</li>
            <li><strong>A conversation first</strong>: Smaller workshops under 10 orders per month who are just exploring; we share benchmarks before recommending a diagnostic.</li>
            <li><strong>Possibly a fit, scope first</strong>: Office or hospitality furniture makers with tender-driven supply chains.</li>
            <li><strong>Probably not the right fit</strong>: Pure traders with zero manufacturing assets or operations outside furniture.</li>
          </ul>
        </div>
      </div>
    </section>
"""

fit_check_js = """
// Quick fit check dynamic calculation per exact canonical rules
document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('fit-check-form');
  const resultCard = document.getElementById('fit-result-card');
  const resultHeadline = document.getElementById('result-headline');
  const resultReason = document.getElementById('result-reason');
  const resultStages = document.getElementById('result-stages');

  if (!form) return;

  const stagePriorities = {
    'Adding capacity': ['Component production', 'Assembly', 'Finishing'],
    'Reducing cost': ['Component production', 'Warehousing', 'Delivery and installation'],
    'Quality or delivery delays': ['Finishing', 'Assembly', 'Delivery and installation'],
    'Preparing to scale': ['Component production', 'Finishing', 'Assembly', 'Warehousing', 'Delivery and installation', 'After-sales service']
  };

  form.addEventListener('submit', (e) => {
    e.preventDefault();

    const getVal = (name) => {
      const radio = form.querySelector(`input[name="${name}"]:checked`);
      return radio ? radio.value : null;
    };

    const q1 = getVal('q1');
    const q2 = getVal('q2');
    const q3 = getVal('q3');
    const q4 = getVal('q4');
    const q5 = getVal('q5');
    const q6 = getVal('q6');

    if (!q1 || !q2 || !q3 || !q4 || !q5 || !q6) {
      alert('Please answer all six questions to see your diagnostic fit result.');
      return;
    }

    let headline = 'A good fit';
    let reason = 'Your operation is at a size and decision point where a Sourcing Diagnostic delivers immediate clarity. The next step is a 30-minute scoping call.';

    // Canonical evaluation rules:
    // 1. If Q1 is "Something else" or Q6 is "Yes" -> "Probably not the right fit"
    // 2. If Q1 is "Office or hospitality furniture" -> "Possibly a fit, scope first"
    // 3. If Q2 is "Under 10" and Q4 is "Just exploring" -> "A conversation first"
    // 4. Otherwise -> "A good fit"

    if (q1 === 'Something else' || q6 === 'Yes') {
      headline = 'Probably not the right fit';
      reason = 'Our framework is optimized specifically for residential furniture manufacturers with existing workshop assets. Pure retail traders or non-furniture operations are outside our focus.';
    } else if (q1 === 'Office or hospitality furniture') {
      headline = 'Possibly a fit, scope first';
      reason = 'Commercial office and hospitality furniture involve tender-driven procurement and different partner capabilities. We recommend a brief scoping call to evaluate fit.';
    } else if (q2 === 'Under 10' && q4 === 'Just exploring') {
      headline = 'A conversation first';
      reason = 'At under 10 orders per month, in-house craftsmanship is usually your core asset. A full diagnostic may be premature, but we are glad to share benchmarks in a short discovery call.';
    }

    resultHeadline.textContent = headline;
    resultReason.textContent = reason;

    // Populate stages based on Q3
    const stages = stagePriorities[q3] || ['Component production', 'Assembly', 'Finishing'];
    resultStages.innerHTML = '';
    stages.forEach(st => {
      const li = document.createElement('li');
      li.textContent = st;
      resultStages.appendChild(li);
    });

    resultCard.style.display = 'block';
    resultCard.scrollIntoView({ behavior: 'smooth', block: 'start' });
  });
});
"""
with open(os.path.join(OUTPUT_DIR, "quick-fit-check.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Quick Fit Check", "Is a diagnostic right for you?", fit_check_content, "quick-fit-check.js"))
with open(os.path.join(JS_PAGES_DIR, "quick-fit-check.js"), "w", encoding="utf-8") as f:
    f.write(fit_check_js)
print("Fixed quick-fit-check.html")

# ==============================================================================
# FIX 4: diagnostic-intake.html
# ==============================================================================
intake_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">Diagnostic intake</span>
        </nav>
        <span class="eyebrow">DIAGNOSTIC INTAKE</span>
        <h1 class="display-title" style="margin-bottom: var(--space-8);">Book your Sourcing Diagnostic</h1>
        <p class="body-lg" style="max-width: 800px;">Six quick steps to prepare your scoping call. Your answers are confidential and saved automatically to your browser.</p>
      </div>
    </section>

    <section class="section section--bordered">
      <div class="container" style="max-width: 840px;">
        <!-- Step Progress Indicator -->
        <div class="step-progress" aria-label="Wizard Steps">
          <div class="step-progress__item step-progress__item--active" id="step-ind-1">
            <span class="step-progress__badge">1</span>
            <span>1 Your business</span>
          </div>
          <div class="step-progress__item" id="step-ind-2">
            <span class="step-progress__badge">2</span>
            <span>2 Product range</span>
          </div>
          <div class="step-progress__item" id="step-ind-3">
            <span class="step-progress__badge">3</span>
            <span>3 Current bottleneck</span>
          </div>
          <div class="step-progress__item" id="step-ind-4">
            <span class="step-progress__badge">4</span>
            <span>4 Previous attempts</span>
          </div>
          <div class="step-progress__item" id="step-ind-5">
            <span class="step-progress__badge">5</span>
            <span>5 Timeline</span>
          </div>
          <div class="step-progress__item" id="step-ind-6">
            <span class="step-progress__badge">6</span>
            <span>6 Contact details</span>
          </div>
        </div>

        <!-- Wizard Form Container -->
        <form id="wizard-form" novalidate>
          
          <!-- STEP 1: Your business -->
          <div class="wizard-step" id="wizard-step-1">
            <div class="content-card">
              <span class="eyebrow">STEP 1 OF 6</span>
              <h2 class="h3-title" style="margin-bottom: var(--space-20);">1 Your business</h2>
              <div class="form-group">
                <label class="form-label" for="w1-business-name">Business name <span class="required">*</span></label>
                <input type="text" id="w1-business-name" class="form-input" placeholder="e.g. Amber Living Woodworks">
              </div>
              <div class="form-group">
                <label class="form-label" for="w1-location">Location (city or state) <span class="required">*</span></label>
                <input type="text" id="w1-location" class="form-input" placeholder="e.g. Jaipur, Rajasthan">
              </div>
              <div class="form-group">
                <label class="form-label" for="w1-employees">Number of people in production <span class="required">*</span></label>
                <select id="w1-employees" class="form-select">
                  <option value="Under 10">Under 10</option>
                  <option value="10 to 50" selected>10 to 50</option>
                  <option value="50 to 100">50 to 100</option>
                  <option value="Over 100">Over 100</option>
                </select>
              </div>
            </div>
          </div>

          <!-- STEP 2: Product range -->
          <div class="wizard-step" id="wizard-step-2" style="display: none;">
            <div class="content-card">
              <span class="eyebrow">STEP 2 OF 6</span>
              <h2 class="h3-title" style="margin-bottom: var(--space-20);">2 Product range</h2>
              <div class="form-group">
                <label class="form-label" for="w2-monthly-orders">Average monthly orders (finished units) <span class="required">*</span></label>
                <input type="number" id="w2-monthly-orders" class="form-input" placeholder="e.g. 85" min="1">
              </div>
              <div class="form-group">
                <label class="form-label">Core furniture categories (select all that apply):</label>
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 8px;">
                  <label class="form-radio-label"><input type="checkbox" name="w2_cat" value="Beds & Wardrobes" checked> Beds &amp; Wardrobes</label>
                  <label class="form-radio-label"><input type="checkbox" name="w2_cat" value="Dining Tables & Chairs" checked> Dining Tables &amp; Chairs</label>
                  <label class="form-radio-label"><input type="checkbox" name="w2_cat" value="Sofas & Upholstery"> Sofas &amp; Upholstery</label>
                  <label class="form-radio-label"><input type="checkbox" name="w2_cat" value="Casegoods & Storage"> Casegoods &amp; Storage</label>
                </div>
              </div>
              <div class="form-group">
                <label class="form-label" for="w2-catalog-split">Standard range vs Made-to-order split</label>
                <select id="w2-catalog-split" class="form-select">
                  <option value="mostly-mto">Mostly custom made-to-order (>70%)</option>
                  <option value="balanced" selected>Balanced mix (~50/50)</option>
                  <option value="mostly-standard">Standard catalogue models (>70%)</option>
                </select>
              </div>
            </div>
          </div>

          <!-- STEP 3: Current bottleneck -->
          <div class="wizard-step" id="wizard-step-3" style="display: none;">
            <div class="content-card">
              <span class="eyebrow">STEP 3 OF 6</span>
              <h2 class="h3-title" style="margin-bottom: var(--space-20);">3 Current bottleneck</h2>
              <div class="form-group">
                <label class="form-label">Which manufacturing stage causes the most delays or cost pressure? <span class="required">*</span></label>
                <div class="form-radio-group">
                  <label class="form-radio-label"><input type="radio" name="w3_bottleneck" value="Component production" checked> Component production (raw timber machining, turning)</label>
                  <label class="form-radio-label"><input type="radio" name="w3_bottleneck" value="Finishing"> Finishing (PU staining, polishing, spray booth)</label>
                  <label class="form-radio-label"><input type="radio" name="w3_bottleneck" value="Assembly"> Assembly (joinery fitting, hardware installation)</label>
                  <label class="form-radio-label"><input type="radio" name="w3_bottleneck" value="Warehousing"> Warehousing (flat-pack holding, buffer stock space)</label>
                  <label class="form-radio-label"><input type="radio" name="w3_bottleneck" value="Delivery and installation"> Delivery and installation (transit damage, regional transit)</label>
                  <label class="form-radio-label"><input type="radio" name="w3_bottleneck" value="After-sales service"> After-sales service (on-site warranty, repairs)</label>
                </div>
              </div>
              <div class="form-group">
                <label class="form-label" for="w3-notes">Describe the issue in your own words</label>
                <textarea id="w3-notes" class="form-textarea" placeholder="e.g. Spray polishing creates a bottleneck during monsoon months, slowing order delivery."></textarea>
              </div>
            </div>
          </div>

          <!-- STEP 4: Previous attempts -->
          <div class="wizard-step" id="wizard-step-4" style="display: none;">
            <div class="content-card">
              <span class="eyebrow">STEP 4 OF 6</span>
              <h2 class="h3-title" style="margin-bottom: var(--space-20);">4 Previous attempts</h2>
              <div class="form-group">
                <label class="form-label">Have you tried outsourcing this bottleneck stage previously? <span class="required">*</span></label>
                <div class="form-radio-group">
                  <label class="form-radio-label"><input type="radio" name="w4_tried" value="Never" checked> Never, kept entirely in-house</label>
                  <label class="form-radio-label"><input type="radio" name="w4_tried" value="Tried job-workers, unsatisfactory"> Tried local job-workers, but quality was inconsistent</label>
                  <label class="form-radio-label"><input type="radio" name="w4_tried" value="Currently outsourced"> Currently outsourced, but looking for better reliability or cost</label>
                </div>
              </div>
              <div class="form-group">
                <label class="form-label" for="w4-reason">What stopped the previous attempt from working?</label>
                <input type="text" id="w4-reason" class="form-input" placeholder="e.g. Unpredictable lead times and moisture variations">
              </div>
            </div>
          </div>

          <!-- STEP 5: Timeline -->
          <div class="wizard-step" id="wizard-step-5" style="display: none;">
            <div class="content-card">
              <span class="eyebrow">STEP 5 OF 6</span>
              <h2 class="h3-title" style="margin-bottom: var(--space-20);">5 Timeline</h2>
              <div class="form-group">
                <label class="form-label">When do you need to implement your sourcing transition? <span class="required">*</span></label>
                <div class="form-radio-group">
                  <label class="form-radio-label"><input type="radio" name="w5_timeline" value="Within 1 month"> Within 1 month (urgent operational need)</label>
                  <label class="form-radio-label"><input type="radio" name="w5_timeline" value="1 to 3 months" checked> 1 to 3 months (next business quarter)</label>
                  <label class="form-radio-label"><input type="radio" name="w5_timeline" value="3 to 6 months"> 3 to 6 months (annual capacity planning)</label>
                </div>
              </div>
              <div class="form-group">
                <label class="form-label" for="w5-budget">Estimated annual operational budget for this stage</label>
                <select id="w5-budget" class="form-select">
                  <option value="Under 25 Lakhs">Under Rs 25 Lakhs</option>
                  <option value="25 to 75 Lakhs" selected>Rs 25 to 75 Lakhs</option>
                  <option value="75 Lakhs to 2 Crores">Rs 75 Lakhs to 2 Crores</option>
                  <option value="Over 2 Crores">Over Rs 2 Crores</option>
                </select>
              </div>
            </div>
          </div>

          <!-- STEP 6: Contact details -->
          <div class="wizard-step" id="wizard-step-6" style="display: none;">
            <div class="content-card">
              <span class="eyebrow">STEP 6 OF 6</span>
              <h2 class="h3-title" style="margin-bottom: var(--space-20);">6 Contact details</h2>
              <div class="form-group">
                <label class="form-label" for="w6-name">Your full name <span class="required">*</span></label>
                <input type="text" id="w6-name" class="form-input" placeholder="e.g. Vikram Singhania" required>
              </div>
              <div class="form-group">
                <label class="form-label" for="w6-email">Work email address <span class="required">*</span></label>
                <input type="email" id="w6-email" class="form-input" placeholder="e.g. vikram@amberliving.in" required>
              </div>
              <div class="form-group">
                <label class="form-label" for="w6-phone">Phone number (WhatsApp enabled) <span class="required">*</span></label>
                <input type="tel" id="w6-phone" class="form-input" placeholder="e.g. +91 98765 43210" required>
              </div>
              <div class="form-group">
                <label class="form-label" for="w6-role">Your role in the business <span class="required">*</span></label>
                <input type="text" id="w6-role" class="form-input" placeholder="e.g. Founder & Managing Director">
              </div>
            </div>
          </div>

          <!-- Navigation Buttons -->
          <div style="display: flex; justify-content: space-between; margin-top: var(--space-24);">
            <button type="button" id="wizard-prev-btn" class="btn btn--secondary" style="display: none;">&larr; Previous step</button>
            <div style="margin-left: auto;">
              <button type="button" id="wizard-next-btn" class="btn btn--primary">Next step &rarr;</button>
              <button type="submit" id="wizard-submit-btn" class="btn btn--primary" style="display: none;">Submit &amp; Book Scoping Call</button>
            </div>
          </div>
        </form>
      </div>
    </section>
"""

intake_js = """
// Diagnostic intake wizard multi-step logic & localStorage
document.addEventListener('DOMContentLoaded', () => {
  let currentStep = 1;
  const totalSteps = 6;

  const prevBtn = document.getElementById('wizard-prev-btn');
  const nextBtn = document.getElementById('wizard-next-btn');
  const submitBtn = document.getElementById('wizard-submit-btn');
  const form = document.getElementById('wizard-form');

  const updateUI = () => {
    for (let i = 1; i <= totalSteps; i++) {
      const stepEl = document.getElementById('wizard-step-' + i);
      const indEl = document.getElementById('step-ind-' + i);

      if (stepEl) {
        stepEl.style.display = (i === currentStep) ? 'block' : 'none';
      }
      if (indEl) {
        indEl.classList.toggle('step-progress__item--active', i === currentStep);
        indEl.classList.toggle('step-progress__item--completed', i < currentStep);
      }
    }

    if (prevBtn) {
      prevBtn.style.display = (currentStep === 1) ? 'none' : 'inline-block';
    }
    if (nextBtn) {
      nextBtn.style.display = (currentStep === totalSteps) ? 'none' : 'inline-block';
    }
    if (submitBtn) {
      submitBtn.style.display = (currentStep === totalSteps) ? 'inline-block' : 'none';
    }
  };

  // Load from localStorage if available
  const savedData = localStorage.getItem('sw_wizard_data');
  if (savedData) {
    try {
      const data = JSON.parse(savedData);
      Object.keys(data).forEach(k => {
        const el = document.getElementById(k);
        if (el) el.value = data[k];
      });
    } catch(e) {}
  }

  const saveData = () => {
    const data = {};
    const inputs = form.querySelectorAll('input[type="text"], input[type="email"], input[type="tel"], input[type="number"], select, textarea');
    inputs.forEach(inp => {
      if (inp.id) data[inp.id] = inp.value;
    });
    localStorage.setItem('sw_wizard_data', JSON.stringify(data));
  };

  if (nextBtn) {
    nextBtn.addEventListener('click', () => {
      saveData();
      if (currentStep < totalSteps) {
        currentStep++;
        updateUI();
        window.scrollTo({ top: 150, behavior: 'smooth' });
      }
    });
  }

  if (prevBtn) {
    prevBtn.addEventListener('click', () => {
      saveData();
      if (currentStep > 1) {
        currentStep--;
        updateUI();
        window.scrollTo({ top: 150, behavior: 'smooth' });
      }
    });
  }

  if (form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      saveData();

      const name = document.getElementById('w6-name')?.value || 'Client';
      const email = document.getElementById('w6-email')?.value || 'client@workshop.in';
      const ref = 'SW-2026-' + Math.floor(1000 + Math.random() * 9000);

      sessionStorage.setItem('sw_name', name);
      sessionStorage.setItem('sw_email', email);
      sessionStorage.setItem('sw_reference', ref);

      window.location.href = `booking-confirmation.html?ref=${ref}&name=${encodeURIComponent(name)}&email=${encodeURIComponent(email)}`;
    });
  }

  updateUI();
});
"""
with open(os.path.join(OUTPUT_DIR, "diagnostic-intake.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Book your Sourcing Diagnostic", "Step-by-step intake wizard for residential furniture makers.", intake_content, "diagnostic-intake.js"))
with open(os.path.join(JS_PAGES_DIR, "diagnostic-intake.js"), "w", encoding="utf-8") as f:
    f.write(intake_js)
print("Fixed diagnostic-intake.html")

# ==============================================================================
# FIX 5: booking-confirmation.html
# ==============================================================================
confirmation_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">Confirmation</span>
        </nav>
        <span class="eyebrow" style="color: var(--color-forest-700);">&check; REQUEST RECEIVED</span>
        <h1 class="display-title" style="margin-bottom: var(--space-16);">Scoping call requested</h1>
        <p class="body-lg" style="max-width: 800px; margin-bottom: var(--space-24);">We will review your details and send a calendar invitation for your 30-minute scoping call.</p>
        
        <div class="content-card" style="background-color: var(--color-white); border-left: 4px solid var(--color-forest-700); margin-bottom: var(--space-32);">
          <div style="font-size: var(--font-size-caption); color: var(--color-stone-600); margin-bottom: 4px;">ENGAGEMENT REFERENCE</div>
          <div id="conf-reference" style="font-family: var(--font-serif); font-size: 26px; font-weight: 700; color: var(--color-forest-700); margin-bottom: var(--space-8);">Reference ID: SW-2026-0142</div>
          <div id="conf-summary" class="body-text">A confirmation summary has been dispatched to your email address.</div>
          <div id="conf-datetime" class="body-sm" style="margin-top: 8px; color: var(--color-stone-600);">Scheduled window: Next available IST slot (typically within 48 business hours).</div>
        </div>
      </div>
    </section>

    <!-- Next steps -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">PROCESS</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">Next steps</h2>
        <div class="grid-3">
          <div class="content-card">
            <span class="eyebrow">STEP 01</span>
            <h3>Calendar invite</h3>
            <p>Our team verifies your submission and sends an invite with Google Meet link within 24 business hours.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">STEP 02</span>
            <h3>30-minute scoping call</h3>
            <p>We review your product mix, volume, and current bottlenecks to agree on the diagnostic scope and fixed fee.</p>
          </div>
          <div class="content-card">
            <span class="eyebrow">STEP 03</span>
            <h3>Diagnostic kickoff</h3>
            <p>Upon kickoff, we conduct the stage-by-stage analysis and deliver your Sourcing Blueprint in 3 weeks.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Rescheduling & Contact -->
    <section class="section section--bordered">
      <div class="container">
        <div class="grid-2">
          <div>
            <span class="eyebrow">RESCHEDULING</span>
            <h3 class="h3-title" style="margin-bottom: var(--space-12);">Need to change something?</h3>
            <p class="body-text" style="margin-bottom: var(--space-16);">If your schedule shifts or you need to invite an operations partner, reply to the calendar invitation or contact us directly:</p>
            <ul style="list-style: none; display: flex; flex-direction: column; gap: 8px; font-size: var(--font-size-body-sm); padding-left: 0;">
              <li>Phone: <a href="tel:+919810000000">+91 98100 00000</a></li>
              <li>WhatsApp: <a href="https://wa.me/919810000000" target="_blank">Chat on WhatsApp</a></li>
              <li>Email: <a href="mailto:hello@sourcewright.in">hello@sourcewright.in</a></li>
            </ul>
          </div>
          <div>
            <span class="eyebrow">WHAT TO HAVE READY</span>
            <h3 class="h3-title" style="margin-bottom: var(--space-12);">Before the scoping call</h3>
            <p class="body-text" style="margin-bottom: var(--space-12);">Have an approximate breakdown of standard models vs made-to-order custom orders, and current piece rates for your bottleneck stage.</p>
            <a href="sample-blueprint.html" class="btn btn--secondary">Review Sample Blueprint in the meantime &rarr;</a>
          </div>
        </div>
      </div>
    </section>
"""

confirmation_js = """
// Booking confirmation personalization from sessionStorage or URL params
document.addEventListener('DOMContentLoaded', () => {
  const urlParams = new URLSearchParams(window.location.search);
  const name = urlParams.get('name') || sessionStorage.getItem('sw_name') || 'Workshop Lead';
  const email = urlParams.get('email') || sessionStorage.getItem('sw_email') || 'founder@workshop.in';
  const ref = urlParams.get('ref') || sessionStorage.getItem('sw_reference') || 'SW-2026-0142';

  const refEl = document.getElementById('conf-reference');
  const sumEl = document.getElementById('conf-summary');

  if (refEl) refEl.textContent = `Reference ID: ${ref}`;
  if (sumEl) {
    sumEl.textContent = `Thank you, ${name}. A confirmation receipt and calendar invitation have been sent to ${email}.`;
  }
});
"""
with open(os.path.join(OUTPUT_DIR, "booking-confirmation.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Scoping call requested", "Thank you, we have your request. Scoping call confirmed.", confirmation_content, "booking-confirmation.js"))
with open(os.path.join(JS_PAGES_DIR, "booking-confirmation.js"), "w", encoding="utf-8") as f:
    f.write(confirmation_js)
print("Fixed booking-confirmation.html")

# ==============================================================================
# FIX 6: privacy.html
# ==============================================================================
privacy_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">Privacy Policy</span>
        </nav>
        <span class="eyebrow">LEGAL</span>
        <h1 class="display-title" style="margin-bottom: var(--space-12);">Privacy Policy</h1>
        <p class="body-lg" style="color: var(--color-stone-600);">Effective 1 January 2024. Contact: <a href="mailto:hello@sourcewright.in">hello@sourcewright.in</a></p>
      </div>
    </section>

    <section class="section section--bordered">
      <div class="container" style="max-width: 820px; line-height: 1.8; font-size: 16px;">
        <h2 class="h3-title" style="margin-bottom: var(--space-12);">1 Information we collect</h2>
        <p style="margin-bottom: var(--space-24);">We collect business contact information (name, work email, phone number, company name, office location) and operational workshop data (order volumes, product categories, bottleneck stages, and staffing figures) provided through our contact forms and diagnostic intake wizard.</p>

        <h2 class="h3-title" style="margin-top: var(--space-32); margin-bottom: var(--space-12);">2 How we use your information</h2>
        <p style="margin-bottom: var(--space-24);">We use your submitted data exclusively to evaluate your operational fit, conduct scoping calls, prepare Sourcing Blueprints, and provide relevant sector research. We do not sell, rent, or lease your personal or business data to third-party commercial vendors.</p>

        <h2 class="h3-title" style="margin-top: var(--space-32); margin-bottom: var(--space-12);">3 Client confidentiality</h2>
        <p style="margin-bottom: var(--space-24);">All operational data, bill-of-materials costs, supplier quotes, and internal processes shared with Sourcewright Advisory Pvt. Ltd. are held under strict confidentiality. We sign bilateral non-disclosure agreements before reviewing proprietary workshop numbers.</p>

        <h2 class="h3-title" style="margin-top: var(--space-32); margin-bottom: var(--space-12);">4 Data storage and security</h2>
        <p style="margin-bottom: var(--space-24);">All diagnostic records and operational models are stored securely in encrypted cloud environments with role-based access restricted solely to the advisory team members working on your engagement.</p>

        <h2 class="h3-title" style="margin-top: var(--space-32); margin-bottom: var(--space-12);">5 Third-party services</h2>
        <p style="margin-bottom: var(--space-24);">We utilize standard enterprise cloud providers for calendar scheduling and secure email communications. These providers process information on our behalf under confidentiality terms compliant with applicable data protection laws.</p>

        <h2 class="h3-title" style="margin-top: var(--space-32); margin-bottom: var(--space-12);">6 Your rights</h2>
        <p style="margin-bottom: var(--space-24);">You retain full ownership of your proprietary operational data. You may request access to, correction of, or permanent deletion of your business records from our systems at any time upon written request.</p>

        <h2 class="h3-title" style="margin-top: var(--space-32); margin-bottom: var(--space-12);">7 Contact us</h2>
        <p style="margin-bottom: var(--space-24);">If you have any questions regarding this Privacy Policy or wish to request data deletion, contact us at <a href="mailto:hello@sourcewright.in">hello@sourcewright.in</a> or write to Sourcewright Advisory Pvt. Ltd., Hindon Business Centre, Ghaziabad, Uttar Pradesh 201002.</p>
      </div>
    </section>
"""
with open(os.path.join(OUTPUT_DIR, "privacy.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Privacy Policy", "Sourcewright Advisory Pvt. Ltd. Privacy Policy. Effective 1 January 2024.", privacy_content))
print("Fixed privacy.html")
