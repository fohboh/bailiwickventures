import base64, os, sys, pathlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from theme import page
import pages_a as A
import pages_b as B
import pages_c as C
import pages_d as D
import pages_f as F
import pages_g as G
import pages_h as H
import pages_i as I

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
OUT.mkdir(exist_ok=True)

def datauri(p):
    return "data:image/jpeg;base64," + base64.b64encode((ROOT / p).read_bytes()).decode()

PORTRAIT = datauri("assets/michael-sm.jpg")
PORTRAIT_LG = datauri("assets/michael.jpg")

def datauri_webp(p):
    return "data:image/webp;base64," + base64.b64encode((ROOT / p).read_bytes()).decode()

BOOK_3D = datauri_webp("assets/book-3d.webp")

S = "Bailiwick Ventures, Inc."

PAGES = [
 ("index.html", f"{S} — AI Advisory · Architecture · Execution",
  "A privately held investment and operating company led by Michael L. Atkinson. We commit capital and operating experience to developing ventures, building businesses, and working with aligned investors and strategic partners.",
  "index.html", A.home(PORTRAIT_LG)),

 ("about.html", f"About — {S}",
  "Bailiwick Ventures is a long-term platform for venture creation and ownership: one parent company, three operating divisions, and clear boundaries between investment, advisory, venture creation, and product engineering.",
  "about.html", A.about(PORTRAIT_LG)),

 ("advisory.html", f"Governed Enterprise AI Transformation — {S}",
  "Bailiwick Ventures Advisory helps restaurant and hospitality executives connect responsible AI transformation to measurable financial and operational performance.",
  "advisory.html", A.advisory()),

 ("business-thesis.html", f"Business Thesis — {S}",
  "Bailiwick Ventures' approach to enterprise transformation, venture creation and independent-practitioner fit.",
  "business-thesis.html", I.business_thesis()),

 ("investing.html", f"Investing — {S}",
  "Bailiwick Ventures invests where architecture can change value: the conditions we look for, the sectors we follow, and the ways we participate.",
  "investing.html", B.investing()),

 ("portfolio.html", f"Portfolio & Holdings — {S}",
  "Operating companies, studio-developed ventures, strategic investments, and intellectual property owned or supported through Bailiwick Ventures.",
  "portfolio.html", B.portfolio()),

 ("studio.html", "Bailiwick Venture Studio — Venture Architecture & Development",
  "Bailiwick Venture Studio is the AI-native venture architecture division of Bailiwick Ventures: from consequential idea to usable proof of concept in 60 days or less.",
  "studio.html", B.studio()),

 ("vibe.html", "BailiwickVibe — Production Engineering & Market Entry",
  "BailiwickVibe takes validated prototypes and MVPs through the hard transition to production: engineering, security, scalability, productization, deployment, and go-to-market.",
  "vibe.html", B.vibe()),

 ("production-gate.html", "The Production Gate — BailiwickVibe",
  "Where the BailiwickVibe 8-Phase Venture Architecture stops being advice and becomes evidence: two certification gates — Readiness-Certified after the diagnostic, Traction-Certified after the first ninety days — with a sealed, reproducible record at each.",
  "vibe.html", G.production_gate()),

 ("plans.html", f"Plans &amp; Pricing — {S}",
  "Three pre-priced engagements — Blueprint, Buildout and Venture — and the paid Triage that begins all of them. Published scope, published price, published exclusions.",
  "plans.html", F.plans()),

 ("overview.html", f"Company &amp; Investor Overview — {S}",
  "Learn how Bailiwick builds ventures and see FohBoh.ai in its portfolio.",
  "overview.html", H.overview()),

 ("insights.html", f"Insights — {S}",
  "Writing on enterprise venture architecture, AI governance, operational intelligence, and the systems that decide whether a company can be trusted with its own data.",
  "insights.html", B.insights()),

 ("contact.html", f"Start a Conversation — {S}",
  "Tell us the situation. Advisory, investment and partnership, Bailiwick Venture Studio, BailiwickVibe, corporate development, speaking and media.",
  "contact.html", B.contact()),

 ("blog.html", f"Blog — {S}",
  "Working notes on trust, architecture, and building companies: shorter and more frequent than the Insights essays.",
  "blog.html", C.blog()),

 ("book.html", "The Certified Enterprise — Michael L. Atkinson",
  "The Certified Enterprise: Taming Data Anarchy in the AI Era. Artificial intelligence is only as reliable as the evidence it consumes. Now available on Amazon, Apple Books and TheCertifiedEnterprise.com.",
  "book.html", C.book(BOOK_3D)),

 ("privacy.html", f"Privacy Policy — {S}",
  "What Bailiwick Ventures collects, why, who else sees it, and how to have it removed. We do not sell your information.",
  "privacy.html", D.privacy()),

 ("404.html", f"Page not found — {S}",
  "That page is outside our bailiwick.",
  "404.html", D.notfound()),

 ("thanks.html", f"Thank you — {S}",
  "Your inquiry reached us.",
  "thanks.html", D.thanks()),
]

for fn, title, desc, active, body in PAGES:
    (OUT / fn).write_text(page(title, desc, active, body), encoding="utf-8")
    print(f"{fn:18} {len((OUT/fn).read_bytes())/1024:7.1f} KB")

print("\nwrote", len(PAGES), "pages to", OUT)
