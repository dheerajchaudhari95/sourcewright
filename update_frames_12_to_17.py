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
# FRAME 12: insight-article.html
# ==============================================================================
article_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <a href="insights.html">Insights</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">Delivery</span>
        </nav>
        <span class="eyebrow">DELIVERY</span>
        <h1 class="display-title" style="margin-bottom: var(--space-16); max-width: 900px;">The 60 km question: when to own your delivery crews</h1>
        <div style="display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: var(--space-16); margin-bottom: var(--space-24);">
          <div class="caption-text" style="color: var(--color-stone-600);">
            <strong>Arjun Rao, Partner, Supply Chain</strong> &bull; 8 October 2026 &bull; 6 min read
          </div>
        </div>
        <div style="background-color: var(--color-canvas); border: 1px solid var(--color-stone-300); border-radius: var(--radius-sm); padding: var(--space-48); text-align: center;">
          <span class="caption-text" style="color: var(--color-stone-600);">Photo: delivery crew unloading a wardrobe</span>
        </div>
      </div>
    </section>

    <!-- Section B: Article layout -->
    <section class="section section--bordered">
      <div class="container">
        <div class="grid-12">
          <!-- Sidebar (3/12) -->
          <div style="grid-column: span 3;">
            <div style="position: sticky; top: 100px; background-color: var(--color-white); border: 1px solid var(--color-stone-300); border-radius: var(--radius-md); padding: var(--space-20);">
              <h3 class="h4-title" style="margin-bottom: var(--space-12);">On this page</h3>
              <ul style="list-style: none; display: flex; flex-direction: column; gap: var(--space-8); font-size: var(--font-size-body-sm); padding-left: 0; margin-bottom: var(--space-20);">
                <li><a href="#section-1" class="toc-link" style="text-decoration: none;">Why distance matters more than volume</a></li>
                <li><a href="#section-2" class="toc-link" style="text-decoration: none;">What a delivery crew really costs</a></li>
                <li><a href="#section-3" class="toc-link" style="text-decoration: none;">Finding your own radius</a></li>
                <li><a href="#section-4" class="toc-link" style="text-decoration: none;">When to revisit</a></li>
              </ul>
              <button id="copy-link-btn" class="btn btn--secondary btn--full" style="font-size: 13px; padding: 8px;">Copy link</button>
            </div>
          </div>

          <!-- Body (8/12) -->
          <div style="grid-column: span 8; grid-column-start: 5; line-height: 1.8; font-size: 16px; color: var(--color-ink-900);">
            <p class="body-lg" style="margin-bottom: var(--space-24); font-weight: 500;">Most furniture makers start with their own delivery vehicle. As orders grow, the question comes up: should we buy a second truck, or hand delivery to a logistics company? Here is the math we use to help them decide.</p>

            <h2 id="section-1" class="h2-title" style="margin-bottom: var(--space-16);">Why distance matters more than volume</h2>
            <p style="margin-bottom: var(--space-16);">Order volume tells you how busy your vehicle is. Distance tells you whether the trip makes financial sense.</p>
            <p style="margin-bottom: var(--space-16);">Within about 60 km of your workshop or warehouse, a two-person crew can complete three to five residential deliveries in a single day. The vehicle returns to base each evening, fuel is predictable, and if an assembly goes wrong, a carpenter can return the next morning.</p>
            <p style="margin-bottom: var(--space-20);">Beyond 60 km, a delivery run quickly becomes a full-day commitment for one or two drops. The crew spends more time driving than assembling. Empty return trips double the fuel cost per delivery, and overnight stays add hotel and food allowances.</p>

            <div class="callout" style="background-color: var(--color-forest-50); border-left: 4px solid var(--color-forest-700); padding: var(--space-20); border-radius: var(--radius-sm); margin-bottom: var(--space-32);">
              <p class="body-text" style="margin: 0;">The 60 km boundary is not a law. It is the distance at which a two-person crew can complete three deliveries, return to the workshop, and avoid overtime on most Indian road corridors.</p>
            </div>

            <h2 id="section-2" class="h2-title" style="margin-top: var(--space-32); margin-bottom: var(--space-16);">What a delivery crew really costs</h2>
            <p style="margin-bottom: var(--space-16);">When makers compare own-crew delivery to a third-party quote, they often compare vehicle fuel to the invoice rate. That misses more than half the cost.</p>
            <p style="margin-bottom: var(--space-16);">A true own-crew cost per delivery includes: vehicle depreciation or EMI; insurance, fitness and permits; driver and helper wages, including benefits; fuel and toll charges; vehicle maintenance and tyre wear; and the cost of idle crew days during slow periods.</p>
            <p style="margin-bottom: var(--space-32);">Across North Indian furniture clusters, our diagnostics find that an owned small commercial vehicle with a two-person crew costs Rs 55,000 to 75,000 per month before fuel. If that vehicle completes 25 deliveries a month, the fixed cost alone is Rs 2,200 to 3,000 per delivery.</p>

            <h2 id="section-3" class="h2-title" style="margin-top: var(--space-32); margin-bottom: var(--space-16);">Finding your own radius</h2>
            <p style="margin-bottom: var(--space-16);">To find your own boundary, plot your last three months of deliveries on a map. Draw a circle around your workshop at 40 km, 60 km and 90 km.</p>
            <p style="margin-bottom: var(--space-16);">Count the deliveries in each band. If 70% or more fall within 60 km, keep your own crew for that zone. For deliveries in the outer bands, compare your true cost per drop against quotes from specialist furniture delivery partners.</p>
            <p style="margin-bottom: var(--space-32);">In most cases, a hybrid model wins: own crew for the core cluster, vetted partners for the outer radius. The savings come not from cheaper freight, but from eliminating empty return trips.</p>

            <h2 id="section-4" class="h2-title" style="margin-top: var(--space-32); margin-bottom: var(--space-16);">When to revisit</h2>
            <p style="margin-bottom: var(--space-16);">A delivery model is not permanent. Revisit your policy when any of these signals appear:</p>
            <ul style="list-style: disc; padding-left: 20px; display: flex; flex-direction: column; gap: var(--space-8); margin-bottom: var(--space-32);">
              <li>Monthly deliveries in a secondary city exceed 15 drops for two consecutive months</li>
              <li>Your transit damage rate with partners exceeds 3% of order value</li>
              <li>Fuel prices change by more than 15% since your last review</li>
              <li>You open a new showroom or dealer hub in another state</li>
            </ul>

            <div class="team-card" style="display: flex; gap: var(--space-20); align-items: center; background-color: var(--color-white); border: 1px solid var(--color-stone-300); border-radius: var(--radius-md); padding: var(--space-24); margin-top: var(--space-32);">
              <div style="width: 64px; height: 64px; border-radius: 50%; background-color: var(--color-forest-700); color: var(--color-forest-50); display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 20px; flex-shrink: 0;">AR</div>
              <div>
                <h3 style="margin-bottom: 4px;">Arjun Rao</h3>
                <p class="body-sm" style="margin: 0; color: var(--color-stone-600);">Partner, Supply Chain at Sourcewright Advisory. Arjun has led 28 logistics and delivery diagnostics for furniture makers across North India.</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Section C: CTA Card -->
    <section class="section" style="background-color: var(--color-forest-50);">
      <div class="container" style="max-width: 840px; text-align: center;">
        <span class="eyebrow">DELIVERY DIAGNOSTIC</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-12);">Want us to run the delivery numbers for your business?</h2>
        <p class="body-lg" style="margin-bottom: var(--space-24);">Delivery is one of six stages we assess in a Sourcing Diagnostic. We compare your real costs against vetted partner rates and give you a clear, argued position.</p>
        <a href="contact.html" class="btn btn--primary">Request a scoping call</a>
      </div>
    </section>

    <!-- CTA Band -->
    <div class="cta-band">
      <div class="container">
        <div class="cta-band__content">
          <div>
            <h2 class="cta-band__title">Have questions about your operations?</h2>
            <p class="cta-band__desc">Talk with Arjun or Meera in a free 30-minute scoping call.</p>
          </div>
          <div class="cta-band__actions">
            <a href="contact.html" class="btn btn--primary">Request a scoping call</a>
          </div>
        </div>
      </div>
    </div>
"""

with open(os.path.join(OUTPUT_DIR, "insight-article.html"), "w", encoding="utf-8") as f:
    f.write(html_template("The 60 km question: when to own your delivery crews", "Why distance matters more than volume. Article by Arjun Rao.", article_content, "insight-article.js"))
print("Wrote insight-article.html")

# ==============================================================================
# FRAME 13: about.html
# ==============================================================================
about_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">About</span>
        </nav>
        <span class="eyebrow">ABOUT SOURCEWRIGHT</span>
        <h1 class="display-title" style="margin-bottom: var(--space-16);">A small team with a narrow focus</h1>
        <p class="body-lg" style="max-width: 800px;">We advise residential furniture makers on one question: what to make, what to buy, and what to share. Nothing else.</p>
      </div>
    </section>

    <!-- Section B: Our story -->
    <section class="section section--bordered">
      <div class="container">
        <div class="grid-2" style="align-items: start;">
          <div>
            <h2 class="h2-title" style="margin-bottom: var(--space-16);">Why we started</h2>
          </div>
          <div>
            <p class="body-lg" style="margin-bottom: var(--space-16);">Sourcewright began in 2022 in Ghaziabad. Our founders had spent years inside furniture and home-furnishing businesses and kept seeing the same pattern: owners made sourcing decisions by instinct or by whichever advisor called first, and many of those advisors earned more when the client outsourced more.</p>
            <p class="body-lg">We built Sourcewright to be the advisor we wished those owners had: independent, specific to furniture, and willing to show the reasoning. Since 2022 we have completed 46 diagnostics for makers in nine states.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section C: The partners -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">The partners</h2>
        <div class="grid-2">
          <!-- Meera -->
          <div class="team-card">
            <h3 class="h3-title" style="margin-bottom: 4px;">Meera Kapoor</h3>
            <div class="caption-text" style="color: var(--color-forest-700); font-weight: 600; margin-bottom: var(--space-12);">Founding Partner</div>
            <p class="body-text">Meera leads sourcing diagnostics and business strategy. Before founding Sourcewright, she spent 14 years in operations and procurement for residential furniture makers and interior brands in Delhi NCR and Rajasthan.</p>
          </div>

          <!-- Arjun -->
          <div class="team-card">
            <h3 class="h3-title" style="margin-bottom: 4px;">Arjun Rao</h3>
            <div class="caption-text" style="color: var(--color-forest-700); font-weight: 600; margin-bottom: var(--space-12);">Partner, Supply Chain</div>
            <p class="body-text">Arjun leads supply chain and logistics analysis. His background is in manufacturing operations, freight modeling and supplier quality across North India. He has worked with over 50 workshops and factories.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section D: How we work -->
    <section class="section section--bordered">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">How we work</h2>
        <div class="grid-3">
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">One question only</h3>
            <p class="body-text">We do not do general consulting, brand strategy or software implementation. We focus entirely on make, buy and hybrid decisions for furniture makers.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Independence first</h3>
            <p class="body-text">We take no commissions from suppliers, logistics companies or equipment vendors. Our only income is fixed client fees agreed upfront.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Show the math</h3>
            <p class="body-text">Every recommendation comes with its assumptions, costs and revisit triggers. We expect clients to challenge our numbers.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section E: Office and registration -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container" style="max-width: 840px;">
        <h2 class="h2-title" style="margin-bottom: var(--space-16);">Our office</h2>
        <p class="body-lg" style="margin-bottom: var(--space-16);">Sourcewright Advisory Pvt. Ltd., Hindon Business Centre, Ghaziabad, Uttar Pradesh 201002</p>
        <ul style="list-style: none; padding-left: 0; display: flex; flex-direction: column; gap: 8px; font-size: var(--font-size-body);">
          <li><strong>Phone +91 98100 00000</strong></li>
          <li><strong>Email hello@sourcewright.in</strong></li>
          <li><strong>Hours Monday to Saturday, 10:00 to 18:00 IST</strong></li>
        </ul>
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

with open(os.path.join(OUTPUT_DIR, "about.html"), "w", encoding="utf-8") as f:
    f.write(html_template("About", "A small team with a narrow focus. Sourcing advisory for furniture makers.", about_content))
print("Wrote about.html")

# ==============================================================================
# FRAME 14: quick-fit-check.html (no CTA band)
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
        <p class="body-lg" style="max-width: 800px;">Six questions, about two minutes. You will see whether our work fits your situation, and what we would probably look at first.</p>
      </div>
    </section>

    <!-- Section B: Two columns -->
    <section class="section section--bordered">
      <div class="container">
        <div class="grid-12">
          <!-- Left Col (7/12) -->
          <div style="grid-column: span 7;">
            <div class="content-card" style="padding: var(--space-32);">
              <h2 class="h3-title" style="margin-bottom: var(--space-20);">Six questions</h2>
              <form id="fit-check-form" novalidate>
                <!-- Q1 -->
                <div class="form-group" style="margin-bottom: var(--space-20);">
                  <label class="form-label">1 What do you make? <span class="required">*</span></label>
                  <div class="form-radio-group">
                    <label class="form-radio-label"><input type="radio" name="q1" value="Residential furniture" checked> Residential furniture</label>
                    <label class="form-radio-label"><input type="radio" name="q1" value="Office or hospitality furniture"> Office or hospitality furniture</label>
                    <label class="form-radio-label"><input type="radio" name="q1" value="Something else"> Something else</label>
                  </div>
                </div>

                <!-- Q2 -->
                <div class="form-group" style="margin-bottom: var(--space-20);">
                  <label class="form-label">2 How many people work in your business? <span class="required">*</span></label>
                  <div class="form-radio-group">
                    <label class="form-radio-label"><input type="radio" name="q2" value="Under 10"> Under 10</label>
                    <label class="form-radio-label"><input type="radio" name="q2" value="10 to 30"> 10 to 30</label>
                    <label class="form-radio-label"><input type="radio" name="q2" value="31 to 80" checked> 31 to 80</label>
                    <label class="form-radio-label"><input type="radio" name="q2" value="81 to 200"> 81 to 200</label>
                    <label class="form-radio-label"><input type="radio" name="q2" value="Over 200"> Over 200</label>
                  </div>
                </div>

                <!-- Q3 -->
                <div class="form-group" style="margin-bottom: var(--space-20);">
                  <label class="form-label">3 What is the main decision in front of you? <span class="required">*</span></label>
                  <div class="form-radio-group">
                    <label class="form-radio-label"><input type="radio" name="q3" value="Adding capacity" checked> Adding capacity</label>
                    <label class="form-radio-label"><input type="radio" name="q3" value="Reducing cost"> Reducing cost</label>
                    <label class="form-radio-label"><input type="radio" name="q3" value="Fixing delivery or quality"> Fixing delivery or quality</label>
                    <label class="form-radio-label"><input type="radio" name="q3" value="Entering a new region"> Entering a new region</label>
                    <label class="form-radio-label"><input type="radio" name="q3" value="Not sure yet"> Not sure yet</label>
                  </div>
                </div>

                <!-- Q4 -->
                <div class="form-group" style="margin-bottom: var(--space-20);">
                  <label class="form-label">4 How soon do you need to decide? <span class="required">*</span></label>
                  <div class="form-radio-group">
                    <label class="form-radio-label"><input type="radio" name="q4" value="Within 1 month"> Within 1 month</label>
                    <label class="form-radio-label"><input type="radio" name="q4" value="1 to 3 months" checked> 1 to 3 months</label>
                    <label class="form-radio-label"><input type="radio" name="q4" value="3 to 6 months"> 3 to 6 months</label>
                    <label class="form-radio-label"><input type="radio" name="q4" value="Just exploring"> Just exploring</label>
                  </div>
                </div>

                <!-- Q5 -->
                <div class="form-group" style="margin-bottom: var(--space-20);">
                  <label class="form-label">5 How much of your production is standard range versus made-to-order? <span class="required">*</span></label>
                  <div class="form-radio-group">
                    <label class="form-radio-label"><input type="radio" name="q5" value="Mostly standard range"> Mostly standard range</label>
                    <label class="form-radio-label"><input type="radio" name="q5" value="Mostly made-to-order"> Mostly made-to-order</label>
                    <label class="form-radio-label"><input type="radio" name="q5" value="About half and half" checked> About half and half</label>
                  </div>
                </div>

                <!-- Q6 -->
                <div class="form-group" style="margin-bottom: var(--space-24);">
                  <label class="form-label">6 Are you looking for someone to introduce you to specific suppliers? <span class="required">*</span></label>
                  <div class="form-radio-group">
                    <label class="form-radio-label"><input type="radio" name="q6" value="Yes"> Yes</label>
                    <label class="form-radio-label"><input type="radio" name="q6" value="No" checked> No</label>
                  </div>
                </div>

                <button type="submit" class="btn btn--primary btn--full">Check fit</button>
              </form>
            </div>
          </div>

          <!-- Right Col (5/12) -->
          <div style="grid-column: span 5; display: flex; flex-direction: column; gap: var(--space-24);">
            <div class="content-card">
              <h3 class="h4-title" style="margin-bottom: var(--space-12);">How we evaluate fit</h3>
              <p class="body-text">We work best with residential furniture makers of 10 to 200 people who face a specific make, buy or hybrid decision. We do not work with commercial fit-out companies, pure traders, or businesses looking for supplier brokerages.</p>
            </div>

            <!-- Dynamic Result Card -->
            <div id="fit-result-card" class="content-card" style="display: none; border: 2px solid var(--color-forest-700); background-color: var(--color-white); padding: var(--space-24);">
              <span class="eyebrow" id="result-eyebrow">RESULT</span>
              <h2 id="result-headline" class="h3-title" style="margin-bottom: var(--space-8);">A good fit</h2>
              <p id="result-reason" class="body-text" style="margin-bottom: var(--space-16);"></p>
              
              <div style="background-color: var(--color-forest-50); padding: var(--space-12); border-radius: var(--radius-sm); margin-bottom: var(--space-20);">
                <strong style="color: var(--color-forest-700); display: block; margin-bottom: 6px;">Relevant stages we would look at first:</strong>
                <ul id="result-stages" style="list-style: disc; padding-left: 20px; font-size: var(--font-size-body-sm); color: var(--color-ink-900);"></ul>
              </div>

              <a href="contact.html" class="btn btn--primary btn--full">Request a scoping call</a>
            </div>
          </div>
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
    'Fixing delivery or quality': ['Delivery and installation', 'Finishing', 'After-sales service'],
    'Entering a new region': ['Delivery and installation', 'Warehousing', 'After-sales service'],
    'Not sure yet': ['Delivery and installation', 'Warehousing', 'Component production']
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
      alert('Please answer all six questions.');
      return;
    }

    let headline = 'A good fit';
    let reason = 'Your operation is at a size and decision point where a Sourcing Diagnostic gives clear value. The next step is a 30-minute scoping call.';

    if (q1 === 'Something else' || q6 === 'Yes') {
      headline = 'Probably not the right fit';
      reason = 'We advise residential furniture makers with workshop operations. We do not work with companies outside furniture, nor do we act as supplier brokers.';
    } else if (q1 === 'Office or hospitality furniture') {
      headline = 'Possibly a fit, scope first';
      reason = 'Commercial office and hospitality furniture involve tender-driven procurement. We recommend a brief scoping call to evaluate whether our benchmarks apply.';
    } else if (q2 === 'Under 10' && q4 === 'Just exploring') {
      headline = 'A conversation first';
      reason = 'At under 10 people, in-house craftsmanship is your main asset. We are happy to share preliminary benchmarks in a short discovery call.';
    }

    resultHeadline.textContent = headline;
    resultReason.textContent = reason;

    const stages = stagePriorities[q3] || ['Component production', 'Finishing', 'Delivery and installation'];
    resultStages.innerHTML = '';
    stages.forEach(st => {
      const li = document.createElement('li');
      li.textContent = st;
      resultStages.appendChild(li);
    });

    resultCard.style.display = 'block';
    resultCard.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  });
});
"""

with open(os.path.join(OUTPUT_DIR, "quick-fit-check.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Quick Fit Check", "Is a diagnostic right for you? Six questions, about two minutes.", fit_check_content, "quick-fit-check.js"))
with open(os.path.join(JS_PAGES_DIR, "quick-fit-check.js"), "w", encoding="utf-8") as f:
    f.write(fit_check_js)
print("Wrote quick-fit-check.html")

# ==============================================================================
# FRAME 15: diagnostic-intake.html
# ==============================================================================
intake_content = """
    <section class="section section--hero">
      <div class="container">
        <span class="eyebrow">DIAGNOSTIC INTAKE</span>
        <h1 class="display-title" style="margin-bottom: var(--space-8);">Capability and capacity</h1>
        <p class="body-lg" style="max-width: 800px;">Step 3 of 6. About 7 minutes. Your answers are confidential.</p>
      </div>
    </section>

    <!-- Section B: Two columns -->
    <section class="section section--bordered">
      <div class="container">
        <div class="grid-12">
          <!-- Left Col (4/12): Step Progress -->
          <div style="grid-column: span 4; display: flex; flex-direction: column; gap: var(--space-24);">
            <div class="content-card" style="padding: var(--space-20);">
              <h3 class="caption-text" style="color: var(--color-stone-600); margin-bottom: var(--space-12);">DIAGNOSTIC STEPS</h3>
              <div style="display: flex; flex-direction: column; gap: var(--space-12);">
                <div class="step-nav" id="step-nav-1" style="display: flex; align-items: center; justify-content: space-between; font-size: var(--font-size-body-sm); cursor: pointer;">
                  <span>1 Business profile</span>
                  <span class="step-check" style="color: var(--color-forest-700); font-weight: 700;">(complete)</span>
                </div>
                <div class="step-nav" id="step-nav-2" style="display: flex; align-items: center; justify-content: space-between; font-size: var(--font-size-body-sm); cursor: pointer;">
                  <span>2 Volume pattern</span>
                  <span class="step-check" style="color: var(--color-forest-700); font-weight: 700;">(complete)</span>
                </div>
                <div class="step-nav step-nav--active" id="step-nav-3" style="display: flex; align-items: center; justify-content: space-between; font-size: var(--font-size-body-sm); font-weight: 700; color: var(--color-forest-700); cursor: pointer;">
                  <span>3 Capability and capacity</span>
                  <span>(current)</span>
                </div>
                <div class="step-nav" id="step-nav-4" style="display: flex; align-items: center; justify-content: space-between; font-size: var(--font-size-body-sm); color: var(--color-stone-600); cursor: pointer;">
                  <span>4 Capital and risk</span>
                </div>
                <div class="step-nav" id="step-nav-5" style="display: flex; align-items: center; justify-content: space-between; font-size: var(--font-size-body-sm); color: var(--color-stone-600); cursor: pointer;">
                  <span>5 Quality and brand</span>
                </div>
                <div class="step-nav" id="step-nav-6" style="display: flex; align-items: center; justify-content: space-between; font-size: var(--font-size-body-sm); color: var(--color-stone-600); cursor: pointer;">
                  <span>6 Current costs</span>
                </div>
              </div>
            </div>

            <div class="content-card" style="padding: var(--space-20); background-color: var(--color-forest-50);">
              <h4 class="h4-title" style="margin-bottom: var(--space-8);">Need help?</h4>
              <p class="body-sm" style="margin: 0;">Call your consultant on +91 98100 00000 or reply to your confirmation email.</p>
            </div>
          </div>

          <!-- Right Col (8/12): Form Container -->
          <div style="grid-column: span 8;">
            <div class="content-card" style="padding: var(--space-32);">
              <p class="body-lg" style="margin-bottom: var(--space-24);">Tell us what your team can do today. A rough answer is fine.</p>
              
              <form id="wizard-form" novalidate>
                <!-- Step 1 Container -->
                <div class="wizard-pane" id="pane-1" style="display: none;">
                  <h3 class="h3-title" style="margin-bottom: var(--space-16);">1 Business profile</h3>
                  <div class="form-group">
                    <label class="form-label" for="p1-business-name">Business name</label>
                    <input type="text" id="p1-business-name" class="form-input" placeholder="e.g. Amber Living Woodworks">
                  </div>
                  <div class="form-group">
                    <label class="form-label" for="p1-location">Location</label>
                    <input type="text" id="p1-location" class="form-input" placeholder="e.g. Jaipur, Rajasthan">
                  </div>
                </div>

                <!-- Step 2 Container -->
                <div class="wizard-pane" id="pane-2" style="display: none;">
                  <h3 class="h3-title" style="margin-bottom: var(--space-16);">2 Volume pattern</h3>
                  <div class="form-group">
                    <label class="form-label" for="p2-monthly-orders">Average monthly orders</label>
                    <input type="number" id="p2-monthly-orders" class="form-input" placeholder="e.g. 120">
                  </div>
                </div>

                <!-- Step 3 Container (ACTIVE BY DEFAULT) -->
                <div class="wizard-pane" id="pane-3">
                  <h3 class="h3-title" style="margin-bottom: var(--space-20);">3 Capability and capacity</h3>
                  
                  <!-- Q1 -->
                  <div class="form-group" style="margin-bottom: var(--space-20);">
                    <label class="form-label">Which stages do you currently do in-house? <span class="required">*</span></label>
                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 8px;">
                      <label class="form-radio-label"><input type="checkbox" name="inhouse_stages" value="Component production" checked> Component production</label>
                      <label class="form-radio-label"><input type="checkbox" name="inhouse_stages" value="Finishing" checked> Finishing</label>
                      <label class="form-radio-label"><input type="checkbox" name="inhouse_stages" value="Assembly" checked> Assembly</label>
                      <label class="form-radio-label"><input type="checkbox" name="inhouse_stages" value="Warehousing" checked> Warehousing</label>
                      <label class="form-radio-label"><input type="checkbox" name="inhouse_stages" value="Delivery and installation"> Delivery and installation</label>
                      <label class="form-radio-label"><input type="checkbox" name="inhouse_stages" value="After-sales service"> After-sales service</label>
                    </div>
                  </div>

                  <!-- Q2 -->
                  <div class="form-group" style="margin-bottom: var(--space-20);">
                    <label class="form-label">How would you rate your team's skill at each stage? <span class="required">*</span></label>
                    <div style="display: flex; flex-direction: column; gap: var(--space-8);">
                      <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--color-stone-300); padding-bottom: 6px;">
                        <span class="body-sm">Component production</span>
                        <select class="form-select" style="width: 140px; padding: 4px 8px;">
                          <option value="Strong" selected>Strong</option>
                          <option value="Adequate">Adequate</option>
                          <option value="Weak">Weak</option>
                          <option value="Not applicable">Not applicable</option>
                        </select>
                      </div>
                      <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--color-stone-300); padding-bottom: 6px;">
                        <span class="body-sm">Finishing</span>
                        <select class="form-select" style="width: 140px; padding: 4px 8px;">
                          <option value="Strong" selected>Strong</option>
                          <option value="Adequate">Adequate</option>
                          <option value="Weak">Weak</option>
                          <option value="Not applicable">Not applicable</option>
                        </select>
                      </div>
                      <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--color-stone-300); padding-bottom: 6px;">
                        <span class="body-sm">Assembly</span>
                        <select class="form-select" style="width: 140px; padding: 4px 8px;">
                          <option value="Strong">Strong</option>
                          <option value="Adequate" selected>Adequate</option>
                          <option value="Weak">Weak</option>
                          <option value="Not applicable">Not applicable</option>
                        </select>
                      </div>
                      <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--color-stone-300); padding-bottom: 6px;">
                        <span class="body-sm">Warehousing</span>
                        <select class="form-select" style="width: 140px; padding: 4px 8px;">
                          <option value="Strong">Strong</option>
                          <option value="Adequate" selected>Adequate</option>
                          <option value="Weak">Weak</option>
                          <option value="Not applicable">Not applicable</option>
                        </select>
                      </div>
                      <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--color-stone-300); padding-bottom: 6px;">
                        <span class="body-sm">Delivery and installation</span>
                        <select class="form-select" style="width: 140px; padding: 4px 8px;">
                          <option value="Strong">Strong</option>
                          <option value="Adequate">Adequate</option>
                          <option value="Weak" selected>Weak</option>
                          <option value="Not applicable">Not applicable</option>
                        </select>
                      </div>
                      <div style="display: flex; justify-content: space-between; align-items: center; padding-bottom: 6px;">
                        <span class="body-sm">After-sales service</span>
                        <select class="form-select" style="width: 140px; padding: 4px 8px;">
                          <option value="Strong" selected>Strong</option>
                          <option value="Adequate">Adequate</option>
                          <option value="Weak">Weak</option>
                          <option value="Not applicable">Not applicable</option>
                        </select>
                      </div>
                    </div>
                  </div>

                  <!-- Q3 -->
                  <div class="form-group" style="margin-bottom: var(--space-20);">
                    <label class="form-label" for="spare-capacity">How much spare capacity do you have at your busiest stage? <span class="required">*</span></label>
                    <select id="spare-capacity" class="form-select">
                      <option value="None">None</option>
                      <option value="Under 10%" selected>Under 10%</option>
                      <option value="10 to 25%">10 to 25%</option>
                      <option value="Over 25%">Over 25%</option>
                      <option value="I do not know">I do not know</option>
                    </select>
                    <span class="form-helper">Think of the stage that most often limits your output.</span>
                  </div>

                  <!-- Q4 -->
                  <div class="form-group" style="margin-bottom: var(--space-20);">
                    <label class="form-label">Does each stage have a named supervisor? <span class="required">*</span></label>
                    <div class="form-radio-group">
                      <label class="form-radio-label"><input type="radio" name="supervisor" value="Yes, for all stages" checked> Yes, for all stages</label>
                      <label class="form-radio-label"><input type="radio" name="supervisor" value="For some stages"> For some stages</label>
                      <label class="form-radio-label"><input type="radio" name="supervisor" value="No"> No</label>
                    </div>
                  </div>

                  <!-- Skip checkbox -->
                  <div class="form-group" style="margin-bottom: var(--space-20);">
                    <label class="form-radio-label">
                      <input type="checkbox" id="skip-step">
                      <span>I do not know, skip this step</span>
                    </label>
                    <span class="form-helper">We will mark related verdicts as lower confidence. You can add data later.</span>
                  </div>

                  <!-- Callout -->
                  <div class="callout" style="background-color: var(--color-teak-50); border-left: 4px solid var(--color-teak-600); padding: var(--space-16); border-radius: var(--radius-sm); margin-bottom: var(--space-24);">
                    <p class="body-sm" style="margin: 0;">How this affects confidence: the more of this step you complete, the higher the confidence of your finishing, assembly and delivery verdicts.</p>
                  </div>
                </div>

                <!-- Step 4 Container -->
                <div class="wizard-pane" id="pane-4" style="display: none;">
                  <h3 class="h3-title" style="margin-bottom: var(--space-16);">4 Capital and risk</h3>
                  <div class="form-group">
                    <label class="form-label">Machinery investment budget</label>
                    <input type="text" class="form-input" placeholder="e.g. Rs 25 Lakhs">
                  </div>
                </div>

                <!-- Step 5 Container -->
                <div class="wizard-pane" id="pane-5" style="display: none;">
                  <h3 class="h3-title" style="margin-bottom: var(--space-16);">5 Quality and brand</h3>
                  <div class="form-group">
                    <label class="form-label">Return or defect rate</label>
                    <input type="text" class="form-input" placeholder="e.g. Under 2%">
                  </div>
                </div>

                <!-- Step 6 Container -->
                <div class="wizard-pane" id="pane-6" style="display: none;">
                  <h3 class="h3-title" style="margin-bottom: var(--space-16);">6 Current costs</h3>
                  <div class="form-group">
                    <label class="form-label">Estimated manufacturing cost per piece</label>
                    <input type="text" class="form-input" placeholder="e.g. Rs 8,500">
                  </div>
                </div>

                <!-- Buttons -->
                <div style="display: flex; justify-content: space-between; align-items: center; margin-top: var(--space-24);">
                  <button type="button" id="wizard-back-btn" class="btn btn--secondary">Back</button>
                  <div style="display: flex; align-items: center; gap: var(--space-16);">
                    <span class="caption-text" style="color: var(--color-stone-600);">Your progress is saved.</span>
                    <button type="button" id="wizard-continue-btn" class="btn btn--primary">Save and continue</button>
                  </div>
                </div>
              </form>
            </div>
          </div>
        </div>
      </div>
    </section>
"""

intake_js = """
// Diagnostic intake wizard multi-step logic & localStorage
document.addEventListener('DOMContentLoaded', () => {
  let currentStep = 3;
  const totalSteps = 6;

  const backBtn = document.getElementById('wizard-back-btn');
  const continueBtn = document.getElementById('wizard-continue-btn');

  const updateUI = () => {
    for (let i = 1; i <= totalSteps; i++) {
      const pane = document.getElementById('pane-' + i);
      const nav = document.getElementById('step-nav-' + i);

      if (pane) pane.style.display = (i === currentStep) ? 'block' : 'none';
      if (nav) {
        nav.classList.toggle('step-nav--active', i === currentStep);
      }
    }
    if (backBtn) {
      backBtn.style.visibility = (currentStep === 1) ? 'hidden' : 'visible';
    }
  };

  for (let i = 1; i <= totalSteps; i++) {
    const nav = document.getElementById('step-nav-' + i);
    if (nav) {
      nav.addEventListener('click', () => {
        currentStep = i;
        updateUI();
      });
    }
  }

  if (continueBtn) {
    continueBtn.addEventListener('click', () => {
      if (currentStep < totalSteps) {
        currentStep++;
        updateUI();
        window.scrollTo({ top: 150, behavior: 'smooth' });
      } else {
        window.location.href = 'booking-confirmation.html';
      }
    });
  }

  if (backBtn) {
    backBtn.addEventListener('click', () => {
      if (currentStep > 1) {
        currentStep--;
        updateUI();
        window.scrollTo({ top: 150, behavior: 'smooth' });
      }
    });
  }

  updateUI();
});
"""

with open(os.path.join(OUTPUT_DIR, "diagnostic-intake.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Diagnostic Intake", "Capability and capacity. Step 3 of 6.", intake_content, "diagnostic-intake.js"))
with open(os.path.join(JS_PAGES_DIR, "diagnostic-intake.js"), "w", encoding="utf-8") as f:
    f.write(intake_js)
print("Wrote diagnostic-intake.html")

# ==============================================================================
# FRAME 16: booking-confirmation.html
# ==============================================================================
confirmation_content = """
    <!-- Section A: Hero -->
    <section class="section section--hero" style="text-align: center;">
      <div class="container" style="max-width: 720px;">
        <div style="width: 64px; height: 64px; border-radius: 50%; background-color: var(--color-forest-50); color: var(--color-forest-700); font-size: 32px; font-weight: 700; display: inline-flex; align-items: center; justify-content: center; margin-bottom: var(--space-16);">&check;</div>
        <div class="eyebrow" style="color: var(--color-forest-700); margin-bottom: var(--space-8);">REQUEST RECEIVED</div>
        <h1 class="display-title" style="margin-bottom: var(--space-16);">Thank you, we have your request</h1>
        <p class="body-lg" id="conf-body" style="margin-bottom: var(--space-24);">Rohit, we will call you within one working day to arrange a 30-minute scoping call.</p>
        
        <div class="content-card" style="display: inline-block; text-align: left; background-color: var(--color-white); border: 1px solid var(--color-stone-300); padding: var(--space-16) var(--space-24); border-radius: var(--radius-sm); margin-bottom: var(--space-32);">
          <div style="font-size: var(--font-size-caption); color: var(--color-stone-600); margin-bottom: 2px;">Your reference</div>
          <div id="conf-ref" style="font-family: var(--font-serif); font-size: 20px; font-weight: 700; color: var(--color-forest-700); margin-bottom: 4px;">SW-2026-0142</div>
          <div id="conf-email" class="caption-text" style="color: var(--color-stone-600);">Sent to rohit@malhotrafurnishings.in</div>
        </div>
      </div>
    </section>

    <!-- Section B: What happens next -->
    <section class="section section--bordered">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">What happens next</h2>
        <div class="grid-3">
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">1 Within one working day</h3>
            <p class="body-text">We call to agree a time for your scoping call.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">2 Scoping call, 30 minutes</h3>
            <p class="body-text">We talk through your products, channels and the decision in front of you.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">3 Proposal, if it makes sense</h3>
            <p class="body-text">You receive a short scope and a fixed fee. There is no obligation.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section C: Prepare -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container">
        <div class="grid-2" style="align-items: start;">
          <div>
            <h2 class="h2-title" style="margin-bottom: var(--space-20);">Helpful to have on hand</h2>
            <ul style="list-style: disc; padding-left: 20px; font-size: var(--font-size-body); display: flex; flex-direction: column; gap: var(--space-12);">
              <li>A rough split of standard and made-to-order products</li>
              <li>Monthly order volumes, roughly</li>
              <li>The main regions you sell and deliver to</li>
              <li>Any supplier or partner quotes you are weighing</li>
            </ul>
          </div>
          <div>
            <div class="callout" style="background-color: var(--color-forest-50); border-left: 4px solid var(--color-forest-700); padding: var(--space-24); border-radius: var(--radius-sm);">
              <h3 class="h4-title" style="margin-bottom: var(--space-8);">No data? That is fine.</h3>
              <p class="body-text" style="margin: 0;">We will work with what you have and mark any verdict that needs more data as lower confidence.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Section D: While you wait -->
    <section class="section section--bordered">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">While you wait</h2>
        <div class="grid-2">
          <div class="content-card" style="border: 1px solid var(--color-stone-300);">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">See a sample blueprint</h3>
            <p class="body-text" style="margin-bottom: var(--space-16);">Read how a fictional client's six stages were assessed.</p>
            <a href="sample-blueprint.html" class="body-text" style="color: var(--color-forest-700); font-weight: 600;">Open the sample blueprint &rarr;</a>
          </div>
          <div class="content-card" style="border: 1px solid var(--color-stone-300);">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">How we work</h3>
            <p class="body-text" style="margin-bottom: var(--space-16);">The three checks behind every verdict.</p>
            <a href="how-we-work.html" class="body-text" style="color: var(--color-forest-700); font-weight: 600;">Read the method &rarr;</a>
          </div>
        </div>
      </div>
    </section>

    <!-- Section E: Contact -->
    <section class="section" style="background-color: var(--color-white); padding-top: var(--space-32); padding-bottom: var(--space-32);">
      <div class="container" style="text-align: center;">
        <p class="body-text" style="margin: 0;">Need to change something? Call +91 98100 00000, message on WhatsApp, or email hello@sourcewright.in.</p>
      </div>
    </section>
"""

confirmation_js = """
// Booking confirmation personalization from sessionStorage or URL params
document.addEventListener('DOMContentLoaded', () => {
  const urlParams = new URLSearchParams(window.location.search);
  const name = urlParams.get('name') || sessionStorage.getItem('sw_name');
  const email = urlParams.get('email') || sessionStorage.getItem('sw_email');
  const ref = urlParams.get('ref') || sessionStorage.getItem('sw_reference');

  if (name) {
    const bodyEl = document.getElementById('conf-body');
    if (bodyEl) {
      bodyEl.textContent = `${name}, we will call you within one working day to arrange a 30-minute scoping call.`;
    }
  }
  if (ref) {
    const refEl = document.getElementById('conf-ref');
    if (refEl) refEl.textContent = ref;
  }
  if (email) {
    const emailEl = document.getElementById('conf-email');
    if (emailEl) emailEl.textContent = `Sent to ${email}`;
  }
});
"""

with open(os.path.join(OUTPUT_DIR, "booking-confirmation.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Booking Confirmed", "Thank you, we have your request. Scoping call requested.", confirmation_content, "booking-confirmation.js"))
with open(os.path.join(JS_PAGES_DIR, "booking-confirmation.js"), "w", encoding="utf-8") as f:
    f.write(confirmation_js)
print("Wrote booking-confirmation.html")

# ==============================================================================
# FRAME 17: privacy.html
# ==============================================================================
privacy_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">Privacy policy</span>
        </nav>
        <span class="eyebrow">LEGAL</span>
        <h1 class="display-title" style="margin-bottom: var(--space-8);">Privacy policy</h1>
        <p class="caption-text" style="color: var(--color-stone-600);">Last updated 1 October 2026.</p>
      </div>
    </section>

    <!-- Section B: Two columns -->
    <section class="section section--bordered">
      <div class="container">
        <div class="grid-12">
          <!-- Left Col (3/12): On this page -->
          <div style="grid-column: span 3;">
            <div style="position: sticky; top: 100px; background-color: var(--color-white); border: 1px solid var(--color-stone-300); border-radius: var(--radius-md); padding: var(--space-20);">
              <h3 class="h4-title" style="margin-bottom: var(--space-12);">On this page</h3>
              <ul style="list-style: none; display: flex; flex-direction: column; gap: var(--space-8); font-size: var(--font-size-body-sm); padding-left: 0;">
                <li><a href="#p-1" class="toc-link" style="text-decoration: none;">1 Who we are</a></li>
                <li><a href="#p-2" class="toc-link" style="text-decoration: none;">2 What we collect</a></li>
                <li><a href="#p-3" class="toc-link" style="text-decoration: none;">3 How we use it</a></li>
                <li><a href="#p-4" class="toc-link" style="text-decoration: none;">4 Who we share it with</a></li>
                <li><a href="#p-5" class="toc-link" style="text-decoration: none;">5 How long we keep it</a></li>
                <li><a href="#p-6" class="toc-link" style="text-decoration: none;">6 Your rights</a></li>
                <li><a href="#p-7" class="toc-link" style="text-decoration: none;">7 Contact</a></li>
              </ul>
            </div>
          </div>

          <!-- Right Col (7/12) -->
          <div style="grid-column: span 7; grid-column-start: 5; line-height: 1.8; font-size: 16px; color: var(--color-ink-900);">
            <h2 id="p-1" class="h3-title" style="margin-bottom: var(--space-8);">1 Who we are</h2>
            <p style="margin-bottom: var(--space-24);">Sourcewright Advisory Pvt. Ltd. is a sourcing advisory based in Ghaziabad, Uttar Pradesh. This policy explains how we handle information you give us through this website.</p>

            <h2 id="p-2" class="h3-title" style="margin-top: var(--space-32); margin-bottom: var(--space-8);">2 What we collect</h2>
            <p style="margin-bottom: var(--space-24);">We collect the details you submit in our forms, such as your name, role, company, phone number, email address and a description of your decision. We also collect basic usage information, such as pages visited, to improve the site.</p>

            <h2 id="p-3" class="h3-title" style="margin-top: var(--space-32); margin-bottom: var(--space-8);">3 How we use it</h2>
            <p style="margin-bottom: var(--space-24);">We use your details to respond to your request, schedule calls, prepare proposals and run diagnostics you have asked for. We do not use them for unrelated marketing without your consent.</p>

            <h2 id="p-4" class="h3-title" style="margin-top: var(--space-32); margin-bottom: var(--space-8);">4 Who we share it with</h2>
            <p style="margin-bottom: var(--space-24);">We do not sell your information. We share it only with service providers who help us run our website and communications, under confidentiality terms, or when the law requires it.</p>

            <h2 id="p-5" class="h3-title" style="margin-top: var(--space-32); margin-bottom: var(--space-8);">5 How long we keep it</h2>
            <p style="margin-bottom: var(--space-24);">We keep enquiry details for up to two years. Client records are kept for as long as our engagement and legal obligations require.</p>

            <h2 id="p-6" class="h3-title" style="margin-top: var(--space-32); margin-bottom: var(--space-8);">6 Your rights</h2>
            <p style="margin-bottom: var(--space-24);">You may ask to see, correct or delete your information, and you may withdraw consent for communications at any time.</p>

            <h2 id="p-7" class="h3-title" style="margin-top: var(--space-32); margin-bottom: var(--space-8);">7 Contact</h2>
            <p style="margin-bottom: var(--space-24);">Write to hello@sourcewright.in or call +91 98100 00000. We reply within five working days.</p>
          </div>
        </div>
      </div>
    </section>
"""

with open(os.path.join(OUTPUT_DIR, "privacy.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Privacy Policy", "Sourcewright Advisory Pvt. Ltd. Privacy policy. Last updated 1 October 2026.", privacy_content))
print("Wrote privacy.html")
