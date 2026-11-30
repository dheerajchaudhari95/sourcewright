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
# FRAME 8: contact.html (no CTA band)
# ==============================================================================
contact_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">Contact</span>
        </nav>
        <span class="eyebrow">REQUEST A DIAGNOSTIC</span>
        <h1 class="display-title" style="margin-bottom: var(--space-12);">Tell us about your decision</h1>
        <p class="body-lg" style="max-width: 800px;">A 30-minute scoping call, free of charge. You will leave with a clearer view of the decision, whether or not we work together.</p>
      </div>
    </section>

    <!-- Section B: Two columns -->
    <section class="section section--bordered">
      <div class="container">
        <div class="grid-12">
          <!-- Left Col (7/12) -->
          <div style="grid-column: span 7;">
            <div class="content-card" style="padding: var(--space-32);">
              <h2 class="h3-title" style="margin-bottom: var(--space-20);">Request a scoping call</h2>
              <form id="scoping-form" novalidate>
                <div class="form-group">
                  <label class="form-label" for="full-name">Full name <span class="required">*</span></label>
                  <input type="text" id="full-name" class="form-input" placeholder="e.g. Rohit Malhotra" required>
                </div>
                <div class="form-group">
                  <label class="form-label" for="your-role">Your role <span class="required">*</span></label>
                  <select id="your-role" class="form-select">
                    <option value="Owner or Managing Director" selected>Owner or Managing Director</option>
                    <option value="Operations Head">Operations Head</option>
                    <option value="Finance Head">Finance Head</option>
                    <option value="Other">Other</option>
                  </select>
                </div>
                <div class="form-group">
                  <label class="form-label" for="company-name">Company name <span class="required">*</span></label>
                  <input type="text" id="company-name" class="form-input" placeholder="e.g. Malhotra Home Furnishings" required>
                </div>
                <div class="form-group">
                  <label class="form-label" for="city-state">City and state <span class="required">*</span></label>
                  <input type="text" id="city-state" class="form-input" placeholder="e.g. Panipat, Haryana" required>
                </div>
                <div class="form-group">
                  <label class="form-label" for="phone-number">Phone number <span class="required">*</span></label>
                  <input type="tel" id="phone-number" class="form-input" placeholder="e.g. +91 98100 00000" required>
                </div>
                <div class="form-group">
                  <label class="form-label" for="work-email">Work email <span class="required">*</span></label>
                  <input type="email" id="work-email" class="form-input" placeholder="e.g. rohit@malhotrafurnishings.in" required>
                </div>
                <div class="form-group">
                  <label class="form-label" for="num-employees">Number of employees <span class="required">*</span></label>
                  <select id="num-employees" class="form-select">
                    <option value="Under 10">Under 10</option>
                    <option value="10 to 30">10 to 30</option>
                    <option value="31 to 80" selected>31 to 80</option>
                    <option value="81 to 200">81 to 200</option>
                    <option value="Over 200">Over 200</option>
                  </select>
                </div>
                <div class="form-group">
                  <label class="form-label" for="main-product">Main product type <span class="required">*</span></label>
                  <select id="main-product" class="form-select">
                    <option value="Mostly standard range">Mostly standard range</option>
                    <option value="Mostly made-to-order">Mostly made-to-order</option>
                    <option value="About half and half" selected>About half and half</option>
                  </select>
                </div>
                <div class="form-group">
                  <label class="form-label" for="decision-facing">What decision are you facing? <span class="required">*</span></label>
                  <textarea id="decision-facing" class="form-textarea" placeholder="For example: whether to buy a second finishing line, or move delivery to a partner."></textarea>
                  <span class="form-helper">For example: whether to buy a second finishing line, or move delivery to a partner.</span>
                </div>
                <div class="form-group">
                  <label class="form-label">Preferred contact method <span class="required">*</span></label>
                  <div class="form-radio-group">
                    <label class="form-radio-label"><input type="radio" name="contact_method" value="Phone" checked> Phone</label>
                    <label class="form-radio-label"><input type="radio" name="contact_method" value="WhatsApp"> WhatsApp</label>
                    <label class="form-radio-label"><input type="radio" name="contact_method" value="Email"> Email</label>
                  </div>
                </div>
                <div class="form-group">
                  <label class="form-radio-label">
                    <input type="checkbox" id="consent-check" checked>
                    <span>I agree to be contacted about my request and to the Privacy policy.</span>
                  </label>
                </div>

                <!-- Error state example -->
                <div style="background-color: var(--color-forest-50); border: 1px dashed var(--color-stone-300); padding: var(--space-12); border-radius: var(--radius-sm); margin-bottom: var(--space-20);">
                  <span class="caption-text" style="font-weight: 600; color: var(--color-stone-600); display: block; margin-bottom: 4px;">Error state example:</span>
                  <div style="font-size: 13px; color: var(--color-alert-600);">Work email &bull; Enter a valid email address</div>
                </div>

                <button type="submit" class="btn btn--primary btn--full">Request a scoping call</button>
                <p class="caption-text" style="margin-top: var(--space-12); color: var(--color-stone-600); text-align: center;">We reply within one working day.</p>
              </form>
            </div>
          </div>

          <!-- Right Col (5/12) -->
          <div style="grid-column: span 5; display: flex; flex-direction: column; gap: var(--space-24);">
            <div class="content-card">
              <h3 class="h4-title" style="margin-bottom: var(--space-16);">What happens next</h3>
              <div style="display: flex; flex-direction: column; gap: var(--space-16);">
                <div style="display: flex; gap: var(--space-12);">
                  <div style="font-weight: 700; color: var(--color-forest-700);">1</div>
                  <p class="body-sm" style="margin: 0;">1 We call you within one working day to arrange a time.</p>
                </div>
                <div style="display: flex; gap: var(--space-12);">
                  <div style="font-weight: 700; color: var(--color-forest-700);">2</div>
                  <p class="body-sm" style="margin: 0;">2 A 30-minute scoping call. No preparation needed.</p>
                </div>
                <div style="display: flex; gap: var(--space-12);">
                  <div style="font-weight: 700; color: var(--color-forest-700);">3</div>
                  <p class="body-sm" style="margin: 0;">3 You receive a short proposal with scope and fixed fee, only if it makes sense for both of us.</p>
                </div>
              </div>
            </div>

            <div class="content-card">
              <h3 class="h4-title" style="margin-bottom: var(--space-16);">Reach us directly</h3>
              <ul style="list-style: none; padding-left: 0; display: flex; flex-direction: column; gap: var(--space-12); font-size: var(--font-size-body-sm);">
                <li><strong>Phone +91 98100 00000</strong></li>
                <li><strong>WhatsApp +91 98100 00000</strong></li>
                <li><strong>Email hello@sourcewright.in</strong></li>
                <li><strong>Office Sourcewright Advisory Pvt. Ltd., Hindon Business Centre, Ghaziabad, Uttar Pradesh 201002</strong></li>
                <li><strong>Hours Monday to Saturday, 10:00 to 18:00 IST</strong></li>
              </ul>
              <div style="margin-top: var(--space-16); background-color: var(--color-canvas); border: 1px solid var(--color-stone-300); border-radius: var(--radius-sm); padding: var(--space-20); text-align: center;">
                <span class="caption-text" style="color: var(--color-stone-600);">Map: Ghaziabad office</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Section C: Short FAQ -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container" style="max-width: 840px;">
        <h2 class="h3-title" style="margin-bottom: var(--space-24);">Common questions</h2>
        <div class="accordion">
          <div class="accordion-item accordion-item--open">
            <button class="accordion-header" aria-expanded="true">
              <span>Is the scoping call really free?</span>
              <span class="accordion-icon">&minus;</span>
            </button>
            <div class="accordion-content">
              <p>Yes. There is no obligation and no sales pressure.</p>
            </div>
          </div>
          <div class="accordion-item">
            <button class="accordion-header" aria-expanded="false">
              <span>Do I need to prepare anything?</span>
              <span class="accordion-icon">+</span>
            </button>
            <div class="accordion-content">
              <p>No. We will ask what we need during the call.</p>
            </div>
          </div>
          <div class="accordion-item">
            <button class="accordion-header" aria-expanded="false">
              <span>Is my information kept confidential?</span>
              <span class="accordion-icon">+</span>
            </button>
            <div class="accordion-content">
              <p>Yes. Your details are used only to respond to your request.</p>
            </div>
          </div>
        </div>
      </div>
    </section>
"""

with open(os.path.join(OUTPUT_DIR, "contact.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Contact", "A 30-minute scoping call, free of charge. Tell us about your decision.", contact_content, "contact.js"))
print("Wrote contact.html")

# ==============================================================================
# FRAME 9: who-we-serve.html
# ==============================================================================
who_we_serve_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">Who we serve</span>
        </nav>
        <span class="eyebrow">WHO WE SERVE</span>
        <h1 class="display-title" style="margin-bottom: var(--space-16);">Built for furniture makers deciding how to grow</h1>
        <p class="body-lg" style="max-width: 800px;">We work with residential furniture makers in India, from ten-person workshops to factories of two hundred, at the moment a sourcing decision starts to matter.</p>
      </div>
    </section>

    <!-- Section B: Four segments -->
    <section class="section section--bordered">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">Four kinds of business we see most</h2>
        <div class="grid-2">
          <!-- Segment 1 -->
          <div class="content-card">
            <h3 class="h3-title" style="margin-bottom: var(--space-8);">Made-to-order workshops</h3>
            <p class="body-text" style="margin-bottom: var(--space-12);">Ten to eighty people, customising for homes and interior designers.</p>
            <div style="margin-bottom: var(--space-8);">
              <strong>Typical decision: how to add capacity without losing finish quality.</strong>
            </div>
            <div class="caption-text" style="color: var(--color-stone-600);">
              Stages that usually matter: finishing, assembly, after-sales.
            </div>
          </div>

          <!-- Segment 2 -->
          <div class="content-card">
            <h3 class="h3-title" style="margin-bottom: var(--space-8);">Standard-range brands</h3>
            <p class="body-text" style="margin-bottom: var(--space-12);">Selling through dealers, managing volume and consistency.</p>
            <div style="margin-bottom: var(--space-8);">
              <strong>Typical decision: which parts to buy in and how to keep delivery reliable.</strong>
            </div>
            <div class="caption-text" style="color: var(--color-stone-600);">
              Stages that usually matter: component production, delivery, warehousing.
            </div>
          </div>

          <!-- Segment 3 -->
          <div class="content-card">
            <h3 class="h3-title" style="margin-bottom: var(--space-8);">Online-first labels</h3>
            <p class="body-text" style="margin-bottom: var(--space-12);">Growing quickly, often outsourcing most stages.</p>
            <div style="margin-bottom: var(--space-8);">
              <strong>Typical decision: what to bring in-house as order volumes become predictable.</strong>
            </div>
            <div class="caption-text" style="color: var(--color-stone-600);">
              Stages that usually matter: assembly, warehousing, delivery.
            </div>
          </div>

          <!-- Segment 4 -->
          <div class="content-card">
            <h3 class="h3-title" style="margin-bottom: var(--space-8);">Dealer-led regional makers</h3>
            <p class="body-text" style="margin-bottom: var(--space-12);">Strong in one region, expanding to neighbouring states.</p>
            <div style="margin-bottom: var(--space-8);">
              <strong>Typical decision: whether to extend own crews or use partners in new regions.</strong>
            </div>
            <div class="caption-text" style="color: var(--color-stone-600);">
              Stages that usually matter: delivery, warehousing, after-sales.
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Section C: Moments that start a diagnostic -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">When clients call us</h2>
        <div style="display: flex; flex-direction: column; gap: var(--space-16); max-width: 900px;">
          <div class="content-card" style="padding: var(--space-16);">
            <p class="body-text" style="margin: 0;"><strong>1 You are about to buy a second finishing line or a new machine.</strong></p>
          </div>
          <div class="content-card" style="padding: var(--space-16);">
            <p class="body-text" style="margin: 0;"><strong>2 Delivery damage or complaints have started to rise.</strong></p>
          </div>
          <div class="content-card" style="padding: var(--space-16);">
            <p class="body-text" style="margin: 0;"><strong>3 A key supplier has raised prices or missed deadlines.</strong></p>
          </div>
          <div class="content-card" style="padding: var(--space-16);">
            <p class="body-text" style="margin: 0;"><strong>4 You are opening a showroom or entering a new state.</strong></p>
          </div>
          <div class="content-card" style="padding: var(--space-16);">
            <p class="body-text" style="margin: 0;"><strong>5 Online orders are growing faster than your team can handle.</strong></p>
          </div>
          <div class="content-card" style="padding: var(--space-16);">
            <p class="body-text" style="margin: 0;"><strong>6 A bank, investor or family partner has asked how you plan to scale.</strong></p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section D: Client stories -->
    <section class="section section--bordered">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">Three decisions we helped with</h2>
        <div class="grid-3">
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-4);">Malhotra Home Furnishings, Panipat</h3>
            <div class="caption-text" style="color: var(--color-stone-600); margin-bottom: var(--space-12);">Standard-range brand, 140 staff</div>
            <div style="margin-bottom: var(--space-8);"><strong>Decision: buy a second finishing line.</strong></div>
            <p class="body-text">Result: The blueprint showed delivery, not finishing, was the constraint. The company restructured delivery first and postponed the purchase.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-4);">Oakline Living, Noida</h3>
            <div class="caption-text" style="color: var(--color-stone-600); margin-bottom: var(--space-12);">Online-first label, 35 staff</div>
            <div style="margin-bottom: var(--space-8);"><strong>Decision: bring assembly in-house.</strong></div>
            <p class="body-text">Result: A hybrid model kept standard items with a partner and moved made-to-order pieces in-house, cutting returns on custom orders.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-4);">Sharma Cane and Wood, Jaipur</h3>
            <div class="caption-text" style="color: var(--color-stone-600); margin-bottom: var(--space-12);">Made-to-order workshop, 24 staff</div>
            <div style="margin-bottom: var(--space-8);"><strong>Decision: buy turned components from outside.</strong></div>
            <p class="body-text">Result: The workshop bought standard legs and rails, kept signature carving in-house and freed two craftsmen for finishing.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section E: Honest fit -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">Who we are not the right fit for</h2>
        <div class="grid-2">
          <div class="content-card" style="border-left: 4px solid var(--color-forest-700);">
            <h3 class="h3-title" style="margin-bottom: var(--space-16);">We are a good fit if</h3>
            <ul style="list-style: disc; padding-left: 20px; font-size: var(--font-size-body); display: flex; flex-direction: column; gap: var(--space-12);">
              <li>You make or sell residential furniture in India</li>
              <li>You have ten to two hundred staff</li>
              <li>You are facing a real sourcing decision in the next year</li>
              <li>You want reasoning you can check, not a verdict to accept</li>
            </ul>
          </div>
          <div class="content-card" style="border-left: 4px solid var(--color-stone-300);">
            <h3 class="h3-title" style="margin-bottom: var(--space-16);">We are probably not right if</h3>
            <ul style="list-style: disc; padding-left: 20px; font-size: var(--font-size-body); display: flex; flex-direction: column; gap: var(--space-12);">
              <li>You want us to introduce or choose suppliers for you</li>
              <li>You are a start-up with no production or sales yet</li>
              <li>You need hands-on implementation management</li>
              <li>You make only institutional or hospitality furniture</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA Band -->
    <div class="cta-band">
      <div class="container">
        <div class="cta-band__content">
          <div>
            <h2 class="cta-band__title">Deciding your next sourcing step?</h2>
            <p class="cta-band__desc">Book an initial scoping call to see if your workshop matches our diagnostic scope.</p>
          </div>
          <div class="cta-band__actions">
            <a href="contact.html" class="btn btn--primary">Request a scoping call</a>
          </div>
        </div>
      </div>
    </div>
"""

with open(os.path.join(OUTPUT_DIR, "who-we-serve.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Who We Serve", "Built for furniture makers deciding how to grow. Four kinds of business we see most.", who_we_serve_content))
print("Wrote who-we-serve.html")

# ==============================================================================
# FRAME 10: stage-delivery-installation.html
# ==============================================================================
stage_page_content = """
    <section class="section section--hero">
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
            <p class="body-lg" style="margin-bottom: var(--space-16);">For many furniture makers, this is where cost, damage and customer trust meet. Here is how to think about it before you decide.</p>
            <p class="caption-text" style="color: var(--color-stone-600);">Reviewed by Arjun Rao, Partner, Supply Chain. Updated 8 October 2026.</p>
          </div>
          <div style="grid-column: span 5;">
            <div class="content-card" style="padding: var(--space-20); background-color: var(--color-white); border-left: 4px solid var(--color-forest-700);">
              <h2 class="h4-title" style="margin-bottom: var(--space-12);">At a glance</h2>
              <ul style="list-style: none; padding-left: 0; display: flex; flex-direction: column; gap: var(--space-8); font-size: var(--font-size-body-sm);">
                <li>&bull; <strong>Often in-house when: orders are dense near your workshop</strong></li>
                <li>&bull; <strong>Often a partner when: orders are spread over long distances</strong></li>
                <li>&bull; <strong>Often hybrid when: both situations exist</strong></li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Section B: What the stage covers -->
    <section class="section section--bordered">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">What this stage covers</h2>
        <div class="grid-3">
          <div class="content-card"><h3 class="h4-title">Loading and dispatch</h3></div>
          <div class="content-card"><h3 class="h4-title">Transport to the customer</h3></div>
          <div class="content-card"><h3 class="h4-title">Unloading and placement</h3></div>
          <div class="content-card"><h3 class="h4-title">Assembly at site</h3></div>
          <div class="content-card"><h3 class="h4-title">Damage handling and claims</h3></div>
          <div class="content-card"><h3 class="h4-title">Customer scheduling and updates</h3></div>
        </div>
      </div>
    </section>

    <!-- Section C: Why it is hard -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-24);">Why this decision is hard</h2>
        <div class="grid-2">
          <div>
            <p class="body-lg" style="margin-bottom: var(--space-16);">Delivery looks like a pure cost, so it is often the first stage to be outsourced. But it is also the moment the customer sees your product, so mistakes are expensive and visible. A cheaper delivery quote can lose money through damage, rework and complaints.</p>
          </div>
          <div>
            <p class="body-lg" style="margin-bottom: var(--space-16);">On the other side, building your own crews carries fixed cost. In regions where orders are thin, crews sit idle. The right answer usually differs by region, not by business.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section D: What points which way -->
    <section class="section section--bordered">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">What points which way</h2>
        <div class="grid-3">
          <!-- Col 1 -->
          <div class="content-card">
            <div style="margin-bottom: var(--space-12);"><span class="chip chip--make">Make</span></div>
            <h3 class="h3-title" style="margin-bottom: var(--space-12);">Make: own crews and vehicles</h3>
            <ul style="list-style: disc; padding-left: 20px; font-size: var(--font-size-body-sm); display: flex; flex-direction: column; gap: var(--space-8);">
              <li>Dense orders within 60 km</li>
              <li>Frequent made-to-order installs</li>
              <li>High damage rates with partners</li>
              <li>Delivery is a selling point</li>
            </ul>
          </div>

          <!-- Col 2 -->
          <div class="content-card">
            <div style="margin-bottom: var(--space-12);"><span class="chip chip--buy">Buy</span></div>
            <h3 class="h3-title" style="margin-bottom: var(--space-12);">Buy: third-party logistics</h3>
            <ul style="list-style: disc; padding-left: 20px; font-size: var(--font-size-body-sm); display: flex; flex-direction: column; gap: var(--space-8);">
              <li>Orders spread over many regions</li>
              <li>Mostly flat-pack products</li>
              <li>Volume is low or seasonal</li>
              <li>Partners already meet your damage standard</li>
            </ul>
          </div>

          <!-- Col 3 -->
          <div class="content-card" style="border: 2px solid var(--color-forest-700);">
            <div style="margin-bottom: var(--space-12);"><span class="chip chip--hybrid">Hybrid</span></div>
            <h3 class="h3-title" style="margin-bottom: var(--space-12);">Hybrid: own core, partner outer</h3>
            <ul style="list-style: disc; padding-left: 20px; font-size: var(--font-size-body-sm); display: flex; flex-direction: column; gap: var(--space-8);">
              <li>A core metro area plus outer regions</li>
              <li>Mix of assembled and flat-pack products</li>
              <li>Volume growing in new regions</li>
              <li>You want to test partners before committing</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- Section E: Questions to answer before you decide -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container" style="max-width: 840px;">
        <h2 class="h2-title" style="margin-bottom: var(--space-24);">Questions to answer before you decide</h2>
        <ul style="list-style: disc; padding-left: 20px; font-size: var(--font-size-body); display: flex; flex-direction: column; gap: var(--space-12);">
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

    <!-- Section F: Common mistakes -->
    <section class="section section--bordered">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">Common mistakes</h2>
        <div class="grid-2">
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Comparing freight only</h3>
            <p class="body-text">Looking at the delivery quote and ignoring damage, rework and complaints.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Deciding for the whole country</h3>
            <p class="body-text">Using one model everywhere instead of by region or product.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Skipping a pilot</h3>
            <p class="body-text">Moving all volume to a partner before testing quality in one or two regions.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Never revisiting</h3>
            <p class="body-text">Leaving the decision untouched while volumes and rates change.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section G: Related -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container">
        <div class="grid-2" style="align-items: start;">
          <div class="callout" style="background-color: var(--color-forest-50); border-left: 4px solid var(--color-forest-700); padding: var(--space-24); border-radius: var(--radius-sm);">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">See this stage in a sample blueprint</h3>
            <p class="body-text" style="margin-bottom: var(--space-16);">Read how a fictional client's delivery decision was reasoned, costed and given revisit triggers.</p>
            <a href="sample-blueprint-delivery.html" class="btn btn--secondary">Open the sample stage detail</a>
          </div>
          <div>
            <h3 class="h4-title" style="margin-bottom: var(--space-12);">Other stages</h3>
            <ul style="list-style: none; padding-left: 0; display: flex; flex-direction: column; gap: var(--space-8); font-size: var(--font-size-body-sm);">
              <li><a href="#" class="footer__link">1 Component production</a></li>
              <li><a href="#" class="footer__link">2 Finishing</a></li>
              <li><a href="#" class="footer__link">3 Assembly</a></li>
              <li><a href="#" class="footer__link">4 Warehousing</a></li>
              <li><strong>5 Delivery and installation (current)</strong></li>
              <li><a href="#" class="footer__link">6 After-sales service</a></li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- Section H: FAQ -->
    <section class="section section--bordered">
      <div class="container" style="max-width: 840px;">
        <h2 class="h2-title" style="margin-bottom: var(--space-24);">Frequently asked questions</h2>
        <div class="accordion">
          <div class="accordion-item accordion-item--open">
            <button class="accordion-header" aria-expanded="true">
              <span>Is outsourcing delivery always cheaper?</span>
              <span class="accordion-icon">&minus;</span>
            </button>
            <div class="accordion-content">
              <p>Not always. Freight may be cheaper, but damage, rework and complaints can erase the saving. Compare total cost.</p>
            </div>
          </div>
          <div class="accordion-item">
            <button class="accordion-header" aria-expanded="false">
              <span>How many orders justify our own crews?</span>
              <span class="accordion-icon">+</span>
            </button>
            <div class="accordion-content">
              <p>There is no single number. It depends on distance, density and how busy a crew would be. Our diagnostic measures this for your business.</p>
            </div>
          </div>
          <div class="accordion-item">
            <button class="accordion-header" aria-expanded="false">
              <span>Should we pilot a delivery partner?</span>
              <span class="accordion-icon">+</span>
            </button>
            <div class="accordion-content">
              <p>Usually yes. Test one or two regions for a set period and track damage rate and on-time delivery before expanding.</p>
            </div>
          </div>
          <div class="accordion-item">
            <button class="accordion-header" aria-expanded="false">
              <span>Can we keep installation in-house and outsource transport?</span>
              <span class="accordion-icon">+</span>
            </button>
            <div class="accordion-content">
              <p>Yes. Many makers split transport and installation. This is one of the hybrid options we assess.</p>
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
            <h2 class="cta-band__title">Deciding your delivery model?</h2>
            <p class="cta-band__desc">Let us help you map your natural own-crew cluster and identify partner options.</p>
          </div>
          <div class="cta-band__actions">
            <a href="contact.html" class="btn btn--primary">Request a scoping call</a>
          </div>
        </div>
      </div>
    </div>
"""

with open(os.path.join(OUTPUT_DIR, "stage-delivery-installation.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Delivery and Installation Stage", "Delivery and installation: make, buy or hybrid? Sourcing guide for furniture makers.", stage_page_content))
print("Wrote stage-delivery-installation.html")

# ==============================================================================
# FRAME 11: insights.html
# ==============================================================================
insights_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">Insights</span>
        </nav>
        <span class="eyebrow">INSIGHTS</span>
        <h1 class="display-title" style="margin-bottom: var(--space-16);">Practical thinking on make, buy and hybrid</h1>
        <p class="body-lg" style="max-width: 800px;">Short, specific articles for owners and operations heads. No supplier sponsorship, ever.</p>
      </div>
    </section>

    <!-- Section B: Featured article -->
    <section class="section section--bordered">
      <div class="container">
        <div class="content-card" style="padding: var(--space-32); background-color: var(--color-white); border: 2px solid var(--color-forest-700);">
          <div class="grid-12" style="align-items: center;">
            <div style="grid-column: span 5;">
              <div style="background-color: var(--color-canvas); border: 1px solid var(--color-stone-300); border-radius: var(--radius-sm); padding: var(--space-48); text-align: center;">
                <span class="caption-text" style="color: var(--color-stone-600);">Image Placeholder 16:9</span>
              </div>
            </div>
            <div style="grid-column: span 7;">
              <span class="eyebrow" style="color: var(--color-forest-700);">DELIVERY</span>
              <h2 class="h2-title" style="margin-top: 4px; margin-bottom: var(--space-12);">
                <a href="insight-article.html" style="color: inherit; text-decoration: none;">Why delivery is the stage furniture makers underestimate</a>
              </h2>
              <p class="body-text" style="margin-bottom: var(--space-16);">It looks like a cost line. It behaves like a brand promise. Here is why delivery decisions go wrong, and how to make them better.</p>
              <div class="caption-text" style="color: var(--color-stone-600); margin-bottom: var(--space-16);">
                Arjun Rao, 8 October 2026, 7 min read
              </div>
              <a href="insight-article.html" class="body-text" style="color: var(--color-forest-700); font-weight: 600;">Read the article &rarr;</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Section C & D: Filter row & Article grid -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container">
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: var(--space-16); margin-bottom: var(--space-32);">
          <div class="filter-pills" id="insights-filter-group">
            <button class="pill pill--active" data-filter="all">All</button>
            <button class="pill" data-filter="delivery">Delivery</button>
            <button class="pill" data-filter="components">Components</button>
            <button class="pill" data-filter="finishing">Finishing</button>
            <button class="pill" data-filter="warehousing">Warehousing</button>
            <button class="pill" data-filter="costing">Costing</button>
            <button class="pill" data-filter="decisions">Decisions</button>
          </div>
          <span class="caption-text" id="article-count-label" style="color: var(--color-stone-600);">6 articles</span>
        </div>

        <div class="grid-3" id="insights-grid">
          <!-- Article 1 -->
          <div class="article-card" data-category="delivery">
            <span class="eyebrow">DELIVERY</span>
            <h3 class="article-card__title" style="margin-top: 6px;">
              <a href="insight-article.html">The 60 km question: when to own your delivery crews</a>
            </h3>
            <div class="caption-text" style="margin-top: auto; color: var(--color-stone-600);">
              Arjun Rao, 8 October 2026, 6 min read
            </div>
          </div>

          <!-- Article 2 -->
          <div class="article-card" data-category="costing">
            <span class="eyebrow">COSTING</span>
            <h3 class="article-card__title" style="margin-top: 6px;">
              <a href="#">Total cost is not the quote: a worked example for finishing</a>
            </h3>
            <div class="caption-text" style="margin-top: auto; color: var(--color-stone-600);">
              Meera Kapoor, 25 September 2026, 8 min read
            </div>
          </div>

          <!-- Article 3 -->
          <div class="article-card" data-category="components">
            <span class="eyebrow">COMPONENTS</span>
            <h3 class="article-card__title" style="margin-top: 6px;">
              <a href="#">How to read a supplier quote for turned components</a>
            </h3>
            <div class="caption-text" style="margin-top: auto; color: var(--color-stone-600);">
              Arjun Rao, 11 September 2026, 6 min read
            </div>
          </div>

          <!-- Article 4 -->
          <div class="article-card" data-category="warehousing">
            <span class="eyebrow">WAREHOUSING</span>
            <h3 class="article-card__title" style="margin-top: 6px;">
              <a href="#">Signs your warehouse is costing more than it earns</a>
            </h3>
            <div class="caption-text" style="margin-top: auto; color: var(--color-stone-600);">
              Meera Kapoor, 28 August 2026, 5 min read
            </div>
          </div>

          <!-- Article 5 -->
          <div class="article-card" data-category="decisions">
            <span class="eyebrow">DECISIONS</span>
            <h3 class="article-card__title" style="margin-top: 6px;">
              <a href="#">Hybrid is not a compromise: how to split a stage</a>
            </h3>
            <div class="caption-text" style="margin-top: auto; color: var(--color-stone-600);">
              Meera Kapoor, 14 August 2026, 7 min read
            </div>
          </div>

          <!-- Article 6 -->
          <div class="article-card" data-category="finishing">
            <span class="eyebrow">FINISHING</span>
            <h3 class="article-card__title" style="margin-top: 6px;">
              <a href="#">Why finishing is rarely the stage to outsource first</a>
            </h3>
            <div class="caption-text" style="margin-top: auto; color: var(--color-stone-600);">
              Arjun Rao, 30 July 2026, 5 min read
            </div>
          </div>
        </div>

        <!-- Section E: Pagination -->
        <div style="display: flex; justify-content: center; gap: var(--space-8); margin-top: var(--space-48);">
          <button class="btn btn--secondary" style="opacity: 0.5; pointer-events: none;">Previous</button>
          <button class="btn btn--primary" style="padding: 8px 16px;">1</button>
          <button class="btn btn--secondary" style="padding: 8px 16px;">2</button>
          <button class="btn btn--secondary">Next</button>
        </div>
      </div>
    </section>

    <!-- Section F: Newsletter band -->
    <section class="section" style="background-color: var(--color-forest-700); color: var(--color-white);">
      <div class="container">
        <div class="grid-2" style="align-items: center;">
          <div>
            <h2 class="h2-title" style="color: var(--color-white); margin-bottom: var(--space-8);">The Sourcing Note</h2>
            <p class="body-lg" style="color: var(--color-forest-50); margin: 0;">One email a month with a worked example and a question to ask your team. No promotions.</p>
          </div>
          <div>
            <form id="newsletter-form" style="display: flex; gap: var(--space-8); flex-wrap: wrap;" novalidate>
              <input type="email" id="nl-email" class="form-input" placeholder="Work email" style="flex: 1; min-width: 200px; background-color: var(--color-white);" required>
              <button type="submit" class="btn" style="background-color: var(--color-white); color: var(--color-forest-700); font-weight: 600;">Subscribe</button>
            </form>
            <p class="caption-text" style="color: var(--color-forest-50); margin-top: 8px;">You can unsubscribe at any time.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA Band -->
    <div class="cta-band">
      <div class="container">
        <div class="cta-band__content">
          <div>
            <h2 class="cta-band__title">Have a sourcing question on your mind?</h2>
            <p class="cta-band__desc">Discuss your specific operational puzzle on a free 30-minute scoping call.</p>
          </div>
          <div class="cta-band__actions">
            <a href="contact.html" class="btn btn--primary">Request a scoping call</a>
          </div>
        </div>
      </div>
    </div>
"""

with open(os.path.join(OUTPUT_DIR, "insights.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Insights Hub", "Practical thinking on make, buy and hybrid for furniture makers.", insights_content, "insights.js"))
print("Wrote insights.html")
