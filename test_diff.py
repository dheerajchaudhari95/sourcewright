from diff_inspector import compare_page

meta = [
    "Home - Desktop 1440", "Services - Desktop 1440", "Sourcing Blueprint - Desktop 1440",
    "How we work - Desktop 1440", "Sample Blueprint Overview - Desktop 1440",
    "Sample Blueprint Stage Detail - Desktop 1440", "Independence - Desktop 1440",
    "Contact - Desktop 1440", "Who we serve - Desktop 1440",
    "Stage page Delivery and installation - Desktop 1440", "Insights hub - Desktop 1440",
    "Insight article - Desktop 1440", "About - Desktop 1440", "Quick fit check - Desktop 1440",
    "Diagnostic intake - Desktop 1440", "Booking confirmation - Desktop 1440",
    "Legal template - Desktop 1440"
]

for i in range(1, 18):
    res = compare_page(i)
    real_missing = [m for m in res['missing'] if m not in meta]
    print(f"Frame {i:2d} ({res['html_file']:30}): Found {len(res['found']):2d}, Real missing: {len(real_missing)}")
    for m in real_missing:
        print("  Missing:", m)
