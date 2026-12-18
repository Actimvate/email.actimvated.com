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

The supplied Actimvated mark (black and metallic gold AV on white) was taken from the 512px source, converted from white background to transparent alpha, trimmed and exported as `assets/img/actimvated-mark.png`. It sits in a bone rounded tile in the header and footer so the black part of the mark is readable on dark surfaces. The same mark is composed into `favicon-32.png`, `apple-touch-icon.png` and `og-image-v4.jpg`.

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

Full images are 720px wide WebP files (`assets/img/work-{slug}-full.webp?v=5`), each carrying a baked, repeating diagonal `ACTIMVATED / EMAIL.ACTIMVATED.COM` watermark in white with a thin dark outline. The hero uses these fulls in three slanted columns; the rail and Work page grid show each full email inside a tall inner-scroll window; the dialog shows the full image inside a scrollable stage; the final CTA uses `work-begmann-full.webp` as tilted, unboxed art. No cropped thumbnails are used anywhere in v2. Clean masters live outside the public repo at `C:\Users\user\actimvated-email-masters` and regenerate the watermarked site assets through `research/watermark_designs.py`.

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

## 4. Offers, pricing and guarantee

- **Free Email Activation Audit:** 20+ page PDF, 90-day roadmap, 30-minute walkthrough, 3-5 business days, collaborator access + NDA, yours to keep. Combines YOCTO's audit/gameplan with Sticky's audit-first funnel and Magnet Monster's 90-day roadmap hook.
- **The Build: from $1,500 one-time.** Three core flows, signup form, one campaign template, copy/design/build, 2-3 weeks, two revision rounds, 30 days support. Anchors to the founder's existing $1,500-$1,800 Contra project pricing and Sticky's $1,500 deep-dive level.
- **The Engine: from $4,500/month, 6-month minimum, then monthly.** Up to 12 campaigns/month, flow optimisation, deliverability monitoring, monthly report + biweekly working calls. Follows Sticky's published structure ("Retainers from $4,500 a month. Six-month minimum, then month to month with 30 days notice") while keeping scope realistic for a founder-led agency. It is above the existing $1,500/month Contra retainer; confirm before launch.
- **Custom: quoted after audit.** Migrations, deliverability rescues, launches, extra capacity.
- **30-day launch promise (our own, not Stimulate's):** if core flows in a signed Build or Engine scope are not live within 30 days of kickoff due to our delay, we keep working at no extra charge until they are live. Clock pauses for missing access/assets/approvals. Remedy is extra work, not a cash refund. Explicitly not a revenue guarantee.

## 5. Claims deliberately avoided

- No Klaviyo Platinum/Master/Elite badges or partner-directory claims; none were verified for Actimvated.
- No invented client logos, testimonials, ratings, years in business or aggregate revenue claims. The trust band uses plain typographic names supplied by the client (Leoshield, This Scent, Wrapama, Inkaraa, Florist's Review, Megan's Miracle, OC Salsa, Crash Acting, Resort Pathways); no logo image files were invented. Browser images cannot be made extension-proof, so the design protection is a baked watermark plus casual drag/long-press deterrents, not a technical download block.
- Hero headline is exactly two lines: "Ads bring active income." and "Email makes it passive." Services copy qualifies the positioning line: "No 'passive income' fairy tales, just the unglamorous flows and campaigns that keep sending, testing and earning."
- No revenue guarantee; every case has a source line.
- No fake scarcity; copy says "a small number of brands at a time".
- No third-party tracking or ad pixels.

## 6. Open items before/after launch

1. **Hosting and DNS: DONE 17 Dec 2026.** Deployed to GitHub Pages at `Actimvate/email.actimvated.com`; proxied Cloudflare CNAME `email` -> `actimvate.github.io`; HTTPS via Cloudflare; HTTP redirects to HTTPS; GitHub custom domain verified.
2. **Form activation:** the contact form posts to FormSubmit `tim@actimvated.com`. Submit once on the live site and click the confirmation email.
3. **Pricing confirmation:** confirm $1,500 Build, $4,500/month Engine and the 6-month minimum are the numbers to honour.
4. **Design labels:** confirm which gallery pieces were paid client work vs self-initiated concepts so per-card tags can replace the blanket note.
5. **Publisher permission:** optional; if Travis gives written permission for naming and metrics, the anonymised case can be upgraded. Never publish MailerLite screenshots with personal data.
6. **Legal review:** privacy and terms are plain-language drafts covering FormSubmit, no analytics/cookies, and Nigerian governing law. Get them reviewed before relying on them.
7. **Analytics:** none installed. If added, update the privacy notice and add consent if required.
