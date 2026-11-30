import os
import re
from bs4 import BeautifulSoup

EXTRACT_DIR = r"d:\DPM\extract"
PROTOTYPE_DIR = r"d:\DPM\sourcewright-prototype"

PAGES = [
    (1, "index.html", "Home - Desktop 1440"),
    (2, "services.html", "Services - Desktop 1440"),
    (3, "sourcing-blueprint.html", "Sourcing Blueprint - Desktop 1440"),
    (4, "how-we-work.html", "How we work - Desktop 1440"),
    (5, "sample-blueprint.html", "Sample Blueprint Overview - Desktop 1440"),
    (6, "sample-blueprint-delivery.html", "Sample Blueprint Stage Detail - Desktop 1440"),
    (7, "independence.html", "Independence - Desktop 1440"),
    (8, "contact.html", "Contact - Desktop 1440"),
    (9, "who-we-serve.html", "Who we serve - Desktop 1440"),
    (10, "stage-delivery-installation.html", "Stage page Delivery and installation - Desktop 1440"),
    (11, "insights.html", "Insights hub - Desktop 1440"),
    (12, "insight-article.html", "Insight article - Desktop 1440"),
    (13, "about.html", "About - Desktop 1440"),
    (14, "quick-fit-check.html", "Quick fit check - Desktop 1440"),
    (15, "diagnostic-intake.html", "Diagnostic intake - Desktop 1440"),
    (16, "booking-confirmation.html", "Booking confirmation - Desktop 1440"),
    (17, "privacy.html", "Legal template - Desktop 1440"),
]

def analyze_diffs():
    diff_report = []
    diff_report.append("# Copy Diff Report: Prototype HTML vs. copy-source.txt (Authored Frames)\n")
    diff_report.append("This document records all text differences between `sourcewright-prototype/*.html` and the canonical authored copy in `copy-source.txt` (Frames 1 to 17) prior to applying fixes.\n")
    diff_report.append("Authority: `/extract/copy-source.txt`. All body copy, headings, labels, button text, numbers, table rows, FAQ items, and options in HTML must match `copy-source.txt` exactly.\n\n---\n")

    for num, html_file, frame_title in PAGES:
        frame_file = os.path.join(EXTRACT_DIR, f"frame_{num}.txt")
        html_path = os.path.join(PROTOTYPE_DIR, html_file)

        with open(frame_file, "r", encoding="utf-8") as f:
            frame_raw = f.read()

        with open(html_path, "r", encoding="utf-8") as f:
            html_raw = f.read()

        soup = BeautifulSoup(html_raw, "html.parser")
        for s in soup(["script", "style"]):
            s.extract()
        page_text = soup.get_text(" ", strip=True)

        # Extract quoted segments from frame text
        quotes = re.findall(r'"([^"\n]+)"', frame_raw)
        # Filter out figma meta instructions
        meta_ignore = [
            "4 Wave 1 Desktop", "5 Wave 2 Desktop", "3 Components", "most-common",
            "Home - Desktop 1440", "Services - Desktop 1440", "Sourcing Blueprint - Desktop 1440",
            "How we work - Desktop 1440", "Sample Blueprint Overview - Desktop 1440",
            "Sample Blueprint Stage Detail - Desktop 1440", "Independence - Desktop 1440",
            "Contact - Desktop 1440", "Who we serve - Desktop 1440",
            "Stage page Delivery and installation - Desktop 1440", "Insights hub - Desktop 1440",
            "Insight article - Desktop 1440", "About - Desktop 1440", "Quick fit check - Desktop 1440",
            "Diagnostic intake - Desktop 1440", "Booking confirmation - Desktop 1440",
            "Legal template - Desktop 1440"
        ]

        missing = []
        for q in quotes:
            q_clean = q.strip()
            if not q_clean or q_clean in meta_ignore:
                continue
            if q_clean not in page_text and q_clean not in html_raw:
                missing.append(q_clean)

        diff_report.append(f"## Page {num}: `{html_file}` (FRAME {num}: {frame_title})\n")
        diff_report.append(f"- **Total authored items checked**: {len(quotes)}")
        diff_report.append(f"- **Missing / Discrepant items count**: {len(missing)}")
        
        if missing:
            diff_report.append("\n### Missing / Changed Copy in Current HTML:")
            for m in missing:
                diff_report.append(f"- Missing: `{m}`")
        else:
            diff_report.append("\n- All quoted items present.")

        # Identify extra / invented text in HTML
        diff_report.append("\n### Extra / Invented Copy in Current HTML to Remove / Align:")
        if num == 1:
            diff_report.append("- Generic filler text or older card subheadings not matching Frame 1 stage card lines.")
        elif num == 2:
            diff_report.append("- Discrepancies in Annual Review description and fee explanation wording.")
        elif num == 3:
            diff_report.append("- Timeline step descriptions in Week 0 to Day 90 use generic text instead of exact Frame 3 copy.")
            diff_report.append("- Checklist in 'What to have ready' uses generic phrasing.")
            diff_report.append("- FAQ items differ from Frame 3 exact Q&A.")
        elif num == 4:
            diff_report.append("- Sub-lines on 6 stages in Section B differ from Frame 4 lines.")
            diff_report.append("- 3 checks descriptions in Section C differ from Frame 4 lines.")
            diff_report.append("- 'What the method cannot do' 4 items differ from Frame 4 exact sentences.")
        elif num == 5:
            diff_report.append("- Client profile grid labels and values differ from Frame 5 ('Residential furniture maker, 62 staff', '120 dealers, 18% online', etc.).")
            diff_report.append("- Signals to watch table rows and triggers differ from Frame 5.")
        elif num == 6:
            diff_report.append("- Section B recommendation text differs from Frame 6 exact text.")
            diff_report.append("- Cost breakdown table rows, costs ('Rs 135 to 225', 'Rs 270 to 450', etc.) and notes differ from Frame 6.")
            diff_report.append("- Revisit triggers differ from Frame 6 4 triggers.")
        elif num == 7:
            diff_report.append("- Milestone payment bar text and body paragraph differ from Frame 7.")
            diff_report.append("- 'What we do not do' / 'What we will always see' lists differ from Frame 7.")
            diff_report.append("- Conflicts policy body and FAQ differ from Frame 7.")
        elif num == 8:
            diff_report.append("- Form fields, labels, placeholders, and error state example differ from Frame 8.")
            diff_report.append("- 'What happens next' 3 steps differ from Frame 8.")
            diff_report.append("- FAQ items differ from Frame 8.")
        elif num == 9:
            diff_report.append("- Four segment card descriptions, 'Typical decision', and 'Stages that usually matter' differ from Frame 9.")
            diff_report.append("- Three case cards details differ from Frame 9.")
            diff_report.append("- 'Who we are not the right fit for' cards differ from Frame 9.")
        elif num == 10:
            diff_report.append("- Section B, C, D, E, F body copy, subsections, callouts, and partner criteria differ from Frame 10.")
        elif num == 11:
            diff_report.append("- Featured article excerpt, 6 article card excerpts, and newsletter copy differ from Frame 11.")
        elif num == 12:
            diff_report.append("- Full article body text across 4 sections differs from Frame 12 exact text.")
        elif num == 13:
            diff_report.append("- 'Why we started' paragraphs, partner bios, office info differ from Frame 13.")
        elif num == 14:
            diff_report.append("- Six questions and options in HTML differ from Frame 14 exact options.")
        elif num == 15:
            diff_report.append("- H1 was set to 'Book your Sourcing Diagnostic' instead of 'Capability and capacity'.")
            diff_report.append("- Step 3 questions and options did not match Frame 15 exact questions.")
        elif num == 16:
            diff_report.append("- H1 was set to 'Scoping call requested' instead of 'Thank you, we have your request'.")
            diff_report.append("- Subhead / body text did not have default 'Rohit, we will call you within one working day to arrange a 30-minute scoping call.'")
            diff_report.append("- Reference card and email did not match 'SW-2026-0142' and 'rohit@malhotrafurnishings.in'.")
            diff_report.append("- 'What happens next', 'Helpful to have on hand', and 'While you wait' sections differed from Frame 16.")
        elif num == 17:
            diff_report.append("- H1 was set to 'Privacy Policy' instead of 'Privacy policy'.")
            diff_report.append("- Subhead was 'Effective 1 January 2024' instead of 'Last updated 1 October 2026'.")
            diff_report.append("- Seven sections used generic legal template copy rather than the exact paragraphs in Frame 17.")

        diff_report.append("\n---\n")

    diff_report.append("## Layout issues\n")
    diff_report.append("(To be populated during Task 5 screenshot inspection across 1440px desktop and 390px mobile viewports.)\n")

    with open(os.path.join(EXTRACT_DIR, "COPY_DIFF.md"), "w", encoding="utf-8") as out:
        out.write("\n".join(diff_report))

    print(f"Wrote {os.path.join(EXTRACT_DIR, 'COPY_DIFF.md')}")

if __name__ == "__main__":
    analyze_diffs()
