# -*- coding: utf-8 -*-
"""Builds the static Actimvated Email site into the project root.
Run: python research/build_site.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://email.actimvated.com"
EMAIL = "tim@actimvated.com"
FORM_ENDPOINT = "https://formsubmit.co/a0cab489050dcaa62cee2667f428abb9"
UPDATED = "26 December 2026"

CHECK = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8.5l3.1 3L13 4.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARROW = '<span class="arrow" aria-hidden="true">→</span>'
MARK = "assets/img/actimvated-mark.webp?v=6"
TRUST_LOGOS = [
    dict(name="Leoshield", slug="leoshield", alt="Leoshield logo", w=244, h=96),
    dict(name="This Scent", slug="this-scent", alt="This Scent Fragrance logo", w=349, h=88),
    dict(name="Wrapama", slug="wrapama", alt="Wrapama logo", w=216, h=112),
    dict(name="Inkaara", slug="inkaara", alt="Inkaara logo", w=300, h=84),
    dict(name="Florists' Review", slug="florists-review", alt="Florists' Review logo", w=600, h=72),
    dict(name="Megan's Miracle", slug="megans-miracle", alt="Megan's Miracle logo", w=248, h=132),
    dict(name="OC Salsa", slug="oc-salsa", alt="OC Salsa logo", w=186, h=59),
    dict(name="Crash Acting", slug="crash-acting", alt="Crash Acting logo", w=490, h=100),
    dict(name="Resort Pathways", slug="resort-pathways", alt="Resort Pathways logo", w=424, h=80),
]

DESIGNS = [
    dict(slug="thisscent", brand="This Scent", type="Abandoned checkout · fragrance", h=4206, alt="This Scent abandoned checkout email for perfume 707 on a black background with a lit glass bottle."),
    dict(slug="begmann", brand="Begmann", type="Cart follow-up · atelier", h=4256, alt="Begmann cart follow-up email headed Ein kleines Dankeschön with a 10% offer in deep green and cream."),
    dict(slug="showerlabs", brand="Shower Labs", type="VIP launch · skincare", h=3961, alt="Shower Labs launch email with five skincare products and a Danish VIP early-access offer."),
    dict(slug="brevite", brand="Liquid I.V.", type="Welcome campaign · hydration", h=4225, alt="Liquid I.V. welcome email in bright blue showing a person pouring a hydration stick into a glass."),
    dict(slug="lumya", brand="Lumya", type="Final-hours reminder · beauty", h=2647, alt="Lumya final-hours email offering a free Anti-Cellulite Cream with a product jar and red free tag."),
    dict(slug="dare", brand="Whiskey Road Hat Co.", type="Campaign · western", h=4880, alt="Whiskey Road Hat Co. campaign email for The Country Club with two smiling women in caps."),
    dict(slug="shades", brand="The Pink Room", type="Seasonal campaign · hair", h=1953, alt="The Pink Room Shades of the Season email with tape-in hair extensions and a pink swoosh."),
    dict(slug="dreamydog", brand="Dreamydog", type="Educational campaign · pet", h=3812, alt="Dreamydog educational email asking which bed size is right for your dog, above a photo of a small dog."),
]
DESIGN_BY_SLUG = {d["slug"]: d for d in DESIGNS}


def design_src(slug):
    return f"assets/img/work-{slug}-full.webp?v=6"


def card_src(slug):
    return f"assets/img/work-{slug}-card.webp"


def hero_img(slug, index):
    d = DESIGN_BY_SLUG[slug]
    h600 = round(d["h"] * 600 / 720)
    base = f"assets/img/work-{slug}-hero-600.webp"
    srcset = f"assets/img/work-{slug}-hero-360.webp 360w, {base} 600w"
    sizes = "(min-width: 1920px) 320px, (min-width: 1100px) 26vw, (min-width: 700px) 31vw, 30vw"
    if index == 0:
        return (
            f'<img src="{base}" srcset="{srcset}" sizes="{sizes}" alt="" width="600" height="{h600}" '
            f'loading="eager" fetchpriority="low" decoding="async" draggable="false">'
        )
    placeholder = f"data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20viewBox='0%200%20600%20{h600}'/%3E"
    return (
        f'<img src="{placeholder}" data-hero-lazy data-src="{base}" data-srcset="{srcset}" data-sizes="{sizes}" '
        f'alt="" width="600" height="{h600}" loading="lazy" decoding="async" draggable="false">'
    )


def trust_band():
    def logos(dup=False):
        rows = []
        for logo in TRUST_LOGOS:
            alt = "" if dup else logo["alt"]
            rows.append(
                f'<li class="trust-logo trust-logo--{logo["slug"]}">'
                f'<img src="assets/img/logos/{logo["slug"]}.webp" alt="{alt}" width="{logo["w"]}" height="{logo["h"]}" '
                f'fetchpriority="low" decoding="async" draggable="false"></li>'
            )
        return "\n          ".join(rows)
    return f'''<section class="trust-band" aria-label="Trusted by brands">
  <div class="shell trust-band__inner">
    <div class="trust-band__head">
      <p class="trust-band__label">Trusted by</p>
      <button class="trust-toggle" type="button" data-trust-toggle aria-pressed="false" aria-label="Pause logo scrolling">
        <svg class="icon-pause" viewBox="0 0 12 12" aria-hidden="true"><rect x="2" y="1.5" width="3" height="9" rx="1" fill="currentColor"/><rect x="7" y="1.5" width="3" height="9" rx="1" fill="currentColor"/></svg>
        <svg class="icon-play" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.6v8.8a.6.6 0 0 0 .92.5l6.4-4.4a.6.6 0 0 0 0-1L3.92 1.1A.6.6 0 0 0 3 1.6z" fill="currentColor"/></svg>
      </button>
    </div>
    <div class="trust-marquee" data-trust-marquee>
      <div class="trust-track">
        <ul class="trust-group" role="list">
          {logos()}
        </ul>
        <ul class="trust-group" role="list" aria-hidden="true">
          {logos(True)}
        </ul>
      </div>
    </div>
  </div>
</section>'''


SMALL_STORE_ANSWER = "Then we size the work to your store. Smaller stores usually start with a Starter Build at $950 or Engine Lite at $1,250 a month. Stores with an in-house person often start with Advisory at $497 a month. Payment plans are available on Builds, and the Engine initial term is matched to your store, with a pause option instead of cancellation. If none of the options fit exactly, tell us your stage after the audit and we will scope the version that does. We would rather fit the work to your store than lose you to a package that was the wrong shape."
NO_CAP_ANSWER = "No. There is no client cap. The Build, The Engine and the advisory options are sized for different store stages, so you do not have to wait for a slot or squeeze into a package built for a bigger store."


def pricing_cards(mode="page"):
    build_foot = (
        f'<a class="text-link" href="pricing.html#plans">See what’s included {ARROW}</a>'
        if mode == "home"
        else f'<a class="text-link" href="contact.html">Book my activation audit {ARROW}</a>'
    )
    return f'''<div class="plans">
      <article class="plan reveal">
        <span class="plan__tag">One-time</span>
        <h3 class="plan__name">The Build</h3>
        <div class="plan__price">From $950</div>
        <p class="plan__tiers">Starter $950 · Core $1,950 · Growth $3,500</p>
        <p class="plan__desc">For stores with no flows, or a foundation that needs fixing before campaigns can work. We size the Build to your store, so you never pay for scope you do not need yet.</p>
        <ul class="plan__list">
          <li>{CHECK}<span><strong>Starter:</strong> signup capture, welcome and abandoned cart flows</span></li>
          <li>{CHECK}<span><strong>Core:</strong> welcome, cart and checkout, browse, post-purchase and winback foundations, plus segmentation and deliverability setup</span></li>
          <li>{CHECK}<span><strong>Growth:</strong> the full flow suite, campaign calendar, SMS where it fits, and a 30-day optimisation window</span></li>
          <li>{CHECK}<span>Your $297 audit fee comes off whichever Build you choose</span></li>
        </ul>
        <div class="plan__foot">{build_foot}</div>
      </article>
      <article class="plan plan--featured reveal" data-delay="1">
        <div class="plan__tags"><span class="plan__tag">Recommended</span><span class="plan__tag plan__tag--quiet">Monthly</span></div>
        <h3 class="plan__name">The Engine</h3>
        <div class="plan__price">From $1,250<small>per month</small></div>
        <p class="plan__tiers">Lite $1,250 · Core $3,500 · Growth $5,500</p>
        <p class="plan__desc">For stores ready to send consistently and improve every month, at a level that fits your revenue today. Start where you are. Move up when the numbers say so.</p>
        <ul class="plan__list">
          <li>{CHECK}<span><strong>Lite:</strong> 4 campaigns a month, flow optimisation and monthly reporting</span></li>
          <li>{CHECK}<span><strong>Core:</strong> campaigns, flows, testing and reporting for established stores</span></li>
          <li>{CHECK}<span><strong>Growth:</strong> higher campaign volume, SMS, structured testing and faster turnaround</span></li>
          <li>{CHECK}<span>Initial term matched to your store, with a pause option instead of cancellation</span></li>
        </ul>
        <div class="plan__foot"><a class="btn btn--light btn--sm" href="contact.html">Book my activation audit {ARROW}</a></div>
      </article>
      <article class="plan reveal" data-delay="2">
        <span class="plan__tag">Flexible</span>
        <h3 class="plan__name">Advisory and single fixes</h3>
        <div class="plan__price">From $450</div>
        <p class="plan__tiers">Single Flow Fix $450 to $750 · Advisory $497 per month</p>
        <p class="plan__desc">Already have someone in-house, or one broken flow that needs repairing properly? Start small, fix the leak, and grow into a Build or Engine when it suits you.</p>
        <ul class="plan__list">
          <li>{CHECK}<span><strong>Single Flow Fix:</strong> one flow rebuilt and QA tested, fixed price agreed before we start</span></li>
          <li>{CHECK}<span><strong>Advisory:</strong> strategy, QA and a monthly plan for your in-house person</span></li>
          <li>{CHECK}<span>Custom scope for migrations, deliverability rescues, multi-store and multi-language programmes, quoted after your audit</span></li>
          <li>{CHECK}<span>If none of these fit your store exactly, tell us your stage and we will scope the version that does</span></li>
        </ul>
        <div class="plan__foot"><a class="text-link" href="contact.html">Tell me what you need {ARROW}</a></div>
      </article>
    </div>'''


def pricing_note():
    return f'''<div class="pricing-note reveal">
      <p class="pricing-note__close">No store should lose revenue because the package was the wrong shape. If price is the only thing in the way, <a href="contact.html">talk to us</a>. There is a version of this that fits.</p>
      <p class="small muted" style="margin:0;max-width:78ch">The Activation Audit is $297, credited in full toward your Build if you book within 30 days. All prices are in USD and separate from platform fees, which are billed to you by Klaviyo or your email platform. Build levels are Starter $950, Core $1,950 and Growth $3,500. Engine levels are Lite $1,250, Core $3,500 and Growth $5,500 per month; the initial term is matched to your store, with a pause option instead of cancellation. Payment plans are available on Builds. Extra campaigns, flows or custom scope are quoted before work starts. <a href="pricing.html#guarantee">Read the 30-day launch promise and its terms.</a></p>
    </div>'''


def partner_strip():
    return f'''<section class="section section--stone partner-strip" aria-labelledby="partner-title">
  <div class="shell partner-strip__grid">
    <div class="partner-strip__lead reveal">
      <div class="eyebrow">For agencies</div>
      <h2 class="h2" id="partner-title">Email, handled under your brand.</h2>
    </div>
    <div class="partner-strip__body reveal" data-delay="1">
      <p class="lead">If your clients need flows, campaigns and deliverability and you do not want to build an email department, we can carry that load white label or by referral. You keep the client and the relationship. Start with a free leak check on one client store, then decide if there is a fit.</p>
      <div class="cta-row"><a class="btn btn--primary" href="mailto:{EMAIL}?subject=Partner%20work">Ask about partner work {ARROW}</a></div>
    </div>
  </div>
</section>'''


def breadcrumb_items(items):
    return [
        {"@type": "ListItem", "position": i, "name": name, "item": (SITE + "/" if path == "index.html" else SITE + "/" + path)}
        for i, (name, path) in enumerate(items, 1)
    ]


def inner_jsonld(page_type, name, desc, path, crumbs, extra=None):
    url = SITE + "/" + path
    graph = [
        {"@type": page_type, "@id": url + "#webpage", "url": url, "name": name, "description": desc, "inLanguage": "en",
         "isPartOf": {"@type": "WebSite", "@id": SITE + "/#website", "name": "Actimvated Email", "url": SITE + "/"}},
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": breadcrumb_items(crumbs)},
    ]
    if extra:
        graph.extend(extra)
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + '</script>'


def work_card(d, index, eager=False):
    n = f"{index + 1:02d}"
    loading = 'loading="eager"' if eager else 'loading="lazy"'
    return f'''<article class="work-card" data-design
        data-brand="{d['brand']}" data-type="{d['type']}"
        data-src="{card_src(d['slug'])}"
        data-full="{design_src(d['slug'])}"
        data-alt="{d['alt']}">
        <div class="work-card__meta">
          <div class="work-card__brand"><strong>{d['brand']}</strong><span>{d['type']}</span></div>
          <span class="work-card__index">{n}</span>
        </div>
        <div class="work-viewport" tabindex="0" role="region" aria-label="{d['brand']} email design. Scroll inside to read the full email, or open full email.">
          <img data-defer-src="{card_src(d['slug'])}" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20viewBox='0%200%20560%20{round(d['h'] * 560 / 720)}'/%3E" alt="{d['alt']}" width="560" height="{round(d['h'] * 560 / 720)}" {loading} decoding="async" draggable="false">
        </div>
        <div class="work-card__foot">
          <span class="work-scroll-hint">Scroll inside to read</span>
          <button class="open-design" type="button">Open full email <span aria-hidden="true">↗</span></button>
        </div>
      </article>'''


def design_dialog():
    return '''<dialog class="design-dialog" id="design-dialog" aria-labelledby="design-dialog-title">
    <div class="design-dialog__bar">
      <div class="design-dialog__title" id="design-dialog-title">Email design</div>
      <div class="design-dialog__tools">
        <button class="icon-btn" type="button" data-dialog-prev aria-label="Previous design">
          <svg viewBox="0 0 20 20" aria-hidden="true"><path d="M12.5 4.5L7 10l5.5 5.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
        </button>
        <button class="icon-btn" type="button" data-dialog-next aria-label="Next design">
          <svg viewBox="0 0 20 20" aria-hidden="true"><path d="M7.5 4.5L13 10l-5.5 5.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
        </button>
        <button class="icon-btn" type="button" data-dialog-close aria-label="Close design preview">
          <svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5 5l10 10M15 5L5 15" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>
        </button>
      </div>
    </div>
    <div class="design-dialog__body">
      <div class="design-dialog__stage" role="region" aria-label="Full email design. Scroll inside this region to read it." tabindex="0"><img data-dialog-img src="" alt="" width="720" height="1200"></div>
      <div class="design-dialog__info">
        <div>
          <div class="eyebrow" style="margin-bottom:12px">Full email design</div>
          <h2 data-dialog-title>Email design</h2>
          <p data-dialog-type style="margin-top:8px;color:var(--muted)">Email design</p>
        </div>
        <p class="small">Shown complete, from header to footer. A mix of client emails and self-initiated concepts. Use the left and right arrow keys to move through the shelf.</p>
        <p class="design-dialog__count" data-dialog-count>Email shown in full</p>
      </div>
    </div>
  </dialog>'''


def header(active=""):
    def cur(page):
        return ' aria-current="page"' if active == page else ""
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="shell">
   <div class="header-shell">
    <a class="brand" href="index.html" aria-label="Actimvated, home">
      <span class="brand__tile"><img src="{MARK}" alt="" width="35" height="35"></span>
      <span class="brand__text"><span class="brand__name">ACTIMVATED</span><span class="brand__tag">Email, activated.</span></span>
    </a>
    <nav class="primary-nav" aria-label="Primary">
      <a href="work.html"{cur("work")}>Work</a>
      <a href="index.html#services">Services</a>
      <a href="pricing.html"{cur("pricing")}>Pricing</a>
      <a href="about.html"{cur("about")}>About</a>
    </nav>
    <div class="header-actions">
      <span class="header-status">Activation Audit · $297</span>
      <a class="btn btn--accent btn--sm header-cta" href="contact.html">Book my activation audit {ARROW}</a>
    </div>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="Open menu">
      <span></span><span></span>
    </button>
   </div>
  </div>
</header>
<div class="mobile-nav" id="mobile-nav" hidden>
  <nav aria-label="Mobile">
    <div class="mobile-nav__links">
      <a href="index.html"{' aria-current="page"' if active == "home" else ""}>Home <span>01</span></a>
      <a href="work.html"{cur("work")}>Work <span>02</span></a>
      <a href="index.html#services">Services <span>03</span></a>
      <a href="pricing.html"{cur("pricing")}>Pricing <span>04</span></a>
      <a href="about.html"{cur("about")}>About <span>05</span></a>
    </div>
  </nav>
  <div class="mobile-nav__foot">
    <a class="btn btn--accent btn--block" href="contact.html">Book my activation audit {ARROW}</a>
    <p>$297, credited in full toward your Build if you book within 30 days. Delivered in 3 to 5 business days from access. Yours to keep.</p>
  </div>
</div>'''


def footer():
    return f'''<footer class="site-footer">
  <div class="shell">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="brand" href="index.html" aria-label="Actimvated, home">
          <span class="brand__tile"><img src="{MARK}" alt="" width="38" height="38"></span>
          <span class="brand__text"><span class="brand__name">ACTIMVATED</span><span class="brand__tag">Email, activated.</span></span>
        </a>
        <p>Email marketing for ecommerce brands that want more from the customers they already paid to acquire.</p>
        <a class="footer-mail" href="mailto:{EMAIL}">{EMAIL}</a>
      </div>
      <div class="footer-col">
        <h3>Services</h3>
        <ul>
          <li><a href="index.html#services">Lifecycle flows</a></li>
          <li><a href="index.html#services">Campaigns and calendar</a></li>
          <li><a href="index.html#services">Deliverability</a></li>
          <li><a href="index.html#services">Segmentation and data</a></li>
          <li><a href="index.html#services">Email design and copy</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h3>Proof</h3>
        <ul>
          <li><a href="work.html">Case studies</a></li>
          <li><a href="work.html#design">Email design shelf</a></li>
          <li><a href="https://contra.com/timolukoya" target="_blank" rel="noopener">Contra profile ↗</a></li>
          <li><a href="https://www.linkedin.com/in/olukoyatimothy" target="_blank" rel="noopener">LinkedIn ↗</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h3>Company</h3>
        <ul>
          <li><a href="about.html">About Timothy</a></li>
          <li><a href="pricing.html">Pricing and guarantee</a></li>
          <li><a href="contact.html">Activation Audit, $297</a></li>
          <li><a href="pricing.html#faq">Pricing FAQ</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <div>© <span data-year>2026</span> Actimvated. Built in Lagos, working worldwide.</div>
      <div class="footer-legal"><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a></div>
      <p class="footer-disclaimer">Results shown are historical account outcomes, not a guarantee of future performance. Where a client is named, the figures come from that client’s account or a published case study; anonymised accounts are labelled. Open rates can be inflated by mailbox privacy features, so we show clicks and CTOR alongside them. Platform fees are billed to you by Klaviyo or your email platform and are separate from our fees.</p>
    </div>
  </div>
</footer>'''


def page(title, desc, canonical, body, active="", og_image="assets/img/og-image-v4.jpg", og_type="website", extra_head="", body_class="", robots="index, follow, max-image-preview:large"):
    canonical_url = SITE + "/" if canonical == "index.html" else SITE + "/" + canonical
    cta_img = design_src("begmann")
    cta_art = f'<div class="big-cta__art" aria-hidden="true"><img src="{cta_img}" alt="" width="720" height="4256" loading="lazy" decoding="async" draggable="false"></div>'
    body = body.replace('<section class="section big-cta" id="audit">', '<section class="section big-cta" id="audit">' + cta_art)
    body = body.replace('<section class="section section--paper big-cta">', '<section class="section section--paper big-cta">' + cta_art)
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{canonical_url}">
  <meta name="theme-color" content="#0F0E0C">
  <meta name="robots" content="{robots}">
  <link rel="icon" href="assets/img/favicon-32.png?v=6" sizes="32x32" type="image/png">
  <link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png?v=6">
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="Actimvated">
  <meta property="og:locale" content="en_US">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{canonical_url}">
  <meta property="og:image" content="{SITE}/{og_image}">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Actimvated Email: email marketing that turns paid traffic into repeat revenue.">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="{SITE}/{og_image}">
  <meta name="twitter:image:alt" content="Actimvated Email: email marketing that turns paid traffic into repeat revenue.">
  <link rel="preload" href="assets/fonts/InterTight-var.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="assets/css/style.css?v=8">
  {extra_head}
</head>
<body{f' class="{body_class}"' if body_class else ''}>
{header(active)}
<main id="main">
{body}
</main>
{footer()}
<script src="assets/js/main.js?v=6" defer></script>
</body>
</html>
'''


# ---------------------------------------------------------------------------
# HOME
# ---------------------------------------------------------------------------
def home_body():
    # Hero design tracks: 3 tilted columns of complete emails moving inside the frame as the page scrolls.
    cols = [
        ["thisscent", "begmann", "showerlabs"],
        ["brevite", "lumya", "dreamydog"],
        ["dare", "shades", "thisscent"],
    ]
    hero_cols = []
    for i, slugs in enumerate(cols):
        imgs = [hero_img(slug, idx) for idx, slug in enumerate(slugs)]
        hero_cols.append(f'<div class="hero-col hero-col--{chr(97 + i)}"><div class="hero-track" data-hero-track>{"".join(imgs)}</div></div>')
    hero_plane = "\n".join(hero_cols)

    rail_cards = "\n".join(work_card(d, i) for i, d in enumerate(DESIGNS))
    total_designs = f"{len(DESIGNS):02d}"

    return f'''
<section class="hero-scroll" data-hero-scroll aria-labelledby="hero-title">
  <div class="hero-sticky">
    <div class="shell hero-layout">
      <div class="hero-copy">
        <div class="eyebrow">Email marketing for ecommerce brands</div>
        <h1 id="hero-title"><span class="line">Ads bring active income.</span> <span class="line accent-text">Email makes it passive.</span></h1>
        <p class="hero-lead">You already paid to acquire the customer. We build the flows, campaigns and deliverability that bring them back, so revenue keeps arriving after the ad click stops.</p>
        <div class="cta-row">
          <a class="btn btn--accent" href="contact.html">Book my activation audit {ARROW}</a>
          <a class="text-link" href="#work">See the work {ARROW}</a>
        </div>
        <p class="hero-note">Start with a free leak check, or the Activation Audit at $297, credited in full toward your Build if you book within 30 days. Options sized to your store, from a single flow fix to a full monthly Engine. Delivered in 3 to 5 business days from access. Yours to keep, even if we never work together.</p>
        <div class="hero-platforms"><span>Klaviyo</span><span>MailerLite</span><span>Kit</span><span>Omnisend</span></div>
      </div>

      <div class="hero-designs" data-hero-gallery role="img" aria-label="Full email designs moving through three columns as the page scrolls">
        <div class="hero-plane" aria-hidden="true">
          {hero_plane}
        </div>
      </div>
    </div>
  </div>
</section>

{trust_band()}

<section class="stat-band" aria-label="Results at a glance">
  <div class="shell">
    <div class="stat-grid">
      <div class="stat-item"><div class="stat-item__figure tnum">4.4×</div><div class="stat-item__label">Email revenue in 29 days</div><div class="stat-item__source">UK store · £1,049 → £4,594</div></div>
      <div class="stat-item"><div class="stat-item__figure tnum">20 → 91</div><div class="stat-item__label">Sender score in 29 days</div><div class="stat-item__source">PPE ecommerce brand · name withheld</div></div>
      <div class="stat-item"><div class="stat-item__figure tnum">41.1%</div><div class="stat-item__label">Open rate across 1.62M emails</div><div class="stat-item__source">Six-title publisher · Jan-Oct 2026</div></div>
      <div class="stat-item"><div class="stat-item__figure tnum">$297</div><div class="stat-item__label">The activation audit</div><div class="stat-item__source">Credited in full toward your Build</div></div>
    </div>
  </div>
</section>

<section class="section section--bone" id="work">
  <div class="shell">
    <div class="work-head reveal">
      <div class="work-head__main">
        <div class="eyebrow">The work</div>
        <h2 class="h2">Email designs that <span class="accent-text">earn the scroll.</span></h2>
        <p class="lead">Drag sideways for more. Hover a design and scroll inside it to read the whole email, from header to footer. No cropped thumbnails standing in for the work.</p>
      </div>
      <div class="work-controls" aria-label="Browse email designs">
        <span class="work-rail-count" data-rail-count>01 / {total_designs}</span>
        <button class="rail-btn" type="button" data-rail-prev aria-label="Previous designs"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M12.5 4.5L7 10l5.5 5.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
        <button class="rail-btn" type="button" data-rail-next aria-label="More designs"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M7.5 4.5L13 10l-5.5 5.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
      </div>
    </div>
  </div>
  <div class="work-rail reveal" data-work-rail tabindex="0" aria-label="Email designs. Drag sideways, use the arrow buttons, or use left and right arrow keys. Hover a design and scroll to read it.">
    {rail_cards}
  </div>
  <div class="shell">
    <div class="leaks-foot reveal">
      <p style="margin:0;color:var(--ink)">Eight designs, shown complete. Scroll inside a card to read it, or drag the row sideways for more.</p>
      <a class="text-link" href="work.html">See the case studies and numbers {ARROW}</a>
    </div>
  </div>
</section>

<section class="section section--paper" id="leaks">
  <div class="shell">
    <div class="section-head reveal">
      <div class="section-head__main">
        <div class="eyebrow">The quiet leaks</div>
        <h2 class="h2">Your list is not the problem. <span class="accent-text">What you send it is.</span></h2>
        <p class="lead">Most stores don’t need more subscribers. They need the ones they already paid for to hear something worth opening.</p>
      </div>
    </div>
    <div class="leaks reveal">
      <div class="leak">
        <div class="leak__num">01</div>
        <h3>Your flow stops after one email.</h3>
        <p>A welcome discount, a cart nudge, then silence. Most of the money sits in emails four to seven, and most stores never send them.</p>
        <p class="leak__fix"><strong>The fix:</strong> a flow map built around real buying triggers, not a template.</p>
      </div>
      <div class="leak">
        <div class="leak__num">02</div>
        <h3>Gmail has stopped trusting you.</h3>
        <p>“Verified” is not the same as “activated”. When the sending domain is misaligned or the list is full of dormant addresses, even good emails land in spam.</p>
        <p class="leak__fix"><strong>The fix:</strong> domain activation, list cleaning and a send cadence inbox providers expect.</p>
      </div>
      <div class="leak">
        <div class="leak__num">03</div>
        <h3>Your campaigns are a calendar, not a reason to buy.</h3>
        <p>New arrivals. 20% off. Another newsletter. If any store in your category could send the same email, it gives no one a reason to open.</p>
        <p class="leak__fix"><strong>The fix:</strong> campaigns built around one idea, one audience and one next step.</p>
      </div>
      <div class="leak">
        <div class="leak__num">04</div>
        <h3>Nobody can tell you which email made money.</h3>
        <p>Without clean segments and attribution, every report is a guess. So decisions get made on opens and vibes.</p>
        <p class="leak__fix"><strong>The fix:</strong> a simple data model and a monthly report that names what earned.</p>
      </div>
    </div>
    <div class="leaks-foot reveal">
      <p style="margin:0;color:var(--ink)">Recognise one? The audit shows where it’s happening in your account.</p>
      <a class="text-link" href="contact.html">Book my activation audit {ARROW}</a>
    </div>
  </div>
</section>

<section class="section section--ink" id="services">
  <div class="shell">
    <div class="section-head reveal">
      <div class="section-head__main">
        <div class="eyebrow">What we do</div>
        <h2 class="h2">One channel. <span class="accent-text">Done properly.</span></h2>
        <p class="lead">We don’t run your ads, your socials or your website. We make the channel you already own pay for the traffic you already bought. No “passive income” fairy tales, just the unglamorous flows and campaigns that keep sending, testing and earning.</p>
      </div>
    </div>
    <div class="services-grid">
      <article class="flow-panel reveal">
        <div class="eyebrow">01 · Lifecycle flows</div>
        <h3>The emails that send themselves.</h3>
        <p>Welcome, browse and cart abandonment, checkout recovery, post-purchase, replenishment and win-back. We map them around how your customers actually buy, then write, design, build and test every one.</p>
        <figure class="flowmap">
          <ol class="flowmap__mobile" aria-label="Example flow map">
            <li class="flowmap__step">Welcome <span>Day 0 → 7</span></li>
            <li class="flowmap__step">Cart <span>1 hour</span></li>
            <li class="flowmap__step">Checkout <span>4 hours</span></li>
            <li class="flowmap__step">Post-purchase <span>Day 7 → 14</span></li>
            <li class="flowmap__step">Win-back <span>Day 45 → 90</span></li>
          </ol>
          <svg viewBox="0 0 520 250" role="img" aria-label="Example flow map: welcome, cart, checkout, post-purchase, win-back">
            <defs>
              <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#E2C07D"/></marker>
            </defs>
            <g fill="none" stroke="#E2C07D" stroke-width="1.5" opacity=".85">
              <path d="M104 58H196" marker-end="url(#arrow)"/>
              <path d="M300 58H392" marker-end="url(#arrow)"/>
              <path d="M438 86V122Q438 136 424 136H288" marker-end="url(#arrow)"/>
              <path d="M196 136H112" marker-end="url(#arrow)"/>
              <path d="M58 164V196" marker-end="url(#arrow)"/>
            </g>
            <g font-family="Inter Tight, Arial, sans-serif" font-size="12" fill="#FFFFFF">
              <g><rect x="8" y="34" width="100" height="48" rx="8" fill="#221F19" stroke="#4A4034"/><text x="24" y="55" font-weight="500">Welcome</text><text x="24" y="71" font-size="10" fill="#B3ADA2">Day 0 → 7</text></g>
              <g><rect x="200" y="34" width="100" height="48" rx="8" fill="#221F19" stroke="#4A4034"/><text x="216" y="55" font-weight="500">Cart</text><text x="216" y="71" font-size="10" fill="#B3ADA2">1 hour</text></g>
              <g><rect x="392" y="34" width="112" height="48" rx="8" fill="#221F19" stroke="#4A4034"/><text x="408" y="55" font-weight="500">Checkout</text><text x="408" y="71" font-size="10" fill="#B3ADA2">4 hours</text></g>
              <g><rect x="196" y="112" width="112" height="48" rx="8" fill="#221F19" stroke="#4A4034"/><text x="212" y="133" font-weight="500">Post-purchase</text><text x="212" y="149" font-size="10" fill="#B3ADA2">Day 7 → 14</text></g>
              <g><rect x="8" y="112" width="100" height="48" rx="8" fill="#221F19" stroke="#4A4034"/><text x="24" y="133" font-weight="500">Win-back</text><text x="24" y="149" font-size="10" fill="#B3ADA2">Day 45 → 90</text></g>
              <g><rect x="8" y="202" width="124" height="34" rx="17" fill="#855426"/><text x="26" y="223" fill="#FFFFFF" font-weight="500" font-size="11">Loyalty / VIP</text></g>
            </g>
          </svg>
          <figcaption>An example first flow map. Yours is built around your buying cycle, not copied from a template.</figcaption>
        </figure>
        <a class="text-link" href="pricing.html">Build the flows first {ARROW}</a>
      </article>
      <div class="service-list reveal" data-delay="1">
        <article class="service-item">
          <div class="service-item__num">02</div>
          <div><h3>Campaigns with a reason to exist</h3><p>A monthly calendar with a point of view: launches, stories, education, offers and the odd plain-text note that sounds like a person wrote it. Copy, design, segmentation and testing, handled.</p></div>
        </article>
        <article class="service-item">
          <div class="service-item__num">03</div>
          <div><h3>Deliverability and list health</h3><p>SPF, DKIM, DMARC, domain activation, list hygiene, sunset flows and send-size discipline. If Gmail doesn’t trust you, nothing else matters.</p><p class="source">We found a domain that was verified in Klaviyo but never activated for sending. Fixing that one gap took a sender score from 42 to 62 in 30 days for a skincare brand.</p></div>
        </article>
        <article class="service-item">
          <div class="service-item__num">04</div>
          <div><h3>Segmentation and clean data</h3><p>Tags, fields and segments that let you talk to a first-time buyer differently from a VIP, in Klaviyo, MailerLite, Kit or Omnisend. Built so the next person who opens your account can understand it.</p></div>
        </article>
        <article class="service-item">
          <div class="service-item__num">05</div>
          <div><h3>Design and copy that earn the click</h3><p>Subject lines, preheaders, art direction and mobile-first templates. Built to look like your brand, not a template with your logo dropped in.</p></div>
        </article>
      </div>
    </div>
  </div>
</section>

<section class="section section--bone" id="numbers">
  <div class="shell">
    <div class="section-head reveal">
      <div class="section-head__main">
        <div class="eyebrow">The receipts</div>
        <h2 class="h2">Numbers we can <span class="accent-text">show you.</span></h2>
        <p class="lead">Real accounts. Real periods. Every figure links to the work behind it, with the caveats left in.</p>
      </div>
      <div class="section-head__aside"><a class="text-link" href="work.html">All case studies {ARROW}</a></div>
    </div>
    <div class="ledger">
      <article class="ledger-item reveal">
        <div class="ledger-item__tag">UK ecommerce · 29 days</div>
        <div class="ledger-item__figure tnum">4.4×</div>
        <h3 class="ledger-item__title">Email revenue in one month.</h3>
        <p class="ledger-item__body">£1,049 → £4,594 after rebuilding the flows, signup capture and campaign calendar. Email went from 10.75% to 26.69% of total revenue.</p>
        <div class="ledger-item__foot"><a class="text-link" href="work.html#uk">Read the 29-day breakdown {ARROW}</a></div>
      </article>
      <article class="ledger-item reveal" data-delay="1">
        <div class="ledger-item__tag">PPE ecommerce · 29 days</div>
        <div class="ledger-item__figure tnum">20 → 91</div>
        <h3 class="ledger-item__title">Sender score. No campaigns paused.</h3>
        <p class="ledger-item__body">Open rate 31.1% → 60.5%. Click rate 0.51% → 1.23%. Unsubscribe rate 2.40% → 0.21%.</p>
        <div class="ledger-item__foot"><a class="text-link" href="work.html#ppe">See the deliverability recovery {ARROW}</a><span class="source">Client name withheld. Account results for the 29-day period.</span></div>
      </article>
      <article class="ledger-item reveal">
        <div class="ledger-item__tag">Canadian ecommerce · Klaviyo flows</div>
        <div class="ledger-item__figure tnum">CA$7.53K</div>
        <h3 class="ledger-item__title">From flows, on autopilot.</h3>
        <p class="ledger-item__body">58.5% open and 8% click rate on the email path, with a conditional split that added CA$2.25K from SMS without replacing email.</p>
        <div class="ledger-item__foot"><a class="text-link" href="work.html#canada">See how the flow was built {ARROW}</a></div>
      </article>
      <article class="ledger-item reveal" data-delay="1">
        <div class="ledger-item__tag">Six-title publisher · Jan-Oct 2026</div>
        <div class="ledger-item__figure tnum">41.1%</div>
        <h3 class="ledger-item__title">Open rate, on 53.7% fewer emails.</h3>
        <p class="ledger-item__body">Up from 11.6% in 2024. Click rate rose from 0.54% to 3.70% while send volume fell from 3.50M to 1.62M.</p>
        <div class="ledger-item__foot"><a class="text-link" href="work.html#publisher">Read the publisher rebuild {ARROW}</a><span class="source">Account campaign log; not solely attributable to our work.</span></div>
      </article>
    </div>
  </div>
</section>

<section class="section section--accent" id="featured">
  <div class="shell featured-grid">
    <div class="featured-copy reveal">
      <div class="eyebrow">The publisher rebuild</div>
      <h2 class="h2">From 11.6% opens to 41.1%. <span class="accent-text" style="color:#fff">On 53.7% fewer emails.</span></h2>
      <p>A six-title floral publisher was sending 3.5 million emails a year to a flat list it couldn’t classify. We authenticated all eight sending domains, cleaned the list, rebuilt the data model, replaced five signup forms, wired the routing in Make.com and launched six lifecycle workflows. The 2026 campaign log tells the rest.</p>
      <div class="featured-metrics">
        <div class="featured-metric"><b class="tnum">+29.4 pts</b><span>Open rate, 2024 to 2026 YTD</span></div>
        <div class="featured-metric"><b class="tnum">6.85×</b><span>Click rate, 2024 to 2026 YTD</span></div>
        <div class="featured-metric"><b class="tnum">−53.7%</b><span>Emails sent, 3.50M to 1.62M</span></div>
      </div>
      <span class="source">Account-level campaign-log outcomes for Jan-Oct 2026. Not solely attributable to our engagement; open rates can be inflated by mailbox privacy features.</span><br>
      <a class="btn btn--light" href="work.html#publisher">Read the publisher case study {ARROW}</a>
    </div>
    <div class="chart-panel reveal" data-delay="1" role="group" aria-label="Before and after results for the publisher account">
      <div class="eyebrow">Before / after</div>
      <h3>Fewer emails. Far higher engagement.</h3>
      <p>2024 full year compared with January-October 2026.</p>
      <div class="bar-groups">
        <div class="bar-group">
          <div class="bar-group__head"><h4>Open rate</h4><span class="tnum">0-50% scale</span></div>
          <div class="bar-row"><div class="bar-row__label">2024</div><div class="bar-row__track"><div class="bar-row__fill" style="--w:23.2%"><span class="bar-row__val">11.6%</span></div></div></div>
          <div class="bar-row"><div class="bar-row__label">2026 YTD</div><div class="bar-row__track"><div class="bar-row__fill bar-row__fill--now" style="--w:82.1%"><span class="bar-row__val">41.1%</span></div></div></div>
        </div>
        <div class="bar-group">
          <div class="bar-group__head"><h4>Click rate</h4><span class="tnum">0-4.5% scale</span></div>
          <div class="bar-row"><div class="bar-row__label">2024</div><div class="bar-row__track"><div class="bar-row__fill" style="--w:12%"><span class="bar-row__val" style="color:var(--ink);transform:translateX(calc(100% + 8px));padding-left:0">0.54%</span></div></div></div>
          <div class="bar-row"><div class="bar-row__label">2026 YTD</div><div class="bar-row__track"><div class="bar-row__fill bar-row__fill--now" style="--w:82.2%"><span class="bar-row__val">3.70%</span></div></div></div>
        </div>
        <div class="bar-group">
          <div class="bar-group__head"><h4>Emails sent</h4><span class="tnum">0-3.5M scale</span></div>
          <div class="bar-row"><div class="bar-row__label">2024</div><div class="bar-row__track"><div class="bar-row__fill" style="--w:100%"><span class="bar-row__val">3.50M</span></div></div></div>
          <div class="bar-row"><div class="bar-row__label">2026 YTD</div><div class="bar-row__track"><div class="bar-row__fill bar-row__fill--now" style="--w:46.3%"><span class="bar-row__val">1.62M</span></div></div></div>
        </div>
      </div>
      <span class="source">Source: MailerLite campaign log, 107 campaigns in 2024 and 221 in Jan-Oct 2026. Bars start at zero.</span>
    </div>
  </div>
</section>

<section class="section section--paper" id="process">
  <div class="shell">
    <div class="section-head reveal">
      <div class="section-head__main">
        <div class="eyebrow">How it starts</div>
        <h2 class="h2">A real audit first. <span class="accent-text">Then a plan.</span></h2>
        <p class="lead">No pitch deck. We look inside your account and show you what we’d fix first, in order of what it’s worth.</p>
      </div>
    </div>
    <div class="process-grid reveal">
      <article class="step"><span class="step__num">01</span><h3>Activation Audit, $297</h3><p>A 20+ page teardown of your flows, campaigns, deliverability, list health and signup capture. The full $297 is credited toward whichever Build suits your store if you proceed within 30 days, so you do not pay twice.</p><span class="step__tag">3-5 business days</span></article>
      <article class="step"><span class="step__num">02</span><h3>Your 90-day roadmap</h3><p>Every finding ranked by revenue impact, with the fix, the owner and the order. Yours to keep, whether you hire us or not.</p><span class="step__tag">Yours to keep</span></article>
      <article class="step"><span class="step__num">03</span><h3>Build and launch</h3><p>We write, design, build and QA the flows and campaigns in your platform. First core flows live within 30 days.</p><span class="step__tag">First flows live in 30 days*</span></article>
      <article class="step"><span class="step__num">04</span><h3>Test and compound</h3><p>Monthly reporting and a standing test queue. We keep what works, kill what doesn’t and tell you why.</p><span class="step__tag">Every month</span></article>
    </div>
    <div class="process-foot reveal">
      <a class="btn btn--primary" href="contact.html">Book my activation audit {ARROW}</a>
      <span class="source">$297, credited in full toward your Build if you book within 30 days. Builds from $950 and Engine plans from $1,250 a month, sized to your store. Delivered in 3 to 5 business days from access. Yours to keep, even if we never work together. *On The Build and The Engine, provided access, assets and approvals arrive on time. <a href="pricing.html#guarantee">See the 30-day launch promise</a>.</span>
    </div>
  </div>
</section>

<section class="section section--bone" id="pricing">
  <div class="shell">
    <div class="section-head reveal">
      <div class="section-head__main">
        <div class="eyebrow">Pricing</div>
        <h2 class="h2">A suitable option at <span class="accent-text">every store size.</span></h2>
        <p class="lead">Every store is at a different stage, so there is no single package you have to fit into. Every engagement starts with the Activation Audit at $297, credited in full toward your Build if you book within 30 days. Then choose the Build and Engine level that suits your store today, and move up as you grow. Payment plans are available.</p>
      </div>
      <div class="section-head__aside"><a class="text-link" href="pricing.html">Full pricing and terms {ARROW}</a></div>
    </div>
    {pricing_cards("home")}
    {pricing_note()}
  </div>
</section>

{partner_strip()}

<section class="section section--paper" id="faq">
  <div class="shell faq-grid">
    <div class="faq-intro reveal">
      <div class="eyebrow">FAQ</div>
      <h2 class="h2">Questions we <span class="accent-text">hear a lot.</span></h2>
      <p>Straight answers on what you get, what it costs and what none of us can promise.</p>
      <a class="text-link" href="mailto:{EMAIL}?subject=Question%20about%20the%20activation%20audit">Ask me something else {ARROW}</a>
    </div>
    <div class="faq-list reveal" data-delay="1">
      <details class="faq-item" open>
        <summary>What exactly do I get in the Activation Audit?</summary>
        <div class="faq-item__body"><p>A 20+ page PDF and a 90-day roadmap, delivered in 3-5 business days. It covers your flows, recent campaigns, deliverability and domain setup, list health, signup capture and segmentation. Every finding is ranked by what we’d fix first and why. We walk you through it on a 30-minute call.</p><p>It’s yours to keep. If you want to take the roadmap and run it yourself, that’s a fine outcome. It is $297, credited in full toward your Build if you book within 30 days.</p></div>
      </details>
      <details class="faq-item">
        <summary>What if my store is small, or the packages do not fit?</summary>
        <div class="faq-item__body"><p>Then we size the work to your store. Smaller stores usually start with a Starter Build at $950 or Engine Lite at $1,250 a month. Stores with an in-house person often start with Advisory at $497 a month. Payment plans are available on Builds, and the Engine initial term is matched to your store, with a pause option instead of cancellation. If none of the options fit exactly, tell us your stage after the audit and we will scope the version that does. We would rather fit the work to your store than lose you to a package that was the wrong shape.</p></div>
      </details>
      <details class="faq-item">
        <summary>What access do you need?</summary>
        <div class="faq-item__body"><p>Collaborator or manager access to your email platform, plus read access to your store’s order and product data (Shopify is ideal). No theme edits or code changes during the audit. We sign an NDA before anything is shared.</p></div>
      </details>
      <details class="faq-item">
        <summary>How quickly will I see results?</summary>
        <div class="faq-item__body"><p>Some fixes show up in the next few sends: a domain that was never activated, a broken signup form, a welcome email that finally gives people a reason to stay. Flows compound over 60-90 days as they gather data. Anyone promising a specific revenue number by a specific date is guessing, or lying.</p></div>
      </details>
      <details class="faq-item">
        <summary>Do you work with MailerLite, Kit or Omnisend?</summary>
        <div class="faq-item__body"><p>Yes. Klaviyo is where most of our ecommerce work lives, but we’ve also shipped in MailerLite, Kit, Omnisend and Constant Contact. We work in the platform you already own; a migration is only suggested when it clearly earns its cost.</p></div>
      </details>
      <details class="faq-item">
        <summary>Do you do SMS too?</summary>
        <div class="faq-item__body"><p>We’re email-led. Where SMS makes sense, we’ll plan the split with your email flow so people get one good message instead of three mediocre ones. We are not a standalone SMS agency.</p></div>
      </details>
      <details class="faq-item">
        <summary>Do you guarantee revenue?</summary>
        <div class="faq-item__body"><p>No. Results depend on your product, traffic, offer, list quality and margins. We guarantee the work we scope: if the core flows in a signed Build or Engine scope aren’t live within 30 days because of us, we keep working at no extra charge until they are. Every case study on this site is a historical result, not a promise.</p></div>
      </details>
    </div>
  </div>
</section>

<section class="section big-cta" id="audit">
  <div class="shell">
    <div class="reveal">
      <div class="eyebrow">One last thing</div>
      <h2 class="h2">Your next sale is already on your list. <span class="accent-text">Let’s go and find it.</span></h2>
      <p>Get the Activation Audit and a roadmap that is yours to keep. It is $297, credited in full toward your Build if you decide to go ahead within 30 days. Builds start at $950 and Engine plans at $1,250 a month, and you will know exactly what your option costs before you decide.</p>
      <div class="cta-row"><a class="btn btn--accent" href="contact.html">Book my activation audit {ARROW}</a></div>
      <p class="source">$297, credited in full toward your Build if you book within 30 days. Delivered in 3 to 5 business days from access. Yours to keep, even if we never work together. No newsletter. No follow-up sequence.</p>
    </div>
    <div class="big-cta__next reveal" data-delay="1">
      <div class="big-cta__step"><b>01</b><span>Tell me about your store. Two minutes.</span></div>
      <div class="big-cta__step"><b>02</b><span>I reply within one business day with next steps.</span></div>
      <div class="big-cta__step"><b>03</b><span>You get the audit in 3-5 business days.</span></div>
    </div>
  </div>
</section>
{design_dialog()}
'''


def write_home():
    body = home_body()
    jsonld = '''<script type="application/ld+json">
{"@context":"https://schema.org","@graph":[
{"@type":["Organization","ProfessionalService"],"@id":"https://email.actimvated.com/#org","name":"Actimvated","url":"https://email.actimvated.com/","logo":"https://email.actimvated.com/assets/img/apple-touch-icon.png","image":"https://email.actimvated.com/assets/img/og-image-v4.jpg","email":"tim@actimvated.com","founder":{"@type":"Person","name":"Timothy Olukoya","url":"https://contra.com/timolukoya"},"description":"Email marketing agency for ecommerce brands. Klaviyo flows, campaigns, deliverability and lifecycle strategy.","areaServed":"Worldwide","sameAs":["https://contra.com/timolukoya","https://www.linkedin.com/in/olukoyatimothy"]},
{"@type":"WebSite","@id":"https://email.actimvated.com/#website","url":"https://email.actimvated.com/","name":"Actimvated Email","publisher":{"@id":"https://email.actimvated.com/#org"},"inLanguage":"en"},
{"@type":"FAQPage","mainEntity":[
{"@type":"Question","name":"What exactly do I get in the Activation Audit?","acceptedAnswer":{"@type":"Answer","text":"A 20+ page PDF and a 90-day roadmap, delivered in 3-5 business days. It covers flows, recent campaigns, deliverability and domain setup, list health, signup capture and segmentation, ranked by what to fix first. It is yours to keep. It is $297, credited in full toward your Build if you book within 30 days."}},
{"@type":"Question","name":"What if my store is small, or the packages do not fit?","acceptedAnswer":{"@type":"Answer","text":"Then we size the work to your store. Smaller stores usually start with a Starter Build at $950 or Engine Lite at $1,250 a month. Stores with an in-house person often start with Advisory at $497 a month. Payment plans are available on Builds, and the Engine initial term is matched to your store, with a pause option instead of cancellation. If none of the options fit exactly, tell us your stage after the audit and we will scope the version that does. We would rather fit the work to your store than lose you to a package that was the wrong shape."}},
{"@type":"Question","name":"What access do you need?","acceptedAnswer":{"@type":"Answer","text":"Collaborator or manager access to your email platform, plus read access to your store order and product data. No theme edits or code changes during the audit. We sign an NDA before anything is shared."}},
{"@type":"Question","name":"How quickly will I see results?","acceptedAnswer":{"@type":"Answer","text":"Some fixes show up in the next few sends. Flows compound over 60-90 days as they gather data. We do not promise a specific revenue number by a specific date."}},
{"@type":"Question","name":"Do you guarantee revenue?","acceptedAnswer":{"@type":"Answer","text":"No. Results depend on product, traffic, offer, list quality and margins. We guarantee the work we scope: if the core flows in a signed Build or Engine scope are not live within 30 days because of us, we keep working at no extra charge until they are."}}
]}
]}
</script>'''
    out = page(
        "Actimvated | Email Marketing Agency for Ecommerce Brands",
        "Klaviyo flows, campaigns and deliverability that turn paid traffic into repeat revenue. Activation Audit $297, credited toward your Build; Builds from $950.",
        "index.html", body, active="home", extra_head=jsonld)
    (ROOT / "index.html").write_text(out, encoding="utf-8")
    print("wrote index.html")



# ---------------------------------------------------------------------------
# WORK
# ---------------------------------------------------------------------------
def work_body():
    gallery = "\n".join(work_card(d, i) for i, d in enumerate(DESIGNS))
    return f'''
<section class="page-hero">
  <div class="shell">
    <div class="page-hero__grid">
      <div>
        <div class="eyebrow">The work</div>
        <h1>The work. <span class="accent-text">And what it did.</span></h1>
      </div>
      <p class="lead">Four accounts, four different problems, and the numbers behind each. Below the case studies is the full email design shelf, shown complete.</p>
    </div>
    <div class="case-index" aria-label="Case studies on this page">
      <a href="#uk"><span>01 · UK ecommerce</span><strong>£1,049 → £4,594</strong><em>4.4× email revenue in 29 days</em></a>
      <a href="#ppe"><span>02 · PPE ecommerce</span><strong>20 → 91</strong><em>Sender score in 29 days</em></a>
      <a href="#canada"><span>03 · Canadian ecommerce</span><strong>CA$7.53K</strong><em>Email flow revenue, plus CA$2.25K SMS</em></a>
      <a href="#publisher"><span>04 · Publisher</span><strong>11.6% → 41.1%</strong><em>Open rate, Jan-Oct 2026</em></a>
    </div>
  </div>
</section>

<section class="case" id="uk">
  <div class="shell case-grid">
    <aside class="case-aside reveal">
      <div class="case-tag">UK ecommerce · 29 days</div>
      <h2 class="h2">£1,049 to £4,594 in 29 days. <span class="accent-text">4.4×.</span></h2>
      <p class="lead">A store with traffic, a real list and almost no email revenue. We rebuilt the foundation, launched the flows and gave the calendar a reason to exist.</p>
      <dl class="case-facts">
        <div class="case-fact"><dt>Market</dt><dd>United Kingdom</dd></div>
        <div class="case-fact"><dt>Window</dt><dd>Feb vs Mar 2025</dd></div>
        <div class="case-fact"><dt>Platform</dt><dd>Klaviyo</dd></div>
        <div class="case-fact"><dt>Scope</dt><dd>Audit, flows, campaigns, signup capture, calendar</dd></div>
        <div class="case-fact"><dt>Result</dt><dd>£1,049 → £4,594 email revenue</dd></div>
      </dl>
    </aside>
    <div class="case-body reveal" data-delay="1">
      <h3>The starting point</h3>
      <p>The brand reached out after following my work. We ran a full Klaviyo audit, then a second call to map the work. Email was contributing <strong>10.75% of total revenue</strong>; campaigns were generating little; the signup forms were thin; the few automations that existed had the wrong triggers and missing steps.</p>
      <h3>The 29-day plan</h3>
      <div class="week-list">
        <div class="week-item"><b>Week 1</b><p><strong>Foundation.</strong> Signup form improvements, including a missing footer form. A clean design direction and reusable templates. A campaign calendar at two sends a week, with copy and design written in advance. Proper segmentation.</p></div>
        <div class="week-item"><b>Week 2</b><p><strong>Revenue flows.</strong> A/B tests on signup timing, exit intent, scroll trigger, copy, design and offer. Cart and checkout abandonment built first, then browse and site abandonment. A first data review to see what was working.</p></div>
        <div class="week-item"><b>Week 3</b><p><strong>The welcome flow.</strong> Five emails: founder story, positioning, offer, proof, close. Subject-line and CTA tests inside the flow. More form tests. By this point, email revenue had already doubled.</p></div>
        <div class="week-item"><b>Week 4</b><p><strong>Scale and retain.</strong> A win-back flow, next month’s calendar written and designed, an extra sales campaign and a light engagement campaign to keep the list warm.</p></div>
      </div>
      <h3>What happened</h3>
      <p>In March, total store revenue rose from £9,766 to £17,211. Email revenue rose from <strong>£1,049 to £4,594</strong> and grew from 10.75% to <strong>26.69% of the store’s total</strong>. The flows did the heavy lifting: flow revenue went from £700 to £4,355.</p>
      <div class="evidence">
        <h3>Before and after</h3>
        <div class="compare-panel">
          <div class="compare-row"><div class="compare-row__label">Total revenue</div><div class="compare-pair"><div class="compare-val"><b>1-28 Feb</b>£9,766.15</div><div class="compare-val compare-val--after"><b>1-29 Mar</b>£17,210.59</div></div></div>
          <div class="compare-row"><div class="compare-row__label">Email revenue</div><div class="compare-pair"><div class="compare-val"><b>1-28 Feb</b>£1,049.48</div><div class="compare-val compare-val--after"><b>1-29 Mar</b>£4,594.27</div></div></div>
          <div class="compare-row"><div class="compare-row__label">Share from email</div><div class="compare-pair"><div class="compare-val"><b>Feb</b>10.75%</div><div class="compare-val compare-val--after"><b>Mar</b>26.69%</div></div></div>
          <div class="compare-row"><div class="compare-row__label">Flow revenue</div><div class="compare-pair"><div class="compare-val"><b>Feb</b>£699.57</div><div class="compare-val compare-val--after"><b>Mar</b>£4,355.43</div></div></div>
        </div>
        <span class="source">Source: Klaviyo business performance summary for 1-28 Feb 2025 and 1-29 Mar 2025. Client name withheld. Historical result, not a guarantee.</span>
      </div>
    </div>
  </div>
</section>

<section class="case" id="ppe">
  <div class="shell case-grid">
    <aside class="case-aside reveal">
      <div class="case-tag">PPE ecommerce · deliverability recovery</div>
      <h2 class="h2">Sender score 20 to 91. <span class="accent-text">In 29 days.</span></h2>
      <p class="lead">A PPE ecommerce brand whose emails had stopped landing where they should. We fixed the reputation problem while the campaigns kept going out.</p>
      <dl class="case-facts">
        <div class="case-fact"><dt>Sector</dt><dd>PPE ecommerce</dd></div>
        <div class="case-fact"><dt>Window</dt><dd>29 days</dd></div>
        <div class="case-fact"><dt>Platform</dt><dd>Klaviyo</dd></div>
        <div class="case-fact"><dt>Scope</dt><dd>Deliverability diagnosis and sender reputation recovery</dd></div>
        <div class="case-fact"><dt>Result</dt><dd>Score 20 → 91, no campaigns paused</dd></div>
      </dl>
      <p class="source" style="margin-top:16px">Client name withheld. <a href="https://contra.com/community/fAQaAtQg-diagnose-klaviyo-email-deliverability-and-gmail" target="_blank" rel="noopener" style="text-decoration:underline;text-underline-offset:3px;color:var(--accent-deep)">Read the original breakdown on Contra ↗</a></p>
    </aside>
    <div class="case-body reveal" data-delay="1">
      <h3>The starting point</h3>
      <p>A Klaviyo sender score of <strong>20</strong> is about as bad as it gets. Inbox providers had little reason to trust the mail, open rates were stuck around 31%, clicks were barely half a percent, and unsubscribes were climbing. Spending more on campaigns would only have poured traffic into a leaky bucket.</p>
      <h3>What changed</h3>
      <p>We worked through the account from the domain up: authentication, list quality and sending habits, and rebuilt trust with inbox providers. Just as important: <strong>we did not pause campaigns</strong> to manufacture a prettier number. The programme kept sending while it healed.</p>
      <h3>What happened</h3>
      <p>Inside 29 days, the sender score moved from 20 to <strong>91</strong>. Open rate nearly doubled, click rate more than doubled, and the unsubscribe rate fell to almost nothing.</p>
      <div class="case-metrics">
        <div class="case-metric"><b>20 → 91</b><span>Klaviyo sender score</span></div>
        <div class="case-metric"><b>31.1% → 60.5%</b><span>Open rate</span></div>
        <div class="case-metric"><b>0.51% → 1.23%</b><span>Click rate</span></div>
        <div class="case-metric"><b>2.40% → 0.21%</b><span>Unsubscribe rate</span></div>
      </div>
      <div class="evidence">
        <h3>Before and after</h3>
        <div class="compare-panel">
          <div class="compare-row"><div class="compare-row__label">Sender score</div><div class="compare-pair"><div class="compare-val"><b>Day 1</b>20</div><div class="compare-val compare-val--after"><b>Day 29</b>91</div></div></div>
          <div class="compare-row"><div class="compare-row__label">Open rate</div><div class="compare-pair"><div class="compare-val"><b>Before</b>31.1%</div><div class="compare-val compare-val--after"><b>After</b>60.5%</div></div></div>
          <div class="compare-row"><div class="compare-row__label">Click rate</div><div class="compare-pair"><div class="compare-val"><b>Before</b>0.51%</div><div class="compare-val compare-val--after"><b>After</b>1.23%</div></div></div>
          <div class="compare-row"><div class="compare-row__label">Unsubscribes</div><div class="compare-pair"><div class="compare-val"><b>Before</b>2.40%</div><div class="compare-val compare-val--after"><b>After</b>0.21%</div></div></div>
        </div>
        <span class="source">Source: client Klaviyo account, 29-day window. No campaigns paused during the recovery. Historical result, not a guarantee.</span>
      </div>
    </div>
  </div>
</section>

<section class="case" id="canada">
  <div class="shell case-grid">
    <aside class="case-aside reveal">
      <div class="case-tag">Canadian ecommerce · Klaviyo flows</div>
      <h2 class="h2">Flows that kept earning <span class="accent-text">after the setup.</span></h2>
      <p class="lead">This brand already had traffic and subscribers. Email revenue was inconsistent because the flows were missing or badly structured. So we rebuilt them around behaviour, not volume.</p>
      <dl class="case-facts">
        <div class="case-fact"><dt>Market</dt><dd>Canada</dd></div>
        <div class="case-fact"><dt>Platform</dt><dd>Klaviyo</dd></div>
        <div class="case-fact"><dt>Scope</dt><dd>Flow rebuild, conditional SMS/email routing, overlap control</dd></div>
        <div class="case-fact"><dt>Result</dt><dd>CA$7.53K email flow revenue + CA$2.25K SMS</dd></div>
      </dl>
    </aside>
    <div class="case-body reveal" data-delay="1">
      <h3>The starting point</h3>
      <p>Traffic was fine. Subscribers were there. But email revenue depended on how often someone remembered to hit send. The flows that should have carried the baseline were either absent or wired in a way that leaked revenue.</p>
      <h3>What changed</h3>
      <ul>
        <li>Rebuilt flow logic with clear triggers and conditions.</li>
        <li>Used a conditional split to route subscribers by SMS eligibility.</li>
        <li>Sent through the most effective channel for each person instead of treating email and SMS as separate broadcasts.</li>
        <li>Removed overlapping messages so subscribers stopped getting hit twice and skipping both.</li>
      </ul>
      <p>The focus was clean structure and intent-based automation, not more sends.</p>
      <h3>What happened</h3>
      <p>The email path settled at a <strong>58.5% open rate</strong> and an <strong>8% click rate</strong>, generating <strong>CA$7.53K</strong> in flow revenue. The SMS branch added <strong>CA$2.25K</strong> from the 22.3% of subscribers who could receive a text: incremental revenue, not a replacement.</p>
      <div class="case-metrics">
        <div class="case-metric"><b>CA$7.53K</b><span>Email flow revenue</span></div>
        <div class="case-metric"><b>58.5%</b><span>Open rate, email path</span></div>
        <div class="case-metric"><b>8%</b><span>Click rate, email path</span></div>
        <div class="case-metric"><b>CA$2.25K</b><span>SMS flow revenue</span></div>
      </div>
      <div class="evidence">
        <h3>The split, in plain numbers</h3>
        <div class="compare-panel">
          <div class="compare-row"><div class="compare-row__label">SMS eligible</div><div class="compare-pair"><div class="compare-val"><b>22.3%</b>6,407 subscribers</div><div class="compare-val compare-val--after"><b>SMS #1</b>CA$2.25K · 1.3% placed order</div></div></div>
          <div class="compare-row"><div class="compare-row__label">Email only</div><div class="compare-pair"><div class="compare-val"><b>77.7%</b>22,386 subscribers</div><div class="compare-val compare-val--after"><b>Email #1</b>CA$7.53K · 1.4% placed order</div></div></div>
          <div class="compare-row"><div class="compare-row__label">Email delivery</div><div class="compare-pair"><div class="compare-val"><b>Delivered</b>5,621</div><div class="compare-val compare-val--after"><b>Engagement</b>3,290 opens · 451 clicks</div></div></div>
        </div>
        <span class="source">Source: Klaviyo flow dashboard screenshot for the period shown. Single flow; client name withheld. Historical result, not a guarantee.</span>
      </div>
    </div>
  </div>
</section>

<section class="case" id="publisher">
  <div class="shell case-grid">
    <aside class="case-aside reveal">
      <div class="case-tag">Multi-title publisher · MailerLite rebuild</div>
      <h2 class="h2">From 11.6% to 41.1% opens. <span class="accent-text">On 53.7% fewer emails.</span></h2>
      <p class="lead">A six-title floral publisher was mailing a flat, unclassified list. We rebuilt the account from the ground up (domains, data, forms, routing and lifecycle), so the list finally knew who was on it.</p>
      <dl class="case-facts">
        <div class="case-fact"><dt>Sector</dt><dd>Multi-title floral publishing</dd></div>
        <div class="case-fact"><dt>Period</dt><dd>2024 baseline vs Jan-Oct 2026</dd></div>
        <div class="case-fact"><dt>Stack</dt><dd>MailerLite, Tally, Make.com, Shopify, WordPress</dd></div>
        <div class="case-fact"><dt>Scope</dt><dd>8 domains, list clean, data model, 5 forms, 3 scenarios, 6 workflows</dd></div>
        <div class="case-fact"><dt>Result</dt><dd>11.6% → 41.1% opens · 0.54% → 3.70% clicks</dd></div>
      </dl>
    </aside>
    <div class="case-body reveal" data-delay="1">
      <h3>The starting point</h3>
      <p>One MailerLite account served six titles across print, digital and e-commerce. A subscriber could be a retail florist, a print reader, an advertiser prospect and a FlowerBox buyer at the same time, and the account had no reliable way to tell them apart.</p>
      <p>The 2024 campaign log showed the cost: <strong>107 campaigns, 3.50 million emails, an average of 32,712 recipients per send, 11.63% opens and 0.54% clicks.</strong> Every dormant address was paid for on every send.</p>
      <h3>What we built</h3>
      <ul>
        <li><strong>Foundation.</strong> Authenticated all eight brand sending domains with SPF and DKIM. Removed 1,649 subscribers inactive for 3+ years and 686 inactive for 1-2 years, staged 1,145 more, and settled the list at roughly <strong>19,988</strong>.</li>
        <li><strong>Data model.</strong> Custom fields for identity, geography, 19 business types with advertiser-prospect flags, print eligibility, print status and source tracking. Consolidated duplicate legacy fields so automations pointed at canonical data.</li>
        <li><strong>Five signup forms, four routes.</strong> Purpose-built Tally forms for general newsletter, free US print, international reader, wholesale bulk request and advertiser referral. Three Make.com scenarios stamped brand origin, source and partner source on each subscriber, then routed US print-eligible, international digital, wholesaler or advertiser referral.</li>
        <li><strong>Lifecycle and launch.</strong> A preference centre, six workflows (welcome, print upsell, print re-verification, evergreen re-engagement, wholesale distribution, monthly print reminder), <code>?partner_source=</code> referral links, embeds for six brand sites and a full handoff document.</li>
      </ul>
      <h3>What happened</h3>
      <p>In Jan-Oct 2026 the account ran <strong>221 campaigns and 1.62 million emails</strong>, with an average of 7,332 recipients per campaign. Opens landed at <strong>41.07%</strong>, clicks at <strong>3.70%</strong> and CTOR at <strong>9.00%</strong>. Hard bounces fell to 0.11%; spam complaints stayed at 0.01%.</p>
      <p>The 2027 Advertising Series to segmented advertisers sent 7,630 emails at 39.61% opens, 5.37% clicks and zero spam complaints. Across 123 campaigns with orders, Shopify recorded <strong>223 attributed orders and $31,488.64 in 30-day click-attributed revenue</strong>.</p>
      <div class="evidence">
        <h3>Before and after</h3>
        <div class="compare-panel">
          <div class="compare-row"><div class="compare-row__label">Open rate</div><div class="compare-pair"><div class="compare-val"><b>2024</b>11.63%</div><div class="compare-val compare-val--after"><b>2026 YTD</b>41.07%</div></div></div>
          <div class="compare-row"><div class="compare-row__label">Click rate</div><div class="compare-pair"><div class="compare-val"><b>2024</b>0.54%</div><div class="compare-val compare-val--after"><b>2026 YTD</b>3.70%</div></div></div>
          <div class="compare-row"><div class="compare-row__label">CTOR</div><div class="compare-pair"><div class="compare-val"><b>2024</b>4.66%</div><div class="compare-val compare-val--after"><b>2026 YTD</b>9.00%</div></div></div>
          <div class="compare-row"><div class="compare-row__label">Avg recipients</div><div class="compare-pair"><div class="compare-val"><b>2024</b>32,712</div><div class="compare-val compare-val--after"><b>2026 YTD</b>7,332</div></div></div>
          <div class="compare-row"><div class="compare-row__label">Emails sent</div><div class="compare-pair"><div class="compare-val"><b>2024</b>3.50M</div><div class="compare-val compare-val--after"><b>2026 YTD</b>1.62M</div></div></div>
        </div>
        <span class="source">Source: MailerLite campaign log, 107 campaigns in 2024 and 221 campaigns in Jan-Oct 2026. Account-level outcomes from the full programme; not solely attributable to our engagement. Revenue is 30-day click-attributed campaign revenue, not total store revenue. Open rates can be inflated by mailbox privacy features; clicks and CTOR are the harder proof. Client anonymised pending written permission.</span>
      </div>
      <div class="evidence">
        <h3>Status note, 16 December 2026</h3>
        <p style="margin-top:8px">For accuracy: the account is currently over its free-plan limits and sending has been paused since 26 October 2026. The Make scenarios are inactive and some legacy field and group IDs need remapping before reactivation. The results above come from the delivered engagement and the account’s campaign log, not from a claim that everything is live today.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--paper" id="more">
  <div class="shell">
    <div class="section-head reveal">
      <div class="section-head__main">
        <div class="eyebrow">Also in the portfolio</div>
        <h2 class="h2">More builds, <span class="accent-text">same standard.</span></h2>
        <p class="lead">Not every engagement needs a headline number. These are systems we’re happy to walk you through line by line.</p>
      </div>
      <div class="section-head__aside"><a class="text-link" href="https://contra.com/timolukoya" target="_blank" rel="noopener">See the Contra profile ↗</a></div>
    </div>
    <div class="more-builds reveal">
      <div class="more-build">
        <h3>Test Prep Insight: Kit architecture &amp; segmentation</h3>
        <p>Verified client project. A 13-tag taxonomy across two verticals, two opt-in forms with goal selectors, four sequences and 12 automations that route subscribers by exam level, learning purpose and link-click intent.</p>
        <a class="text-link text-link--sm" href="https://contra.com/p/6sRbqAUN-test-prep-insight-kit-email-architecture-and-segmentation-build" target="_blank" rel="noopener">View project ↗</a>
      </div>
      <div class="more-build">
        <h3>Resort Pathways: email foundation</h3>
        <p>DNS records, sender authentication, domain warming and inbox-safe listing campaigns for a hospitality brand launching new resort opportunities.</p>
        <a class="text-link text-link--sm" href="https://contra.com/p/APlRgvZW-building-a-high-trust-email-foundation-for-resort-pathways" target="_blank" rel="noopener">View project ↗</a>
      </div>
      <div class="more-build">
        <h3>Actimate Labs: email design overhaul</h3>
        <p>A full visual system for a water-filtration and wellness brand: clearer hierarchy, warmer art direction and a mobile-first template kit. The published case reports a 2.0 percentage-point lift in click-through rate.</p>
        <a class="text-link text-link--sm" href="https://contra.com/p/XeYXroNl-actimate-labs-email-marketing-redesign" target="_blank" rel="noopener">View project ↗</a>
      </div>
    </div>
  </div>
</section>

<section class="section section--bone" id="design">
  <div class="shell">
    <div class="section-head reveal">
      <div class="section-head__main">
        <div class="eyebrow">Email design shelf</div>
        <h2 class="h2">Designs shown complete. <span class="accent-text">Header to footer.</span></h2>
        <p class="lead">A mix of client emails and self-initiated concepts. Hover any design and scroll inside it to read the whole email, or open it full size. Nothing here is cut off to fit a template.</p>
      </div>
    </div>
    <div class="work-grid reveal">
      {gallery}
    </div>
    <div class="leaks-foot reveal">
      <p style="margin:0;color:var(--ink)">Want this level of design on your list?</p>
      <a class="text-link" href="contact.html">Book my activation audit {ARROW}</a>
    </div>
  </div>
</section>

<section class="section section--paper">
  <div class="shell">
    <div class="section-head reveal">
      <div class="section-head__main">
        <div class="eyebrow">A client, in their own words</div>
        <h2 class="h2">Don’t take my word for it. <span class="accent-text">Take Nareg’s.</span></h2>
      </div>
    </div>
    <div class="founder-copy reveal" style="max-width:820px">
      <figure class="pullquote" style="margin-top:0;border-top:0;padding-top:0">
        <blockquote style="font-size:var(--fs-xl);max-width:30ch">Timothy built a segmented Kit architecture across 2 verticals: sequences, intent tagging, PDF delivery. Scope expanded and he absorbed it professionally. Will hire again for phase 2.</blockquote>
        <figcaption><strong>Nareg Dermanuelian</strong><span>Client review · 5.0 on Contra · <a href="https://contra.com/timolukoya" target="_blank" rel="noopener" style="text-decoration:underline;text-underline-offset:3px">View profile ↗</a></span></figcaption>
      </figure>
    </div>
  </div>
</section>

<section class="section section--paper big-cta">
  <div class="shell">
    <div class="reveal">
      <div class="eyebrow">Your turn</div>
      <h2 class="h2">Find the revenue already sitting in your account. <span class="accent-text">Then decide.</span></h2>
      <p>The Activation Audit is $297, credited in full toward your Build if you book within 30 days, and comes with a 90-day roadmap. If you want us to build it, you’ll know the scope and the price first.</p>
      <div class="cta-row"><a class="btn btn--primary" href="contact.html">Book my activation audit {ARROW}</a></div>
      <p class="source">$297, credited in full toward your Build if you book within 30 days. Delivered in 3 to 5 business days from access. Yours to keep, even if we never work together.</p>
    </div>
  </div>
</section>
{design_dialog()}
'''



# ---------------------------------------------------------------------------
# PRICING
# ---------------------------------------------------------------------------
def pricing_body():
    plan_check = CHECK
    return f'''
<section class="page-hero">
  <div class="shell">
    <div class="page-hero__grid">
      <div>
        <div class="eyebrow">Pricing</div>
        <h1>Pricing, out in the open. <span class="accent-text">Terms in plain words.</span></h1>
      </div>
      <p class="lead">Every engagement starts with the Activation Audit at $297, credited in full toward your Build if you book within 30 days. Then choose the Build, Engine or advisory option that fits your store today, and move up as you grow. Payment plans are available.</p>
    </div>
  </div>
</section>

<section class="section section--paper section--tight" id="audit">
  <div class="shell">
    <div class="audit-panel reveal">
      <div class="audit-panel__main">
        <div class="eyebrow">Step one, always</div>
        <h2 class="h2">The Email Activation Audit. <span class="accent-text">$297.</span></h2>
        <p class="lead" style="margin-top:16px;max-width:52ch">A 20+ page teardown of your account and a 90-day plan to fix it, built from your real numbers, before you commit to a retainer or decide anything. The full $297 is credited toward whichever Build suits your store if you book within 30 days.</p>
        <div class="audit-includes">
          <div class="audit-include">{plan_check}<div><b>Flow scorecard</b><span>Every core flow graded on logic, timing, offer and revenue.</span></div></div>
          <div class="audit-include">{plan_check}<div><b>Campaign review</b><span>Recent sends: cadence, creative, segmentation and results.</span></div></div>
          <div class="audit-include">{plan_check}<div><b>Deliverability &amp; domain check</b><span>SPF, DKIM, DMARC, domain activation, list hygiene and send sizes.</span></div></div>
          <div class="audit-include">{plan_check}<div><b>List &amp; data health</b><span>Engaged vs dormant, fatigue signs, and the fields or segments that are missing.</span></div></div>
          <div class="audit-include">{plan_check}<div><b>Signup &amp; capture</b><span>Forms, popups and offers, and where subscribers leak before they join.</span></div></div>
          <div class="audit-include">{plan_check}<div><b>Your 90-day roadmap</b><span>Every fix ranked by impact, with the order to do it in.</span></div></div>
        </div>
      </div>
      <div class="audit-panel__side">
        <div class="eyebrow">The practical bits</div>
        <div class="audit-price">$297</div>
        <p>Credited in full toward your Build if you book within 30 days. No obligation to hire us afterward.</p>
        <dl>
          <div class="fact"><dt>Length</dt><dd>20+ pages</dd></div>
          <div class="fact"><dt>Turnaround</dt><dd>3-5 business days</dd></div>
          <div class="fact"><dt>What we need</dt><dd>Collaborator access + NDA</dd></div>
          <div class="fact"><dt>Ownership</dt><dd>Yours to keep, either way</dd></div>
        </dl>
        <a class="btn btn--light btn--block" href="contact.html">Book my activation audit {ARROW}</a>
        <p class="source" style="color:var(--muted-dark);text-align:center">Not sure it fits your store? Send the form anyway. I’ll tell you honestly.</p>
      </div>
    </div>
  </div>
</section>

<section class="section" id="plans">
  <div class="shell">
    <div class="section-head reveal">
      <div class="section-head__main">
        <div class="eyebrow">Monthly &amp; project pricing</div>
        <h2 class="h2">A suitable option at <span class="accent-text">every store size.</span></h2>
        <p class="lead">Every store is at a different stage, so there is no single package you have to fit into. Every engagement starts with the Activation Audit at $297, credited in full toward your Build if you book within 30 days. Then choose the Build and Engine level that suits your store today, and move up as you grow. Payment plans are available.</p>
      </div>
    </div>
    {pricing_cards("page")}
    {pricing_note()}

    <div class="pricing-compare reveal" aria-label="Compare plans">
      <table>
        <thead>
          <tr><th scope="col">What changes</th><th scope="col">The Build</th><th scope="col">The Engine</th><th scope="col">Advisory &amp; fixes</th></tr>
        </thead>
        <tbody>
          <tr><th scope="row">From</th><td data-plan="The Build">$950</td><td data-plan="The Engine">$1,250 / month</td><td data-plan="Advisory &amp; fixes">$450</td></tr>
          <tr><th scope="row">Levels</th><td data-plan="The Build">Starter / Core / Growth</td><td data-plan="The Engine">Lite / Core / Growth</td><td data-plan="Advisory &amp; fixes">Single Flow Fix / Advisory / Custom</td></tr>
          <tr><th scope="row">Campaigns a month</th><td data-plan="The Build">None</td><td data-plan="The Engine">4+ by level</td><td data-plan="Advisory &amp; fixes">Advisory only</td></tr>
          <tr><th scope="row">Core flows</th><td data-plan="The Build">Scoped by level</td><td data-plan="The Engine">Optimised at your level</td><td data-plan="Advisory &amp; fixes">One flow rebuilt or rescue scope</td></tr>
          <tr><th scope="row">Reporting</th><td data-plan="The Build">30-day handoff on Growth</td><td data-plan="The Engine">Monthly reporting</td><td data-plan="Advisory &amp; fixes">Monthly plan for your team</td></tr>
          <tr><th scope="row">Term</th><td data-plan="The Build">One-time project</td><td data-plan="The Engine">Matched to your store, pause option</td><td data-plan="Advisory &amp; fixes">Per fix or monthly</td></tr>
          <tr><th scope="row">Best for</th><td data-plan="The Build">Building the foundation</td><td data-plan="The Engine">Running email every month</td><td data-plan="Advisory &amp; fixes">In-house teams and one-off leaks</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</section>

<section class="section section--paper section--tight" id="guarantee">
  <div class="shell">
    <div class="guarantee reveal">
      <div>
        <div class="guarantee__seal" aria-hidden="true">
          <span style="font-family:var(--font-display);font-size:2.25rem;line-height:1">30</span>
          <span style="font-size:.625rem;font-weight:600;letter-spacing:.16em;text-transform:uppercase;margin-top:2px">days</span>
        </div>
        <div class="eyebrow">Our promise</div>
        <h2 class="h2">The 30-day <span class="accent-text">launch promise.</span></h2>
        <p class="guarantee__lead">Most agencies ask you to wait two months to see whether they’ll deliver. We’d rather put a date on it.</p>
      </div>
      <div>
        <ul class="guarantee__terms">
          <li><b>01</b><span><strong style="color:#fff">What we promise.</strong> If the core flows in your signed Build or Engine scope are not live within 30 days of kickoff, and the delay is on us, we keep working at no additional charge until they are live.</span></li>
          <li><b>02</b><span><strong style="color:#fff">What “live” means.</strong> Switched on in your email platform and receiving real customer traffic, not sitting in a draft or waiting on a sign-off we already have.</span></li>
          <li><b>03</b><span><strong style="color:#fff">When the clock pauses.</strong> While we’re waiting on access, brand assets, product information, approvals or feedback from your team. It restarts when they arrive.</span></li>
          <li><b>04</b><span><strong style="color:#fff">What happens if we miss it.</strong> We work at no extra charge until the scoped flows are live. No cash refund is offered for fees already earned (including the Activation Audit) or platform costs.</span></li>
          <li><b>05</b><span><strong style="color:#fff">What this is not.</strong> A revenue guarantee. We can’t control your product, traffic, offer or margins. No honest agency can promise a specific return, and we won’t.</span></li>
        </ul>
        <p class="guarantee__not">Applies to The Build and the first 30 days of The Engine once the signed scope and kickoff date are confirmed. The full wording is in your proposal and in our <a href="terms.html#guarantee" style="text-decoration:underline;text-underline-offset:3px;color:#fff">terms</a>.</p>
      </div>
    </div>
  </div>
</section>

<section class="section" id="terms">
  <div class="shell">
    <div class="section-head reveal">
      <div class="section-head__main">
        <div class="eyebrow">Contract terms</div>
        <h2 class="h2">In plain words.</h2>
      </div>
    </div>
    <div class="terms-grid reveal">
      <div class="term"><b>01</b><h3>The audit is $297</h3><p>The full $297 is credited toward your Build if you book within 30 days. If the roadmap is all you need, take it and run.</p></div>
      <div class="term"><b>02</b><h3>A term matched to your store</h3><p>The Engine initial term is matched to your store in the proposal, then month to month. Start at the level that fits and move up as you grow.</p></div>
      <div class="term"><b>03</b><h3>Pause instead of cancel</h3><p>If your store needs a breather, pause The Engine instead of cancelling. Pick back up when the timing is right; the details are set out in your proposal.</p></div>
      <div class="term"><b>04</b><h3>Your accounts stay yours</h3><p>We work as a collaborator. You own the platform, the data and the subscriber relationship. Platform fees are separate.</p></div>
    </div>
  </div>
</section>

<section class="section section--bone" id="faq">
  <div class="shell faq-grid">
    <div class="faq-intro reveal">
      <div class="eyebrow">Pricing FAQ</div>
      <h2 class="h2">Money questions, <span class="accent-text">straight answers.</span></h2>
      <p>If something’s missing, ask before you buy. That’s what the Activation Audit is for.</p>
      <a class="text-link" href="mailto:{EMAIL}?subject=Pricing%20question">Ask me directly {ARROW}</a>
    </div>
    <div class="faq-list reveal" data-delay="1">
      <details class="faq-item" open>
        <summary>Why does the Activation Audit cost $297?</summary>
        <div class="faq-item__body"><p>It’s the best sales call we know. We look inside your actual account and show you what we’d fix first, in order of what it’s worth. The full $297 is credited toward your Build if you book within 30 days, so if you go ahead you do not pay twice. If you take the roadmap and run it yourself, that’s a fine outcome.</p></div>
      </details>
      <details class="faq-item">
        <summary>What if my store is small, or the packages do not fit?</summary>
        <div class="faq-item__body"><p>Then we size the work to your store. Smaller stores usually start with a Starter Build at $950 or Engine Lite at $1,250 a month. Stores with an in-house person often start with Advisory at $497 a month. Payment plans are available on Builds, and the Engine initial term is matched to your store, with a pause option instead of cancellation. If none of the options fit exactly, tell us your stage after the audit and we will scope the version that does. We would rather fit the work to your store than lose you to a package that was the wrong shape.</p></div>
      </details>
      <details class="faq-item">
        <summary>What do you need from me to start a paid engagement?</summary>
        <div class="faq-item__body"><p>Access to your email platform and store data, brand assets, product information, an offer calendar and one decision-maker who can approve copy. We agree the exact scope and start date in writing before any invoice is sent.</p></div>
      </details>
      <details class="faq-item">
        <summary>Do you cap the number of clients you take on?</summary>
        <div class="faq-item__body"><p>No. There is no client cap. The Build, The Engine and the advisory options are sized for different store stages, so you do not have to wait for a slot or squeeze into a package built for a bigger store.</p></div>
      </details>
      <details class="faq-item">
        <summary>Do you offer refunds?</summary>
        <div class="faq-item__body"><p>The Activation Audit is $297, credited in full toward your Build if you book within 30 days. For paid work, the 30-day launch promise applies. Outside that, fees cover work already scheduled and delivered and are non-refundable. We’d rather fix a problem than hide behind a policy.</p></div>
      </details>
      <details class="faq-item">
        <summary>Can you guarantee inbox placement or revenue?</summary>
        <div class="faq-item__body"><p>No. Mailbox providers change the rules and revenue depends on factors outside our control. We fix what is in our control (authentication, domain activation, list quality, cadence, offer and creative) and report honestly on what changes.</p></div>
      </details>
      <details class="faq-item">
        <summary>Do I have to switch email platforms?</summary>
        <div class="faq-item__body"><p>No. We work in Klaviyo, MailerLite, Kit, Omnisend and Constant Contact. A migration is only recommended when the current platform is clearly costing more than it earns, and it’s quoted as its own project.</p></div>
      </details>
    </div>
  </div>
</section>

<section class="section section--paper big-cta">
  <div class="shell">
    <div class="reveal">
      <div class="eyebrow">Start here</div>
      <h2 class="h2">Know what your programme needs <span class="accent-text">before you commit.</span></h2>
      <p>The Activation Audit is $297, credited in full toward your Build if you book within 30 days. Builds start at $950 and Engine plans at $1,250 a month. The roadmap is yours, and the decision stays yours. That’s the whole funnel.</p>
      <div class="cta-row"><a class="btn btn--primary" href="contact.html">Book my activation audit {ARROW}</a></div>
      <p class="source">$297, credited in full toward your Build if you book within 30 days. Delivered in 3 to 5 business days from access. Yours to keep, even if we never work together.</p>
    </div>
  </div>
</section>
'''



# ---------------------------------------------------------------------------
# ABOUT
# ---------------------------------------------------------------------------
def about_body():
    return f'''
<section class="page-hero page-hero--ink">
  <div class="shell">
    <div class="page-hero__grid">
      <div>
        <div class="eyebrow">About Actimvated</div>
        <h1>Most email is almost activated. <span class="accent-text">We finish the job.</span></h1>
      </div>
      <p class="lead">Actimvated is a deliberate misspelling of activated. It’s also a diagnosis: most stores already have the platform, the list and a few flows, sitting at 80%, never switched fully on.</p>
    </div>
  </div>
</section>

<section class="section section--paper">
  <div class="shell founder-grid">
    <figure class="founder-photo reveal">
      <img src="assets/img/founder-timothy.webp" alt="Timothy Olukoya, founder of Actimvated, smiling in a patterned shirt against a yellow background." width="640" height="640">
      <figcaption><strong>Timothy Olukoya</strong><span>Founder · Lagos, Nigeria</span></figcaption>
    </figure>
    <div class="founder-copy reveal" data-delay="1">
      <div class="eyebrow">The short version</div>
      <h2 class="h2">I’m Timothy. <span class="accent-text">I answer every audit myself.</span></h2>
      <p>I started Actimvated because most ecommerce brands don’t have an email problem. They have an activation problem. The platform is paid for. The list exists. A welcome email is technically live and a popup collects addresses. Then nothing: no second email, no cart sequence worth reading, no idea which campaign paid for itself.</p>
      <p>I’ve built email systems for skincare, fragrance, supplements, publishing and education brands across the US, UK, Canada and Denmark, in Klaviyo, MailerLite, Kit, Omnisend and Constant Contact. Some were full rebuilds. Some were a single deliverability fix that unlocked everything else.</p>
      <p>You won’t meet an account manager or a junior. You’ll meet me, and I’ll be the one inside your account. I size the work to the store in front of me, because that’s the only way the work stays good.</p>
      <div class="profile-links">
        <a class="btn btn--primary btn--sm" href="contact.html">Work with me {ARROW}</a>
        <a class="text-link text-link--sm" href="https://contra.com/timolukoya" target="_blank" rel="noopener">Contra profile ↗</a>
        <a class="text-link text-link--sm" href="https://www.linkedin.com/in/olukoyatimothy" target="_blank" rel="noopener">LinkedIn ↗</a>
      </div>
    </div>
  </div>
</section>

<section class="section" id="principles">
  <div class="shell">
    <div class="section-head reveal">
      <div class="section-head__main">
        <div class="eyebrow">How I work</div>
        <h2 class="h2">Five rules I don’t <span class="accent-text">bend.</span></h2>
        <p class="lead">They make some conversations shorter. They make the work better.</p>
      </div>
    </div>
    <div class="principles reveal">
      <article class="principle"><b>01</b><div><h3>Audit before you buy.</h3><p>No retainer until you’ve seen the findings and the plan. If email isn’t your bottleneck, I’ll tell you that too, and you can keep the roadmap.</p></div></article>
      <article class="principle"><b>02</b><div><h3>One job per email.</h3><p>Every email gets one idea, one audience and one next step. If it needs a meeting to explain what it’s asking for, it isn’t ready to send.</p></div></article>
      <article class="principle"><b>03</b><div><h3>The list is people.</h3><p>Suppress the subscribers who never open. Don’t send someone who bought a dog bed an email about cat food. Relevance is the deliverability strategy.</p></div></article>
      <article class="principle"><b>04</b><div><h3>You own your accounts.</h3><p>Your email platform, your data, your subscriber relationship. I work as a collaborator and leave clean documentation behind. No hostage situations.</p></div></article>
      <article class="principle"><b>05</b><div><h3>Say the honest thing.</h3><p>If an open rate is inflated by Apple Mail Privacy, I’ll say so. If a test lost, I’ll say so. If something is outside my control, I’ll say that too.</p></div></article>
    </div>
  </div>
</section>

<section class="section section--bone">
  <div class="shell">
    <div class="founder-grid">
      <div class="founder-copy reveal">
        <div class="eyebrow">What clients say</div>
        <h2 class="h2">Don’t take my word for it. <span class="accent-text">Take Nareg’s.</span></h2>
        <p style="margin-top:16px">A client review from Contra, where I also hold a 5.0 rating across two reviews. One of those projects (the Kit architecture for Test Prep Insight) is formally verified on the platform.</p>
        <figure class="pullquote">
          <blockquote>Timothy built a segmented Kit architecture across 2 verticals: sequences, intent tagging, PDF delivery. Scope expanded and he absorbed it professionally. Clean delivery, strong comms, genuinely useful advice. Will hire again for phase 2.</blockquote>
          <figcaption><strong>Nareg Dermanuelian</strong><span>Client review · 5 May 2026</span></figcaption>
        </figure>
        <div class="profile-links">
          <a class="text-link" href="https://contra.com/timolukoya" target="_blank" rel="noopener">Read the profile on Contra {ARROW}</a>
        </div>
      </div>
      <div class="reveal" data-delay="1">
        <div class="evidence" style="margin-top:0;background:var(--paper)">
          <div class="eyebrow">The practical details</div>
          <dl class="case-facts" style="margin-top:16px">
            <div class="case-fact"><dt>Based in</dt><dd>Lagos, Nigeria</dd></div>
            <div class="case-fact"><dt>Working with</dt><dd>Brands in the US, UK, Canada, Europe &amp; beyond</dd></div>
            <div class="case-fact"><dt>Platforms</dt><dd>Klaviyo, MailerLite, Kit, Omnisend, Constant Contact</dd></div>
            <div class="case-fact"><dt>Best at</dt><dd>Ecommerce brands with 500+ subscribers and something to sell again</dd></div>
            <div class="case-fact"><dt>Not the right fit</dt><dd>Businesses wanting a blast service, a revenue promise or a 24/7 reply</dd></div>
            <div class="case-fact"><dt>Email</dt><dd><a href="mailto:{EMAIL}" style="text-decoration:underline;text-underline-offset:3px">tim@actimvated.com</a></dd></div>
          </dl>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--paper big-cta">
  <div class="shell">
    <div class="reveal">
      <div class="eyebrow">Let’s find out</div>
      <h2 class="h2">See what your email is <span class="accent-text">leaving on the table.</span></h2>
      <p>The Activation Audit is $297, credited in full toward your Build if you book within 30 days, and comes with a 90-day roadmap. You’ll know what I’d fix before you decide whether to hire me.</p>
      <div class="cta-row"><a class="btn btn--primary" href="contact.html">Book my activation audit {ARROW}</a></div>
      <p class="source">$297, credited in full toward your Build if you book within 30 days. Delivered in 3 to 5 business days from access. Yours to keep, even if we never work together.</p>
    </div>
  </div>
</section>
'''



def write_work():
    body = work_body()
    jsonld = inner_jsonld(
        "CollectionPage",
        "Email marketing case studies and results",
        "Real email marketing results across ecommerce, PPE, skincare and publishing accounts, plus the full Actimvated email design shelf.",
        "work.html",
        [("Home", "index.html"), ("Work", "work.html")],
        extra=[{"@type": "ItemList", "name": "Actimvated email marketing case studies", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "UK ecommerce: 4.4x email revenue in 29 days", "url": SITE + "/work.html#uk"},
            {"@type": "ListItem", "position": 2, "name": "PPE ecommerce: sender score 20 to 91 in 29 days", "url": SITE + "/work.html#ppe"},
            {"@type": "ListItem", "position": 3, "name": "Canadian ecommerce: Klaviyo flows that kept earning", "url": SITE + "/work.html#canada"},
            {"@type": "ListItem", "position": 4, "name": "Multi-title publisher: 11.6% to 41.1% opens", "url": SITE + "/work.html#publisher"},
        ]}],
    )
    out = page(
        "Email Marketing Case Studies & Results | Actimvated",
        "Real email marketing results: 4.4x email revenue in 29 days for a UK store, sender score 20 to 91 for a PPE brand, and 11.6% to 41.1% opens.",
        "work.html", body, active="work", extra_head=jsonld)
    (ROOT / "work.html").write_text(out, encoding="utf-8")
    print("wrote work.html")


def write_pricing():
    body = pricing_body()
    faq = {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": "Why does the Activation Audit cost $297?", "acceptedAnswer": {"@type": "Answer", "text": "It is the best sales call we know. We look inside your actual account and show you what we would fix first, in order of what it is worth. The full $297 is credited toward your Build if you book within 30 days, so if you go ahead you do not pay twice. If you take the roadmap and run it yourself, that is a fine outcome."}},
            {"@type": "Question", "name": "What if my store is small, or the packages do not fit?", "acceptedAnswer": {"@type": "Answer", "text": SMALL_STORE_ANSWER}},
            {"@type": "Question", "name": "Do you cap the number of clients you take on?", "acceptedAnswer": {"@type": "Answer", "text": NO_CAP_ANSWER}},
            {"@type": "Question", "name": "Can you guarantee inbox placement or revenue?", "acceptedAnswer": {"@type": "Answer", "text": "No. We fix what is in our control: authentication, domain activation, list quality, cadence, offer and creative, and report honestly on what changes."}},
        ],
    }
    desc = "Email marketing pricing: Activation Audit $297 credited toward your Build, Builds from $950, Engine plans from $1,250 a month, single fixes from $450."
    extra = inner_jsonld(
        "WebPage",
        "Email marketing pricing and guarantee",
        desc,
        "pricing.html",
        [("Home", "index.html"), ("Pricing", "pricing.html")],
        extra=[faq],
    )
    out = page(
        "Email Marketing Pricing & Activation Audit | Actimvated",
        desc,
        "pricing.html", body, active="pricing", extra_head=extra)
    (ROOT / "pricing.html").write_text(out, encoding="utf-8")
    print("wrote pricing.html")

def write_about():
    body = about_body()
    person = {
        "@type": "Person",
        "@id": SITE + "/about.html#timothy",
        "name": "Timothy Olukoya",
        "jobTitle": "Founder and email marketing strategist",
        "url": SITE + "/about.html",
        "sameAs": ["https://contra.com/timolukoya", "https://www.linkedin.com/in/olukoyatimothy"],
        "worksFor": {"@type": "Organization", "@id": SITE + "/#org", "name": "Actimvated", "url": SITE + "/"},
    }
    jsonld = inner_jsonld(
        "AboutPage",
        "About Timothy Olukoya and Actimvated Email",
        "Meet Timothy Olukoya, the founder behind Actimvated's Klaviyo, MailerLite, Kit and Omnisend email work for ecommerce brands.",
        "about.html",
        [("Home", "index.html"), ("About", "about.html")],
        extra=[person],
    )
    out = page(
        "About Timothy Olukoya | Actimvated Email",
        "Meet Timothy Olukoya, the founder behind Actimvated's Klaviyo, MailerLite, Kit and Omnisend email work for ecommerce brands.",
        "about.html", body, active="about", extra_head=jsonld)
    (ROOT / "about.html").write_text(out, encoding="utf-8")
    print("wrote about.html")


# ---------------------------------------------------------------------------
# LEGAL
# ---------------------------------------------------------------------------
def legal_body(toc, prose):
    links = "\n".join(f'<li><a href="#{anchor}">{label}</a></li>' for anchor, label in toc)
    return f'''
<section class="page-hero">
  <div class="shell">
    <div style="max-width:820px">
      <div class="eyebrow" id="top">Legal</div>
      <h1 style="max-width:16ch;margin-top:16px">{prose["h1"]}</h1>
      <p class="updated" style="margin-top:16px;color:var(--muted-dark);font-size:var(--fs-xs)">Last updated: {UPDATED}</p>
    </div>
  </div>
</section>
<section class="section section--paper section--tight" style="padding-bottom:96px">
  <div class="shell legal-layout">
    <nav class="legal-toc" aria-label="On this page">
      <h2>On this page</h2>
      <ul>{links}</ul>
    </nav>
    <div class="prose">
      {prose["body"]}
    </div>
  </div>
</section>
'''


def write_privacy():
    toc = [("who", "Who we are"), ("collect", "What we collect"), ("use", "How we use it"), ("form", "Form delivery"), ("cookies", "Cookies & logs"), ("share", "Sharing"), ("keep", "How long we keep it"), ("rights", "Your choices"), ("security", "Security"), ("changes", "Changes"), ("contact", "Contact")]
    body = f'''
<h2 id="who">Who we are</h2>
<p>This website is operated by Actimvated, a founder-led email marketing practice run by Timothy Olukoya in Lagos, Nigeria. For the purposes of this notice, Actimvated is the controller of the personal data described below. You can reach us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="collect">What we collect</h2>
<p>We only collect what you choose to send us through the audit request form or by email:</p>
<ul>
  <li>Your first name and email address.</li>
  <li>Your store URL, if you share it.</li>
  <li>Your email platform and whatever you write in the “What do you want fixed first?” box.</li>
  <li>Any information you include in a later email or call.</li>
</ul>
<p>We do not ask for passwords, payment details or access to your email platform through this website. Access for an audit is arranged separately after an NDA is signed.</p>

<h2 id="use">How we use it</h2>
<ul>
  <li>To reply to your request and decide whether the audit is a fit.</li>
  <li>To prepare and deliver the audit if we agree to proceed.</li>
  <li>To keep a record of the enquiry and the work for our own admin and legal purposes.</li>
</ul>
<p>We do not add form enquiries to a newsletter, and we do not sell or rent your details. Our lawful bases are taking steps at your request before entering a contract, performing a contract, and our legitimate interest in running and protecting the business.</p>

<h2 id="form">Form delivery</h2>
<p>The audit form is delivered to our inbox through FormSubmit, a form-to-email service. When you submit the form, the fields above are transmitted through FormSubmit’s servers and sent to our email provider. FormSubmit may process technical data such as your IP address to deliver the message and prevent abuse. We do not use the form for any purpose other than receiving and answering your enquiry.</p>

<h2 id="cookies">Cookies and server logs</h2>
<p>This site does not set advertising or analytics cookies and does not run third-party tracking scripts. Fonts are served from this website, not from Google. Our hosting provider may keep standard server logs (such as IP address, browser type, pages requested and timestamps) for security and reliability. If we add privacy-friendly analytics later, we will update this notice and, where required, ask for consent first.</p>

<h2 id="share">Who we share it with</h2>
<p>Only the people and services needed to run the practice: our email provider, our hosting provider, FormSubmit for form delivery, and professional advisers if legally required. If we ever bring in a trusted subcontractor for a specific task, we share only what that task needs and require confidentiality. We do not share your details with advertisers or data brokers.</p>

<h2 id="keep">How long we keep it</h2>
<p>Enquiries that do not become projects are kept for up to 12 months so we can pick up the conversation if you come back. If we work together, project records are kept for as long as needed to deliver the work and meet legal, tax and accounting obligations. You can ask us to delete an enquiry sooner.</p>

<h2 id="rights">Your choices</h2>
<p>Depending on where you live, you may have the right to ask for a copy of your personal data, correct it, delete it, restrict or object to how we use it, or ask us to transfer it. You can also complain to your local data protection authority. To make a request, email <a href="mailto:{EMAIL}">{EMAIL}</a> and I will respond within a reasonable time, normally within 30 days.</p>

<h2 id="security">Security</h2>
<p>We use reputable providers, strong passwords, two-factor authentication where available and access controls. No method of transmission over the internet is perfectly secure, but we take reasonable steps to protect the information you send. Please do not send passwords, card numbers or other sensitive data through the form or by email.</p>

<h2 id="changes">Changes to this notice</h2>
<p>If the way we handle data changes, we will update this page and change the date at the top. Where the change is significant, we will take reasonable steps to let people who have an active project know.</p>

<h2 id="contact">Contact</h2>
<p>Questions about this notice or your data? Email <a href="mailto:{EMAIL}">{EMAIL}</a> with “Privacy” in the subject line.</p>
'''
    jsonld = inner_jsonld("WebPage", "Privacy notice", "How Actimvated collects, uses and protects the personal data you send through the audit form and email.", "privacy.html", [("Home", "index.html"), ("Privacy notice", "privacy.html")])
    out = page("Privacy Notice | Actimvated Email", "How Actimvated collects, uses and protects the personal data you send through the audit form and email.", "privacy.html", legal_body(toc, {"h1": "Privacy notice, without the fog.", "body": body}), extra_head=jsonld)
    (ROOT / "privacy.html").write_text(out, encoding="utf-8")
    print("wrote privacy.html")


def write_terms():
    toc = [("who", "Who we are"), ("audit", "The Activation Audit"), ("paid", "Paid engagements"), ("guarantee", "30-day launch promise"), ("client", "What we need from you"), ("results", "Results & no guarantee"), ("ownership", "Ownership & confidentiality"), ("cancel", "Cancellation"), ("liability", "Liability"), ("law", "Governing law"), ("changes", "Changes"), ("contact", "Contact")]
    body = f'''
<h2 id="who">Who we are</h2>
<p>These terms govern your use of this website and the services provided by Actimvated, a founder-led email marketing practice operated by Timothy Olukoya in Lagos, Nigeria. By requesting an Activation Audit, booking a call or engaging us for paid work, you agree to these terms. If a signed proposal or contract says something different, the signed document wins for that engagement.</p>

<h2 id="audit">The Activation Audit</h2>
<p>The Activation Audit is $297. It is based on the access, data and information you provide, and it is delivered as a written teardown and roadmap with a walkthrough call, normally within 3 to 5 business days from receiving access. The audit is general business advice, not legal, financial, tax or accounting advice. You are free to use it or not. The $297 fee is credited in full toward your Build if you book within 30 days. Booking the Activation Audit does not create an obligation to hire us for further work, and we are not obliged to accept every request.</p>

<h2 id="paid">Paid engagements</h2>
<p>Paid work is scoped and confirmed in writing before it starts. Unless your proposal says otherwise:</p>
<ul>
  <li><strong>The Build</strong> is a fixed-fee, one-time project with three levels: Starter at $950, Core at $1,950 and Growth at $3,500. The $297 Activation Audit fee is credited in full toward your Build if you book within 30 days. The fee is invoiced as set out in your proposal (normally 50% to reserve the start date and 50% before launch), and payment plans are available on Builds.</li>
  <li><strong>The Engine</strong> is a monthly retainer with three levels: Lite at $1,250 per month, Core at $3,500 per month and Growth at $5,500 per month. Its initial term is matched to your store in the signed proposal, then it runs month to month. You can pause The Engine instead of cancelling; paused periods and restart terms are set out in your proposal. Monthly fees are invoiced in advance.</li>
  <li><strong>Advisory and single fixes</strong> include a Single Flow Fix from $450 to $750 (fixed price agreed before work starts), Advisory at $497 per month, and custom-scope work such as migrations, deliverability rescues and multi-store or multi-language programmes, quoted after your audit. They follow the payment schedule in the proposal.</li>
</ul>
<p>All prices are in US dollars unless stated otherwise, and are exclusive of bank transfer charges, taxes and third-party platform fees. You pay Klaviyo or your email platform directly for your subscription and usage. We do not accept responsibility for a platform’s pricing, outages or policy changes.</p>

<h2 id="guarantee">The 30-day launch promise</h2>
<p>This promise applies to The Build and the first 30 days of The Engine once the signed scope and kickoff date are confirmed.</p>
<ul>
  <li><strong>What we promise.</strong> If the core flows in your signed Build or Engine scope are not live within 30 days of kickoff, and the delay is caused by us, we will keep working at no additional charge until they are live.</li>
  <li><strong>What “live” means.</strong> Switched on in your email platform and receiving real customer traffic, not sitting in a draft or waiting on a sign-off we already hold.</li>
  <li><strong>When the clock pauses.</strong> While we are waiting on access, brand assets, product information, approvals or feedback from your team. It restarts when those arrive.</li>
  <li><strong>What happens if we miss it.</strong> The remedy is continued work at no extra charge until the scoped flows are live. No cash refund is offered for fees already earned (including the Activation Audit) or platform costs.</li>
  <li><strong>What it is not.</strong> A revenue, deliverability or ranking guarantee. Those depend on factors outside our control.</li>
</ul>

<h2 id="client">What we need from you</h2>
<p>To deliver well and on time, you agree to provide timely access to your email platform and store data, brand assets, product information, offer details and approvals, and to nominate one decision-maker for sign-off. You confirm that you have the right to share the data and access you give us, and that your subscriber list was collected lawfully. Delays caused by missing access, assets or approvals may move timelines and pause the 30-day promise.</p>

<h2 id="results">Results and no guarantee</h2>
<p>We work hard and show our receipts, but we do not guarantee any specific revenue, open rate, click rate, deliverability, ranking or profit. Case studies, figures and testimonials on this site are historical outcomes for specific accounts and periods. They are not averages, targets or promises. Some are account-level outcomes that result from a wider programme and are not solely attributable to us. Your results depend on your product, offer, traffic, list quality, pricing, margins and decisions.</p>

<h2 id="ownership">Ownership and confidentiality</h2>
<p>When a paid engagement is completed and paid for, you own the deliverables created specifically for you (flows, campaigns, templates and documentation) and the accounts they live in. We may keep general know-how, methods, templates and anonymised learnings, and may reference the work in our portfolio only where anonymity is preserved or you have given permission. Each side will keep the other’s non-public information confidential and use it only for the engagement. We sign client NDAs on request.</p>

<h2 id="cancel">Cancellation</h2>
<p>The Build can be cancelled in writing before the start date for a full refund of any deposit paid, less any third-party costs already committed on your behalf. After work starts, it can be cancelled for the unused portion of the fee, less work completed and costs committed. The Engine initial term is matched to your store in the signed proposal; after that it runs month to month, and you can pause The Engine instead of cancelling as set out in your proposal. We may suspend or end an engagement if fees are overdue, if you ask us to do something unlawful or deceptive, or if the working relationship becomes abusive. We will give you a clear handover of what has been delivered.</p>

<h2 id="liability">Liability</h2>
<p>To the fullest extent permitted by law, Actimvated is not liable for indirect, incidental, special or consequential losses, lost profits, lost revenue, lost data or reputational harm arising from the services or this website. Our total liability for any claim relating to an engagement is limited to the fees you paid us for that engagement in the three months before the claim arose. Nothing in these terms limits liability that cannot be limited by law.</p>

<h2 id="law">Governing law</h2>
<p>These terms are governed by the laws of the Federal Republic of Nigeria. The parties will try in good faith to resolve any dispute by discussion first. If that fails, the courts of Lagos State, Nigeria have jurisdiction, unless your local consumer law gives you a different right that cannot be waived.</p>

<h2 id="changes">Changes</h2>
<p>We may update these terms from time to time. The date at the top shows the latest version. Changes apply to future engagements; the terms in your signed proposal govern work already under way.</p>

<h2 id="contact">Contact</h2>
<p>Questions about these terms or a project? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
'''
    jsonld = inner_jsonld("WebPage", "Terms and guarantee", "Terms for Actimvated Activation Audits and paid email marketing engagements, including the 30-day launch promise and its clear conditions.", "terms.html", [("Home", "index.html"), ("Terms", "terms.html")])
    out = page("Terms & Guarantee | Actimvated Email", "Terms for Actimvated Activation Audits and paid email marketing engagements, including the 30-day launch promise and its clear conditions.", "terms.html", legal_body(toc, {"h1": "Terms, without the fine-print games.", "body": body}), extra_head=jsonld)
    (ROOT / "terms.html").write_text(out, encoding="utf-8")
    print("wrote terms.html")

# ---------------------------------------------------------------------------
# CONTACT
# ---------------------------------------------------------------------------
def contact_body():
    return f"""
<section class="page-hero">
  <div class="shell">
    <div class="page-hero__grid">
      <div>
        <div class="eyebrow">Activation Audit · $297</div>
        <h1>Tell me what’s <span class="accent-text">leaking.</span></h1>
      </div>
      <p class="lead">Five fields, two minutes. I’ll reply within one business day with a straight answer on fit, what access I need and the next step to book the $297 Activation Audit.</p>
    </div>
  </div>
</section>

<section class="section section--bone" id="contact">
  <div class="shell contact-grid">
    <div class="contact-aside reveal">
      <div class="eyebrow">What happens next</div>
      <h2 class="h2">No pitch deck. <span class="accent-text">Just a plan.</span></h2>
      <p>You don’t need a brief. Tell me where the store is and what feels stuck, and I’ll take it from there.</p>
      <div class="contact-steps">
        <div class="contact-step"><b>01</b><div><strong>I reply within one business day.</strong><span>With a straight answer on fit and the next step.</span></div></div>
        <div class="contact-step"><b>02</b><div><strong>We sign an NDA and get access.</strong><span>Collaborator access to your email platform and read access to store data. Nothing else.</span></div></div>
        <div class="contact-step"><b>03</b><div><strong>Your audit lands in 3-5 business days from access.</strong><span>20+ pages, a ranked 90-day roadmap and a 30-minute walkthrough. $297, credited in full toward your Build if you book within 30 days.</span></div></div>
        <div class="contact-step"><b>04</b><div><strong>You decide.</strong><span>Take the roadmap and run, or we scope the build together. No pressure either way.</span></div></div>
      </div>
      <p class="contact-direct">Prefer email? <a href="mailto:{EMAIL}?subject=Activation%20audit%20question">{EMAIL}</a>. I read it myself.</p>
    </div>

    <form class="contact-form reveal" data-contact-form action="{FORM_ENDPOINT}" method="POST" novalidate>
      <input type="hidden" name="_subject" value="New activation audit request from email.actimvated.com">
      <input type="hidden" name="_next" value="{SITE}/thank-you.html">
      <input type="hidden" name="_template" value="table">
      <input type="hidden" name="_captcha" value="false">
      <div style="display:none" aria-hidden="true"><label>Leave this empty <input type="text" name="_honey" tabindex="-1" autocomplete="off" data-ignore></label></div>

      <div class="form-head">
        <div>
          <h2 class="h2">Request the Activation Audit</h2>
          <p>$297, credited in full toward your Build if you book within 30 days. No newsletter.</p>
        </div>
        <span class="form-badge">Reply in 1 business day</span>
      </div>

      <div class="field">
        <label for="first-name">First name <span class="req" aria-hidden="true">*</span></label>
        <input id="first-name" name="First name" type="text" autocomplete="given-name" placeholder="Ada" required aria-required="true">
        <span class="field__help">So I know who I’m writing to.</span>
        <span class="field__error" role="alert"></span>
      </div>

      <div class="field">
        <label for="email">Email <span class="req" aria-hidden="true">*</span></label>
        <input id="email" name="email" type="email" autocomplete="email" inputmode="email" placeholder="ada@yourstore.com" required aria-required="true">
        <span class="field__help">The best address to reach you. I reply from {EMAIL}.</span>
        <span class="field__error" role="alert"></span>
      </div>

      <div class="field">
        <label for="store-url">Store URL</label>
        <input id="store-url" name="Store URL" type="url" autocomplete="url" inputmode="url" placeholder="https://yourstore.com">
        <span class="field__help">If it’s live. A Shopify preview link or a product page works too.</span>
        <span class="field__error" role="alert"></span>
      </div>

      <div class="field">
        <label for="platform">Email platform <span class="req" aria-hidden="true">*</span></label>
        <select id="platform" name="Email platform" required aria-required="true">
          <option value="">Choose one…</option>
          <option>Klaviyo</option>
          <option>MailerLite</option>
          <option>Kit (ConvertKit)</option>
          <option>Omnisend</option>
          <option>Constant Contact</option>
          <option>Something else / not sure yet</option>
        </select>
        <span class="field__help">The one you’re on now. “Not sure” is a valid answer.</span>
        <span class="field__error" role="alert"></span>
      </div>

      <div class="field">
        <label for="goal">What do you want fixed first?</label>
        <textarea id="goal" name="Message" rows="4" placeholder="Optional. One or two lines is plenty, e.g. “flows barely earn” or “opens fell off a cliff”."></textarea>
        <span class="field__help">Optional. Plain English beats a brief.</span>
        <span class="field__error" role="alert"></span>
      </div>

      <p class="form-status" data-form-status role="alert" hidden></p>

      <div class="form-foot">
        <button class="btn btn--accent btn--block" type="submit">Send my audit request {ARROW}</button>
        <span class="source">By sending this you agree to the <a href="privacy.html">privacy notice</a>. I use your details to reply and prepare your audit. Nothing else.</span>
      </div>
    </form>
  </div>
</section>

<section class="section section--tight section--paper">
  <div class="shell">
    <div class="leaks-foot reveal" style="margin-top:0">
      <p style="margin:0;color:var(--ink)">Not ready to ask for the audit? See what we’ve built first.</p>
      <a class="text-link" href="work.html">Read the case studies {ARROW}</a>
    </div>
  </div>
</section>
"""


def write_contact():
    body = contact_body()
    jsonld = inner_jsonld(
        "ContactPage",
        "Book an Email Activation Audit",
        "Request the $297 Activation Audit for your ecommerce store. Credited toward your Build if booked within 30 days. Reply in 1 business day; audit in 3-5 days.",
        "contact.html",
        [("Home", "index.html"), ("Contact", "contact.html")],
    )
    out = page(
        "Book an Email Activation Audit | Actimvated",
        "Request the $297 Activation Audit for your ecommerce store. Credited toward your Build if booked within 30 days. Reply in 1 business day; audit in 3-5 days.",
        "contact.html", body, extra_head=jsonld)
    (ROOT / "contact.html").write_text(out, encoding="utf-8")
    print("wrote contact.html")


def thank_you_body():
    return f"""
<section class="page-hero">
  <div class="shell">
    <div style="max-width:960px">
      <div class="eyebrow">Request received</div>
      <h1 style="max-width:13ch">Thank you. <span class="accent-text">Here’s what happens next.</span></h1>
      <p class="lead" style="margin-top:24px">Your note is with me. I reply within one business day, Monday to Friday, Lagos time. If it’s urgent, email <a href="mailto:{EMAIL}" class="thank-you-link">{EMAIL}</a>.</p>
    </div>
  </div>
</section>

<section class="section section--bone">
  <div class="shell">
    <div class="next-grid reveal">
      <div class="next-step"><b>01</b><h3>I read it myself.</h3><p>Within one business day you get a straight reply: fit, questions, next step. No automated sequence.</p></div>
      <div class="next-step"><b>02</b><h3>We sign an NDA and get access.</h3><p>If it’s a fit, I send a short NDA, confirm the $297 Activation Audit and ask for collaborator access to your email platform and store data.</p></div>
      <div class="next-step"><b>03</b><h3>Your audit lands in 3-5 days.</h3><p>20+ pages, a ranked 90-day roadmap and a 30-minute call to walk through it. Yours to keep. The $297 is credited in full toward your Build if you book within 30 days.</p></div>
    </div>
    <div class="cta-row" style="margin-top:40px">
      <a class="btn btn--primary" href="work.html">Read a case study while you wait {ARROW}</a>
      <a class="text-link" href="index.html">Back to home {ARROW}</a>
    </div>
    <p class="source" style="margin-top:24px;max-width:60ch">No newsletter. No automated sales sequence. Just a reply from me.</p>
  </div>
</section>
"""


def write_thank_you():
    out = page(
        "Request received | Actimvated Email",
        "Your activation audit request has been received. I reply within one business day, Monday to Friday, Lagos time.",
        "thank-you.html", thank_you_body(), robots="noindex, follow")
    (ROOT / "thank-you.html").write_text(out, encoding="utf-8")
    print("wrote thank-you.html")


def write_404():
    body = """
<section class="section big-cta" style="padding-top:190px;padding-bottom:128px">
  <div class="shell">
    <div class="error-code" aria-hidden="true">404</div>
    <div class="eyebrow" style="margin-top:24px">Wrong turn</div>
    <h1 class="h2" style="margin-top:16px;max-width:15ch">This page took an <span class="accent-text">unplanned unsubscribe.</span></h1>
    <p>The link is broken or the page has moved. The good stuff is still one click away.</p>
    <div class="cta-row">
      <a class="btn btn--accent" href="index.html">Back to home """ + ARROW + """</a>
      <a class="text-link" href="work.html">Read the case studies """ + ARROW + """</a>
    </div>
  </div>
</section>
"""
    out = page("Page not found | Actimvated Email", "That page could not be found. Head back to Actimvated or read the email marketing case studies.", "404.html", body, robots="noindex, follow")
    (ROOT / "404.html").write_text(out, encoding="utf-8")
    print("wrote 404.html")


if __name__ == "__main__":
    write_home()
    write_work()
    write_pricing()
    write_about()
    write_contact()
    write_thank_you()
    write_privacy()
    write_terms()
    write_404()
