# Actimvated Email: `email.actimvated.com`

A hand-built static website for Actimvated's email marketing agency: **"Email, activated."**

**Live:** <https://email.actimvated.com/>
**Repo:** <https://github.com/Actimvate/email.actimvated.com>
**Hosting:** GitHub Pages (`main` / root) behind a Cloudflare-proxied CNAME (`email` -> `actimvate.github.io`).

## What changed in v2 (the redesign)

The first build was rejected for looking like a generic premium template: sage/cream/rust palette, serif display italics, em dashes, misaligned side padding, the founder block on the homepage, cropped design cards, and a flat hero. V2 replaces all of that.

- **One font family:** self-hosted **Inter Tight** (the same family Zettler uses for body copy), weights 400/500/600. No serif, no italic clichés. Headings use Inter Tight 500 with tight tracking, in the Zettler spirit.
- **New palette tied to the supplied black-and-gold Actimvated mark:** ink `#0F0E0C`, deep panel `#191713`, bone `#F4F1E9`, paper `#FBFAF6`, warm solid grays, and one bronze accent `#855426` with a warm gold `#E2C07D` on dark. No sage, no cream/rust, no gradients.
- **The supplied Actimvated logo mark** is now used in the header, footer, favicons and OG card, inside a bone tile so the black and gold read on dark surfaces.
- **Email Kong-style floating header:** brand left, translucent pill nav centre, status pill + bronze CTA right. It turns into one dark frosted pill on scroll.
- **Scroll-driven hero, unboxed and slanted:** the hero is a 280vh section with a sticky stage. There is no frame, panel, crop container or progress bar, and the design stage is `overflow: visible`. Three columns of complete emails sit on one plane rotated `-6.5deg` around its top-right corner, so their natural card tops show and the columns lean toward the headline and spill off the right and bottom of the viewport as you scroll. The design tracks move upward at different distances, revealing different designs and sections of each. Copy stays anchored and the hero only leaves when its section scrolls out of view.
- **Two-line hero headline, text untouched:** "Ads bring active income." / "Email makes it passive." Copy stays 55% of the shell at the same size and position as revision 3. At 1440px the copy block is still `[56, 269, 786, 727]` and the headline lines end at 623px and 583px. The first email sits beside the headline (its left edge is about 641px at the headline centre, an 18px gap) and all three columns are visible at about 251px wide each. At 1280px the gap is about 12px. The plane top-right starts at 1412px (28px inside the viewport) and slants off the right edge lower down, so no third column is mostly cropped.
- **January 2027 pricing menu (26 Dec 2026 paste):** the three-card Pricing section now reads "A suitable option at every store size." and is sized for smaller stores and larger ones alike. **The Build** starts from $950 (Starter $950, Core $1,950, Growth $3,500). **The Engine** starts from $1,250 per month (Lite $1,250, Core $3,500, Growth $5,500); the initial term is matched to the store, with a pause option instead of cancellation, and the 6-month minimum is gone. **Advisory and single fixes** starts from $450 (Single Flow Fix $450 to $750, Advisory $497 per month, custom scope quoted after audit). Every card carries the exact send-ready copy and tier bullets from `15-site-update-paste-january-2027.md`; the closing line says no store should lose revenue because the package was the wrong shape, and invites a conversation if price is the only thing in the way. The Activation Audit stays $297 and is "credited in full toward your Build" every time it appears. Hero note, How it starts, FAQ (new small-store/payment-plan question), final CTA, Pricing page, comparison table, contract terms, metadata and FAQ JSON-LD are aligned. Payment plans are stated on Builds; there is no client cap. The agency partner strip is unchanged. All 9 pages have zero matches for "6-month minimum", "$1,950 fixed", "$1,653 due", "toward The Build", "toward the Build" or "small number".
- **Trust logo marquee:** directly below the hero, a bone strip labels "Trusted by" and scrolls the nine brand logos in a seamless CSS marquee: Leoshield, This Scent, Wrapama, Inkaara (the official spelling of the supplied "Inkaraa" name), Florists' Review, Megan's Miracle, OC Salsa, Crash Acting and Resort Pathways. Each logo is a trimmed transparent WebP in `assets/img/logos/`, sourced from the brand site (Crash Acting uses the client-supplied `CRASH ACTING LOGO.png` mark plus its official wordmark recoloured for the light strip). Hovering a logo pauses the scroll and fades that logo to pale black and white. A 40px pause/play button gives keyboard and touch users the same stop control (WCAG 2.2.2); with `prefers-reduced-motion` the logos render as a static wrapped row and the button hides.
- **Load speed:** the 132KB header PNG mark is now a 6KB 128px WebP. The single font preload matches the CSS URL, removing a duplicate 45KB download. Hero images use 360w and 600w WebP variants (`srcset`) with only the first three images eager (`fetchpriority="low"`); the other six load on the first scroll, and the third image in each hero column stays lazy until needed. Work cards use 560w variants and load via IntersectionObserver 400px before they enter view, with the full 720w file reserved for the dialog and final CTA. Initial image requests fell to 5 on desktop and 11 on mobile. Local Lighthouse mobile on the final build: Performance 77-87 (was 64 on the same local setup before the asset pass), FCP 1.4-1.5s, Speed Index 2.2-2.8s, TBT 270-630ms, Accessibility 100, Best Practices 100, SEO 100; total transfer 563KiB against 2,003KiB before. Live lab runs also receive Cloudflare's headless-bot challenge script, which added 1-1.9s of TBT in those runs; the live page itself transferred 482KiB.
- **Technical SEO:** every indexable page has one H1, a unique title (33-56 characters), a unique meta description (95-156 characters), a self-referencing canonical, one robots meta, complete Open Graph and Twitter tags with image alt text, and valid JSON-LD. Structured data now covers Organization, ProfessionalService, WebSite and FAQPage on home; CollectionPage, BreadcrumbList and ItemList on Work; WebPage, BreadcrumbList and FAQPage on Pricing; AboutPage, BreadcrumbList and Person on About; ContactPage and BreadcrumbList on Contact; WebPage and BreadcrumbList on Privacy and Terms. Thank-you and 404 are single `noindex, follow` pages, 404 now has an H1, and `sitemap.xml` carries the 2026-12-26 lastmod date.
- **Design protection, without false promises:** the eight complete email WebPs carry a baked, repeating diagonal watermark ("ACTIMVATED" plus "EMAIL.ACTIMVATED.COM") in white with a thin dark outline so it stays readable on dark, coloured and cream designs. Because it is baked into the pixels it survives Save Image As, right-click download and browser-extension grabs. Markup also sets `draggable="false"` and CSS disables image drag, selection and iOS long-press callouts. Those are casual deterrents only: no public browser image can be made extension-proof, and clean pre-watermark masters are kept outside the repo.
- **Sticky / Yocto-style work scroller:** a horizontal rail of eight complete email designs. Drag it sideways with the mouse, use the arrow buttons or arrow keys, and hover any design and scroll inside it to read from header to footer. Touch users swipe sideways and tap a design to open the full email.
- **Work page shelf:** all eight designs in a three-column grid of tall scroll windows, plus a dialog showing each full email. Nothing is cropped to a thumbnail.
- **Consistent sides:** one `.shell` grid (`max-width: 1440px`, padding `clamp(20px, 3.9vw, 56px)`) owns every section. At 1440px the logo tile, hero copy, work heading, trust label and ledger start at 56px; header CTA and shell sections end at 1384px; the trust logo marquee runs from the label to the viewport's right edge, and the unboxed hero designs deliberately sit outside the shell from just beside the headline to the viewport edge.
- **Final CTA rebuilt as a split section:** the dark CTA now shares its section with a tilted, unboxed Begmann email bleeding in from the right, with the copy and the three next-step columns held to 60% on the left. Works, pricing and about CTA buttons now use the bronze fill so they read as buttons on the dark ground.
- **No em dashes or en dashes** anywhere in the generated HTML. Ranges use hyphens; lists use commas, colons or brackets.
- **Founder section removed from the homepage.** Timothy's story, photo and review live only on `about.html`.
- **No decorative gradients, blobs, stock teams, icon circles or fake badges.** Bronze is the single accent, with one full-bleed bronze feature band for the publisher case.

Read `GERMAINE-PLAN-V2.md` and `GERMAINE-VERIFICATION.md` for the design rules applied and the checked evidence.

## Preview locally

```powershell
cd C:\Users\user\actimvated-email
python -m http.server 8765 --bind 127.0.0.1
```

Open <http://127.0.0.1:8765/>.

## Pages

| File | Purpose |
|---|---|
| `index.html` | Homepage: scroll-driven unboxed hero, nine-brand trust band, stat band ($297 Activation Audit proof), draggable work rail with inner-scroll designs, leak diagnosis, dark services section, ruled receipts ledger, bronze publisher feature, process, full three-card pricing menu (Build from $950, Engine from $1,250/month, Advisory and single fixes from $450), agency partner strip, FAQ with small-store question, dark CTA. No founder block. |
| `work.html` | Four case studies (`#uk`, `#ppe`, `#canada`, `#publisher`), more builds, and the eight-piece complete-design shelf (`#design`). |
| `pricing.html` | Activation Audit ($297, credited toward your Build within 30 days), Build tiers (Starter $950 / Core $1,950 / Growth $3,500), Engine tiers (Lite $1,250 / Core $3,500 / Growth $5,500 per month, term matched to store, pause instead of cancel), Advisory and single fixes (Single Flow Fix $450-$750, Advisory $497/month), comparison table, 30-day launch promise, contract terms, pricing FAQ. |
| `about.html` | The name story, founder story, photo, five principles, client review, practical details. |
| `contact.html` | Five-field audit request form, what happens next, direct email fallback. |
| `thank-you.html` | Post-submission page with concrete next steps (noindex). |
| `privacy.html`, `terms.html` | Plain-language legal drafts (get them reviewed). |
| `404.html` | Not-found page. |

## Assets and code

| Path | Purpose |
|---|---|
| `assets/css/style.css` | One stylesheet: v2 tokens, floating header, sticky slanted hero, logo marquee trust band, drag rail, scroll windows, ledger, plans, legal, contact form, dialog, responsive, reduced motion. |
| `assets/js/main.js` | Header scroll state, mobile nav focus trap, hero scroll progress, deferred hero/card image loading, trust marquee start and pause control, work rail mouse drag + arrows + counter, touch tap-to-open, design dialog, form validation/loading, reveals. |
| `assets/fonts/InterTight-var.woff2` | The single self-hosted variable font (400-600). |
| `assets/img/actimvated-mark.webp` | 128px WebP version (6KB) of the supplied Actimvated mark used in the header and footer; the 132KB PNG was removed. |
| `assets/img/work-*-full.webp` | Complete email designs at 720px wide (8 files, baked Actimvated watermark) used in the dialog and final CTA. URLs carry `?v=6` to bypass cached pre-watermark copies. |
| `assets/img/work-*-hero-360.webp`, `work-*-hero-600.webp` | Responsive watermarked hero variants (16 files) served through `srcset`; 360w for phones, 600w for desktop. |
| `assets/img/work-*-card.webp` | 560px watermarked card variants (8 files) used in the work rail and Work grid; deferred until 400px before view. |
| `assets/img/logos/*.webp` | Nine trimmed transparent brand logo WebPs (99KB total) for the trust marquee. |
| `assets/img/og-image-v4.jpg` | 1200x630 social card built from the final bronze hero composition and two-line headline. |
| `assets/img/favicon-32.png`, `apple-touch-icon.png`, `founder-timothy.webp` | Icons and founder photo. |
| `research/build_site.py` | Generator for all nine HTML pages (shared header, footer, metadata, home, work, pricing, about, contact, legal, thank-you, 404). |
| `research/watermark_designs.py` | Local helper that bakes the watermark into the eight WebPs from clean masters in `C:\Users\user\actimvated-email-masters`. Never put clean masters in the repo or deploy zip. |
| `research/` | Working research, reference screenshots, QA captures and generator helpers; not required at runtime and ignored by git except `build_site.py` and `watermark_designs.py`. |

## Editing and deploying

The nine pages are generated by `research/build_site.py` so the header, footer, logo, metadata and pricing stay consistent. Either edit the generated HTML directly, or edit `research/build_site.py` and run:

```powershell
python research/build_site.py
```

Then commit and push:

```powershell
git add -A
git commit -m "Describe the change"
git push origin main
```

GitHub Pages rebuilds in about a minute. Cloudflare caches assets for up to four hours (`Cache-Control: max-age=14400`) and HTML for ten minutes. CSS carries `?v=8`; JS, page image and full-email URLs carry `?v=6`; hero, card and logo files use their own unique names. When you make a major asset change, bump the version in `page()` / `design_src()` (or purge the Cloudflare cache for `email.actimvated.com`).

### Current hosting details

- GitHub repo: `Actimvate/email.actimvated.com`, public, `main`, root folder.
- GitHub Pages URL: `https://actimvate.github.io/email.actimvated.com/` (redirects to the custom domain).
- `CNAME`: `email.actimvated.com`.
- Cloudflare DNS for `actimvated.com`: `CNAME` · name `email` · target `actimvate.github.io` · **Proxied** · Auto TTL. Cloudflare terminates edge HTTPS and redirects HTTP to HTTPS.
- GitHub reports the custom domain as verified (`protected_domain_state: verified`). GitHub's own cert field may remain empty while Cloudflare proxies the hostname.

## Contact form

The form posts to FormSubmit through its endpoint alias, which maps to `tim@actimvated.com` without putting the plain address in the form action:

```
https://formsubmit.co/a0cab489050dcaa62cee2667f428abb9
```

- **Activation: DONE 29 December 2026.** The activation link sent to `tim@actimvated.com` was clicked, and a post-activation test submission arrived and rendered the "Request received" flow. Submissions arrive as a table and redirect to `https://email.actimvated.com/thank-you.html`.
- The alias is FormSubmit's recommended replacement for a naked email address in the form action. It is public form configuration, not a secret. It lives in `FORM_ENDPOINT` in `research/build_site.py`.
- Hidden fields already included: `_subject`, `_next`, `_template=table`, `_captcha=false` and a `_honey` honeypot.
- To change inbox, update the destination in FormSubmit, then update `EMAIL`, `FORM_ENDPOINT` if FormSubmit issues a new alias, and any remaining hard-coded links in `research/build_site.py`, then regenerate.

## Quality checks run after v2

- **axe-core (WCAG 2.0/2.1 A + AA):** 0 violations on all 9 pages at 1440px and 390px, plus the open design dialog and open mobile navigation.
- **No horizontal overflow** at 375, 390, 768, 900, 1024, 1099, 1100, 1200, 1280, 1366, 1440, 1600 and 1920px across all 9 pages.
- **No console errors or failed local assets**, all internal links and anchors resolve.
- **No em or en dash characters** in any generated HTML file.
- **Interactions tested in Playwright:** hero scroll progress + track transforms at 0/450/900/1350/1750px; rail next button scrolls 432px and updates `02 / 08`; hovering card 2 and wheeling scrolls its inner email `420px`; mouse drag starting on a card moves the rail `432 -> 692`; open full email opens the dialog with the right full asset, Esc closes and returns focus; mobile tap opens the dialog; mobile nav opens with focus trap; invalid form shows 3 field errors and focuses first name.
- **Layout checks (revision 4):** at 1440px H1 is exactly two lines (60px each); copy block is unchanged at `[56, 269, 786, 727]`; the design stage has `overflow: visible`, transparent background and zero border; the plane is rotated `-6.5deg` around its top-right corner; first email top-left is at 624px, 198px and sits about 18px from the headline at its vertical centre; three columns are about 251px wide each; third column top-right is at 1412px, 28px inside the viewport, then overflows right as it descends; natural card tops start at 114-198px, not at a clipped box edge. Mobile and tablet show natural slanted card tops at scroll 0 with zero cropping line. Watermark verified in hero, work rail, Work grid and dialog; 8 WebPs contain the baked mark and cache-busting `?v=6`. Checked 375, 390, 768, 900, 1024, 1099, 1100, 1200, 1280, 1366, 1440, 1600 and 1920px with zero horizontal overflow.
- **Layout checks (revision 7, 26 Dec 2026 January 2027 pricing menu):** final generated HTML has 0 matches across all 9 pages for "6-month minimum", "6-month initial", "6 months, then monthly", "$1,950 fixed", "$1,653 due", "toward The Build", "toward the Build" and "small number", and 0 em/en dashes. Required new copy is present: heading "A suitable option at every store size." on home and Pricing; all seven prices ($950, $1,950, $3,500, $1,250, $5,500, $497, $450); home tier rows "Starter $950 · Core $1,950 · Growth $3,500", "Lite $1,250 · Core $3,500 · Growth $5,500", "Single Flow Fix $450 to $750 · Advisory $497 per month"; Engine price reads "From $1,250" + "per month"; Recommended badge and Monthly label both present; closing line about no store losing revenue to the wrong package present under cards on home and Pricing. Hero note, How it starts step/closing line, new small-store FAQ (visible + home/pricing JSON-LD), audit FAQ last line, final CTA, Pricing lead/menu/comparison table/terms grid/no-cap FAQ/CTA, About narrative, Terms paid engagements/cancellation and all "credited toward your Build" instances verified. 1440px cards: Build 711px, Engine 743px (16px lift), Advisory 711px; pricing note 183px tall in 2-column text block; zero horizontal overflow at 375, 390, 768, 900, 1024, 1099, 1100, 1200, 1280, 1366, 1440, 1600 and 1920px. Hero copy block fits 1280x720 (bottom 629, platforms bottom 629), 1100x800 (bottom 663) and 1440x900 (bottom 756) with the longer note. axe-core 0 WCAG A/AA violations on all 9 pages at 1440x900 and 390x844; 0 console errors/failed requests/missing refs; rail, dialog and form validation (3 errors, first-name focus) pass. Meta descriptions now 95-156 chars (home 156, contact 156, pricing 150), titles 33-56 chars, one H1 per page, single robots meta, canonical, valid JSON-LD (home + pricing FAQ updated), sitemap lastmod 2026-12-26, legal pages "Last updated: 26 December 2026", CSS `?v=8`. Local Lighthouse not rerun for this copy/CSS-only update; performance assets unchanged.
- **Layout checks (revision 6, 23 Dec offer patch):** final generated HTML has 0 matches for "free audit", "$0", "$1,500" and "$4,500" across all 9 pages, 0 old CTAs ("Get my start/request free audit" variants or "Complimentary 20+ page audit"), and 0 em/en dashes. Required ladder copy present: hero proof `$297` / "The activation audit" / "Credited in full toward The Build"; Build card `$1,950 fixed` + `$1,653 due after your audit credit`; Engine card `$3,500` + `Per month · 6-month minimum, then monthly`; process step "Activation Audit, $297"; FAQ Q "What exactly do I get in the Activation Audit?" with the $297 credit line in visible copy and JSON-LD. Homepage partner strip sits between `#pricing` and `#faq`, stone background, max-width 1440 shell: at 1440px 404px tall, heading left 56-527px, body 824-1384px, CTA 236x50px; at 375px 573px tall, 20-355px content, zero overflow; at 1920px shell centred 296-1624px, zero overflow. Pricing page contains no "free" text. Meta descriptions 95-155 chars on all 9 pages; titles 33-56 chars; every page one H1; canonical, single robots meta, OG/Twitter alt and valid JSON-LD (FAQ answers updated to paid audit) verified. axe-core 0 WCAG A/AA violations across all 9 pages at 1440x900 and 390x844; no console errors, failed requests, missing links/assets/srcset files; width matrix 375-1920px zero overflow; anchors land at 112px; rail, dialog, mobile nav, form validation all still pass. Final local Lighthouse not rerun for this copy-only/CSS-coupling pass; CSS version bumped to `?v=7`, sitemap lastmod 2026-12-23, `UPDATED` date in legal pages 23 December 2026.
- **Layout checks (revision 5):** at 1440px the trust label and 40px pause button sit at 56px; the marquee runs from 245px to the viewport edge, 58px gaps, 9 logos at balanced visual heights. The marquee animates only once the band is within 5% of the viewport, hover pauses the track and turns the hovered logo into a pale grayscale (`filter: grayscale(1) contrast(0.82) brightness(1.28)`, opacity 0.46), the pause/play button toggles `aria-pressed` and the `is-paused` class, and reduced motion gives a static wrapped row with the toggle hidden. No horizontal overflow at 375-1920px. Hero/lockup tests confirm only 3 eager hero images load at first paint on desktop; the other six load on first scroll; card images load only when 400px from view; dialog loads the full 720w image. Lighthouse mobile (local final build): 77-87 Performance, 100 Accessibility, 100 Best Practices, 100 SEO; live lab runs are lower only because Cloudflare injects its headless-bot challenge script (1-1.9s TBT in the audit trace) and HTML is `cf-cache-status: DYNAMIC`. SEO audit: all 9 pages have one H1 (404 included), unique titles and descriptions 95-155 chars, single robots meta, valid JSON-LD, complete OG/Twitter tags, canonical and sitemap lastmod 2026-12-18 at that revision; anchors land at 112px after hash navigation with no content-visibility offset issues.
- **Fonts and requests:** one self-hosted font family, no runtime third-party calls, no analytics.

## Still to do (business/hosting, not design)

1. **FormSubmit inbox: DONE 29 December 2026.** Activation link clicked, post-activation test arrived, and the live form now uses FormSubmit's endpoint alias instead of the plain email address.
2. **Pricing menu: DONE 26 December 2026.** The January 2027 paste (`15-site-update-paste-january-2027.md`) is live site-wide: Activation Audit $297 credited toward your Build, Build from $950 (Starter $950 / Core $1,950 / Growth $3,500), Engine from $1,250/month (Lite $1,250 / Core $3,500 / Growth $5,500), Advisory and single fixes from $450 (Single Flow Fix $450-$750, Advisory $497/month), no client cap, payment plans on Builds, Engine term matched to the store with pause instead of cancellation. Old 6-month minimum, $1,950 fixed, $1,653 due and "toward The Build" wording removed site-wide. The 30-day launch promise stays; legal review of the updated terms is still outstanding.
3. **Confirm design labels.** The gallery says it is a mix of client emails and self-initiated concepts. If you tell me which are paid client work, each card can get a "Client work" or "Concept" tag.
4. **Optional publisher permission.** The floral publisher case is anonymised pending written permission; naming it would make the case stronger.
5. **Legal review.** Privacy and terms are plain-language drafts, not legal advice. The 23 Dec and 26 Dec patches updated the audit section, tier prices, payment-plan line, Engine term/pause language and fee wording; have a lawyer review the paid-audit credit/refund and pause terms before relying on them.
6. **Analytics.** None installed. If added, update the privacy notice and add consent if required.
7. **Repo history and clean masters.** The GitHub repo is public, so commits before the watermark commit still contain the clean design files. Make the repo private or rewrite history before force-pushing if the clean assets must not be public. Clean local masters live at `C:\Users\user\actimvated-email-masters`; do not commit or zip them into the deploy package.
8. **Cloudflare edge cache and bot challenge.** HTML is currently served `cf-cache-status: DYNAMIC` (TTFB 250-2,200ms in lab runs). A Cloudflare Cache Rule to cache HTML at the edge would cut repeat TTFB. Cloudflare's Bot Fight / challenge script is injected into Lighthouse headless runs and inflates lab TBT by 1-1.9s; if clean third-party lab scores matter, allowlist verified bots or turn off the challenge for this zone. Neither is controlled by the repo.

## SEO and AI-search pass (26 December 2026)

- FAQPage JSON-LD on home now mirrors all 7 visible FAQs; pricing FAQPage mirrors all 7 visible pricing FAQs.
- Pricing page carries an OfferCatalog (Activation Audit $297, Build from $950, Engine from $1,250/month, Single Flow Fix $450-$750, Advisory $497/month) in USD, matching visible copy.
- Organization schema links the founder to the About page Person node, adds a sales ContactPoint and knowsAbout; page nodes carry dateModified 2026-12-26; robots meta adds max-snippet:-1 and max-video-preview:-1.
- New: `llms.txt` (AI-readable summary of services, pricing, results and sources), IndexNow key `43f13fb5504605de750708faa4d00c67.txt`, and robots.txt with explicit allow groups for search and AI crawlers.
- All 7 sitemap URLs submitted to IndexNow (Bing, Yandex and the shared endpoint) on 26 Dec 2026.
