# Levin Contracting — Website Strategy & Build Documentation

A premium, conversion-first, locally-dominant rebuild of levincontracting.com.
This document covers the nine strategy deliverables; the working site is in `site/`.

---

## 1. Full Sitemap (38 pages, 36 indexable)

```
/                               Home — "roofing company virginia beach / hampton roads"
/about/                         EEAT anchor: story, team (Jim Levin, Christopher Garren, Lynne Moody), credentials
/services/                      Services hub (internal-link distributor)
│
├─ Core services
│  /residential-roofing/        "residential roofing hampton roads"
│  /commercial-roofing/         "commercial roofing hampton roads"
│  /roof-replacement/           "roof replacement hampton roads" (money page #1)
│  /roof-repair/                "roof repair virginia beach" (money page #2)
│  /storm-damage-restoration/   "storm damage roof repair hampton roads"
│  /metal-roofing/              "metal roofing hampton roads"
│  /gutter-installation/        "gutter installation hampton roads"
│  /siding/                     "siding installation hampton roads"
│  /insurance-claims/           "roof insurance claims assistance"
│
├─ Supporting SEO services (long-tail capture + internal linking)
│  /roof-inspection/  /roof-maintenance/  /emergency-roof-tarping/
│  /flat-roofing/  /shingle-roofing/  /commercial-roof-coatings/  /roof-ventilation/
│
├─ Local SEO layer
│  /service-areas/              Hub
│  /virginia-beach-roofing/     "roofing company virginia beach" (home-turf page, priority 0.9)
│  /norfolk-roofing/  /chesapeake-roofing/  /portsmouth-roofing/
│  /suffolk-roofing/  /hampton-roads-roofing/
│
├─ Trust & conversion
│  /gallery/   /reviews/   /financing/   /warranty/   /faq/
│  /contact/                    Primary conversion page
│  /thank-you/                  noindex; sets next-step expectations
│
└─ Resources (topical authority)
   /blog/
   /blog/roof-replacement-cost-hampton-roads/
   /blog/wind-damage-roof-insurance-claims-virginia/
   /blog/best-shingles-coastal-virginia/
```

Plus: `sitemap.xml`, `robots.txt` (blocks /thank-you/), `404.html`.

## 2. Homepage Section Outline (as built)

1. **Hero** — real Levin drone video (autoplay/muted/loop, poster fallback), H1 "Trusted Roof Repair & Replacement in Hampton Roads", city-list eyebrow, dual CTAs, proof row (Since 1995 / 4,000+ projects / Class A / 4.7★)
2. **Trust strip** — 6 items: 30+ years, locally owned, licensed & insured, res+com, GAF Certified™, financing
3. **Pathways** — full-bleed Residential / Commercial split (segments the two audiences within one scroll)
4. **Services overview** — 6 cards with real project photos → money pages
5. **Why Levin** (dark) — real crew photo, differentiator checklist, stats band
6. **Reviews** — 3 quote cards from real Google review language + 4.7★ pill → /reviews/
7. **Featured projects** — 3 gallery teasers → /gallery/
8. **Service area** — local-proximity narrative + city chips → all 6 city pages
9. **Financing / Warranty / Insurance trio** — anxiety-reduction checkpoints
10. **FAQ** — 5 questions with FAQPage schema
11. **Final CTA band** — "Your roof has one job. So do we." + call/estimate + NAP/hours

## 3. Conversion Copy — Principles Used

- Every page answers: why trust Levin (30 yrs, Class A, GAF, same address), why now (compounding damage, storm clock, insurer roof-age letters), why this service, why us over competitors (storm-chaser contrast, itemized estimates).
- Anxiety reducers placed before every form: response time (1 business day), cleanup (magnetic sweeps), warranty in writing, named staff (Lynne/Chris answer).
- "Honest contractor" positioning is the recurring differentiator: repair-over-replace honesty, moisture testing before coatings, "don't file marginal claims" — credibility that converts the skeptical.

## 4. SEO Strategy Per Page

- **One keyword target per page** (listed in sitemap above); one H1 each; unique title ≤60 chars and meta description ≤160 chars with phone number in high-intent descriptions.
- **Internal linking lattice:** services ↔ related services, every city page → 4–6 services, every service → 2–3 city pages, blog → services. Footer carries full service + city link blocks site-wide.
- **NAP consistency:** `Levin Contracting, Inc. · 201 Horace Ave, Virginia Beach, VA 23462 · (757) 431-2900` appears identically in footer (sitewide), contact, CTA bands, and schema. Match this string exactly on Google Business Profile, Yelp, BBB, Angi, etc.
- **City pages are not doorways:** each has unique local substance (Norfolk = historic homes/tree canopy/PCS timelines; Chesapeake = subdivision age-wave; Suffolk = rural+boom split; Portsmouth = historic districts/river wind; VB = five micro-markets) + city-specific FAQs with schema.
- **EEAT:** named team with photos, founding date, license class, certification, first-person experience claims in blog content ("after thousands of estimates…").

## 5. Design System

- **Type:** Fraunces (display serif, 450–650 — premium/editorial, deliberately unlike every template roofing site) + Inter (UI/body). Fluid `clamp()` scale.
- **Palette — derived from the actual Levin logo** (royal blue `#14259B` roofline + black serif wordmark): blue-black ink `#0A1430` / `#122152` (dark sections), cool paper `#F3F5FA`, brand accent `#1D2FA6` (hover `#16247F`), on-dark periwinkle `#8FA2FF`. The real logo lockup (white plate knocked out) anchors the header; an auto-generated white/periwinkle variant sits in the navy footer so the mark reads natively on both light and dark.
- **Facebook:** integrated as part of the system, not a bolt-on — a monochrome glyph in the topbar utility row and a circled, label-accompanied "Follow our work on Facebook" link in the footer brand column (border/hover states match footer links); also emitted as `sameAs` in the LocalBusiness schema.
- **Rhythm:** sections `clamp(4rem,9vw,7.5rem)`; alternating white/paper/dark bands; 1180px container.
- **Components:** buttons (solid/ghost/outline), trust strip, pathway tiles, photo cards, media-split, numbered steps, stat band, quote cards, FAQ accordions (native `<details>`), city chips, quote form card, CTA band, sticky mobile bar.
- **Motion:** IntersectionObserver reveals, card lift + image zoom hovers, dropdown fades — all CSS-transition based, `prefers-reduced-motion` respected.

## 6. Gallery / Testimonials / CTAs / Forms — Recommendations

- **Gallery:** 16 real project photos with location-tagged captions + lightbox (built). *Next:* add before/after pairs as side-by-side cards (not gimmicky sliders) and 2–3 project case studies with city, system, duration.
- **Testimonials:** real Google review language only (T.G., M.D., F.B. preserved). *Next:* embed live Google reviews widget on /reviews/ and add a post-completion review-request flow (text link to Google review form) — 18 reviews is the #1 local-pack growth lever.
- **CTA placement (as built):** header button + phone, hero dual CTA, form in hero on service/city/contact pages, mid-page links, CTA band on every page, sticky mobile call/estimate bar. One primary verb everywhere: "Request a Free Estimate."
- **Forms:** 4 fields + select (name, phone, ZIP, service) — frictionless by design. Keep under 5 fields; add photo upload only on the contact page if desired, never on hero forms.

## 7. Must-Have Trust Modules

Built: Class A license · GAF Certified™ · licensed & insured · 4.7★/18 Google reviews · since 1995 / 30+ years · locally owned · 4,000+ projects · named team with photos · physical address everywhere · footer trust bar.
**Add when available/verified:** GAF Master Elite badge artwork (the about page already references the 20+ year certified history), BBB rating, Angi/HomeAdvisor "Screened & Approved" (badge image already in assets: `google-rating-badges.png`), manufacturer warranty certificate imagery, photo of the actual office/trucks.

## 8. Structured Data (implemented in build.py)

- `RoofingContractor` (`@id`-anchored) on **every page**: NAP, geo, hours, areaServed (7 cities), foundingDate 1995, license credential, GAF membership, logo/image.
- `BreadcrumbList` on every interior page.
- `FAQPage` on the 20 pages with FAQ blocks (answers stripped to plain text).
- `AggregateRating` 4.7/18 on /reviews/ only — attached to the business, sourced from real Google data (compliant placement; do not sitewide-spam it).
- *Post-launch:* add `Review` items with named reviewers once explicit permission is collected; add `VideoObject` if the hero video gets a dedicated page.

## 9. Outperforming the Old Site & Outclassing Tecta

**vs. old Levin site (6 pages on Wix):** 36 indexable pages vs 6; every service and city now has a dedicated ranking page; estimate form above the fold on 20+ pages vs a buried contact page; full schema vs none; same real photos/video, now presented with editorial art direction instead of template slots.

**vs. Tecta America:** Tecta is corporate-generic — stock-feel imagery, no local proof, no pricing honesty, CTA = "find a location." This build wins on (a) typographic identity (Fraunces vs default corporate sans), (b) real local proof in every section (named staff, one address, drive-past references), (c) conversion architecture Tecta structurally can't do (owner's phone number as a feature), and (d) copy with a human voice and actual numbers. The premium feel comes from restraint: two typefaces, three colors, real photography, generous spacing — not effects.

**Post-launch priorities, in order:**
1. Google Business Profile: align categories/NAP, upload the same project photos, start systematic review collection.
2. Wire forms to a real endpoint + call tracking number that forwards to (757) 431-2900 (use a tracking number ONLY in ads, never in NAP/schema).
3. GA4 + conversion events (form submit = thank-you pageview, tel: clicks).
4. 301-map the old Wix URLs (/services, /about-us, /projects, /contact, /blog) to their new equivalents.
5. Citations cleanup (Yelp, BBB, Angi, Nextdoor) to the exact NAP string.
6. One new locally-specific blog guide per month; expand gallery with city-tagged projects.
