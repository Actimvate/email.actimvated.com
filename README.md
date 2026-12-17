# Actimvated Email — `email.actimvated.com`

A hand-built static website for Actimvated’s email marketing agency: **“Email, activated.”**
No framework, no build step required to host, no runtime dependencies beyond the files in this folder.

**Live:** <https://email.actimvated.com/>
**Repo:** <https://github.com/Actimvate/email.actimvated.com>
**Hosting:** GitHub Pages (`main` / root) behind a Cloudflare-proxied CNAME (`email` → `actimvate.github.io`). HTTPS is served by Cloudflare and HTTP redirects to HTTPS.

## Preview locally

From this folder:

```powershell
python -m http.server 8765 --bind 127.0.0.1
```

Then open <http://127.0.0.1:8765/>.

## What’s here

| File | Purpose |
|---|---|
| `index.html` | Homepage: hero, stat strip, design rail, leak diagnosis, services, numbers, publisher case band, process, pricing preview, founder, FAQ, final CTA |
| `work.html` | Four full case studies (`#uk`, `#ppe`, `#canada`, `#publisher`), more builds, 8-piece design gallery with lightbox |
| `pricing.html` | Free audit details, Build / Engine / Custom plans, comparison table, 30-day launch promise, contract terms, pricing FAQ |
| `about.html` | The name story, founder story, five working principles, client review, practical details |
| `contact.html` | Five-field audit request form, what happens next, direct email fallback |
| `thank-you.html` | Post-submission page with next steps (noindex) |
| `privacy.html`, `terms.html` | Plain-language legal pages (draft — get them reviewed) |
| `404.html` | Not-found page |
| `assets/css/style.css` | One stylesheet: tokens, layout, components, responsive, reduced motion, print |
| `assets/js/main.js` | Header state, mobile nav, rail controls, design lightbox, form validation/loading, reveal motion |
| `assets/fonts/` | Self-hosted WOFF2: Fraunces 400 normal + italic and Instrument Sans variable (400–600) |
| `assets/img/` | Optimised WebP/JPG crops, full-size design images for the lightbox, founder photo, favicons, OG image |
| `research/` | Source notes, screenshots, build script, original research downloads. Not required at runtime. |
| `GERMAINE-PLAN.md` | Design rule plan written before the site was built |
| `RESEARCH.md` | Every reference takeaway, every proof number and its source, caveats and open items |
| `CNAME`, `robots.txt`, `sitemap.xml` | Hosting/SEO basics for `https://email.actimvated.com/` |

## Deployment

The site is already live on **GitHub Pages**:

- Repo: `Actimvate/email.actimvated.com` (public, `main` branch, root folder).
- Pages URL: `https://actimvate.github.io/email.actimvated.com/` (redirects to the custom domain).
- Custom domain: `email.actimvated.com`; `CNAME` holds the domain.
- Cloudflare DNS (zone `actimvated.com`): `CNAME` · name `email` · target `actimvate.github.io` · **Proxied**. Cloudflare handles edge HTTPS and the HTTP→HTTPS redirect. This matches the existing `translate` and `business` subdomains.
- GitHub Pages also shows `protected_domain_state: verified`; its own certificate field may stay empty while Cloudflare terminates TLS at the edge.

### To update the live site

```powershell
cd C:\Users\user\actimvated-email
# make changes (browser preview: python -m http.server 8765 --bind 127.0.0.1)
git add -A
git commit -m "Describe the change"
git push origin main
```

GitHub Pages rebuilds in about a minute. Cloudflare caches HTML for up to 10 minutes (`Cache-Control: max-age=600`); use Cloudflare **Purge Cache** or a hard refresh if a change seems slow to appear.

### Alternative hosts

The folder also works unchanged on Netlify, Cloudflare Pages or Vercel (no build command, publish root). Only switch if you have a reason to; the GitHub deployment is live now.

### After deploying / launch checklist

- Submit `https://email.actimvated.com/sitemap.xml` in Google Search Console.
- Test the OG card in LinkedIn Post Inspector / Facebook Sharing Debugger.
- Test the contact form once from the live domain (see below).

## Contact form

The form posts to FormSubmit:

```
https://formsubmit.co/tim@actimvated.com
```

- **First submission requires activation.** FormSubmit emails `tim@actimvated.com` a confirmation link. Click it once. After that, submissions arrive as a table and redirect to `https://email.actimvated.com/thank-you.html`.
- If you want to use a different inbox (e.g. `hello@actimvated.com`), replace the address in `contact.html`, `privacy.html`, `terms.html` and the footer across all pages. The generator is `research/build_site.py` (`EMAIL = "tim@actimvated.com"` at the top).
- If you prefer not to use FormSubmit, point `action` at your own form endpoint (Basin, Netlify Forms, Tally embed, etc.) and keep the field names. Current validation/loading behaviour is in `assets/js/main.js`; native submission still works if JS is disabled.
- Optional: add a hidden `_replyto` field or adjust `_subject`; it already sends `_subject`, `_template=table`, `_captcha=false` and a `_honey` honeypot.

## Editing the site

The nine HTML pages were generated by `research/build_site.py` so the header, footer and metadata stay consistent. You can either:

- edit the HTML files directly (they are plain, commented only lightly, and complete), or
- edit `research/build_site.py` and run `python research/build_site.py` to regenerate all pages.

Useful places to edit:

| What | Where |
|---|---|
| Email address | `EMAIL` at the top of `research/build_site.py` + the generated HTML |
| Palette / type / spacing | `:root` tokens at the top of `assets/css/style.css` |
| Case-study numbers and caveats | `work_body()` in `research/build_site.py` or `work.html` directly |
| Pricing / guarantee | `pricing_body()` / `write_terms()` and `index.html` pricing preview |
| Design gallery captions / labels | `DESIGNS` list at the top of `research/build_site.py` |
| Contact form endpoint | `action` in `contact.html` |

The `research/` folder includes the original Figma exports, Drive assets, reference screenshots, axe-core results tooling, and `build_site.py`. It is safe to leave it in the repo; none of it is loaded by the pages.

## Quality checks run (17 Dec 2026)

- **No browser console errors** on all 9 pages, desktop and mobile.
- **No horizontal overflow** at 375, 390, 768, 1024 and 1440 px.
- **axe-core (WCAG 2.0/2.1 A + AA)** — 0 violations on all 9 pages, desktop and mobile, after fixing contrast on the header micro-label, sage-band source lines and guarantee eyebrow.
- **Keyboard/focus tests** — skip link, mobile menu (focus moves in, Esc closes, focus returns), design dialog (`showModal`, arrow-key next/previous, Esc closes, focus returns, scroll locks), form validation (errors on submit, focus first invalid field, error clears on input).
- **Local links, anchors and assets** — all resolve.
- **Image dimensions** — explicit `width`/`height` on content images; below-fold images lazy-loaded; fonts preloaded.
- **Reduced motion** — all non-essential motion disabled under `prefers-reduced-motion: reduce`.
- **No third-party network calls at runtime** (fonts self-hosted, no analytics, no tracking).

## Honesty notes baked into the copy

- The publisher case is anonymised, labelled account-level, and includes a 16 Dec 2026 status note (free plan over limits, sending paused, Make scenarios inactive).
- The UK and Canadian cases have no client names because none were supplied.
- The PPE case is labelled “name withheld”.
- The design gallery says it is a mix of client work and self-initiated concepts.
- No revenue guarantee is made. The 30-day launch promise is about delivery of signed flows, not income.
- Stimulate does not publish a guarantee; our 30-day launch promise is Actimvated’s own. See `RESEARCH.md` §1 and §4.

## Still to do — confirm these

1. **Activate the FormSubmit email address** with one test submission from the live site (confirmation link goes to `tim@actimvated.com`).
2. Confirm the prices: Build from $1,500, Engine from $4,500/month with a 6-month minimum (aligned with Sticky Digital’s published “retainers from $4,500 a month / six-month minimum” structure).
3. Confirm which gallery designs were paid client work so labels can be made per-card.
4. Optional: get the floral publisher’s written permission to name them, then replace the anonymised case; do not publish screenshots with personal data.
5. Have a lawyer review `privacy.html` and `terms.html`; they are plain-language drafts, not legal advice.
6. If you add analytics, update the privacy notice and add consent if required.
