# Actimvated Email — research, proof and decisions

Research date: 17 December 2026. This file records where every claim on the site comes from and what was deliberately left out.

## 1. Reference sites — what was taken

| Reference | What it gave us | What we did not copy |
|---|---|---|
| **Sticky Digital** (`stickydigital.io`) | The premium feel: muted sage header, warm cream canvas, deep teal ink, serif display with rust italic accent, real email designs stacked in the hero, audit-first funnel, four-stat strip, “numbers we can show you” cards, editorial section rhythm, pricing structured as free audit → monthly retainers from $4,500 with a six-month minimum → custom, plain-word contract terms. | Their brand, client names, partner badges, exact copy, 35–40 page audit claim, $5,500–$15,000 upper tiers (left for Custom, which is scoped after audit), and team-of-people language (Actimvated is founder-led). |
| **Email Kong** (`emailkong.com`) | Conversion discipline: a specific promise above the fold, receipts treated as the main argument, direct language, a small-number-of-clients stance instead of “we serve everyone”. | Unverifiable “140+ brands / $59M+ / top 2.5%” style claims, partner badges, and their dark cinematic photo hero. |
| **YOCTO** (`yocto.agency/ecommerce-email-marketing-agency`) | The audit offer: the free audit comes first, is built from the account’s real numbers, and ends with a prioritised gameplan the client can keep even if they never hire the agency. Flow scorecards, domain/deliverability check, list health and a 90-day plan all come from this direction. | Their neon-green brutalist look, trademarked partner claims, “audit by the founder” claim (not applicable to a one-person agency in the same way), and their exact copy. |
| **Magnet Monster** (`magnetmonster.com`) | The offer hook: a “90-day roadmap” delivered fast. We translated that into a 90-day roadmap **inside** the free audit, delivered in 3–5 business days rather than a separate 48-hour sales asset. | Video-first hero, flat-fee unlimited SMS/WhatsApp/direct-mail promise, and proprietary badges. |
| **Zettler Digital** (`zettlerdigital.com`) | Clean portfolio grid, restrained typography, real work shown large, plain service naming, quiet confidence. | Their Shopify-plus-Klaviyo-plus-paid-ads positioning (Actimvated is email-only) and partner logos. |
| **Stimulate** (`stimulate.agency`) | Researched because the brief asked for “Stimulate’s guarantee with clear terms”. Their site pushes a free audit, clear contract choices (month-to-month or six months), and separate platform fees. | **No public guarantee was found.** Homepage, email marketing pages, FAQ, T&Cs and sitemap have no guarantee page; the T&Cs say refunds are not provided unless stated in a signed contract and results are not guaranteed unless stated in a signed contract. We therefore did **not** attribute a guarantee to Stimulate. We built Actimvated’s own *30-day launch promise* with explicit conditions (see §4). |

## 2. Proof used on the site

### A. UK ecommerce store — 4.4× email revenue in 29 days
- Source: user-supplied PDF `https://drive.google.com/file/d/1LTngxoTZ3TF7yLQM2j7CgrWpTn2S1EOq/view` (downloaded export filename: “4.5× Email Revenue Growth in a Month”).
- The embedded Klaviyo dashboard (the actual receipt) shows:
  - 1–28 Feb 2025: total revenue £9,766.15; attributed email revenue £1,049.48 (10.75% of total); campaigns £349.91; flows £699.57.
  - 1–29 Mar 2025: total revenue £17,210.59; attributed email revenue £4,594.27 (26.69% of total); campaigns £238.84; flows £4,355.43.
  - £4,594.27 ÷ £1,049.48 = **4.38×**, shown as **4.4×** on the site.
- We used the dashboard figures, not the PDF’s “4.5×” headline, because the screenshot is the harder receipt. Store name/category were not supplied, so the site calls it “UK ecommerce store”.
- Process details (week-by-week plan) are taken from the same PDF. The “email revenue had already doubled by week 3” line is from the PDF; used in the case-study narrative only.

### B. Canadian ecommerce store — Klaviyo flows
- Source: user-supplied PDF `https://drive.google.com/file/d/1ggQ5DxI9uTQ8W6fnd_0Ix4Sb1sfn8oVv/view` (“Turned Klaviyo Flows Into a Consistent Revenue Channel”).
- Numbers used: **CA$7.53K** email flow revenue; **58.5%** open and **8%** click rate on the email path; **CA$2.25K** SMS flow revenue; conditional split **22.3% / 77.7%**; email path delivered 5,621; SMS path delivered 2,086. All from the PDF text and the embedded Klaviyo dashboard.
- Store name/category were not supplied; the site calls it “Canadian ecommerce store”.

### C. PPE ecommerce brand — sender score 20 → 91 in 29 days
- Source: user’s LinkedIn engagement tracker (`linkedin-engagement-olukoya/tracker.json`, imported from the account’s confirmed results, 8 Dec 2026) — “Klaviyo deliverability recovery for a PPE ecommerce brand: sender score 20 to 91 in 29 days; open rate 31.1% to 60.5%; click rate 0.51% to 1.23%; unsubscribe rate 2.40% to 0.21%; no campaigns paused. Mention nothing else. Do NOT mention the Trustpilot review flow.”
- The site uses exactly those numbers, labels the client “PPE ecommerce brand · name withheld”, and makes no mention of Trustpilot or any other work.
- The narrative about authentication, list quality and sending habits is a general description of a deliverability recovery, not a list of specific undocumented tactics.

### D. Multi-title floral publisher — 11.6% → 41.1% opens on 53.7% fewer emails
- Source: `mailerlite-review/CASE-STUDY.md`, `NUMBERS-CHEATSHEET.md` and `raw/campaigns-merged.json` (MailerLite account audit, 16 Dec 2026; client-communication summary confirmed Timothy built Milestones 1–3; Make scenarios inspected live).
- Headline numbers: 2024 (full year) 107 campaigns, 3,500,191 emails, average 32,712 recipients, **11.63% opens / 0.54% clicks / 4.66% CTOR**; Jan–Oct 2026 221 campaigns, 1,620,351 emails, average 7,332 recipients, **41.07% opens / 3.70% clicks / 9.00% CTOR**.
- Secondary numbers used: 8 authenticated sending domains; 1,649 + 686 removed, 1,145 staged, list ~19,988; 19 business types; 5 Tally forms; 3 Make.com scenarios; 4 routing paths; 6 automation workflows; 318 RSS campaigns; 2027 Advertising Series 7,630 sent, 39.61% open, 5.37% click, 0 spam; 123 campaigns with orders, 223 orders, $31,488.64 in 30-day click-attributed revenue.
- Honesty handling on the site: the publisher is anonymised pending written permission; the campaign-log figures are labelled account-level outcomes, not solely attributable to our engagement; revenue is labelled 30-day click-attributed campaign revenue, not total store revenue; open-rate inflation from mailbox privacy is disclosed; and a status note dated 16 Dec 2026 states the account is currently over free-plan limits, sending paused since 26 Oct 2026, Make scenarios inactive and legacy field/group IDs needing remapping before reactivation.
- “Six-title” follows the case-study/RSS stream framing. The account has 7 brand groups plus advertiser/wholesale; the copy was kept to “six titles” for consistency with the verified case-study title and 2026 RSS streams.

### E. Megan Miracle — skincare deliverability case (supporting note only)
- Source: Contra public portfolio project `eYYBUscY-megan-miracle-or-klaviyo-email-deliverability-improvement` (25 Aug–24 Sep 2026).
- Public case says deliverability score **42 → 62 in 30 days**, domain “verified but never activated”, campaign 59.55% open / 2.48% click.
- On the site it appears only as a one-line supporting note under Deliverability: “a sender score from 42 to 62 in 30 days for a skincare brand”. It is not merged with the stronger PPE 20 → 91 case.

### F. Other portfolio work listed on `work.html`
- **Test Prep Insight** — Contra project `6sRbqAUN...`, verified client project: 13-tag taxonomy, 2 opt-in forms, 4 sequences, 12 automations; dates 26 Mar–24 Apr 2026.
- **Resort Pathways** — Contra project `APlRgvZW...`: DNS, sender authentication, domain warming, newsletter-style listing campaigns.
- **Actimate Labs** — Contra project `XeYXroNl...`: email design overhaul; the published case reports a 2.0 percentage-point CTR lift. The site says “the published case reports” to avoid presenting it as independently audited.

### G. Reviews and profile details
- Contra profile `timolukoya` — 5.0 average from 2 reviews (fetched 17 Dec 2026).
- Nareg Dermanuelian review (client, 5 May 2026): “Timothy built a segmented Kit architecture across 2 verticals: sequences, intent tagging, PDF delivery. Scope expanded and he absorbed it professionally. Clean delivery, strong comms, genuinely useful advice. Will hire again for phase 2.” Used in full on home/work/about. The other review (achu chidera, 5.0, 28 May 2026) is a collaborator review and was not used.
- Founder photo: Timothy’s Contra profile avatar (`media.contra.com/.../mtqaiqubmm62gagvynon`), downloaded, cropped to square and converted to WebP/JPG.
- Profile links: `https://contra.com/timolukoya`, `https://www.linkedin.com/in/olukoyatimothy`.

## 3. Design portfolio assets used

| Site image | Source | Label on site |
|---|---|---|
| Begmann | Figma `6Om0GA3rsxoPmM4TLIH0g3` — CART 2 frame, exported as PNG | Cart follow-up · atelier |
| This Scent | Figma `y2JwBYQ7xv3SFCyxeVYjWk` — abandoned checkout group, exported @2x | Abandoned checkout · fragrance |
| Shower Labs | Figma `PcPdxsxWyKBq34plvkgzUQ` — “SKINCARE LAUNCH BRIEF - SHOWERLABS” frame, exported JPG | VIP launch · skincare |
| Liquid I.V. | Figma `2kgDnNmRoCBqQKh8hlLEQo` (file named BREVITE) — “Layer 19 1” frame, exported PNG | Welcome campaign · hydration |
| Whiskey Road Hat Co. | Figma `fh3zZG2oMwETIrzBNEVt2K` — “whiskeyroadhatco” frame, exported PNG | Campaign · western |
| Lumya | Drive folder `1M6ls-R-kCEDANogdUQtKiE89e-XOfBmW` — `Follow-up-campaign.png` | Final-hours reminder · beauty |
| The Pink Room | Same Drive folder — `Shades-of-the-seaseon.png` | Seasonal campaign · hair |
| Dreamydog | Same Drive folder — `Chosing-the-right-bed-size-campaign.png` | Educational campaign · pet |

The gallery intro says explicitly: “A mix of client emails and self-initiated concepts.” Do not change that to claim every piece is paid client work unless you can verify each one. Begmann, This Scent and Shower Labs in the hero are shown as design examples, not as revenue case studies.

## 4. Offers, pricing and guarantee decisions

- **Free Email Activation Audit**: 20+ page PDF, 90-day roadmap, 30-minute walkthrough, 3–5 business days, collaborator access + NDA, yours to keep. This combines YOCTO’s audit/gameplan structure with Sticky’s “audit first” funnel and Magnet Monster’s 90-day roadmap hook.
- **The Build — from $1,500 one-time**: three core flows, signup form, one campaign template, copy/design/build, 2–3 weeks, two revision rounds, 30 days of support. Anchored below the founder’s existing $1,500–$1,800 Contra project pricing.
- **The Engine — from $4,500/month**: **6-month minimum**, then month to month; up to 12 campaigns/month, flow optimisation, deliverability monitoring, monthly report + biweekly working calls. This follows Sticky Digital’s published structure (“Retainers from $4,500 a month. Six-month minimum, then month to month with 30 days notice”) while keeping the scope honest for a founder-led agency (no account producer/coordinator layer). It is higher than the founder’s current $1,500/month Contra retainer — this is a deliberate premium repositioning for Timothy to confirm before launch.
- **Custom — quoted after audit**: migrations, deliverability rescues, launches, extra capacity. Sticky’s separate deep-dive/migration prices ($1,500, $0–$25,000) are echoed in the Build’s $1,500 anchor; we did not invent fixed migration prices.
- Contract terms mirror Sticky’s clarity: free audit, 6-month initial term on The Engine, 30 days’ notice after, accounts stay with the client, platform fees separate.
- **30-day launch promise** (our own, not Stimulate’s): if core flows in a signed Build or Engine scope are not live within 30 days of kickoff due to our delay, we keep working at no extra charge until they are live. Clock pauses for missing access/assets/approvals. Remedy is extra work, not a cash refund. It is explicitly not a revenue guarantee. Full terms are on `pricing.html#guarantee` and `terms.html#guarantee`.

## 5. Claims deliberately avoided

- No “Klaviyo Platinum/Master/Elite Partner” badges or partner-directory claims. None were verified for Actimvated.
- No invented client logos, testimonials, star ratings, review counts, years-in-business or “clients earned $X” totals.
- No “passive income” promise. The hero uses the line “Ads bring the active income. Email brings the passive.” as positioning, and the services copy immediately qualifies it: “No ‘passive income’ fairy tales — just the unglamorous flows and campaigns that keep sending, testing and earning.”
- No revenue guarantee. Every case has a source line and a “historical result, not a guarantee” note in the case body.
- No fake scarcity (“1 spot left”). Copy says “a small number of brands at a time”.
- No third-party tracking or ad pixels. No Google Fonts request at runtime (fonts self-hosted).

## 6. Open items before or at launch

1. **DNS / hosting — DONE (17 Dec 2026).** Deployed to GitHub Pages at `Actimvate/email.actimvated.com` and added a proxied Cloudflare CNAME: `email` → `actimvate.github.io`. `https://email.actimvated.com/` is live, HTTP redirects to HTTPS, and GitHub reports the custom domain as verified. Cloudflare terminates edge TLS, matching the existing `translate` and `business` subdomains.
2. **Form activation** — the contact form posts to FormSubmit’s endpoint for `tim@actimvated.com`. FormSubmit requires the recipient to click a confirmation link on the first submission. Until then, use `mailto:tim@actimvated.com` in the contact aside, or swap in another endpoint (e.g. a form backend you already use).
3. **Publisher permission** — the floral publisher case is anonymised. If Travis gives written permission for naming and metrics, replace “six-title floral publisher” with the real brand names and add screenshots; do not publish cropped MailerLite screenshots with personal data.
4. **Pricing confirmation** — confirm $1,500 Build, $4,500/month Engine and the 6-month minimum are the numbers you want to honour. The Engine is priced in line with Sticky Digital’s published entry retainer; the Build sits at Sticky’s $1,500 deep-dive level. Your existing Contra retainer is $1,500/month, so be prepared to explain the jump or route smaller stores to The Build.
5. **Design labels** — confirm which gallery pieces were paid client work vs concepts, then tighten labels from “mix of client emails and self-initiated concepts” to per-card badges.
6. **Legal review** — privacy notice and terms are plain-language drafts covering the current site (no analytics, no cookies, FormSubmit, Nigerian governing law). Have them reviewed for your jurisdiction before relying on them.
7. **Analytics** — none installed. If added, update `privacy.html` and add a consent mechanism if required.
