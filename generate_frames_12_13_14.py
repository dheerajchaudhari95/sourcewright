import os

PROTOTYPE_DIR = r"d:\DPM\sourcewright-prototype"
JS_PAGES_DIR = os.path.join(PROTOTYPE_DIR, "js", "pages")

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
                <li><a href="#why-distance-matters" class="toc-link" style="text-decoration: none;">Why distance matters more than volume</a></li>
                <li><a href="#what-delivery-costs" class="toc-link" style="text-decoration: none;">What a delivery crew really costs</a></li>
                <li><a href="#finding-your-radius" class="toc-link" style="text-decoration: none;">Finding your own radius</a></li>
                <li><a href="#when-to-revisit" class="toc-link" style="text-decoration: none;">When to revisit</a></li>
              </ul>
              <div style="border-top: 1px solid var(--color-stone-300); padding-top: var(--space-16);">
                <div class="caption-text" style="font-weight: 600; color: var(--color-stone-600); margin-bottom: var(--space-8);">Share</div>
                <div style="display: flex; flex-direction: column; gap: 8px;">
                  <button id="copy-link-btn" class="btn btn--secondary btn--full" style="font-size: 13px; padding: 8px;">Copy link</button>
                  <a href="https://api.whatsapp.com/send?text=The%2060%20km%20question" target="_blank" rel="noopener noreferrer" class="btn btn--secondary btn--full" style="font-size: 13px; padding: 8px; text-align: center; text-decoration: none;">WhatsApp</a>
                  <a href="https://www.linkedin.com/sharing/share-offsite/" target="_blank" rel="noopener noreferrer" class="btn btn--secondary btn--full" style="font-size: 13px; padding: 8px; text-align: center; text-decoration: none;">LinkedIn</a>
                </div>
              </div>
            </div>
          </div>

          <!-- Body (8/12) -->
          <div style="grid-column: span 8; grid-column-start: 5; line-height: 1.8; font-size: 16px; color: var(--color-ink-900);">
            <!-- Takeaways box -->
            <div style="background-color: var(--color-forest-50); border-left: 4px solid var(--color-forest-700); padding: var(--space-24); border-radius: var(--radius-sm); margin-bottom: var(--space-32);">
              <h3 class="h4-title" style="margin-bottom: var(--space-12); color: var(--color-forest-700);">Key takeaways</h3>
              <ul style="margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 8px;">
                <li>Own crews pay off where orders are dense and distances are short.</li>
                <li>Beyond a certain radius, travel and idle time erase the benefit of control.</li>
                <li>The right radius is specific to your business, so measure before you copy a number.</li>
              </ul>
            </div>

            <h2 id="why-distance-matters" class="h2-title" style="margin-bottom: var(--space-16);">Why distance matters more than volume</h2>
            <p style="margin-bottom: var(--space-24);">Most makers start by asking how many orders they ship. The better first question is how far those orders travel. A crew that completes four installations in a morning near the workshop is a different business from a crew that spends a full day driving to complete two.</p>

            <h2 id="what-delivery-costs" class="h2-title" style="margin-top: var(--space-32); margin-bottom: var(--space-16);">What a delivery crew really costs</h2>
            <p style="margin-bottom: var(--space-24);">Wages are only the start. Add vehicle costs, fuel, tolls, insurance, supervision, damage claims and the cost of idle days. Idle days are the quiet killer: a crew you cannot keep busy still draws a salary, and the cost lands on your margin.</p>

            <!-- Pull Quote -->
            <div class="quote-block" style="background-color: var(--color-canvas); border-left: 4px solid var(--color-teak-600); padding: var(--space-24); margin: var(--space-32) 0; font-family: var(--font-serif); font-size: 20px; font-style: italic; color: var(--color-ink-900);">
              &ldquo;Control is worth paying for where it protects the customer experience, and not worth paying for where it only protects pride.&rdquo;
            </div>

            <h2 id="finding-your-radius" class="h2-title" style="margin-top: var(--space-32); margin-bottom: var(--space-16);">Finding your own radius</h2>
            <p style="margin-bottom: var(--space-16);">You can answer this with your own records. Use three steps.</p>
            <ol style="margin: 0 0 var(--space-24) 0; padding-left: 20px; display: flex; flex-direction: column; gap: 8px;">
              <li>Map the last twelve months of orders by distance from the workshop, in bands.</li>
              <li>Estimate how busy a crew would be in each band, and what each idle day costs.</li>
              <li>Compare damage and complaint rates for own crews and partners wherever you use both.</li>
            </ol>

            <h3 class="h3-title" style="margin-top: var(--space-32); margin-bottom: var(--space-16);">Illustrative starting positions</h3>
            <div class="table-container" style="margin-bottom: var(--space-12);">
              <table class="data-table">
                <thead>
                  <tr>
                    <th>Distance from workshop</th>
                    <th>Typical share of orders</th>
                    <th>Usual starting position</th>
                  </tr>
                </thead>
                <tbody>
                  <tr>
                    <td><strong>Up to 30 km</strong></td>
                    <td>25 to 40%</td>
                    <td>Own crews</td>
                  </tr>
                  <tr>
                    <td><strong>30 to 80 km</strong></td>
                    <td>20 to 30%</td>
                    <td>Own crews or hybrid, depending on density</td>
                  </tr>
                  <tr>
                    <td><strong>Over 80 km</strong></td>
                    <td>30 to 50%</td>
                    <td>Partners, with clear quality standards</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <p class="caption-text" style="color: var(--color-stone-600); margin-bottom: var(--space-32);">Illustrative ranges for a mid-sized residential furniture maker. Your numbers will differ.</p>

            <h2 id="when-to-revisit" class="h2-title" style="margin-top: var(--space-32); margin-bottom: var(--space-16);">When to revisit</h2>
            <p style="margin-bottom: var(--space-24);">Treat the radius as a working assumption, not a rule. Revisit it when order density shifts, when a partner's rates change by more than ten per cent, or when damage rates move for two months in a row.</p>

            <!-- Callout card (teak-50) -->
            <div class="callout" style="background-color: var(--color-teak-50); border: 1px solid var(--color-stone-300); border-left: 4px solid var(--color-teak-600); padding: var(--space-20); border-radius: var(--radius-sm); margin-top: var(--space-32);">
              <p class="body-text" style="margin: 0; font-weight: 500; color: var(--color-ink-900);">
                See how this decision looks in a full blueprint. <a href="sample-blueprint-delivery.html" style="color: var(--color-forest-700); font-weight: 600; text-decoration: underline; margin-left: 8px;">Open the sample stage detail</a>
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Section C: Author card (canvas) -->
    <section class="section" style="background-color: var(--color-canvas);">
      <div class="container" style="max-width: 800px;">
        <div class="team-card" style="display: flex; gap: var(--space-24); align-items: center; background-color: var(--color-white); padding: var(--space-24); border-radius: var(--radius-md); border: 1px solid var(--color-stone-300);">
          <div style="width: 100px; height: 100px; border-radius: 50%; background-color: var(--color-forest-50); border: 1px solid var(--color-stone-300); display: flex; align-items: center; justify-content: center; flex-shrink: 0;">
            <span class="caption-text" style="color: var(--color-forest-700); font-weight: 600;">1:1 Photo</span>
          </div>
          <div>
            <h3 class="h3-title" style="margin-bottom: 4px;">Arjun Rao</h3>
            <div class="caption-text" style="color: var(--color-forest-700); font-weight: 600; margin-bottom: var(--space-8);">Partner, Supply Chain</div>
            <p class="body-text" style="margin-bottom: var(--space-8); font-size: 14px;">Arjun leads our work on delivery, warehousing and logistics decisions. He previously ran supply chain operations at a Delhi NCR modular furniture manufacturer.</p>
            <a href="about.html" style="color: var(--color-forest-700); font-weight: 600; font-size: 14px; text-decoration: underline;">More from Arjun</a>
          </div>
        </div>
      </div>
    </section>

    <!-- Section D: Related articles (white) -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">Keep reading</h2>
        <div class="grid-3">
          <!-- Card 1 -->
          <div class="article-card">
            <div class="caption-text" style="color: var(--color-forest-700); font-weight: 600; margin-bottom: 4px;">Delivery</div>
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">
              <a href="#" style="text-decoration: none; color: inherit;">Why delivery is the stage furniture makers underestimate</a>
            </h3>
            <div class="caption-text" style="color: var(--color-stone-600);">
              Arjun Rao &bull; 8 October 2026 &bull; 7 min read
            </div>
          </div>

          <!-- Card 2 -->
          <div class="article-card">
            <div class="caption-text" style="color: var(--color-forest-700); font-weight: 600; margin-bottom: 4px;">Decisions</div>
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">
              <a href="#" style="text-decoration: none; color: inherit;">Hybrid is not a compromise: how to split a stage</a>
            </h3>
            <div class="caption-text" style="color: var(--color-stone-600);">
              Meera Kapoor &bull; 14 August 2026 &bull; 7 min read
            </div>
          </div>

          <!-- Card 3 -->
          <div class="article-card">
            <div class="caption-text" style="color: var(--color-forest-700); font-weight: 600; margin-bottom: 4px;">Costing</div>
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">
              <a href="#" style="text-decoration: none; color: inherit;">Total cost is not the quote: a worked example for finishing</a>
            </h3>
            <div class="caption-text" style="color: var(--color-stone-600);">
              Meera Kapoor &bull; 25 September 2026 &bull; 8 min read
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

with open(os.path.join(PROTOTYPE_DIR, "insight-article.html"), "w", encoding="utf-8") as f:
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
            <p class="body-text">Meera has fifteen years of operations and strategy experience in furniture and home-furnishing companies across North India. She reviews every blueprint before it reaches a client.</p>
          </div>

          <!-- Arjun -->
          <div class="team-card">
            <h3 class="h3-title" style="margin-bottom: 4px;">Arjun Rao</h3>
            <div class="caption-text" style="color: var(--color-forest-700); font-weight: 600; margin-bottom: var(--space-12);">Partner, Supply Chain</div>
            <p class="body-text">Arjun leads our work on delivery, warehousing and logistics decisions. He previously ran supply chain operations at a Delhi NCR modular furniture manufacturer.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section D: How we work -->
    <section class="section section--bordered">
      <div class="container">
        <h2 class="h2-title" style="margin-bottom: var(--space-32);">How we work</h2>
        <div class="grid-2" style="grid-template-columns: repeat(2, 1fr); gap: var(--space-24);">
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Show the reasoning</h3>
            <p class="body-text">If we cannot explain a verdict simply, we do not give it.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Stay independent</h3>
            <p class="body-text">No commissions, no implementation fees, no exceptions.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Respect the workshop</h3>
            <p class="body-text">Owners know their craft and their customers. We bring structure, not lectures.</p>
          </div>
          <div class="content-card">
            <h3 class="h4-title" style="margin-bottom: var(--space-8);">Say what we do not know</h3>
            <p class="body-text">Every verdict carries a confidence level, and low data means low confidence.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section E: Numbers (forest-700) -->
    <section class="section" style="background-color: var(--color-forest-700); color: var(--color-white);">
      <div class="container">
        <div class="grid-4" style="grid-template-columns: repeat(4, 1fr); gap: var(--space-24); text-align: center;">
          <div class="stat-block">
            <div class="stat-block__value" style="color: var(--color-white); font-family: var(--font-serif); font-size: 48px; font-weight: 700; margin-bottom: 8px;">2022</div>
            <div class="stat-block__label" style="color: var(--color-forest-50); font-size: 16px;">year we began</div>
          </div>
          <div class="stat-block">
            <div class="stat-block__value" style="color: var(--color-white); font-family: var(--font-serif); font-size: 48px; font-weight: 700; margin-bottom: 8px;">46</div>
            <div class="stat-block__label" style="color: var(--color-forest-50); font-size: 16px;">diagnostics completed</div>
          </div>
          <div class="stat-block">
            <div class="stat-block__value" style="color: var(--color-white); font-family: var(--font-serif); font-size: 48px; font-weight: 700; margin-bottom: 8px;">9</div>
            <div class="stat-block__label" style="color: var(--color-forest-50); font-size: 16px;">states where our clients operate</div>
          </div>
          <div class="stat-block">
            <div class="stat-block__value" style="color: var(--color-white); font-family: var(--font-serif); font-size: 48px; font-weight: 700; margin-bottom: 8px;">2</div>
            <div class="stat-block__label" style="color: var(--color-forest-50); font-size: 16px;">partners review every blueprint</div>
          </div>
        </div>
      </div>
    </section>

    <!-- Section F: Visit us (white) -->
    <section class="section" style="background-color: var(--color-white);">
      <div class="container">
        <div class="grid-2" style="align-items: center; gap: var(--space-48);">
          <div>
            <h2 class="h2-title" style="margin-bottom: var(--space-16);">Our office</h2>
            <p class="body-lg" style="margin-bottom: var(--space-16);">Sourcewright Advisory Pvt. Ltd., Hindon Business Centre, Ghaziabad, Uttar Pradesh 201002</p>
            <p class="body-text" style="color: var(--color-stone-600); margin-bottom: var(--space-20);">Monday to Saturday, 10:00 to 18:00 IST</p>
            <a href="contact.html" class="btn btn--secondary" style="display: inline-block;">Contact us</a>
          </div>
          <div style="background-color: var(--color-canvas); border: 1px solid var(--color-stone-300); border-radius: var(--radius-md); padding: var(--space-48); text-align: center;">
            <span class="caption-text" style="color: var(--color-stone-600); font-weight: 500;">Map: Ghaziabad office</span>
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

with open(os.path.join(PROTOTYPE_DIR, "about.html"), "w", encoding="utf-8") as f:
    f.write(html_template("About", "A small team with a narrow focus. Learn about Sourcewright Advisory.", about_content))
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
            <div class="content-card" style="padding: var(--space-32); background-color: var(--color-white); border: 1px solid var(--color-stone-300); border-radius: var(--radius-md);">
              <h2 class="h3-title" style="margin-bottom: var(--space-20);">Six questions</h2>
              <form id="fit-check-form" novalidate>
                <!-- Q1 -->
                <div class="form-group" style="margin-bottom: var(--space-20);">
                  <label class="form-label" style="font-weight: 600; display: block; margin-bottom: 8px;">1 What do you make?</label>
                  <div class="form-radio-group" style="display: flex; flex-direction: column; gap: 8px;">
                    <label class="form-radio-label"><input type="radio" name="q1" value="Residential furniture"> Residential furniture</label>
                    <label class="form-radio-label"><input type="radio" name="q1" value="Office or hospitality furniture" checked> Office or hospitality furniture</label>
                    <label class="form-radio-label"><input type="radio" name="q1" value="Something else"> Something else</label>
                  </div>
                </div>

                <!-- Q2 -->
                <div class="form-group" style="margin-bottom: var(--space-20);">
                  <label class="form-label" style="font-weight: 600; display: block; margin-bottom: 8px;">2 How many people work in your business?</label>
                  <div class="form-radio-group" style="display: flex; flex-direction: column; gap: 8px;">
                    <label class="form-radio-label"><input type="radio" name="q2" value="Under 10"> Under 10</label>
                    <label class="form-radio-label"><input type="radio" name="q2" value="10 to 30" checked> 10 to 30</label>
                    <label class="form-radio-label"><input type="radio" name="q2" value="31 to 80"> 31 to 80</label>
                    <label class="form-radio-label"><input type="radio" name="q2" value="81 to 200"> 81 to 200</label>
                    <label class="form-radio-label"><input type="radio" name="q2" value="Over 200"> Over 200</label>
                  </div>
                </div>

                <!-- Q3 -->
                <div class="form-group" style="margin-bottom: var(--space-20);">
                  <label class="form-label" style="font-weight: 600; display: block; margin-bottom: 8px;">3 What is the decision on your mind?</label>
                  <div class="form-radio-group" style="display: flex; flex-direction: column; gap: 8px;">
                    <label class="form-radio-label"><input type="radio" name="q3" value="Adding capacity"> Adding capacity</label>
                    <label class="form-radio-label"><input type="radio" name="q3" value="Reducing cost" checked> Reducing cost</label>
                    <label class="form-radio-label"><input type="radio" name="q3" value="Fixing delivery or quality"> Fixing delivery or quality</label>
                    <label class="form-radio-label"><input type="radio" name="q3" value="Entering a new region"> Entering a new region</label>
                    <label class="form-radio-label"><input type="radio" name="q3" value="Not sure yet"> Not sure yet</label>
                  </div>
                </div>

                <!-- Q4 -->
                <div class="form-group" style="margin-bottom: var(--space-20);">
                  <label class="form-label" style="font-weight: 600; display: block; margin-bottom: 8px;">4 When do you need to decide?</label>
                  <div class="form-radio-group" style="display: flex; flex-direction: column; gap: 8px;">
                    <label class="form-radio-label"><input type="radio" name="q4" value="Within 3 months"> Within 3 months</label>
                    <label class="form-radio-label"><input type="radio" name="q4" value="In 3 to 12 months" checked> In 3 to 12 months</label>
                    <label class="form-radio-label"><input type="radio" name="q4" value="Just exploring"> Just exploring</label>
                  </div>
                </div>

                <!-- Q5 -->
                <div class="form-group" style="margin-bottom: var(--space-20);">
                  <label class="form-label" style="font-weight: 600; display: block; margin-bottom: 8px;">5 What data do you have on cost per stage?</label>
                  <div class="form-radio-group" style="display: flex; flex-direction: column; gap: 8px;">
                    <label class="form-radio-label"><input type="radio" name="q5" value="Good records"> Good records</label>
                    <label class="form-radio-label"><input type="radio" name="q5" value="Rough figures" checked> Rough figures</label>
                    <label class="form-radio-label"><input type="radio" name="q5" value="Very little"> Very little</label>
                  </div>
                </div>

                <!-- Q6 -->
                <div class="form-group" style="margin-bottom: var(--space-24);">
                  <label class="form-label" style="font-weight: 600; display: block; margin-bottom: 8px;">6 Do you want us to choose suppliers or partners for you?</label>
                  <div class="form-radio-group" style="display: flex; flex-direction: column; gap: 8px;">
                    <label class="form-radio-label"><input type="radio" name="q6" value="No, I want to decide myself" checked> No, I want to decide myself</label>
                    <label class="form-radio-label"><input type="radio" name="q6" value="Yes"> Yes</label>
                  </div>
                </div>

                <button type="submit" class="btn btn--primary btn--full">See my result</button>
              </form>
            </div>
          </div>

          <!-- Right Col (5/12) -->
          <div style="grid-column: span 5; display: flex; flex-direction: column; gap: var(--space-24);">
            <div class="content-card" style="padding: var(--space-24); background-color: var(--color-white); border: 1px solid var(--color-stone-300); border-radius: var(--radius-md);">
              <h3 class="h4-title" style="margin-bottom: var(--space-16);">Example result</h3>
              
              <div style="background-color: var(--color-forest-50); padding: var(--space-16); border-radius: var(--radius-sm); margin-bottom: var(--space-16);">
                <div id="result-status" style="font-weight: 700; color: var(--color-forest-700); font-size: 18px; margin-bottom: 8px;">A good fit</div>
                <p id="result-desc" class="body-text" style="margin: 0; color: var(--color-ink-900);">You make residential furniture, you have a real decision ahead, and you want to decide yourself. A diagnostic should help.</p>
              </div>

              <div style="margin-bottom: var(--space-20);">
                <div style="font-weight: 600; color: var(--color-ink-900); margin-bottom: var(--space-12);">What we would probably look at first</div>
                
                <div id="stages-container" style="display: flex; flex-direction: column; gap: 12px;">
                  <div style="border-bottom: 1px solid var(--color-stone-300); padding-bottom: 8px;">
                    <div style="font-weight: 600; color: var(--color-forest-700);">Delivery and installation</div>
                    <div class="caption-text" style="color: var(--color-stone-600);">Where cost, damage and trust meet.</div>
                  </div>
                  <div style="border-bottom: 1px solid var(--color-stone-300); padding-bottom: 8px;">
                    <div style="font-weight: 600; color: var(--color-forest-700);">Warehousing</div>
                    <div class="caption-text" style="color: var(--color-stone-600);">Whether your storage earns its cost.</div>
                  </div>
                  <div>
                    <div style="font-weight: 600; color: var(--color-forest-700);">Component production</div>
                    <div class="caption-text" style="color: var(--color-stone-600);">Which parts to buy in and which to keep.</div>
                  </div>
                </div>
              </div>

              <a href="contact.html" class="btn btn--primary btn--full" style="text-align: center; margin-bottom: var(--space-12);">Request a diagnostic</a>
              <p class="caption-text" style="color: var(--color-stone-600); margin: 0; text-align: center;">This check takes two minutes and does not replace a scoping call.</p>
            </div>
          </div>
        </div>
      </div>
    </section>
"""

fit_check_js = """
// Quick fit check dynamic calculation
document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('fit-check-form');
  const resultStatus = document.getElementById('result-status');
  const resultDesc = document.getElementById('result-desc');
  const stagesContainer = document.getElementById('stages-container');

  if (!form) return;

  const stageDescriptions = {
    'Component production': 'Which parts to buy in and which to keep.',
    'Finishing': 'Balancing throughput against surface quality.',
    'Assembly': 'Speed, modularity and craft control.',
    'Warehousing': 'Whether your storage earns its cost.',
    'Delivery and installation': 'Where cost, damage and trust meet.',
    'After-sales service': 'Protecting repeat business without leaking margin.'
  };

  const decisionTriples = {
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

    let status = 'A good fit';
    let desc = 'You make residential furniture, you have a real decision ahead, and you want to decide yourself. A diagnostic should help.';

    // Exact canonical logic
    if (q1 === 'Something else' || q6 === 'Yes') {
      status = 'Probably not the right fit';
      desc = 'Our diagnostic is built specifically for residential furniture operations. If you make other products or need a supplier broker, we are not the right partner.';
    } else if (q1 === 'Office or hospitality furniture') {
      status = 'Possibly a fit, scope first';
      desc = 'Office and hospitality furniture follow different project procurement cycles. We should speak first to confirm our diagnostic can answer your specific question.';
    } else if (q2 === 'Under 10' && q4 === 'Just exploring') {
      status = 'A conversation first';
      desc = 'At under 10 people, in-house craft is often your biggest advantage. A brief conversation can help clarify whether a full diagnostic makes sense now or later.';
    }

    resultStatus.textContent = status;
    resultDesc.textContent = desc;

    const stages = decisionTriples[q3] || ['Delivery and installation', 'Warehousing', 'Component production'];
    stagesContainer.innerHTML = '';
    stages.forEach((st, idx) => {
      const div = document.createElement('div');
      if (idx < stages.length - 1) {
        div.style.borderBottom = '1px solid var(--color-stone-300)';
        div.style.paddingBottom = '8px';
      }
      div.innerHTML = `<div style="font-weight: 600; color: var(--color-forest-700);">${st}</div><div class="caption-text" style="color: var(--color-stone-600);">${stageDescriptions[st] || ''}</div>`;
      stagesContainer.appendChild(div);
    });
  });
});
"""

with open(os.path.join(PROTOTYPE_DIR, "quick-fit-check.html"), "w", encoding="utf-8") as f:
    f.write(html_template("Is a diagnostic right for you?", "Quick fit check: six questions to see if a diagnostic is right for you.", fit_check_content, "quick-fit-check.js"))
print("Wrote quick-fit-check.html")

with open(os.path.join(JS_PAGES_DIR, "quick-fit-check.js"), "w", encoding="utf-8") as f:
    f.write(fit_check_js)
print("Wrote quick-fit-check.js")
