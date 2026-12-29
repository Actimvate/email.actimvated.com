# Actimvated Email: research, proof and decisions

Last updated: 17 December 2026. This file records the design direction, every proof number on the site and what was deliberately left out.

## 1. V2 design direction (after client critique)

The first build was rejected: sage/cream/rust plus a serif display italic felt like generic AI design, side paddings did not agree, em dashes were a tell, the founder block did not belong on the homepage, the logo was missing, and the email designs looked cropped. V2 was rebuilt from those notes.

| Source the client named | What v2 took | What it did not take |
|---|---|---|
| **Zettler Digital** (`zettlerdigital.com`) | The typography direction. Zettler uses **Degular** for headings and **Inter Tight** for body copy. V2 uses one family, self-hosted **Inter Tight**, throughout, with 500/600 headings and tight tracking. Also a bone/off-white canvas, near-black ink and a clean all-sans, no-italic tone. | Their Shopify/paid-media services, partner logos, client names, or paid Degular font files. Inter Tight is open source. |
| **Email Kong** (`emailkong.com`) | The header structure: brand left, translucent pill nav centre, status pill and bright CTA right, all on a dark hero. V2 uses a floating header that turns into one dark frosted pill on scroll. | Their cinematic photo hero, partner badges, unverified "140+ brands / $59M+" claims, or mint colour. V2 uses a bronze and gold palette pulled from the supplied Actimvated logo. |
| **Magnet Monster** (`magnetmonster.com`) | The second-section behaviour: multiple columns of email mockups moving at different rates inside a fixed tilted frame as the page scrolls. In v2 this became the **hero**: a 280vh section with a sticky stage and three columns of complete emails moving upward, revealing different designs and sections while the copy stays anchored. Revision 3 removed the boxed frame and progress bar. Revision 4 fixed the remaining critique: the copy position and size did not move, but the designs now sit on one plane rotated `-6.5deg` around its top-right corner, with natural card tops, no clipping stage (`overflow: visible`, no panel or border) and no perspective blow-up. At 1440px the first email starts just beside the headline (about 18px away at the headline centre), all three columns are visible at about 251px wide each, the third column top-right starts 28px inside the viewport and the plane overflows off the right and bottom edges. The designs do not fly off on their own; the whole hero only leaves when the section scrolls out. | Red/coral palette, video hero, flat-fee unlimited promise, or partner badges. |
| **Sticky Digital** (`stickydigital.io`) | The horizontal work scroller idea: a full-bleed row of tall email designs cut off by the frame so you can tell each is a real long design, not a thumbnail. Also audit-first funnel, receipts, $4,500/month six-month-minimum pricing structure and plain-word contract terms. | Sage/cream/rust palette, serif display type, 35-40 page audit claim, $5,500-$15,000 upper tiers, or team-of-people wording. |
| **YOCTO** (`yocto.agency/ecommerce-email-marketing-agency`) | The work-rail interaction concept: "Drag sideways for more emails, and scroll inside one to read all of it." V2's rail is mouse-draggable, has arrow/keyboard controls and a counter, and every card is a vertical scroll window showing the complete design. Also the audit gameplan offer. | Neon green brutalist look, founder-runs-every-audit claim, partner credentials. |
| **Stimulate** (`stimulate.agency`) | Researched for the requested guarantee. Their site pushes a free audit, month-to-month or six-month choice, and separate platform fees. | **No public guarantee was found** on their site, FAQ, T&Cs or sitemap; T&Cs say refunds are not provided unless stated in a signed contract. V2 does not attribute a guarantee to Stimulate. It uses Actimvated's own 30-day launch promise with explicit terms. |

### Palette and type in v2

- Ink `#0F0E0C`, deep panel `#191713`, deep footer `#090806`.
- Bone `#F4F1E9`, paper `#FBFAF6`, stone `#E8E2D5`.
- One accent: bronze `#855426`, deep `#6B431B`, soft on dark `#E2C07D`, wash `#F1E6D2`.
- Solid warm grays for text; no gradients, blobs, glass cards, serif italics, em dashes or en dashes.
- One font family: Inter Tight variable, 400/500/600, self-hosted (`assets/fonts/InterTight-var.woff2`). No Google Fonts request at runtime.

### Logo

The supplied Actimvated mark (black and metallic gold AV on white) was taken from the 512px source, converted from white background to transparent alpha and trimmed. Revision 5 replaced the 132KB `actimvated-mark.png` header/footer asset with a 128px `assets/img/actimvated-mark.webp` (6KB); the full 512px source stays in `research/logo-original-512.png`. It sits in a bone rounded tile in the header and footer so the black part of the mark is readable on dark surfaces. The same mark is composed into `favicon-32.png`, `apple-touch-icon.png` and `og-image-v4.jpg`.

## 2. Proof used on the site

### A. UK ecommerce store: 4.4x email revenue in 29 days
- Source: user-supplied PDF `https://drive.google.com/file/d/1LTngxoTZ3TF7yLQM2j7CgrWpTn2S1EOq/view` (export filename said "4.5x Email Revenue Growth in a Month").
- Embedded Klaviyo dashboard:
  - 1-28 Feb 2025: total revenue £9,766.15; attributed email revenue £1,049.48 (10.75% of total); campaigns £349.91; flows £699.57.
  - 1-29 Mar 2025: total revenue £17,210.59; attributed email revenue £4,594.27 (26.69% of total); campaigns £238.84; flows £4,355.43.
  - £4,594.27 / £1,049.48 = 4.38x, shown as **4.4x**. The site uses the dashboard figure, not the PDF's 4.5x headline.
- Store name and category were not supplied, so it is called "UK ecommerce store". Week-by-week plan comes from the same PDF.

### B. Canadian ecommerce store: Klaviyo flows
- Source: user-supplied PDF `https://drive.google.com/file/d/1ggQ5DxI9uTQ8W6fnd_0Ix4Sb1sfn8oVv/view`.
- Numbers: **CA$7.53K** email flow revenue; **58.5%** open and **8%** click rate on the email path; **CA$2.25K** SMS flow revenue; conditional split **22.3% / 77.7%**; email path delivered 5,621; SMS path delivered 2,086.
- Store name/category were not supplied, so it is called "Canadian ecommerce store".

### C. PPE ecommerce brand: sender score 20 to 91 in 29 days
- Source: user's LinkedIn engagement tracker (`linkedin-engagement-olukoya/tracker.json`, imported from confirmed results, 8 Dec 2026): "Klaviyo deliverability recovery for a PPE ecommerce brand: sender score 20 to 91 in 29 days; open rate 31.1% to 60.5%; click rate 0.51% to 1.23%; unsubscribe rate 2.40% to 0.21%; no campaigns paused. Mention nothing else. Do NOT mention the Trustpilot review flow."
- Site uses exactly those numbers and labels the client "PPE ecommerce brand, name withheld". No Trustpilot mention, no other claims.
- The narrative about authentication, list quality and sending habits is a general description of a deliverability recovery, not a list of undocumented tactics.

### D. Multi-title floral publisher: 11.6% to 41.1% opens on 53.7% fewer emails
- Source: `mailerlite-review/CASE-STUDY.md`, `NUMBERS-CHEATSHEET.md` and `raw/campaigns-merged.json` (MailerLite account audit, 16 Dec 2026; confirmed delivery record; Make scenarios inspected live).
- 2024 full year: 107 campaigns, 3,500,191 emails, average 32,712 recipients, **11.63% opens / 0.54% clicks / 4.66% CTOR**.
- Jan-Oct 2026: 221 campaigns, 1,620,351 emails, average 7,332 recipients, **41.07% opens / 3.70% clicks / 9.00% CTOR**.
- Secondary numbers: 8 authenticated sending domains; 1,649 + 686 removed, 1,145 staged, list ~19,988; 19 business types; 5 Tally forms; 3 Make.com scenarios; 4 routing paths; 6 automation workflows; 318 RSS campaigns; 2027 Advertising Series 7,630 sent, 39.61% open, 5.37% click, 0 spam; 123 campaigns with orders, 223 orders, $31,488.64 in 30-day click-attributed revenue.
- Honesty handling: anonymised pending written permission; labelled account-level outcomes not solely attributable to the engagement; revenue is 30-day click-attributed campaign revenue, not total store revenue; open-rate inflation disclosed; status note dated 16 Dec 2026 says account is over free-plan limits, sending paused since 26 Oct 2026, Make scenarios inactive and legacy field/group IDs need remapping before reactivation.

### E. Megan Miracle (supporting note only)
- Contra public project `eYYBUscY-megan-miracle-or-klaviyo-email-deliverability-improvement`: deliverability score **42 to 62 in 30 days**, domain "verified but never activated", campaign 59.55% open / 2.48% click.
- Used only as a one-line supporting note under Deliverability and as the 42-62/30-day fact in the About/services copy. Not merged with the PPE 20-91 case.

### F. Other work listed on `work.html`
- **Test Prep Insight**: Contra project `6sRbqAUN...`, verified client project; 13-tag taxonomy, 2 opt-in forms, 4 sequences, 12 automations; 26 Mar-24 Apr 2026.
- **Resort Pathways**: Contra project `APlRgvZW...`; DNS, sender authentication, domain warming, listing campaigns.
- **Actimate Labs**: Contra project `XeYXroNl...`; email design overhaul; published case reports a 2.0 percentage-point CTR lift. Site says "the published case reports".

### G. Reviews and profile
- Contra profile `timolukoya`: 5.0 average from 2 reviews (fetched 17 Dec 2026).
- Nareg Dermanuelian (client, 5 May 2026): "Timothy built a segmented Kit architecture across 2 verticals: sequences, intent tagging, PDF delivery. Scope expanded and he absorbed it professionally. Clean delivery, strong comms, genuinely useful advice. Will hire again for phase 2." Used on home? No: founder block and quote are only on `about.html` and `work.html`. The second review (achu chidera, collaborator) was not used.
- Founder photo: Timothy's Contra avatar, cropped square and converted to WebP.
- Links: `https://contra.com/timolukoya`, `https://www.linkedin.com/in/olukoyatimothy`.

## 3. Email design assets (all shown complete in v2)

Full images are 720px wide WebP files (`assets/img/work-{slug}-full.webp?v=6`), each carrying a baked, repeating diagonal `ACTIMVATED / EMAIL.ACTIMVATED.COM` watermark in white with a thin dark outline. The dialog and final CTA use these 720px fulls. Revision 5 added responsive derivatives so the initial page does not download 1.7MB of tall fulls: `work-{slug}-hero-360.webp` and `work-{slug}-hero-600.webp` (complete, uncropped 360w/600w versions for the hero `srcset`), and `work-{slug}-card.webp` (560w uncropped versions for the work rail and Work grid cards). Hero columns show the top of each email and scrolling inside a rail/grid window still reaches the footer, so no thumbnails are cropped. Clean masters live outside the public repo at `C:\Users\user\actimvated-email-masters` and regenerate the watermarked site assets through `research/watermark_designs.py`.

| Site label | Source | Type |
|---|---|---|
| This Scent | Figma `y2JwBYQ7xv3SFCyxeVYjWk`, abandoned checkout group, exported @2x | Abandoned checkout, fragrance |
| Begmann | Figma `6Om0GA3rsxoPmM4TLIH0g3`, CART 2 frame, exported PNG | Cart follow-up, atelier |
| Shower Labs | Figma `PcPdxsxWyKBq34plvkgzUQ`, "SKINCARE LAUNCH BRIEF - SHOWERLABS" frame, exported JPG | VIP launch, skincare |
| Liquid I.V. | Figma `2kgDnNmRoCBqQKh8hlLEQo` (file named BREVITE), "Layer 19 1" frame, exported PNG | Welcome campaign, hydration |
| Lumya | Drive folder `1M6ls-R-kCEDANogdUQtKiE89e-XOfBmW`, `Follow-up-campaign.png` | Final-hours reminder, beauty |
| Whiskey Road Hat Co. | Figma `fh3zZG2oMwETIrzBNEVt2K`, "whiskeyroadhatco" frame, exported PNG | Campaign, western |
| The Pink Room | Same Drive folder, `Shades-of-the-seaseon.png` | Seasonal campaign, hair |
| Dreamydog | Same Drive folder, `Chosing-the-right-bed-size-campaign.png` | Educational campaign, pet |

The gallery and dialog say: "A mix of client emails and self-initiated concepts." Do not remove that until Timothy confirms which pieces are paid client work.

## 4. Offers, pricing and guarantee (updated 26 Dec 2026)

The current source of truth for price and offer copy is the pasted `15-site-update-paste-january-2027.md` (prepared 26 December 2026, approved by Jane 24 December 2026: no client cap, a suitable option for every client, no client lost to an unsuitable price). It supersedes the 23 Dec ladder.

- **Activation Audit: $297.** A 20+ page PDF teardown and 90-day roadmap with a 30-minute walkthrough, delivered in 3 to 5 business days from access, collaborator access + NDA, yours to keep. The full $297 is credited toward your Build if booked within 30 days. There is no free full audit; the only free offer is the agency-specific leak check on one client store.
- **The Build: from $950, one-time.** Starter $950 (signup capture, welcome and abandoned cart flows); Core $1,950 (welcome, cart and checkout, browse, post-purchase and winback foundations, plus segmentation and deliverability setup); Growth $3,500 (full flow suite, campaign calendar, SMS where it fits, 30-day optimisation window). The $297 audit fee comes off whichever Build is chosen. Payment plans are available on Builds.
- **The Engine: from $1,250 per month.** Lite $1,250 (4 campaigns/month, flow optimisation, monthly reporting); Core $3,500 (campaigns, flows, testing and reporting for established stores); Growth $5,500 (higher campaign volume, SMS, structured testing, faster turnaround). The initial term is matched to the store, with a pause option instead of cancellation. The old 6-month minimum is gone.
- **Advisory and single fixes: from $450.** Single Flow Fix $450 to $750 (one flow rebuilt and QA tested, fixed price agreed before work starts); Advisory $497 per month (strategy, QA and a monthly plan for an in-house person); custom scope for migrations, deliverability rescues and multi-store or multi-language programmes, quoted after audit. If none fit, scope the version that does.
- **Pricing section copy:** heading "A suitable option at every store size." and intro "Every store is at a different stage, so there is no single package you have to fit into. Every engagement starts with the Activation Audit at $297, credited in full toward your Build if you book within 30 days. Then choose the Build and Engine level that suits your store today, and move up as you grow. Payment plans are available." Closing line under the cards: "No store should lose revenue because the package was the wrong shape. If price is the only thing in the way, talk to us. There is a version of this that fits."
- **Agency partner route (unchanged):** a stone strip on the homepage between pricing and FAQ: "For agencies" / "Email, handled under your brand.", white-label or referral delivery, a free leak check on one client store, and an "Ask about partner work" mailto button (`subject=Partner%20work`).
- **No client cap:** the old pricing FAQ "How many clients do you take at once? A small number..." and About's "small number of brands at a time" were removed; the pricing FAQ now asks "Do you cap the number of clients you take on?" and answers "No. There is no client cap." with options for different store stages.
- **30-day launch promise (our own, not Stimulate's):** unchanged; applies to The Build and the first 30 days of The Engine once signed scope and kickoff are confirmed. Remedy is extra work, not a cash refund. Explicitly not a revenue guarantee.

## 5. Claims deliberately avoided

- No Klaviyo Platinum/Master/Elite badges or partner-directory claims; none were verified for Actimvated.
- No invented client logos, testimonials, ratings, years in business or aggregate revenue claims. The trust marquee uses official logo files downloaded from each brand's own public website (Leoshield/leoshield.com.au, This Scent/thisscent.dk, Wrapama/wrapama.com, Inkaara/inkaara.com [official spelling of the supplied "Inkaraa"], Florists' Review/floristsreview.com, Megan's Miracle/megansmiraclestudio.com, OC Salsa/estebanconde.com, Resort Pathways/resortpathways.com) and, for Crash Acting, the client-supplied `CRASH ACTING LOGO.png` mark paired with its official site wordmark recoloured dark for the light strip. They are trimmed transparent WebPs totalling 99KB in `assets/img/logos/`. Browser images cannot be made extension-proof, so the design protection is a baked watermark plus casual drag/long-press deterrents, not a technical download block.
- Hero headline is exactly two lines: "Ads bring active income." and "Email makes it passive." Services copy qualifies the positioning line: "No 'passive income' fairy tales, just the unglamorous flows and campaigns that keep sending, testing and earning."
- No revenue guarantee; every case has a source line.
- No fake scarcity; copy says "a small number of brands at a time".
- No third-party tracking or ad pixels. The offer ladder on the site comes from the 26 Dec 2026 January 2027 site update paste: tiered From prices for Build, Engine and Advisory/fixes, no free full audit, no client cap, and only the agency-specific free leak check remains.

## 6. Open items before/after launch

1. **Hosting and DNS: DONE 17 Dec 2026.** Deployed to GitHub Pages at `Actimvate/email.actimvated.com`; proxied Cloudflare CNAME `email` -> `actimvate.github.io`; HTTPS via Cloudflare; HTTP redirects to HTTPS; GitHub custom domain verified.
2. **Form activation: DONE 29 Dec 2026.** The contact form posts to FormSubmit through the endpoint alias `a0cab489050dcaa62cee2667f428abb9`, which maps to `tim@actimvated.com`. The activation email was confirmed, a post-activation test submission arrived, and the live form now uses the alias in its `action` attribute instead of the naked email address. See section 10.
3. **Pricing menu: DONE 26 Dec 2026.** The January 2027 paste superseded the 23 Dec ladder: Activation Audit $297 credited toward your Build; Build from $950 (Starter $950 / Core $1,950 / Growth $3,500); Engine from $1,250/month (Lite $1,250 / Core $3,500 / Growth $5,500) with term matched to store and pause instead of cancellation; Advisory and single fixes from $450 (Single Flow Fix $450-$750, Advisory $497/month); payment plans on Builds; no client cap. See sections 4 and 9.
4. **Design labels:** confirm which gallery pieces were paid client work vs self-initiated concepts so per-card tags can replace the blanket note.
5. **Publisher permission:** optional; if Travis gives written permission for naming and metrics, the anonymised case can be upgraded. Never publish MailerLite screenshots with personal data.
6. **Legal review:** privacy and terms are plain-language drafts covering FormSubmit, no analytics/cookies, and Nigerian governing law. Get them reviewed before relying on them.
7. **Analytics:** none installed. If added, update the privacy notice and add consent if required.
8. **Edge cache and lab bot challenge:** Cloudflare currently returns `cf-cache-status: DYNAMIC` for HTML (TTFB 250-2,200ms in lab runs) and injects its headless-bot challenge script (`/cdn-cgi/challenge-platform/scripts/jsd/main.js`) into Lighthouse runs, adding 1-1.9s of simulated TBT. A Cloudflare Cache Rule to cache HTML at the edge is the remaining TTFB lever; allowlisting verified bots or turning off the challenge for this zone would remove the lab-only penalty. Neither is controlled by the repository.

## 7. Performance and SEO pass (revision 5)

### Load-speed changes
- Header/footer mark: 132KB `actimvated-mark.png` to 6KB 128px `actimvated-mark.webp`.
- Font: one preload URL matching the CSS `@font-face` URL, removing the duplicate 45KB font transfer (2 requests to 1).
- Hero: `srcset` 360w/600w WebPs with `sizes` tuned to the three columns. Only the first image in each column is eager (3 total, `fetchpriority="low"`). The other six use a ratio-preserving SVG placeholder and swap to real sources on the first scroll; the third image in each column remains native-lazy until the track needs it.
- Work rail and grid: 560w card WebPs (904KB total vs 1,665KB for fulls) load through one IntersectionObserver with `rootMargin: 400px 0px`; the dialog and CTA still load the 720w fulls. All 8 cards used to be native-lazy, which on a 390px viewport fetched four fulls (~750KB) before the work section was visible.
- Trust logos: trimmed transparent WebPs (99KB total for 9 logos) loaded eagerly with `fetchpriority="low"` so no logo is blank when the marquee reaches it; the marquee animation only starts when the band is within 5% of the viewport, so it costs nothing during initial load.
- Cache busting: CSS carries `?v=8` (bumped for the 26 Dec pricing tier/badge/note rules); JS, page images and fulls carry `?v=6`; hero/card/logo files have unique names.

### Measured results
- Live baseline Lighthouse mobile (before): Performance 66, FCP 2.7s, LCP 3.4s, Speed Index 7.6s, TBT 560ms, total 1,957KiB. Resource table: ~1.84MB images (eight 110-356KB fulls plus hero repeats), two font transfers, 132KB header mark.
- Final build local Lighthouse mobile (served static, two runs): Performance 77-87, FCP 1.4-1.5s, LCP 3.2s, Speed Index 2.2-2.8s, TBT 270-630ms, CLS 0, total 563KiB; Accessibility 100, Best Practices 100, SEO 100. Initial desktop image requests: 5 (mark, 3 hero images, favicon); mobile initial image requests: 11 (mark, 3 hero 360w images, 6 trust logos loaded by then, favicon); the remaining hero images, cards and third hero row load on scroll or near the work rail.
- Live Lighthouse runs after the change score lower (43-51) even though live byte weight is 482-488KiB: the trace shows Cloudflare's `/cdn-cgi/challenge-platform/scripts/jsd/main.js` consuming 1.1-1.9s of bootup/scripting time and Cloudflare returning HTML as `DYNAMIC` (uncached TTFB 250-2,200ms). Local static runs confirm the page itself is not the cause. A Cloudflare dashboard change is needed if clean live lab scores are required.
- LCP remains the hero lead paragraph; under simulated 4x CPU throttling its paint waits on first layout of the full page. `content-visibility: auto` on `.section` was tested and cut layout time, but broke in-page anchor offsets (#services, #faq, #design, #audit) even after an anchor correction script, so it was removed to keep anchor navigation exact (hash targets land at 112px). The remaining LCP lever is the Cloudflare edge HTML cache/TTFB and real-device rendering.

### SEO changes
- Metadata: unique title (33-56 chars) and description (95-156 chars) per page; home description rewritten for the January 2027 menu to 156 chars, pricing description to 150 chars, contact to 156 chars; Work/About titles and descriptions stay within range; canonical, theme-color and one robots meta per page.
- Robots: `page()` now takes a single `robots` argument; fixed duplicate/conflicting robots tags on Thank-you, Privacy and 404. Thank-you and 404 are single `noindex, follow`; Privacy and Terms are indexable.
- Social: added `og:image:type`, `og:image:alt`, `twitter:image:alt`.
- Structured data (valid JSON, no invented ratings or reviews): home keeps Organization/ProfessionalService + WebSite + FAQPage; Work adds CollectionPage + BreadcrumbList + ItemList (4 case studies linking to `#uk`, `#ppe`, `#canada`, `#publisher`); Pricing replaces its bare FAQ script with a `@graph` of WebPage + BreadcrumbList + FAQPage (same 3 Q&As as the visible FAQ); About adds AboutPage + BreadcrumbList + Person (Timothy Olukoya, founder, Contra and LinkedIn sameAs); Contact adds ContactPage + BreadcrumbList; Privacy and Terms add WebPage + BreadcrumbList.
- Headings: 404 now has an H1 (was H2); every page has exactly one H1.
- Sitemap: lastmod moved to 2026-12-26 in the January 2027 pricing update (was 2026-12-23 and 2026-12-18); still excludes thank-you and 404. Robots.txt still allows everything except `/thank-you.html` and points to the sitemap.
- Images: hero decorative images use empty alt inside the labelled hero gallery; work cards keep descriptive alt; trust logos have brand-name alt; duplicate marquee group is `aria-hidden`.

## 8. Offer-ladder patch (23 Dec 2026, superseded by section 9)

Source: `actimvated-site-patch-2026-12-23.md`, supplied by the client after five agency emails went out. The live site previously offered a free 20+ page audit, Build from $1,500 and Engine from $4,500/month; the patch aligns the site with the ladder Tim is actually selling.

### Changes shipped
- Hero proof band: `$297` / The activation audit / "Credited in full toward The Build".
- Every audit CTA: "Book my activation audit" (header, mobile nav, hero, leak section, process, pricing cards, work, About, pricing CTA, 404, footer). Contact submit stays "Send my audit request" because the form is a request, not payment.
- Supporting notes: "$297, credited in full toward The Build if you book within 30 days. Delivered in 3 to 5 business days from access. Yours to keep, even if we never work together."; shorter variants keep the same first two sentences plus section-specific tail.
- Process step 01: "Activation Audit, $297" plus the credit sentence "The full $297 is credited toward The Build if you proceed within 30 days, so you do not pay twice."
- Pricing preview intro: "Every engagement starts with the Activation Audit. It is $297, and the full amount is credited toward The Build if you book within 30 days."
- Build card: `$1,950 fixed` + `$1,653 due after your audit credit` (home and pricing). Engine card: `$3,500` + `Per month · 6-month minimum, then monthly` (home and pricing).
- FAQ Q1: "What exactly do I get in the Activation Audit?" with "It is $297, credited in full toward The Build if you book within 30 days." added to the answer (visible copy and FAQPage JSON-LD on home). Pricing FAQ updated to "Why does the Activation Audit cost $297?", refunds answer updated, pricing intro/terms/guarantee refund sentence aligned, pricing CTA updated.
- Closing CTA: "Get the Activation Audit and a roadmap that is yours to keep. It is $297, credited in full toward The Build if you decide to go ahead within 30 days. ..." plus new supporting note. Work, About and pricing CTAs use the same ladder.
- Contact page: eyebrow "Activation Audit · $297", lead mentions the $297 Activation Audit, form heading "Request the Activation Audit" with the credit line, "No card / No obligation" removed, step 03 mentions delivery from access and the credit. Contact title/meta/JSON-LD updated. Thank-you and Terms step/legal copy updated.
- Terms page: TOC label "The Activation Audit"; section rewritten for the paid $297 audit, 3 to 5 business days from access, credit in full toward The Build within 30 days and no obligation to hire; "Paid engagements" lists Build $1,950 fixed / $1,653 after credit and Engine $3,500 per month with 6-month minimum; guarantee refund sentence updated; JSON-LD/page description updated; "Last updated" now 23 December 2026.
- Agency partner strip added to the homepage between `#pricing` and `#faq`: stone background (`--stone`), two-column shell grid at ≥900px, header/lead left, body/CTA right, centre-aligned; copy exactly from the patch ("For agencies", "Email, handled under your brand.", white-label/referral paragraph, "Ask about partner work" button linking to `mailto:tim@actimvated.com?subject=Partner%20work`). CSS added under Partner strip; stylesheet cache version bumped to `?v=7`.
- Metadata and schema: home/contact/pricing titles and descriptions updated (0 "free audit"); pricing JSON-LD FAQ updated; home FAQ JSON-LD updated; sitemap lastmod 2026-12-23; no em/en dashes introduced.

### Checks run
- All 9 generated pages: 0 matches for "free audit", "$0", "$1,500", "$4,500" (case-insensitive). Remaining "free" uses are only the agency free leak check, a free US print mention inside the publisher case study, the publisher account's free-plan status, the Lumya email's free gift alt text and "free to use [the audit advice] or not" in the Terms.
- Required copy present: `$297`, `$1,950 fixed`, `$1,653 due after your audit credit`, `$3,500`, partner strip copy, FAQs, step 01, closing CTA. Pricing page contains no "free".
- axe-core WCAG 2.0/2.1 A+AA: 0 violations on all 9 pages, 1440x900 and 390x844; no console errors or failed requests; 0 horizontal overflow at 375, 390, 768, 900, 1024, 1099, 1100, 1200, 1280, 1366, 1440, 1600 and 1920px; anchors land at 112px; rail, dialog and form validation still pass.
- Partner strip measurements: 1440px 404px tall, heading left 56-527px, body 824-1384px, CTA 236x50px; 375px 573px tall, content 20-355px, zero overflow; 1920px shell centred 296-1624px.
- Meta descriptions 95-155 chars and titles 33-56 chars on all pages; one H1 per page; JSON-LD parses; sitemap has 2026-12-23 lastmod.
- Not done: audit billing/collection mechanism (no payment provider connected) and legal review of the revised paid-audit terms remain open. FormSubmit inbox activation was completed separately on 29 Dec 2026 (section 10).

### Legal note
Terms now state the Activation Audit is $297, delivered in 3 to 5 business days from access, credited in full toward The Build within 30 days, and that fees for work scheduled and delivered are non-refundable outside the 30-day launch promise. This matches the patch without inventing a separate audit refund policy; a lawyer should review before relying on it.`

## 9. January 2027 pricing menu (applied 26 Dec 2026)

Source: `15-site-update-paste-january-2027.md`, prepared 26 December 2026 from a live check the same morning. It supersedes the 23 Dec ladder. Approved positioning: Jane, 24 December 2026. No client cap. A suitable option for every client. No client lost to an unsuitable price.

### What changed
- **Homepage Pricing section** keeps its three-card layout but is rewritten: eyebrow Pricing; heading "A suitable option at every store size."; intro exactly as supplied; cards:
  - The Build (One-time), From $950, tiers Starter $950 / Core $1,950 / Growth $3,500, exact body, four tier bullets including "Your $297 audit fee comes off whichever Build you choose", footer link "See what's included".
  - The Engine (Recommended badge + Monthly label as two pills), From $1,250 per month, tiers Lite $1,250 / Core $3,500 / Growth $5,500, exact body, four tier bullets including "Initial term matched to your store, with a pause option instead of cancellation", footer button "Book my activation audit".
  - Advisory and single fixes (Flexible), From $450, tiers Single Flow Fix $450 to $750 / Advisory $497 per month, exact body, four bullets including custom scope and "If none of these fit your store exactly...", footer link "Tell me what you need".
  - Closing line under the cards in `.pricing-note__close` (with "talk to us" linked to contact) followed by the platform-fee/terms note updated for tier levels, payment plans, matched Engine term and pause option.
- **Other homepage edits:** hero note now starts "Start with a free leak check, or the Activation Audit at $297, credited in full toward your Build if you book within 30 days. Options sized to your store, from a single flow fix to a full monthly Engine." plus the delivery/keep line; How it starts step 01 uses "credited toward whichever Build suits your store if you proceed within 30 days"; process-foot line adds "Builds from $950 and Engine plans from $1,250 a month, sized to your store."; FAQ gets the supplied small-store/payment-plan question and answer directly after the Activation Audit question (visible + JSON-LD); audit FAQ last line reads "credited in full toward your Build"; final CTA reads "Builds start at $950 and Engine plans at $1,250 a month, and you will know exactly what your option costs before you decide."
- **Global:** every "toward The Build" became "toward your Build" (hero, stat band, notes, contact, work, about, footer, thank-you, meta, schema, terms). All 6-month Engine references removed.
- **Pricing page:** rebuilt to match, not left on the old single-price ladder. Hero lead describes the menu; audit panel keeps $297 but says credited toward your Build / whichever Build suits the store; plans section uses the same heading, intro, three cards and closing note; comparison table now compares The Build / The Engine / Advisory & fixes with From prices and "Matched to your store, pause option" term; terms grid replaces "Six months, then monthly" / "30 days' notice" with "A term matched to your store" / "Pause instead of cancel"; pricing FAQ adds the small-store question and replaces "How many clients... A small number" with "Do you cap the number of clients you take on? No. There is no client cap..."; bottom CTA mentions Builds from $950 and Engine plans from $1,250 a month; title stays "Email Marketing Pricing & Activation Audit | Actimvated", description rewritten (150 chars).
- **Terms page:** paid engagements rewritten for Build tiers (Starter $950 / Core $1,950 / Growth $3,500, audit fee credited toward your Build if booked within 30 days, payment plans available on Builds), Engine tiers (Lite $1,250 / Core $3,500 / Growth $5,500 per month, initial term matched to store, pause instead of cancelling, monthly invoiced in advance), and Advisory and single fixes (Single Flow Fix $450-$750, Advisory $497/month, custom scope quoted after audit). Cancellation paragraph replaces the old 6-month/30-day-notice Engine clause with the matched-term/pause-to-cancel language. Audit section credit line now says toward your Build. Last updated 26 December 2026.
- **About page:** "I take on a small number of brands at a time..." replaced with "I size the work to the store in front of me, because that's the only way the work stays good." so there is no client-cap contradiction.
- **Contact, Work, Thank-you, Privacy, 404:** all credit-line instances now say "toward your Build"; contact meta/schema updated the same way. Agency partner strip unchanged.
- **Technical:** CSS `.plan__tiers`, `.plan__tags` / `.plan__tag--quiet`, `.plan__list strong`, featured-tier colors and `.pricing-note` grid/close style added; CSS bumped to `?v=8`; `UPDATED` and legal last-updated date 26 December 2026; sitemap lastmod 2026-12-26; titles/meta verified 33-56 and 95-156 chars.

### Checks run
- Required search across all 9 generated pages: 0 matches for "6-month minimum", "6-month initial", "6 months, then monthly", "$1,950 fixed", "$1,653 due", "toward The Build", "toward the Build" and "small number". Also 0 `6-month`, `six month`, `minimum`, `notice period` pricing references in rendered page text.
- Required new prices present on home and Pricing: $950, $1,950, $3,500, $1,250, $5,500, $497, $450. New heading appears once on home and once on Pricing. All three tier sub-lines, closing line, hero edit, step 01 edit, process-foot closing line, new FAQ (home + pricing, visible + JSON-LD), final CTA edit, no-cap FAQ and partner strip verified.
- Layout: 1440px home cards 711px (Build), 743px (Engine, 16px lift), 711px (Advisory); pricing note 183px; 390px cards 709-812px, zero overflow; comparison table 4 columns on desktop, mobile labelled rows. Hero fits 1280x720 (copy bottom 629px), 1100x800 (663px) and 1440x900 (756px) with the longer hero note.
- axe-core WCAG 2.0/2.1 A+AA: 0 violations on all 9 pages at 1440x900 and 390x844. 0 console errors, 0 failed requests, 0 broken links/assets/srcset; 0 horizontal overflow at 375, 390, 768, 900, 1024, 1099, 1100, 1200, 1280, 1366, 1440, 1600, 1920px. Rail, dialog and form validation (3 errors, focuses first name) pass. JSON-LD parses on every page; every page has one H1 and one robots meta; sitemap lastmod 2026-12-26.
- Not done: no payment provider connected for audit or payment plans; legal review of the updated paid-audit credit/refund and Engine pause terms remains open. FormSubmit inbox activation was completed on 29 Dec 2026 (section 10).

### Legal note
The 26 Dec paste describes pause instead of cancellation and payment plans on Builds but does not give a full pause/cancellation schedule. Terms say the initial term, paused periods and restart terms are set out in the proposal, and payment plans are available on Builds and set out in the proposal. This avoids inventing a detailed policy beyond the supplied summary; a lawyer should review before relying on it.

## 10. FormSubmit activation (29 Dec 2026)

The live contact form test triggered FormSubmit's activation email to `tim@actimvated.com`. The activation link was clicked, and a post-activation submission arrived and returned the "Request received" thank-you flow.

FormSubmit recommends replacing the plain inbox address in the form `action` with the random endpoint string issued in its activation email. Applied: `FORM_ENDPOINT = "https://formsubmit.co/a0cab489050dcaa62cee2667f428abb9"` in `research/build_site.py`, regenerated `contact.html`, deployed, and verified with a live test submission. The visible `mailto:` links and email text still show `tim@actimvated.com` normally. The alias is public form configuration, not a secret, so keep it with the contact form code unless the destination inbox or FormSubmit setup changes.
