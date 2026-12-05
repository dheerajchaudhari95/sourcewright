from django.urls import path

from .views import NoCacheStaticPageView, StaticPageView, legacy_html_redirect, styleguide_view

PAGE_SPECS = [
    ("", "home", "pages/index.html", "Independent sourcing advice for furniture makers | Sourcewright Advisory", "Know what to make, what to buy, and what to share. Stage by stage."),
    ("services/", "services", "pages/services.html", "Services | Sourcewright Advisory", "Start with a diagnostic across all six stages. Three ways to work with us."),
    ("sourcing-blueprint/", "sourcing_blueprint", "pages/sourcing-blueprint.html", "Sourcing Blueprint | Sourcewright Advisory", "A clear position on every stage of your operation. The Sourcing Blueprint."),
    ("how-we-work/", "how_we_work", "pages/how-we-work.html", "How We Work | Sourcewright Advisory", "How we decide, and how you can check our work."),
    ("sample-blueprint/", "sample_blueprint", "pages/sample-blueprint.html", "Sample Blueprint | Sourcewright Advisory", "Kalyan Woodcraft Pvt. Ltd., Saharanpur. Complete 12-page sample Sourcing Blueprint."),
    ("sample-blueprint/document/", "sample_blueprint_document", "pages/sample-blueprint-document.html", "Sample Sourcing Blueprint Document | Kalyan Woodcraft Pvt. Ltd. | Sourcewright Advisory", "Complete 12-page sample Sourcing Blueprint for Kalyan Woodcraft Pvt. Ltd., Saharanpur."),
    ("independence/", "independence", "pages/independence.html", "Independence | Sourcewright Advisory", "Advice with no one else's interests in it. Our commitments and terms."),
    ("contact/", "contact", "pages/contact.html", "Contact | Sourcewright Advisory", "A 30-minute scoping call, free of charge. Tell us about your decision."),
    ("who-we-serve/", "who_we_serve", "pages/who-we-serve.html", "Who We Serve | Sourcewright Advisory", "Built for furniture makers deciding how to grow. Four kinds of business we see most."),
    ("stages/delivery-and-installation/", "stage_delivery_installation", "pages/stage-delivery-installation.html", "Delivery and installation: make, buy or hybrid? | Sourcewright Advisory", "For many furniture makers, this is where cost, damage and customer trust meet."),
    ("insights/", "insights", "pages/insights.html", "Insights Hub | Sourcewright Advisory", "Practical thinking on make, buy and hybrid for furniture makers."),
    ("insights/the-60-km-question/", "insight_article", "pages/insight-article.html", "The 60 km question: when to own your delivery crews | Sourcewright Advisory", "Why distance matters more than volume. Article by Arjun Rao."),
    ("about/", "about", "pages/about.html", "About | Sourcewright Advisory", "A small team with a narrow focus. Learn about Sourcewright Advisory."),
    ("quick-fit-check/", "quick_fit_check", "pages/quick-fit-check.html", "Is a diagnostic right for you? | Sourcewright Advisory", "Quick fit check: six questions to see if a diagnostic is right for you."),
    ("diagnostic-intake/", "diagnostic_intake", "pages/diagnostic-intake.html", "Diagnostic Intake | Sourcewright Advisory", "Capability and capacity. Step 3 of 6."),
    ("booking-confirmation/", "booking_confirmation", "pages/booking-confirmation.html", "Booking Confirmed | Sourcewright Advisory", "Thank you, we have your request. Scoping call requested."),
    ("privacy/", "privacy", "pages/privacy.html", "Privacy Policy | Sourcewright Advisory", "Sourcewright Advisory Pvt. Ltd. Privacy policy. Last updated 1 October 2026."),
]

LEGACY_HTML_REDIRECTS = [
    ("index.html", "home", ""),
    ("services.html", "services", ""),
    ("sourcing-blueprint.html", "sourcing_blueprint", ""),
    ("how-we-work.html", "how_we_work", ""),
    ("sample-blueprint.html", "sample_blueprint", ""),
    ("sample-blueprint-document.html", "sample_blueprint_document", ""),
    ("sample-blueprint-delivery.html", "sample_blueprint_document", "page-9"),
    ("independence.html", "independence", ""),
    ("contact.html", "contact", ""),
    ("who-we-serve.html", "who_we_serve", ""),
    ("stage-delivery-installation.html", "stage_delivery_installation", ""),
    ("insights.html", "insights", ""),
    ("insight-article.html", "insight_article", ""),
    ("about.html", "about", ""),
    ("quick-fit-check.html", "quick_fit_check", ""),
    ("diagnostic-intake.html", "diagnostic_intake", ""),
    ("booking-confirmation.html", "booking_confirmation", ""),
    ("privacy.html", "privacy", ""),
    ("styleguide.html", "styleguide", ""),
]

NO_CACHE_PAGES = {"booking_confirmation"}

urlpatterns = [
    path(
        route,
        (NoCacheStaticPageView if name in NO_CACHE_PAGES else StaticPageView).as_view(
            template_name=template,
            meta_title=title,
            meta_description=desc,
            page_name=name,
        ),
        name=name,
    )
    for route, name, template, title, desc in PAGE_SPECS
]

urlpatterns.append(path("styleguide/", styleguide_view, name="styleguide"))

for old_file, target_name, fragment in LEGACY_HTML_REDIRECTS:
    urlpatterns.append(
        path(
            old_file,
            legacy_html_redirect,
            kwargs={"url_name": target_name, "fragment": fragment},
            name=f"legacy_{old_file.replace('.', '_').replace('-', '_')}",
        )
    )
