"""Home, About, Advisory."""
from theme import mark
from flywheel import build as _flywheel

_FW_JS = """<script>
(function(){
  var m=document.getElementById('fwm'); if(!m) return;
  var c=m.querySelector('.fw-close'); if(!c) return;
  var triggers=Array.prototype.slice.call(document.querySelectorAll('[data-fw]'));
  var opener=null, previousOverflow='';
  function expanded(v){ triggers.forEach(function(b){b.setAttribute('aria-expanded',String(v));}); }
  function open(e){ if(!m.hidden) return; opener=e.currentTarget; previousOverflow=document.body.style.overflow; m.hidden=false; document.body.style.overflow='hidden'; expanded(true); c.focus(); }
  function shut(){ if(m.hidden) return; m.hidden=true; document.body.style.overflow=previousOverflow; expanded(false); if(opener) opener.focus(); opener=null; }
  triggers.forEach(function(b){b.addEventListener('click',open);});
  c.addEventListener('click',shut);
  m.addEventListener('click',function(e){ if(e.target===m) shut(); });
  document.addEventListener('keydown',function(e){
    if(m.hidden) return;
    if(e.key==='Escape'){e.preventDefault();shut();}
    else if(e.key==='Tab'){e.preventDefault();c.focus();}
  });
})();
</script>"""


def more(label, inner):
    return (f'<details class="more"><summary>'
            f'<span class="pm"><span>+</span></span>'
            f'<span class="lbl-o">{label}</span><span class="lbl-c">Close</span></summary>'
            f'<div class="inner">{inner}</div></details>')




# --- hoisted disclosure blocks (py3.11: no nested same-quote f-strings) ---
_M1 = more("More on the holding-company model", """
        <p>The company provides the institutional foundation through which new ventures are originated, existing businesses are supported, intellectual property is developed, and capital is allocated. It holds investments and ownership interests, participates in transactions and capital formation, and sponsors its operating divisions.</p>
        <p>Our work is guided by a simple principle: <b>the strongest companies are designed as coherent systems before they are scaled.</b> That means aligning the opportunity, product, operating model, technology, governance, economics, leadership, and capital strategy from the beginning.</p>
        <p>Bailiwick Ventures is not defined by a single industry or product. It invests behind durable theses, experienced operators, differentiated technologies, and business models capable of creating measurable enterprise value.</p>""")

_M2 = more("More on where we look", """
        <p>We are especially interested in enterprise technology, artificial intelligence, restaurant and hospitality technology, food and consumer markets, finance, operational infrastructure, and businesses undergoing technology-enabled transformation.</p>
        <p>We do not invest simply because a category is fashionable. We look for situations where a thoughtful change in architecture can materially alter enterprise value — and where active ownership creates value beyond capital alone.</p>""")

_M3 = more("More on the work", """
        <p>That range has given him a practical understanding of how ideas move through the full enterprise lifecycle: insight, strategy, product, operations, economics, capital, execution, value.</p>
        <p>His work is grounded in the belief that complex problems cannot be solved by optimizing one business function in isolation. Technology must align with the operating model. The operating model must support the customer promise. The economics must support the product. Capital must fund measurable value-creation milestones. Governance must be designed into the system. And the company narrative must accurately explain what the enterprise can prove and deliver.</p>
        <p>Michael is also the creator of the Certified Intelligence framework and the author of <i>The Certified Enterprise</i>, and is the founder of FohBoh.ai — the first major commercial implementation of that work.</p>""")

_M4 = more("More on the discipline", """
      <p>Most specialists work within one layer of a business. A strategist defines the market opportunity. A product leader shapes the offering. A systems architect designs the technology. A CFO builds the financial structure. An investment banker considers valuation and capital. An operator creates the processes required to execute.</p>
      <p>An Enterprise Venture Architect connects all of them. The work begins with a consequential problem and a clear thesis, then translates that thesis into a category, business model, operating system, technology platform, governance framework, commercial strategy, and credible path to capital. The result is not simply a company with a product — it is an enterprise designed as an integrated system.</p>
      <p><b>The distinction.</b> A systems architect designs the technical structure that lets complex systems function. An enterprise systems architect aligns technology, data, applications, and business processes across an organization. An Enterprise Venture Architect operates one level above and across both: systems architecture helps the technology work; enterprise venture architecture helps the entire company work.</p>""")


HERO_MOTIF = """<svg class="hero-motif" viewBox="0 0 400 300" fill="none" aria-hidden="true">
  <g stroke="#12304F" stroke-width="1.6" stroke-linecap="round">
    <path d="M28 268 L96 224 M96 224 L152 252 M96 224 L182 168 M182 168 L248 196
             M182 168 L256 108 M248 196 L330 138 M256 108 L330 138 M256 108 L302 32
             M330 138 L360 56 M360 56 L302 32 M96 224 L112 142 M112 142 L58 92
             M112 142 L182 168"/>
  </g>
  <g fill="#12304F">
    <circle cx="28" cy="268" r="5"/><circle cx="96" cy="224" r="7"/>
    <circle cx="152" cy="252" r="4.5"/><circle cx="182" cy="168" r="7"/>
    <circle cx="248" cy="196" r="5"/><circle cx="256" cy="108" r="7"/>
    <circle cx="330" cy="138" r="5.5"/><circle cx="112" cy="142" r="5"/>
    <circle cx="58" cy="92" r="4.5"/><circle cx="360" cy="56" r="5"/>
    <circle cx="302" cy="32" r="10"/>
  </g>
</svg>"""




STAGES = [
    ("01", "BV pre-seed", "Bailiwick Ventures supplies the initial capital."),
    ("02", "Studio", "Bailiwick Venture Studio architects and validates the venture."),
    ("03", "Vibe builds", "BailiwickVibe engineers and develops the MVP."),
    ("04", "MVP ready", "The product and its supporting evidence are ready to evaluate."),
    ("05", "Seed round", "Project investing begins. Outside investors join the selected venture."),
    ("06", "GTM", "Seed capital funds commercialization, market entry, and early scale."),
]


def _stages():
    cells = "".join(
        f'<div class="stg{" out" if n in ("05", "06") else ""}" style="--i:{i}">'
        f'<span class="n">Stage {n}</span><h3>{h}</h3><p>{d}</p></div>'
        for i, (n, h, d) in enumerate(STAGES, 1))
    return f"""<div class="stages">
      {cells}
      <div class="band bv"><span>Funded by Bailiwick Ventures</span></div>
      <div class="band inv"><span>Outside project investing</span></div>
      <div class="band ceo"><span>CEO recruitment and transition &mdash; before or after Seed</span></div>
    </div>"""


def home(portrait):
    return f"""
<section class="hero" aria-labelledby="h-top">
  {HERO_MOTIF}
  <div class="shell hero-in">
    <p class="eyebrow">Bailiwick Ventures, Inc.</p>
    <h1 id="h-top">We build, own, and advise businesses at inflection points.</h1>
    <p class="lede">Bailiwick Ventures is a privately held investment and operating company led by Michael&nbsp;L.&nbsp;Atkinson. We commit capital and operating experience to developing ventures, building businesses, and working with aligned investors and strategic partners.</p>
    <div class="btns">
      <a class="btn btn-p" href="contact.html">Start a Conversation <span class="arrow" aria-hidden="true">→</span></a>
      <a class="btn btn-s" href="portfolio.html">Explore Our Ventures <span class="arrow" aria-hidden="true">→</span></a>
    </div>
  </div>
</section>


<section class="bord on-warm" aria-labelledby="h-advisory">
  <div class="shell">
    <p class="eyebrow">Bailiwick Ventures | Advisory</p>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,390px),1fr));gap:clamp(25px,4vw,62px);align-items:center">
      <div>
        <p class="small" style="color:var(--steel);font-weight:600;margin:0 0 10px">Governed Enterprise AI Transformation</p>
        <h2 id="h-advisory" style="font-size:clamp(34px,4vw,51px);max-width:16ch">Make AI an operating advantage.</h2>
        <p class="lede" style="margin-top:22px">Executive advisory for restaurant and hospitality enterprises. We connect AI investment to financial and operational performance with trusted intelligence and accountable governance.</p>
        <a class="btn btn-p" href="advisory.html">Explore Bailiwick advisory <span class="arrow" aria-hidden="true">→</span></a>
      </div>
      <a href="advisory.html" aria-label="Explore Governed Enterprise AI Transformation advisory"><img src="assets/advisory-hero.webp" width="1672" height="941" loading="lazy" decoding="async" alt="Illustrative meeting of business and restaurant professionals in a restaurant setting" style="display:block;aspect-ratio:16/10;object-fit:cover;object-position:82% center;width:100%;height:auto;border-radius:3px"></a>
    </div>
  </div>
</section>

<section class="bord" aria-labelledby="h-build">
  <div class="shell">
    <p class="eyebrow">How we build</p>
    <h2 id="h-build" style="max-width:24ch">We fund the early work. Investors join after the MVP.</h2>
    <p class="lede" style="margin-top:20px;margin-bottom:clamp(30px,3.6vw,44px)">Bailiwick funds the early work, develops the venture through its Studio and engineering division, and invites outside investors to participate after the MVP is complete.</p>
    {_stages()}
    <div class="stage-notes">
      <p><b>Outside investors participate in the selected venture</b>, under that venture&rsquo;s own structure and terms, beginning at Stage&nbsp;5.</p>
      <p><b>That participation does not grant ownership</b> in Bailiwick Ventures or its operating divisions.</p>
    </div>
    <a class="tlink" href="overview.html">The full venture model: Company &amp; Investor Overview <span class="arrow" aria-hidden="true">→</span></a>
  </div>
</section>


<section class="bord on-ink" id="collaborate-with-bailiwick" aria-labelledby="h-partners">
  <div class="shell split">
    <div>
      <p class="eyebrow">Independent expertise &middot; Common purpose</p>
      <h2 id="h-partners" style="font-size:clamp(36px,4.5vw,58px);max-width:15ch">Collaborate with Bailiwick.</h2>
    </div>
    <div>
      <p class="lede">We believe the future of enterprise transformation belongs to small, multidisciplinary teams of exceptional independent practitioners. Bailiwick is developing a network of people who combine industry expertise, entrepreneurial judgment and AI-enabled execution. Together, we can help enterprises transform and build new businesses with confidence.</p>
      <div class="btns">
        <a class="btn btn-light" href="business-thesis.html#partner-fit">Express interest in becoming a Bailiwick Partner <span class="arrow" aria-hidden="true">→</span></a>
      </div>
      <p style="margin-top:18px;margin-bottom:10px"><a class="tlink" href="business-thesis.html">Read our Business Thesis <span class="arrow" aria-hidden="true">→</span></a></p>
      <p class="small" style="margin:0;color:#b9c9d7">An expression of interest, not a promise of work or an established partner program.</p>
    </div>
  </div>
</section>

<section class="on-warm bord" aria-labelledby="h-ventures">
  <div class="shell">
    <div style="display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap;margin-bottom:clamp(24px,3vw,36px)">
      <div>
        <p class="eyebrow">Selected ventures</p>
        <h2 id="h-ventures">FohBoh.ai</h2>
      </div>
      <a class="tlink" href="portfolio.html">The full portfolio <span class="arrow" aria-hidden="true">→</span></a>
    </div>
    <div class="split">
      <div>
        <p class="lede" style="margin-bottom:24px">FohBoh.ai is developing certification infrastructure that checks business data against evidence and governing rules, with restaurant operations as its first configured sector.</p>
        <p class="body">Its first modules address fees and costs restaurants pay every day:</p>
        <dl class="mods">
          <div><dt>M01 &middot; Merchant processing</dt><dd>Reconciles processing charges, settlements, and deposits against agreements and records.</dd></div>
          <div><dt>M02 &middot; Delivery marketplace fees</dt><dd>Checks marketplace charges against the applicable agreements and transaction evidence.</dd></div>
          <div><dt>M04 &middot; Supply chain and supplier invoices</dt><dd>Checks purchasing, invoice, receiving, payment, and credit evidence.</dd></div>
        </dl>
        <p class="body" style="margin-top:24px;margin-bottom:0">Each module runs on MGE, the Metrics Governance Engine. MGE is deterministic: the same records and rules always produce the same result, with no AI inference in the check. Countersign extends the same discipline to AI agents, approving or denying an agent&rsquo;s proposed action before it executes.</p>
      </div>
      <aside class="opp" aria-label="FohBoh.ai status and next steps">
        <p class="eyebrow" style="margin-bottom:14px">Product status</p>
        <dl class="status">
          <div><dt>MGE Certified Intelligence</dt><dd>In production</dd></div>
          <div><dt>Sentry</dt><dd>Production-ready</dd></div>
          <div><dt>Countersign</dt><dd>In development; not yet available</dd></div>
        </dl>
        <hr class="rule" style="margin:22px 0">
        <a class="btn btn-p" href="portfolio.html#fohboh">View FohBoh.ai in the portfolio <span class="arrow" aria-hidden="true">→</span></a>
        <div class="opp-links"><a class="tlink" href="https://fohboh.ai" target="_blank" rel="noopener">Learn about FohBoh.ai</a></div>
      </aside>
    </div>
  </div>
</section>

<section class="bord" aria-labelledby="h-michael">
  <div class="shell portrait-row">
    <div class="portrait"><img src="{portrait}" alt="Michael L. Atkinson" width="900" height="900" loading="lazy"></div>
    <div>
      <p class="eyebrow">Founder and Chief Executive Officer</p>
      <h2 id="h-michael">Michael L. Atkinson</h2>
      <p class="body" style="margin-top:22px">Michael brings experience across business operations, CFO leadership, investment banking, investing, software and systems architecture, and commercialization. He has owned and operated restaurants, served as CFO of restaurant companies, completed more than 200 transactions and assignments as an investment banker, and founded technology companies including FohBoh.ai.</p>
      <p class="body">Through Bailiwick Ventures, he connects that experience to the work of designing, funding, and developing businesses. He is the author of <i>The Certified Enterprise</i>.</p>
      <div class="btns" style="margin-top:22px">
        <a class="btn btn-s" href="about.html">About Michael and Bailiwick <span class="arrow" aria-hidden="true">→</span></a>
      </div>
    </div>
  </div>
</section>

<section class="on-ink" aria-labelledby="h-talk">
  <div class="shell talk">
    <div>
      <p class="eyebrow">Start a conversation</p>
      <h2 id="h-talk">Let&rsquo;s explore where our interests align.</h2>
      <p class="lede" style="margin-top:20px">Connect with Michael to discuss a venture, investment relationship, or strategic partnership.</p>
      <p class="body" style="margin-bottom:0">Introductions from investors, fellow principals, wealth managers, and professional advisers are welcome.</p>
    </div>
    <div><a class="btn btn-light" href="contact.html">Start a Conversation <span class="arrow" aria-hidden="true">→</span></a></div>
  </div>
</section>
"""


ORG_SVG = """
<svg class="org" viewBox="0 0 1000 415" role="img" aria-label="Bailiwick organizational structure: Michael L. Atkinson, Founder and CEO; Bailiwick Ventures, Inc. parent, with Advisory, Venture Studio, and BailiwickVibe as operating divisions and FohBoh.ai as a separate studio-born portfolio asset. MichaelAtkinson.me is a personal authority platform.">
  <defs><style>
    .orgbox{fill:#FFFDF9;stroke:#12304F;stroke-width:1.5}
    .orgline{stroke:#12304F;stroke-width:1.3;fill:none}
    .orgdash{stroke:#6B8AA6;stroke-width:1.2;stroke-dasharray:5 4;fill:none}
    .orgtitle{font:600 16px var(--sans);fill:#14181D}
    .orgsub{font:500 12px var(--sans);fill:#4A5560}
  </style></defs>
  <rect x="360" y="9" width="280" height="56" rx="3" fill="#12304F"/>
  <text x="500" y="32" text-anchor="middle" font-size="16" font-weight="600" fill="#FFFDF9">Michael L. Atkinson</text>
  <text x="500" y="50" text-anchor="middle" font-size="12" fill="#D9E1E9">Founder &amp; CEO</text>
  <path class="orgdash" d="M360 37 H147 V105"/>
  <path class="orgline" d="M500 65 V105"/>
  <rect x="15" y="105" width="264" height="60" rx="3" fill="#FFFDF9" stroke="#6B8AA6" stroke-dasharray="5 4"/>
  <text class="orgtitle" x="147" y="129" text-anchor="middle">MichaelAtkinson.me</text>
  <text class="orgsub" x="147" y="148" text-anchor="middle">Executive authority platform</text>
  <rect class="orgbox" x="330" y="105" width="340" height="65" rx="3"/>
  <text class="orgtitle" x="500" y="132" text-anchor="middle">Bailiwick Ventures, Inc.</text>
  <text class="orgsub" x="500" y="151" text-anchor="middle">Parent investment &amp; operating company</text>
  <path class="orgline" d="M500 170 V215 M130 215 H630 M130 215 V248 M380 215 V248 M630 215 V248"/>
  <path class="orgdash" d="M670 138 H880 V248"/>
  <rect class="orgbox" x="15" y="248" width="230" height="123" rx="3"/><rect x="15" y="248" width="230" height="4" fill="#12304F"/>
  <text class="orgtitle" x="130" y="279" text-anchor="middle">Advisory</text><text class="orgsub" x="130" y="298" text-anchor="middle">Operating division</text>
  <text class="orgsub" x="130" y="329" text-anchor="middle">Governed enterprise AI</text><text class="orgsub" x="130" y="347" text-anchor="middle">transformation</text>
  <rect class="orgbox" x="265" y="248" width="230" height="123" rx="3"/><rect x="265" y="248" width="230" height="4" fill="#1F5FD0"/>
  <text class="orgtitle" x="380" y="279" text-anchor="middle">Venture Studio</text><text class="orgsub" x="380" y="298" text-anchor="middle">Operating division</text>
  <text class="orgsub" x="380" y="329" text-anchor="middle">Venture architecture</text><text class="orgsub" x="380" y="347" text-anchor="middle">and validation</text>
  <rect class="orgbox" x="515" y="248" width="230" height="123" rx="3"/><rect x="515" y="248" width="230" height="4" fill="#E2551F"/>
  <text class="orgtitle" x="630" y="279" text-anchor="middle">BailiwickVibe</text><text class="orgsub" x="630" y="298" text-anchor="middle">Operating division</text>
  <text class="orgsub" x="630" y="329" text-anchor="middle">Production engineering</text><text class="orgsub" x="630" y="347" text-anchor="middle">and market entry</text>
  <rect x="765" y="248" width="230" height="123" rx="3" fill="#FFFDF9" stroke="#A8763E" stroke-width="1.5" stroke-dasharray="5 4"/><rect x="765" y="248" width="230" height="4" fill="#A8763E"/>
  <text class="orgtitle" x="880" y="279" text-anchor="middle">FohBoh.ai</text><text class="orgsub" x="880" y="298" text-anchor="middle">Studio-born portfolio asset</text>
  <text class="orgsub" x="880" y="329" text-anchor="middle">Certified intelligence</text><text class="orgsub" x="880" y="347" text-anchor="middle">infrastructure</text>
  <text class="orgsub" x="500" y="403" text-anchor="middle" font-style="italic">Operating divisions and portfolio assets are distinct.</text>
</svg>
"""


def about(portrait):
    _FLYWHEEL = _flywheel()
    _FLYWHEEL_LG = _flywheel("fwx")
    return f"""
<div class="hero">
  <div class="shell hero-in" style="padding-bottom:clamp(36px,4vw,60px)">
    <p class="eyebrow">About</p>
    <h1>A long-term platform for venture creation and ownership.</h1>
    <p class="lede">Bailiwick Ventures, Inc. is Michael L. Atkinson's privately held investment and operating company. Michael serves as Founder and Chief Executive Officer, directing the company's strategy, investments, operating divisions, and venture-development priorities.</p>
  </div>
</div>

<section class="tight bord" id="intro-video" aria-labelledby="intro-video-h">
  <div class="shell">
    <p class="eyebrow">Introduction</p>
    <h2 id="intro-video-h" style="margin-bottom:clamp(24px,3vw,36px)">The Bailiwick Ventures Video</h2>
    <div style="border:1px solid var(--line);border-radius:3px;background:var(--navy-deep);overflow:hidden">
      <video controls preload="metadata" playsinline poster="assets/architecting-the-transferable-venture-poster.jpg" aria-label="Architecting the Transferable Venture Asset" style="display:block;width:100%;height:auto;aspect-ratio:16/9;background:var(--navy-deep)">
        <source src="assets/architecting-the-transferable-venture.mp4" type="video/mp4">
        <track kind="captions" src="assets/architecting-the-transferable-venture-en.vtt" srclang="en" label="English">
        <a href="assets/architecting-the-transferable-venture.mp4">Download the Bailiwick Ventures video</a>
      </video>
    </div>
  </div>
</section>

<section class="on-warm">
  <div class="shell split">
    <div>
      <p class="eyebrow">Approach</p>
      <h2>Architecture before acceleration.</h2>
    </div>
    <div>
      <p class="lede" style="margin-bottom:26px">Bailiwick Ventures reflects a multidisciplinary career across operations, finance, investment banking, investing, enterprise technology, software design, commercialization, and company building. That experience shapes how the company works.</p>
      <ul class="crit">
        <li><b>Architecture before acceleration.</b> Design the system before you scale it.</li>
        <li><b>Evidence before investment.</b> Fund what has been demonstrated, not what has been asserted.</li>
        <li><b>Economics before scale.</b> Unit economics decide whether growth creates or destroys value.</li>
        <li><b>Governance before complexity.</b> Controls are cheaper to design in than to retrofit.</li>
        <li><b>Commercial validation before institutional expansion.</b> Customers first, headcount second.</li>
        <li><b>Active ownership rather than passive participation.</b> Judgment is part of the capital.</li>
      </ul>
      <p style="margin:22px 0 0"><a class="tlink" href="business-thesis.html">Read our Business Thesis <span class="arrow" aria-hidden="true">→</span></a></p>
    </div>
  </div>
</section>

<section class="bord">
  <div class="shell">
    <p class="eyebrow">The structure</p>
    <h2 style="max-width:26ch">One parent company. Three operating divisions. Clear boundaries.</h2>
    <p class="body" style="margin-top:20px;margin-bottom:clamp(32px,4vw,48px)">Bailiwick Ventures supports companies throughout their development while preserving clear distinctions between investment, enterprise advisory, venture creation, and product engineering.</p>
    <div style="border:1px solid var(--line);border-radius:3px;background:var(--warm);padding:clamp(20px,3vw,40px)">
      {ORG_SVG}
    </div>
    <div class="grid g3" style="margin-top:clamp(26px,3vw,38px)">
      <div>
        <h4 style="margin-bottom:10px">Bailiwick Ventures, Inc.</h4>
        <p class="small">The parent investment and operating company. It holds investments and ownership interests, develops and supports new ventures, participates in transactions and capital formation, owns intellectual property, and sponsors its operating divisions.</p>
      </div>
      <div>
        <h4 style="margin-bottom:10px">Bailiwick Venture Studio</h4>
        <p class="small">A wholly owned operating division, not a separate legal entity. The Studio applies Enterprise Venture Architecture to the development, validation, commercialization, and funding of new ventures.</p>
      </div>
      <div>
        <h4 style="margin-bottom:10px">BailiwickVibe</h4>
        <p class="small">A wholly owned operating division carrying validated products through production engineering, enterprise readiness, market entry, and early scale. <a class="tlink" href="https://bailiwickvibe.com" target="_blank" rel="noopener">bailiwickvibe.com ↗</a></p>
      </div>
    </div>
    <div class="grid g3" style="margin-top:clamp(20px,2.4vw,28px)">
      <div>
        <h4 style="margin-bottom:10px">MichaelAtkinson.me</h4>
        <p class="small">Michael’s personal authority platform for writing, speaking and executive thought leadership. <a class="tlink" href="https://michaelatkinson.me" target="_blank" rel="noopener">michaelatkinson.me ↗</a></p>
      </div>
      <div>
        <h4 style="margin-bottom:10px">FohBoh.ai</h4>
        <p class="small">The Studio-born portfolio asset commercializing certified intelligence for the restaurant industry. <a class="tlink" href="https://fohboh.ai" target="_blank" rel="noopener">fohboh.ai ↗</a></p>
      </div>
      <div>
        <h4 style="margin-bottom:10px">Bailiwick Ventures Advisory</h4>
        <p class="small">The advisory division: governed enterprise AI transformation for restaurant and hospitality enterprises, executives and private equity. <a class="tlink" href="advisory.html">Advisory</a></p>
      </div>
    </div>
  </div>
</section>

<section class="on-ink">
  <div class="shell portrait-row flip">
    <div>
      <p class="eyebrow">Michael L. Atkinson</p>
      <h2>A career built across the systems that make enterprises work.</h2>
      <p class="body" style="margin-top:22px">Michael's career does not fit neatly into one conventional category. He has operated businesses, managed finance, advised transactions, invested capital, designed software, created ventures, developed enterprise frameworks, and built companies.</p>
      {_M3}
      <div class="btns" style="margin-top:26px">
        <a class="btn btn-g" href="advisory.html">Strategic Advisory <span class="arrow">→</span></a>
        <a class="btn btn-g" href="contact.html">Start a Conversation <span class="arrow">→</span></a>
      </div>
    </div>
    <div class="portrait" style="border-color:#274259;margin-left:auto"><img src="{portrait}" alt="Michael L. Atkinson" width="900" height="900" loading="lazy"></div>
  </div>
</section>

<style>
.phases.p5{{grid-template-columns:repeat(5,minmax(0,1fr))}}
@media(max-width:1080px){{.phases.p5{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media(max-width:620px){{.phases.p5{{grid-template-columns:1fr}}}}
.fw-close:focus-visible{{outline:2px solid var(--bronze-lt);outline-offset:4px}}
.fw-tap:focus-visible{{outline:2px solid var(--bronze-lt);outline-offset:4px}}
</style>
<section class="on-ink">
  <div class="shell">
    <p class="eyebrow">How it compounds</p>
    <div class="split" style="margin-bottom:clamp(30px,3.6vw,44px)">
      <div>
        <h2 style="max-width:20ch">Bailiwick is a flywheel, not just a firm.</h2>
      </div>
      <div>
        <p class="body" style="margin-bottom:14px">Advisory identifies the opportunity and brings governed transformation into focus. The Studio architects and validates where a new venture is the right path; Vibe builds validated solutions for production. They operate within a client enterprise or a portfolio company; proven methods, lessons and capabilities can inform the next opportunity.</p>
        <p class="body" style="margin-bottom:0"><b>Every turn is an opportunity to strengthen the next one.</b> We compound what earns its place through evidence, not headcount. Each engagement has a distinct scope and need not pass through every stage.</p>
      </div>
    </div>

    <div class="fwbox">
      <button class="fw-trigger" type="button" data-fw aria-haspopup="dialog" aria-controls="fwm" aria-expanded="false" aria-label="Expand the five-stage flywheel diagram to full screen">
        {_FLYWHEEL}
        <span class="fw-hint">Expand <svg width="11" height="11" viewBox="0 0 11 11" fill="none" aria-hidden="true"><path d="M4 1H1v3M7 10h3V7" stroke="#8195A6" stroke-width="1.4" stroke-linecap="round"/><path d="M1 10L10 1" stroke="#8195A6" stroke-width="1.4" stroke-linecap="round" opacity=".55"/></svg></span>
      </button>
      <button class="fw-tap" type="button" data-fw aria-haspopup="dialog" aria-controls="fwm" aria-expanded="false">View the flywheel <span class="arrow">&rarr;</span></button>
    </div>

    <div class="fw-modal" id="fwm" role="dialog" aria-modal="true" aria-label="Bailiwick five-stage flywheel" hidden>
      <button class="fw-close" type="button" aria-label="Close the flywheel">&times;</button>
      <div class="fw-stage">{_FLYWHEEL_LG}</div>
    </div>

    <details class="reveal" style="margin-top:clamp(26px,3.2vw,40px)">
      <summary>
        <span class="rl">The five turns, in detail</span>
        <span class="rn">What happens at each stage, and who does it</span>
        <span class="chev"><svg width="12" height="8" viewBox="0 0 12 8" fill="none" aria-hidden="true"><path d="M1 1.5L6 6.5L11 1.5" stroke="#AEBDCA" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
      </summary>
      <div class="rbody">
        <div class="phases p5">
          <div class="phase">
            <div class="pn">01</div>
            <h4>Advise</h4>
            <p>Advisory identifies the opportunity, tests AI readiness and guides governed enterprise transformation and accountable decisions.</p>
          </div>
          <div class="phase">
            <div class="pn">02</div>
            <h4>Architect</h4>
            <p>Bailiwick Venture Studio architects and validates a new venture or business opportunity against a coherent thesis, economics and evidence.</p>
          </div>
          <div class="phase">
            <div class="pn">03</div>
            <h4>Build</h4>
            <p>BailiwickVibe engineers validated solutions for production: security, operational readiness, productization and market entry.</p>
          </div>
          <div class="phase">
            <div class="pn">04</div>
            <h4>Operate</h4>
            <p>Solutions are operated within the client enterprise or a portfolio company, with the appropriate ownership, decision rights and accountable operating teams.</p>
          </div>
          <div class="phase">
            <div class="pn">05</div>
            <h4>Compound</h4>
            <p>Proven methods, lessons and capabilities can inform the next opportunity. Reuse respects client confidentiality, contractual rights and agreed boundaries.</p>
          </div>
        </div>
      </div>
    </details>

    <p class="fine" style="margin-top:clamp(24px,2.8vw,34px);color:#8195A6;max-width:70ch">The three operating divisions have distinct mandates. Client engagements and portfolio investments remain separate; ownership and intellectual property rights are governed by the applicable agreements.</p>
  </div>
</section>

{_FW_JS}

<section class="bord on-warm tight" id="bailiwick-overview">
  <div class="shell" style="display:flex;justify-content:space-between;align-items:center;gap:20px 40px;flex-wrap:wrap">
    <div>
      <p class="eyebrow">Company &amp; Investor Overview</p>
      <h2 style="max-width:30ch;font-size:clamp(22px,2.4vw,28px)">How the venture model works, from pre-seed to market.</h2>
      <p class="body" style="margin:14px 0 0">Two public PDFs: the Bailiwick Ventures overview and the investment perspective on FohBoh.ai.</p>
    </div>
    <a class="btn btn-p" href="overview.html">View the overview <span class="arrow" aria-hidden="true">→</span></a>
  </div>
</section>

<section class="bord">
  <div class="shell">
    <p class="eyebrow">The team</p>
    <h2 style="max-width:26ch">The team works across three divisions.</h2>
    <p class="lede" style="margin-top:20px">Bailiwick Ventures carries no operating headcount, and that is a structural choice rather than a stage of growth. Capability is assembled around the scope: Advisory for executive transformation, the Studio for venture architecture, and BailiwickVibe for production engineering.</p>
    <p class="body" style="max-width:64ch;margin-bottom:clamp(30px,3.6vw,44px)">There is no bench to feed between engagements and no head office of generalists to carry. A venture gets people who have already shipped certified infrastructure in this industry, not a team hired for the occasion. <b>Advisory combines Michael’s executive judgment with a repeatable, AI-assisted delivery methodology.</b></p>
    <div class="grid g4">
      <div><h4 style="margin-bottom:10px">Build</h4><p class="body" style="font-size:14.4px">Engineers, AI agent developers, systems architects, and QA managers.</p></div>
      <div><h4 style="margin-bottom:10px">Intelligence</h4><p class="body" style="font-size:14.4px">Data and analytics specialists.</p></div>
      <div><h4 style="margin-bottom:10px">Product</h4><p class="body" style="font-size:14.4px">UI and UX designers, and project managers.</p></div>
      <div><h4 style="margin-bottom:10px">Market</h4><p class="body" style="font-size:14.4px">Go-to-market strategists, sales, and marketing.</p></div>
    </div>
    <div class="grid g2" style="margin-top:clamp(24px,3vw,34px)">
      <div class="card">
        <div class="kicker">Where the people sit</div>
        <h3 style="font-size:19px">Through the divisions and FohBoh.ai</h3>
        <p style="margin-bottom:0">Teams are drawn from <a class="tlink" href="studio.html">Bailiwick Venture Studio</a>, <a class="tlink" href="https://bailiwickvibe.com" target="_blank" rel="noopener">BailiwickVibe</a>, and <a class="tlink" href="https://fohboh.ai" target="_blank" rel="noopener">FohBoh.ai</a> — which means a venture gets people who have already shipped certified infrastructure, not a team hired for the occasion.</p>
      </div>
      <div class="card">
        <div class="kicker">Counsel</div>
        <h3 style="font-size:19px">Velawood</h3>
        <p style="margin-bottom:0">General counsel is provided through Velawood, a full-service law firm for startups and early-stage companies, based in Dallas, Texas. <a class="tlink" href="https://velawood.com" target="_blank" rel="noopener">velawood.com <span class="arrow">↗</span></a></p>
      </div>
    </div>
  </div>
</section>

<section class="bord on-warm">
  <div class="shell">
    <p class="eyebrow">What an Enterprise Venture Architect does</p>
    <h2 style="max-width:24ch">Most people build products. Some build companies.</h2>
    <p class="lede" style="margin-top:20px">Michael designs the frameworks from which companies can be built — integrating strategy, product, capital formation, governance, operating models, technology architecture, commercialization, and organizational design into a scalable enterprise.</p>
    {_M4}
  </div>
</section>
"""


def advisory():
    return """
<style>
.adv-hero{position:relative;isolation:isolate;background:#0c2138;color:#fff;overflow:hidden;min-height:560px;border:0}
.adv-hero-media{position:absolute;inset:0;z-index:-2;margin:0}
.adv-hero-media img{width:100%;height:100%;object-fit:cover;object-position:65% 47%}
.adv-hero-media figcaption{position:absolute;bottom:13px;right:22px;color:#fff;font-size:10px;letter-spacing:.08em;text-shadow:0 1px 3px #000}
.adv-hero:after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(9,24,39,.95) 0%,rgba(9,24,39,.91) 25%,rgba(9,24,39,.70) 40%,rgba(9,24,39,.28) 58%,rgba(9,24,39,0) 77%);pointer-events:none}
.adv-hero .hero-in{padding-top:clamp(60px,7.3vw,108px);padding-bottom:clamp(58px,6vw,95px)}
.adv-hero .adv-copy{max-width:550px}
.adv-hero .eyebrow{color:#f2c2a4;font-size:12px;margin-bottom:12px;letter-spacing:.17em}
.adv-specialty{color:#e9edf0;font-size:clamp(15px,1.2vw,18px);font-weight:500;margin-bottom:19px;line-height:1.4}
.adv-hero h1{color:#fffdf9;font-size:clamp(46px,5.3vw,76px);max-width:13ch;line-height:1.02;font-weight:400}
.adv-hero .lede{color:#f2f4f6;font-size:clamp(16px,1.36vw,19px);line-height:1.55;max-width:46ch;margin:23px 0 14px}
.adv-hero .hero-proof{font-size:14px;color:#dce4ec;line-height:1.52;max-width:44ch;margin-bottom:0}
.adv-hero .btns{margin-top:26px;gap:12px}
.adv-hero .btn-ghost{color:#fff;background:transparent;border:1px solid #dbe3ec}
.adv-hero .btn-ghost:hover{background:rgba(255,255,255,.13)}
.adv-hero .btn-light{background:#fffdf9;color:#12304f;border-color:#fffdf9}
.adv-hero .btn-light:hover{background:#e9e0d1;color:#12304f}
.adv-hero .btn:focus-visible{outline-color:#fff}
.adv-principle{max-width:830px;margin:34px auto 0;background:#0c2138;padding:clamp(24px,3vw,38px);border-left:4px solid var(--signal);color:#fffdf9}
.adv-principle p{margin:0;color:#fffdf9;font-size:clamp(17px,1.8vw,24px);line-height:1.4;font-family:var(--serif)}
.adv-steps{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line);margin-top:clamp(26px,3vw,44px)}
.adv-step{background:var(--warm);padding:clamp(18px,2vw,29px);min-width:0}
.adv-step .number{display:block;color:var(--signal);font-weight:600;font-size:13px;letter-spacing:.15em;margin-bottom:16px}
.adv-step h3{font-size:clamp(19px,1.8vw,23px);margin-bottom:12px}
.adv-step p{margin:0;line-height:1.55;font-size:14.5px;color:var(--body)}
.adv-services .card{border-top:3px solid var(--navy);padding:clamp(23px,3vw,36px)}
.adv-services .card .kicker{color:var(--steel)}
.adv-services .card p{font-size:15.5px;line-height:1.65;margin:0}
@media(max-width:1050px){.adv-steps{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:760px){.adv-hero{min-height:0}.adv-hero:after{display:none}.adv-hero-media{position:relative;inset:auto;z-index:0;aspect-ratio:16/9;max-height:310px}.adv-hero-media img{object-position:73% center}.adv-hero .hero-in{padding-top:34px;padding-bottom:38px}.adv-hero h1{font-size:clamp(43px,10vw,57px)}.adv-hero .adv-copy{max-width:600px}.adv-steps{grid-template-columns:repeat(2,minmax(0,1fr))}.adv-hero-media figcaption{right:10px;bottom:7px}.adv-hero .btns{align-items:stretch;flex-direction:column}.adv-hero .btn{white-space:normal;line-height:1.35}}
@media(max-width:460px){.adv-steps{grid-template-columns:1fr}}
</style>

<section class="hero adv-hero" aria-labelledby="adv-heading">
  <figure class="adv-hero-media">
    <img src="assets/advisory-hero.webp" width="1672" height="941" alt="Illustrative scene of business and restaurant professionals reviewing information together in a restaurant workspace" fetchpriority="high" decoding="async">
  </figure>
  <div class="shell hero-in">
    <div class="adv-copy">
      <p class="eyebrow">BAILIWICK VENTURES | ADVISORY</p>
      <p class="adv-specialty">Governed Enterprise AI Transformation</p>
      <h1 id="adv-heading">Make AI an operating advantage.</h1>
      <p class="lede">We help CEOs, CFOs and boards turn artificial intelligence into measurable financial and operational performance, with the governance, accountability and trusted intelligence needed to scale it responsibly.</p>
      <p class="hero-proof">Built on decades of experience in restaurant operations, corporate finance, technology and enterprise architecture.</p>
      <div class="btns">
        <a class="btn btn-light" href="#services">Explore our advisory services <span class="arrow" aria-hidden="true">→</span></a>
        <a class="btn btn-ghost" href="contact.html?service=advisory#form">Discuss your AI strategy <span class="arrow" aria-hidden="true">→</span></a>
      </div>
    </div>
  </div>
</section>

<section class="bord on-warm" aria-labelledby="adv-business">
  <div class="shell split">
    <div>
      <p class="eyebrow">The mandate</p>
      <h2 id="adv-business">AI transformation is a business decision.</h2>
    </div>
    <div>
      <p class="lede">The technology is advancing faster than most enterprises can adapt. Yet deploying another AI tool will not fix fragmented systems, unreliable data, inefficient workflows or unclear accountability.</p>
      <p class="body">The question is not how much AI your company can adopt. It is where AI can materially improve the economics of the business, what must be true before it acts, and how leadership can prove the results.</p>
      <p class="body" style="margin-bottom:0">Bailiwick Ventures Advisory brings operating experience, financial discipline and a systems-level perspective to that challenge. We help leadership teams move from experimentation to a coordinated, governed transformation.</p>
    </div>
  </div>
</section>

<section class="bord" aria-labelledby="adv-method">
  <div class="shell">
    <p class="eyebrow">A methodology built for the real enterprise</p>
    <h2 id="adv-method">The Intelligent Restaurant Enterprise™</h2>
    <p class="lede" style="margin-top:20px">We begin with multi-unit restaurants and hospitality, connecting five essential disciplines to guide investment and execution.</p>
    <div class="adv-steps">
      <div class="adv-step"><span class="number">01</span><h3>Economics</h3><p>Identify opportunities for revenue growth, margin improvement and productivity.</p></div>
      <div class="adv-step"><span class="number">02</span><h3>Readiness</h3><p>Assess the data, technology, processes and people that determine whether AI can succeed.</p></div>
      <div class="adv-step"><span class="number">03</span><h3>Governance</h3><p>Establish trusted metrics, decision rights and controls before AI is given authority.</p></div>
      <div class="adv-step"><span class="number">04</span><h3>Execution</h3><p>Prioritize initiatives, assign ownership and create a practical implementation roadmap.</p></div>
      <div class="adv-step"><span class="number">05</span><h3>Measurement</h3><p>Evaluate performance against a defined baseline and scale what works.</p></div>
    </div>
    <div class="adv-principle"><p>The goal is a business that becomes more intelligent without becoming less accountable.</p></div>
  </div>
</section>

<section class="bord on-warm adv-services" id="services" aria-labelledby="adv-service-title">
  <div class="shell">
    <p class="eyebrow">How we help</p>
    <h2 id="adv-service-title">Clear decisions. Defined engagements.</h2>
    <p class="lede" style="margin-top:20px">Start with the business problem, not a technology stack. Leave with a ranked view of where to invest, what evidence would justify a pilot and who should own the decision.</p>
    <div class="grid g2" style="margin-top:clamp(26px,3vw,38px)">
      <div class="card"><div class="kicker">01 &middot; Assess</div><h3>Enterprise AI Readiness Assessment</h3><p>A focused evaluation of your current environment, financial opportunities, governance gaps and immediate priorities.</p></div>
      <div class="card"><div class="kicker">02 &middot; Architect</div><h3>Governed AI Transformation Blueprint</h3><p>A board-ready investment strategy, target architecture, prioritized use cases and actionable roadmap.</p></div>
      <div class="card"><div class="kicker">03 &middot; Lead</div><h3>Fractional Chief AI Officer</h3><p>Experienced executive leadership for organizations navigating AI transformation without immediately building a full-time AI leadership function. Engagements are selective and scoped to the mandate.</p></div>
      <div class="card"><div class="kicker">04 &middot; Scale</div><h3>Private Equity &amp; Portfolio Advisory</h3><p>Identify AI-driven value-creation opportunities across operating companies, grounded in their economics and readiness to execute.</p></div>
    </div>
    <div class="btns"><a class="btn btn-p" href="contact.html?service=advisory#form">Request an AI Readiness Assessment <span class="arrow" aria-hidden="true">→</span></a></div>
  </div>
</section>

<section class="on-ink bord" aria-labelledby="adv-experience">
  <div class="shell split">
    <div>
      <p class="eyebrow">The experience behind the methodology</p>
      <h2 id="adv-experience">Executive judgment. A repeatable method.</h2>
    </div>
    <div>
      <p class="lede">Michael L. Atkinson, founder of Bailiwick Ventures and author of <i>The Certified Enterprise</i>, brings more than four decades of restaurant industry experience as an operator, CFO, technology entrepreneur and venture architect.</p>
      <p class="body">He developed this practice to combine executive judgment with a repeatable, AI-assisted delivery methodology. Our objective is to equip organizations with capabilities they can sustain, not make them permanently dependent on an outside consultant.</p>
      <p class="body">We evaluate the merits of the opportunity and the client&rsquo;s existing systems first. Where a separately scoped technology implementation is appropriate, we explain the options and disclose any relevant interests.</p>
      <a class="tlink" href="about.html">About Michael and Bailiwick <span class="arrow" aria-hidden="true">→</span></a>
    </div>
  </div>
</section>

<section class="bord on-warm" aria-labelledby="adv-platform">
  <div class="shell">
    <p class="eyebrow">Where strategy meets execution</p>
    <h2 id="adv-platform" style="max-width:27ch">Three disciplines. Distinct engagements.</h2>
    <p class="body" style="margin-top:20px">Bailiwick connects advisory, venture architecture and production engineering without conflating them. Advisory is an executive service; a client implementation is a separately scoped engagement; an owned venture is an investment.</p>
    <div class="grid g3" style="margin-top:clamp(26px,3vw,38px)">
      <div class="card k-adv"><div class="swatch"></div><div class="kicker">Advisory</div><h3>Decide what matters.</h3><p>Governed AI transformation, readiness, executive leadership and measurable value.</p><a class="tlink" href="#services">Advisory services <span class="arrow">→</span></a></div>
      <div class="card k-studio"><div class="swatch"></div><div class="kicker">Venture Studio</div><h3>Architect the opportunity.</h3><p>Design and validate a venture with coherent economics, operating architecture and proof.</p><a class="tlink" href="studio.html">Explore the Studio <span class="arrow">→</span></a></div>
      <div class="card k-vibe"><div class="swatch"></div><div class="kicker">BailiwickVibe</div><h3>Engineer for production.</h3><p>Turn a defined scope and validated prototype into a product that can be operated.</p><a class="tlink" href="vibe.html">Explore BailiwickVibe <span class="arrow">→</span></a></div>
    </div>
    <p class="small" style="margin:24px 0 0">For separately scoped task-specific AI engineering, see <a class="tlink" href="applied-ai.html">Applied AI &amp; Agent Engineering</a>. See the <a class="tlink" href="portfolio.html">venture portfolio</a> separately.</p>
  </div>
</section>


<section class="bord" aria-labelledby="adv-partners">
  <div class="shell split">
    <div>
      <p class="eyebrow">Independent practitioners</p>
      <h2 id="adv-partners">Collaborate with Bailiwick.</h2>
    </div>
    <div><p class="body">We are developing a network that brings industry expertise, entrepreneurial judgment and AI-enabled execution together. If that approach resonates with how you think and work, explore our thesis and the questions that guide a potential fit.</p>
      <a class="tlink" href="business-thesis.html">Read our Business Thesis <span class="arrow" aria-hidden="true">→</span></a>
      <p style="margin:16px 0 0"><a class="btn btn-s" href="business-thesis.html#partner-fit">Express interest in becoming a Bailiwick Partner <span class="arrow" aria-hidden="true">→</span></a></p>
    </div>
  </div>
</section>

<section class="on-ink" aria-labelledby="adv-cta">
  <div class="shell talk">
    <div>
      <p class="eyebrow">Start with a consequential decision</p>
      <h2 id="adv-cta">Where could AI make the greatest financial or operational difference in your business?</h2>
      <p class="lede" style="margin-top:20px">Let&rsquo;s determine what is worth doing, what needs to be proven and how to move forward.</p>
      <p class="small">Begin with a written advisory inquiry. No payment or sensitive records are needed to contact us.</p>
    </div>
    <div><a class="btn btn-light" href="contact.html?service=advisory#form">Request an AI Readiness Assessment <span class="arrow" aria-hidden="true">→</span></a></div>
  </div>
</section>
"""
