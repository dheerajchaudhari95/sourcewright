"""
SourceWright Static Prototype  -  Part 2 Generator
Generates pages 7 through 17 and all interactive page scripts.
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
# 7. independence.html (Independence)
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

    <!-- Three Commitments -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">OUR THREE PLEDGES</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">How we keep our advice pure</h2>
        <div class="grid-3">
          <div class="content-card">
            <h3>No supplier or partner commissions</h3>
            <p>Traditional brokers make money when you sign with their preferred factory or logistics carrier. We refuse all kickbacks, commissions, and referral gifts.</p>
          </div>
          <div class="content-card">
            <h3>No implementation upsell</h3>
            <p>Advisors who sell implementation have an incentive to recommend complex, painful restructuring that requires high billable hours. We give you a clear roadmap that your own team can execute.</p>
          </div>
          <div class="content-card">
            <h3>Fixed fee, agreed upfront</h3>
            <p>We quote a transparent fixed fee after our scoping call. You know the exact cost before sharing any data. No surprise invoices or percentage cuts.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- The Problem with Brokers -->
    <section class="section section--bordered">
      <div class="container">
        <div class="grid-2">
          <div>
            <span class="eyebrow">THE BROKER CONFLICT</span>
            <h2 class="h3-title" style="margin-bottom: var(--space-16);">Why outsourcing advice is often biased</h2>
            <p class="body-text" style="margin-bottom: var(--space-12);">In Indian manufacturing clusters, most "sourcing advisors" are actually sales agents in disguise. They earn 3% to 8% ongoing commissions from contract CNC workshops, lumber suppliers, or freight hauliers.</p>
            <p class="body-text">When you ask them whether to make or buy, the answer is always "buy"  -  because when you produce in-house, they make nothing.</p>
          </div>
          <div>
            <span class="eyebrow">OUR STANDARD</span>
            <h2 class="h3-title" style="margin-bottom: var(--space-16);">Why fee-only advisory works</h2>
            <p class="body-text" style="margin-bottom: var(--space-12);">Sourcewright operates like an independent auditor or surveyor. You pay us for rigorous analysis and truth, not for introductions.</p>
            <p class="body-text">If keeping a stage in-house gives your workshop superior quality and margin, we tell you unequivocally. Over 60% of our diagnostic verdicts recommend keeping stages in-house or running a hybrid model.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Testimonials -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">EVIDENCE</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">Trusted by workshop founders</h2>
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
          <h2 class="h2-title">Experience independent advice</h2>
          <p>Book an initial scoping call to review your current production setup without pressure.</p>
        </div>
        <a href="contact.html" class="btn btn--inverse">Request a diagnostic</a>
      </div>
    </section>
"""
with open(os.path.join(OUTPUT_DIR, "independence.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Independence", "We take no commissions from suppliers. Our advice stays yours.", independence_content))
print("Created independence.html")

# ==============================================================================
# 8. contact.html (Contact Form & Logic)
# ==============================================================================
contact_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">Contact</span>
        </nav>
        <span class="eyebrow">CONTACT</span>
        <h1 class="display-title" style="margin-bottom: var(--space-16);">Start with a scoping call</h1>
        <p class="body-lg" style="max-width: 800px;">A 30-minute conversation about your products, channels and the decision you are facing. We will review your current operation and agree on fixed scoping.</p>
      </div>
    </section>

    <section class="section section--bordered">
      <div class="container">
        <div class="grid-12">
          <!-- Form (8 cols) -->
          <div style="grid-column: span 8;">
            <div class="content-card">
              <h2 class="h3-title" style="margin-bottom: var(--space-20);">Tell us about your workshop</h2>
              <form id="contact-form" novalidate>
                <div class="grid-2">
                  <div class="form-group" id="group-name">
                    <label for="name" class="form-label">Full name <span class="required">*</span></label>
                    <input type="text" id="name" name="name" class="form-input" required placeholder="e.g. Ramesh Sharma">
                    <div class="form-error">Please enter your full name</div>
                  </div>
                  <div class="form-group" id="group-role">
                    <label for="role" class="form-label">Role or title <span class="required">*</span></label>
                    <input type="text" id="role" name="role" class="form-input" required placeholder="e.g. Founder, Operations Head">
                    <div class="form-error">Please enter your role</div>
                  </div>
                </div>

                <div class="grid-2">
                  <div class="form-group" id="group-company">
                    <label for="company" class="form-label">Company / Workshop name <span class="required">*</span></label>
                    <input type="text" id="company" name="company" class="form-input" required placeholder="e.g. Sharma Woodworks">
                    <div class="form-error">Please enter your company name</div>
                  </div>
                  <div class="form-group" id="group-location">
                    <label for="location" class="form-label">City and State <span class="required">*</span></label>
                    <input type="text" id="location" name="location" class="form-input" required placeholder="e.g. Saharanpur, UP">
                    <div class="form-error">Please enter city and state</div>
                  </div>
                </div>

                <div class="grid-2">
                  <div class="form-group" id="group-phone">
                    <label for="phone" class="form-label">Phone number <span class="required">*</span></label>
                    <input type="tel" id="phone" name="phone" class="form-input" required placeholder="+91 98000 00000">
                    <div class="form-error">Please enter a valid phone number</div>
                  </div>
                  <div class="form-group" id="group-email">
                    <label for="email" class="form-label">Work email address <span class="required">*</span></label>
                    <input type="email" id="email" name="email" class="form-input" required placeholder="name@workshop.in">
                    <div class="form-error">Enter a valid email address</div>
                  </div>
                </div>

                <div class="grid-2">
                  <div class="form-group" id="group-employees">
                    <label for="employees" class="form-label">Number of employees <span class="required">*</span></label>
                    <select id="employees" name="employees" class="form-select" required>
                      <option value="">Select range...</option>
                      <option value="Under 10">Under 10 people</option>
                      <option value="10 to 50">10 to 50 people</option>
                      <option value="50 to 100">50 to 100 people</option>
                      <option value="Over 100">Over 100 people</option>
                    </select>
                    <div class="form-error">Please select team size</div>
                  </div>
                  <div class="form-group" id="group-product">
                    <label for="product" class="form-label">Main product category <span class="required">*</span></label>
                    <select id="product" name="product" class="form-select" required>
                      <option value="">Select product...</option>
                      <option value="Solid-wood residential">Solid-wood residential furniture</option>
                      <option value="Upholstered furniture">Upholstered residential furniture</option>
                      <option value="Modular panel furniture">Modular panel / cabinetry</option>
                      <option value="Office & Commercial">Office &amp; hospitality furniture</option>
                    </select>
                    <div class="form-error">Please select product category</div>
                  </div>
                </div>

                <div class="form-group" id="group-decision">
                  <label for="decision" class="form-label">Which production stage is your immediate concern? <span class="required">*</span></label>
                  <select id="decision" name="decision" class="form-select" required>
                    <option value="">Select stage...</option>
                    <option value="All six stages (Full Diagnostic)">All six stages (Complete Diagnostic)</option>
                    <option value="Component production">Stage 01: Component production / machining</option>
                    <option value="Finishing">Stage 02: Finishing / polishing quality</option>
                    <option value="Assembly">Stage 03: Assembly &amp; joinery</option>
                    <option value="Warehousing">Stage 04: Warehousing &amp; WIP stock</option>
                    <option value="Delivery and installation">Stage 05: Delivery and installation / transit damage</option>
                    <option value="After-sales service">Stage 06: After-sales &amp; customer repairs</option>
                  </select>
                  <div class="form-error">Please select a primary stage</div>
                </div>

                <div class="form-group" id="group-contact-method">
                  <label class="form-label">Preferred contact method <span class="required">*</span></label>
                  <div class="form-radio-group">
                    <label class="form-radio-label">
                      <input type="radio" name="contact_method" value="Phone" checked>
                      Phone call (+91)
                    </label>
                    <label class="form-radio-label">
                      <input type="radio" name="contact_method" value="WhatsApp">
                      WhatsApp message
                    </label>
                    <label class="form-radio-label">
                      <input type="radio" name="contact_method" value="Email">
                      Email
                    </label>
                  </div>
                </div>

                <div class="form-group" id="group-consent" style="margin-top: var(--space-24);">
                  <label class="form-checkbox-label">
                    <input type="checkbox" id="consent" name="consent" required>
                    <span>I agree that Sourcewright Advisory Pvt. Ltd. may contact me regarding this enquiry. All shared operational figures remain strictly confidential under NDA. <span class="required">*</span></span>
                  </label>
                  <div class="form-error">Consent is required to submit</div>
                </div>

                <button type="submit" class="btn btn--primary btn--full" style="padding: 14px; font-size: 16px; margin-top: var(--space-16);">Submit &amp; Schedule Scoping Call</button>
              </form>
            </div>
          </div>

          <!-- Contact Sidebar (4 cols) -->
          <div style="grid-column: span 4;">
            <div class="content-card" style="margin-bottom: var(--space-24);">
              <span class="eyebrow">DIRECT CONTACT</span>
              <h3 class="h4-title" style="margin-bottom: var(--space-16);">Need to change something?</h3>
              <p class="body-text" style="margin-bottom: var(--space-16);">Call or message us directly. We reply within five working days or sooner.</p>
              
              <div style="display: flex; flex-direction: column; gap: var(--space-12); font-size: var(--font-size-body-sm);">
                <div>
                  <strong>Phone:</strong><br>
                  <a href="tel:+919810000000" class="btn--ghost" style="padding-left: 0;">+91 98100 00000</a>
                </div>
                <div>
                  <strong>WhatsApp:</strong><br>
                  <a href="https://wa.me/919810000000" class="btn--ghost" style="padding-left: 0;" target="_blank">Chat on WhatsApp</a>
                </div>
                <div>
                  <strong>Email:</strong><br>
                  <a href="mailto:hello@sourcewright.in" class="btn--ghost" style="padding-left: 0;">hello@sourcewright.in</a>
                </div>
              </div>
            </div>

            <div class="content-card">
              <span class="eyebrow">REGISTERED OFFICE</span>
              <address class="body-text" style="font-style: normal; line-height: 1.6;">
                <strong>Sourcewright Advisory Pvt. Ltd.</strong><br>
                Hindon Business Centre<br>
                Ghaziabad, Uttar Pradesh 201002<br>
                India
              </address>
            </div>
          </div>
        </div>
      </div>
    </section>
"""

contact_js = """
// Contact form validation & session storage
document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('contact-form');
  if (!form) return;

  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    let hasError = false;

    // Validate inputs
    const requiredFields = ['name', 'role', 'company', 'location', 'phone', 'employees', 'product', 'decision'];
    requiredFields.forEach(id => {
      const field = document.getElementById(id);
      const group = document.getElementById('group-' + id);
      if (!field.value.trim()) {
        group.classList.add('form-field--error');
        hasError = true;
      } else {
        group.classList.remove('form-field--error');
      }
    });

    // Email validation
    const emailField = document.getElementById('email');
    const emailGroup = document.getElementById('group-email');
    if (!emailRegex.test(emailField.value.trim())) {
      emailGroup.classList.add('form-field--error');
      hasError = true;
    } else {
      emailGroup.classList.remove('form-field--error');
    }

    // Consent checkbox
    const consent = document.getElementById('consent');
    const consentGroup = document.getElementById('group-consent');
    if (!consent.checked) {
      consentGroup.classList.add('form-field--error');
      hasError = true;
    } else {
      consentGroup.classList.remove('form-field--error');
    }

    if (hasError) {
      const firstError = document.querySelector('.form-field--error');
      if (firstError) {
        firstError.scrollIntoView({ behavior: 'smooth', block: 'center' });
      }
      return;
    }

    // Generate reference code
    const randNum = Math.floor(1000 + Math.random() * 9000);
    const refCode = 'SW-2026-' + randNum;

    // Store in sessionStorage
    sessionStorage.setItem('sw_name', document.getElementById('name').value.trim());
    sessionStorage.setItem('sw_email', emailField.value.trim());
    sessionStorage.setItem('sw_company', document.getElementById('company').value.trim());
    sessionStorage.setItem('sw_reference', refCode);

    // Redirect to booking-confirmation.html
    window.location.href = 'booking-confirmation.html';
  });
});
"""

with open(os.path.join(OUTPUT_DIR, "contact.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Contact", "Start a conversation with Sourcewright Advisory Pvt. Ltd.", contact_content, "contact.js"))
with open(os.path.join(JS_PAGES_DIR, "contact.js"), "w", encoding="utf-8") as f:
    f.write(contact_js)
print("Created contact.html and contact.js")

# ==============================================================================
# 9. who-we-serve.html (Who We Serve)
# ==============================================================================
who_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">Who we serve</span>
        </nav>
        <span class="eyebrow">WHO WE SERVE</span>
        <h1 class="display-title" style="margin-bottom: var(--space-16);">Built specifically for residential furniture makers</h1>
        <p class="body-lg" style="max-width: 820px;">We work with workshop owners and brand leaders at the moment a sourcing decision starts to matter.</p>
      </div>
    </section>

    <!-- Four Maker Profiles -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">CLIENT PROFILES</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">Four kinds of businesses we see most</h2>
        <div class="grid-2">
          <!-- Segment 1 -->
          <div class="content-card">
            <span class="eyebrow">PROFILE 01</span>
            <h3 class="h3-title" style="margin-bottom: var(--space-8);">Made-to-order workshops</h3>
            <p class="caption-text" style="color: var(--color-stone-600); margin-bottom: var(--space-12);">Ten to eighty people, customising for homes and interior designers.</p>
            <p class="body-text" style="margin-bottom: var(--space-16);"><strong>Typical decision:</strong> How to add machine capacity without losing finish quality or joinery integrity.</p>
            <div class="callout-banner" style="margin-bottom: 0;">
              Stages that usually matter: finishing, assembly, after-sales.
            </div>
          </div>

          <!-- Segment 2 -->
          <div class="content-card">
            <span class="eyebrow">PROFILE 02</span>
            <h3 class="h3-title" style="margin-bottom: var(--space-8);">Standard-range brands</h3>
            <p class="caption-text" style="color: var(--color-stone-600); margin-bottom: var(--space-12);">Selling through dealer networks and direct showrooms across multiple cities.</p>
            <p class="body-text" style="margin-bottom: var(--space-16);"><strong>Typical decision:</strong> Managing batch volume, long-haul delivery damage, and regional warehousing.</p>
            <div class="callout-banner" style="margin-bottom: 0;">
              Stages that usually matter: component production, delivery, warehousing.
            </div>
          </div>

          <!-- Segment 3 -->
          <div class="content-card">
            <span class="eyebrow">PROFILE 03</span>
            <h3 class="h3-title" style="margin-bottom: var(--space-8);">Growing batch producers</h3>
            <p class="caption-text" style="color: var(--color-stone-600); margin-bottom: var(--space-12);">Scaling past their first factory, evaluating 5-axis CNC machines vs. contract joinery.</p>
            <p class="body-text" style="margin-bottom: var(--space-16);"><strong>Typical decision:</strong> How much debt capital to lock into machines vs. contract parts.</p>
            <div class="callout-banner" style="margin-bottom: 0;">
              Stages that usually matter: component production, assembly, warehousing.
            </div>
          </div>

          <!-- Segment 4 -->
          <div class="content-card">
            <span class="eyebrow">PROFILE 04</span>
            <h3 class="h3-title" style="margin-bottom: var(--space-8);">Online-first labels</h3>
            <p class="caption-text" style="color: var(--color-stone-600); margin-bottom: var(--space-12);">Rapidly growing e-commerce brands, often outsourcing most stages.</p>
            <p class="body-text" style="margin-bottom: var(--space-16);"><strong>Typical decision:</strong> When to bring finishing or packaging in-house to curb customer returns.</p>
            <div class="callout-banner" style="margin-bottom: 0;">
              Stages that usually matter: delivery, warehousing, after-sales.
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Geographic Coverage -->
    <section class="section section--bordered">
      <div class="container">
        <span class="eyebrow">REGIONAL PRESENCE</span>
        <h2 class="h2-title" style="margin-bottom: var(--space-20);">Ground truth across North and West India</h2>
        <p class="body-text" style="max-width: 760px; margin-bottom: var(--space-32);">We understand the operational realities of the major furniture clusters: Saharanpur, Panipat, Kirti Nagar (Delhi), Noida, Ghaziabad, Jaipur, Jodhpur, and Chhatrapati Sambhajinagar.</p>
        <div class="grid-3">
          <div class="content-card">
            <h4>Delhi NCR &amp; Western UP</h4>
            <p class="caption-text">Ghaziabad, Noida, Saharanpur, Meerut. Core woodturning, hand carving, and finishing clusters.</p>
          </div>
          <div class="content-card">
            <h4>Haryana &amp; Punjab</h4>
            <p class="caption-text">Panipat, Yamunanagar, Ludhiana, Chandigarh. Plywood, particle board, and upholstery hubs.</p>
          </div>
          <div class="content-card">
            <h4>Rajasthan &amp; Western India</h4>
            <p class="caption-text">Jaipur, Jodhpur, Shekhawati. Solid sheesham, acacia, cast metal hardware, and export finishes.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA Band -->
    <section class="cta-band">
      <div class="container">
        <div class="cta-band__content">
          <h2 class="h2-title">Check if your workshop fits our scope</h2>
          <p>Answer six quick questions to see our preliminary fit verdict.</p>
        </div>
        <a href="quick-fit-check.html" class="btn btn--inverse">Take Quick Fit Check</a>
      </div>
    </section>
"""
with open(os.path.join(OUTPUT_DIR, "who-we-serve.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Who We Serve", "Independent sourcing advisory for residential furniture makers across India.", who_content))
print("Created who-we-serve.html")

# ==============================================================================
# 10. stage-delivery-installation.html (Stage Page Deep-Dive)
# ==============================================================================
stage_page_content = """
    <section class="section section--hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a>
          <span class="breadcrumb__separator">/</span>
          <a href="services.html">Services</a>
          <span class="breadcrumb__separator">/</span>
          <a href="services.html#deep-dive">Stage Deep-Dive</a>
          <span class="breadcrumb__separator">/</span>
          <span class="breadcrumb__current">Delivery and installation</span>
        </nav>
        <span class="eyebrow">STAGE DEEP-DIVE &bull; STAGE 05 OF 06</span>
        <h1 class="display-title" style="margin-bottom: var(--space-16);">Delivery and installation</h1>
        <p class="body-lg" style="max-width: 800px; margin-bottom: var(--space-24);">Getting furniture to homes, assembled. Getting furniture from the workshop or hub into customer living rooms without transit scuffs.</p>
        
        <div class="content-card" style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: var(--space-16); border-left: 4px solid var(--color-teak-600);">
          <div>
            <div style="display: flex; gap: var(--space-12); align-items: center; margin-bottom: var(--space-8);">
              <span class="verdict-chip verdict-chip--hybrid"><span class="verdict-chip__icon"></span>Hybrid</span>
              <span class="confidence-meter confidence-meter--medium">
                <span class="confidence-meter__bars"><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span><span class="confidence-meter__bar"></span></span>
                Medium confidence
              </span>
            </div>
            <div style="font-weight: 600; color: var(--color-ink-900);">Own crews within 60 km of Delhi NCR. Vetted partners beyond.</div>
          </div>
          <a href="contact.html" class="btn btn--primary">Discuss a delivery study</a>
        </div>
      </div>
    </section>

    <!-- Deep-Dive Breakdown -->
    <section class="section section--bordered">
      <div class="container">
        <div class="grid-2">
          <div>
            <span class="eyebrow">THE OPERATIONAL DILEMMA</span>
            <h2 class="h3-title" style="margin-bottom: var(--space-16);">The 60 km Question</h2>
            <p class="body-text" style="margin-bottom: var(--space-12);">Most furniture founders start by owning their delivery vehicles. It feels safe: you can train the drivers, guarantee on-time arrival, and ensure careful handling of finished solid-wood surfaces.</p>
            <p class="body-text" style="margin-bottom: var(--space-12);">However, once customer deliveries extend past a 60 km radius into neighbouring districts, own fleets become wildly inefficient. Vehicles return empty, drivers incur overnight allowances, and transit damage actually spikes as fatigued drivers rush multi-point assembly.</p>
          </div>
          <div>
            <span class="eyebrow">OUR BENCHMARK FINDINGS</span>
            <h2 class="h3-title" style="margin-bottom: var(--space-16);">When to Hand Off to 3PL Specialists</h2>
            <p class="body-text" style="margin-bottom: var(--space-12);">Our diagnostics across 46 manufacturers reveal that a hybrid model cuts logistics costs by 22% to 28% while improving Net Promoter Scores.</p>
            <p class="body-text">Keep your own branded white-glove team for flagship metropolitan orders within 60 km. Contract vetted specialist furniture freight carriers with blanket-wrapping and tailgates for outer corridors.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Related Insight -->
    <section class="section section--bordered" style="background-color: var(--color-white);">
      <div class="container">
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: var(--space-24);">
          <div>
            <span class="eyebrow">RELATED INSIGHT</span>
            <h3 class="h3-title" style="margin-bottom: var(--space-8);">The 60 km question: when to own your delivery crews</h3>
            <p class="caption-text" style="color: var(--color-stone-600);">By Arjun Rao, Partner, Supply Chain &bull; 8 October 2026 &bull; 6 min read</p>
          </div>
          <a href="insight-article.html" class="btn btn--secondary">Read article &rarr;</a>
        </div>
      </div>
    </section>
"""
with open(os.path.join(OUTPUT_DIR, "stage-delivery-installation.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Stage: Delivery & Installation", "Deep dive into Stage 05: Delivery and installation for furniture makers.", stage_page_content))
print("Created stage-delivery-installation.html")

print("Generator script part 2 complete.")
