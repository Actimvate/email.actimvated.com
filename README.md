# Actimvated Email: `email.actimvated.com`

A hand-built static website for Actimvated's email marketing agency: **"Email, activated."**

**Live:** <https://email.actimvated.com/>
**Repo:** <https://github.com/Actimvate/email.actimvated.com>
**Hosting:** GitHub Pages (`main` / root) behind a Cloudflare-proxied CNAME (`email` -> `actimvate.github.io`).

## What changed in v2 (the redesign)

The first build was rejected for looking like a generic premium template: sage/cream/rust palette, serif display italics, em dashes, misaligned side padding, the founder block on the homepage, cropped design cards, and a flat hero. V2 replaces all of that.

- **One font family:** self-hosted **Inter Tight** (the same family Zettler uses for body copy), weights 400/500/600. No serif, no italic clichés. Headings use Inter Tight 500 with tight tracking, in the Zettler spirit.
- **New palette tied to the supplied black-and-gold Actimvated mark:** ink `#0B0E14`, deep panel `#141A24`, bone `#F2F1EC`, paper `#FCFCFA`, cool solid grays, and one electric cobalt accent `#2247F5` with a light `#B4C0FF` on dark. No sage, no cream/rust, no gradients.
- **The supplied Actimvated logo mark** is now used in the header, footer, favicons and OG card, inside a bone tile so the black and gold read on dark surfaces.
- **Email Kong-style floating header:** brand left, translucent pill nav centre, status pill + cobalt CTA right. It turns into one dark frosted pill on scroll.
- **Scroll-driven hero:** the hero is a 280vh section with a sticky stage. Copy stays anchored while three tilted columns of full email designs move upward through a fixed frame as you scroll, revealing different designs and different sections of each. The hero only leaves when its section scrolls out of view. No designs "fly away" independently.
- **Sticky / Yocto-style work scroller:** a horizontal rail of eight complete email designs. Drag it sideways with the mouse, use the arrow buttons or arrow keys, and hover any design and scroll inside it to read from header to footer. Touch users swipe sideways and tap a design to open the full email.
- **Work page shelf:** all eight designs in a three-column grid of tall scroll windows, plus a dialog showing each full email. Nothing is cropped to a thumbnail.
- **Consistent sides:** one `.shell` grid (`max-width: 1440px`, padding `clamp(20px, 3.9vw, 56px)`) owns every section. At 1440px the logo tile starts at 56px, hero copy at 56px, work heading at 56px, and the gallery, header CTA and ledger end at 1384px.
- **No em dashes or en dashes** anywhere in the generated HTML. Ranges use hyphens; lists use commas, colons or brackets.
- **Founder section removed from the homepage.** Timothy's story, photo and review live only on `about.html`.
- **No decorative gradients, blobs, stock teams, icon circles or fake badges.** Cobalt is the single accent, with one full-bleed cobalt feature band for the publisher case.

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
| `index.html` | Homepage: scroll-driven hero, stat band, draggable work rail with inner-scroll designs, leak diagnosis, dark services section, ruled receipts ledger, cobalt publisher feature, process, pricing preview, FAQ, dark CTA. No founder block. |
| `work.html` | Four case studies (`#uk`, `#ppe`, `#canada`, `#publisher`), more builds, and the eight-piece complete-design shelf (`#design`). |
| `pricing.html` | Free audit, Build / Engine / Custom plans, comparison table, 30-day launch promise, contract terms, pricing FAQ. |
| `about.html` | The name story, founder story, photo, five principles, client review, practical details. |
| `contact.html` | Five-field audit request form, what happens next, direct email fallback. |
| `thank-you.html` | Post-submission page with concrete next steps (noindex). |
| `privacy.html`, `terms.html` | Plain-language legal drafts (get them reviewed). |
| `404.html` | Not-found page. |

## Assets and code

| Path | Purpose |
|---|---|
| `assets/css/style.css` | One stylesheet: v2 tokens, floating header, sticky hero, drag rail, scroll windows, ledger, plans, legal, contact form, dialog, responsive, reduced motion. |
| `assets/js/main.js` | Header scroll state, mobile nav focus trap, hero scroll progress, work rail mouse drag + arrows + counter, touch tap-to-open, design dialog, form validation/loading, reveals. |
| `assets/fonts/InterTight-var.woff2` | The single self-hosted variable font (400-600). |
| `assets/img/actimvated-mark.png` | Supplied Actimvated mark, background removed from the 512px source. |
| `assets/img/work-*-full.webp` | Complete email designs at 720px wide (8 files) used in the hero, rail, grid and dialog. |
| `assets/img/og-image-v2.jpg` | 1200x630 social card built from the new hero composition. |
| `assets/img/favicon-32.png`, `apple-touch-icon.png`, `founder-timothy.webp` | Icons and founder photo. |
| `research/build_site.py` | Generator for all nine HTML pages (shared header, footer, metadata, home, work, pricing, about, contact, legal, thank-you, 404). |
| `research/` | Working research, reference screenshots, QA captures and generator helpers; not required at runtime and ignored by git except `build_site.py`. |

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

GitHub Pages rebuilds in about a minute. Cloudflare caches assets for up to four hours (`Cache-Control: max-age=14400`) and HTML for ten minutes. CSS and JS URLs carry `?v=2`; when you make a major asset change, bump `?v=2` in `page()` (or purge the Cloudflare cache for `email.actimvated.com`).

### Current hosting details

- GitHub repo: `Actimvate/email.actimvated.com`, public, `main`, root folder.
- GitHub Pages URL: `https://actimvate.github.io/email.actimvated.com/` (redirects to the custom domain).
- `CNAME`: `email.actimvated.com`.
- Cloudflare DNS for `actimvated.com`: `CNAME` · name `email` · target `actimvate.github.io` · **Proxied** · Auto TTL. Cloudflare terminates edge HTTPS and redirects HTTP to HTTPS.
- GitHub reports the custom domain as verified (`protected_domain_state: verified`). GitHub's own cert field may remain empty while Cloudflare proxies the hostname.

## Contact form

The form posts to FormSubmit:

```
https://formsubmit.co/tim@actimvated.com
```

- **First submission requires activation.** FormSubmit emails `tim@actimvated.com` a confirmation link. Click it once. After that, submissions arrive as a table and redirect to `https://email.actimvated.com/thank-you.html`.
- Hidden fields already included: `_subject`, `_next`, `_template=table`, `_captcha=false` and a `_honey` honeypot.
- To change inbox, update `EMAIL` in `research/build_site.py`, regenerate, and update any remaining hard-coded links.

## Quality checks run after v2

- **axe-core (WCAG 2.0/2.1 A + AA):** 0 violations on all 9 pages at 1440px and 390px, plus the open design dialog and open mobile navigation.
- **No horizontal overflow** at 375, 390, 768, 900, 1024 and 1440px across all 9 pages.
- **No console errors or failed local assets**, all internal links and anchors resolve.
- **No em or en dash characters** in any generated HTML file.
- **Interactions tested in Playwright:** hero scroll progress + track transforms at 0/450/900/1350/1750px; rail next button scrolls 432px and updates `02 / 08`; hovering card 2 and wheeling scrolls its inner email `420px`; mouse drag starting on a card moves the rail `432 -> 692`; open full email opens the dialog with the right full asset, Esc closes and returns focus; mobile tap opens the dialog; mobile nav opens with focus trap; invalid form shows 3 field errors and focuses first name.
- **Layout checks:** at 1440px header logo tile starts at 56px, hero copy at 56px, work heading/list at 56px, gallery and header actions end at 1384px; hero fits 1280x720 without clipping.
- **Fonts and requests:** one self-hosted font family, no runtime third-party calls, no analytics.

## Still to do (business/hosting, not design)

1. **Activate the FormSubmit inbox** with one test submission from the live site, then click the confirmation email sent to `tim@actimvated.com`.
2. **Confirm prices:** Build from $1,500; Engine from $4,500/month with a 6-month minimum. The Engine follows Sticky's published entry structure and is higher than the existing $1,500/month Contra retainer, so be ready to explain the jump or send smaller stores to The Build.
3. **Confirm design labels.** The gallery says it is a mix of client emails and self-initiated concepts. If you tell me which are paid client work, each card can get a "Client work" or "Concept" tag.
4. **Optional publisher permission.** The floral publisher case is anonymised pending written permission; naming it would make the case stronger.
5. **Legal review.** Privacy and terms are plain-language drafts, not legal advice.
6. **Analytics.** None installed. If added, update the privacy notice and add consent if required.
