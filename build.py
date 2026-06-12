#!/usr/bin/env python3
"""Static site builder for Levin Contracting, Inc.

Reads content fragments from content/*.html (JSON front matter inside an
HTML comment), wraps them in templates/base.html, and writes the finished
site to site/. Also emits sitemap.xml, robots.txt, and copies assets.

Usage:  python3 build.py
Preview: cd site && python3 -m http.server 8080
"""
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).parent
CONTENT = ROOT / "content"
OUT = ROOT / "site"
BASE_URL = "https://www.levincontracting.com"

NAP = {
    "name": "Levin Contracting, Inc.",
    "street": "201 Horace Ave",
    "city": "Virginia Beach",
    "state": "VA",
    "zip": "23462",
    "phone": "(757) 431-2900",
    "phone_tel": "+17574312900",
    "email": "info@levincontracting.com",
}

SERVICES_NAV = [
    ("commercial-roofing", "Commercial Roofing"),
    ("residential-roofing", "Residential Roofing"),
    ("roof-replacement", "Roof Replacement"),
    ("roof-repair", "Roof Repair"),
    ("storm-damage-restoration", "Storm Damage Restoration"),
    ("metal-roofing", "Metal & Composite Roofing"),
    ("gutter-installation", "Gutter Installation"),
    ("siding", "Siding"),
    ("insurance-claims", "Insurance Claims Assistance"),
]

MORE_SERVICES = [
    ("roof-inspection", "Roof Inspection"),
    ("roof-maintenance", "Roof Maintenance"),
    ("emergency-roof-tarping", "Emergency Roof Tarping"),
    ("flat-roofing", "Flat Roofing"),
    ("shingle-roofing", "Shingle Roofing"),
    ("commercial-roof-coatings", "Commercial Roof Coatings"),
    ("roof-ventilation", "Roof Ventilation"),
]

CITIES_NAV = [
    ("virginia-beach-roofing", "Virginia Beach"),
    ("norfolk-roofing", "Norfolk"),
    ("chesapeake-roofing", "Chesapeake"),
    ("portsmouth-roofing", "Portsmouth"),
    ("suffolk-roofing", "Suffolk"),
    ("hampton-roads-roofing", "Hampton Roads"),
]

COMPANY_NAV = [
    ("about", "About Us"),
    ("gallery", "Project Gallery"),
    ("reviews", "Reviews"),
    ("financing", "Financing"),
    ("warranty", "Warranty"),
    ("faq", "FAQ"),
    ("blog", "Resources"),
    ("contact", "Contact"),
]


def nav_dropdown(label, items, extra_link=None):
    lis = "\n".join(
        f'<li><a href="/{slug}/">{text}</a></li>' for slug, text in items
    )
    if extra_link:
        lis += f'\n<li class="nav-all"><a href="/{extra_link[0]}/">{extra_link[1]} &rarr;</a></li>'
    return lis


def estimate_form(context="page"):
    """Short, frictionless estimate form. Wire to Netlify/Formspree per README."""
    return f"""
<form class="quote-form" name="estimate-{context}" method="POST" action="/thank-you/" data-estimate-form>
  <p class="quote-form__title">Request a Free Estimate</p>
  <p class="quote-form__note">No pressure, no obligation. We respond within one business day.</p>
  <div class="quote-form__row">
    <label><span>Name</span><input type="text" name="name" autocomplete="name" required></label>
    <label><span>Phone</span><input type="tel" name="phone" autocomplete="tel" required></label>
  </div>
  <label><span>Property ZIP code</span><input type="text" name="zip" inputmode="numeric" autocomplete="postal-code" required></label>
  <label><span>What do you need?</span>
    <select name="service" required>
      <option value="" disabled selected>Select a service</option>
      <option>Commercial roofing</option>
      <option>Roof replacement</option>
      <option>Roof repair</option>
      <option>Storm damage / insurance claim</option>
      <option>Gutters or siding</option>
      <option>Something else</option>
    </select>
  </label>
  <button class="btn btn--solid btn--block" type="submit">Get My Free Estimate</button>
  <p class="quote-form__trust">Locally owned &middot; Class&nbsp;A licensed &amp; insured &middot; Since 1995</p>
</form>"""


def breadcrumb_html(meta, slug):
    if slug == "index":
        return ""
    parts = [('Home', '/')]
    if slug.startswith("blog/") :
        parts.append(("Resources", "/blog/"))
    elif slug in dict(SERVICES_NAV) or slug in dict(MORE_SERVICES) or slug == "services":
        if slug != "services":
            parts.append(("Services", "/services/"))
    elif slug in dict(CITIES_NAV):
        parts.append(("Service Areas", "/service-areas/"))
    crumb = meta.get("crumb", meta.get("h1", "Page"))
    links = " <span aria-hidden=\"true\">/</span> ".join(
        f'<a href="{href}">{label}</a>' for label, href in parts
    )
    return f'<nav class="crumbs" aria-label="Breadcrumb">{links} <span aria-hidden="true">/</span> <span aria-current="page">{crumb}</span></nav>'


def breadcrumb_schema(meta, slug):
    if slug == "index":
        return None
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE_URL + "/"}]
    pos = 2
    if slug.startswith("blog/"):
        items.append({"@type": "ListItem", "position": pos, "name": "Resources", "item": f"{BASE_URL}/blog/"}); pos += 1
    elif slug in dict(SERVICES_NAV) or slug in dict(MORE_SERVICES):
        items.append({"@type": "ListItem", "position": pos, "name": "Services", "item": f"{BASE_URL}/services/"}); pos += 1
    elif slug in dict(CITIES_NAV):
        items.append({"@type": "ListItem", "position": pos, "name": "Service Areas", "item": f"{BASE_URL}/service-areas/"}); pos += 1
    items.append({"@type": "ListItem", "position": pos, "name": meta.get("crumb", meta.get("h1", "Page"))})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


def business_schema():
    return {
        "@context": "https://schema.org",
        "@type": "RoofingContractor",
        "@id": BASE_URL + "/#business",
        "name": NAP["name"],
        "url": BASE_URL + "/",
        "telephone": NAP["phone_tel"],
        "email": NAP["email"],
        "image": BASE_URL + "/assets/img/crew-shingle-installation-hampton-roads.webp",
        "logo": BASE_URL + "/assets/img/levin-logo.png",
        "sameAs": ["https://www.facebook.com/levincontracting"],
        "slogan": "Trusted roof repair & replacement in Hampton Roads since 1995.",
        "foundingDate": "1995",
        "priceRange": "$$",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": NAP["street"],
            "addressLocality": NAP["city"],
            "addressRegion": NAP["state"],
            "postalCode": NAP["zip"],
            "addressCountry": "US",
        },
        "geo": {"@type": "GeoCoordinates", "latitude": 36.8389, "longitude": -76.1369},
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
            "opens": "08:00", "closes": "17:00",
        }],
        "areaServed": [
            {"@type": "City", "name": c} for c in
            ["Virginia Beach", "Norfolk", "Chesapeake", "Portsmouth", "Suffolk", "Newport News", "Hampton"]
        ],
        "knowsAbout": ["Commercial roofing", "Roof replacement", "Roof repair",
                        "Storm damage restoration", "Metal roofing", "Gutter installation", "Siding"],
        "hasCredential": [
            {"@type": "EducationalOccupationalCredential", "credentialCategory": "license",
             "name": "Virginia Class A Contractor License"},
        ],
        "memberOf": {"@type": "Organization", "name": "GAF Certified Contractor Program"},
    }


def faq_section(faqs):
    items = "\n".join(
        f"""<details class="faq-item"><summary>{q}</summary><div class="faq-item__a"><p>{a}</p></div></details>"""
        for q, a in faqs
    )
    return f"""
<section class="section section--paper" id="faq">
  <div class="container container--narrow">
    <p class="eyebrow">Good to know</p>
    <h2>Frequently asked questions</h2>
    <div class="faq-list">{items}</div>
  </div>
</section>"""


def faq_schema(faqs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
            for q, a in faqs
        ],
    }


def hero_block(meta, slug):
    kind = meta.get("hero", "plain")
    if kind == "none":
        return ""
    img = meta.get("hero_img", "/assets/img/aerial-shingle-roof.webp")
    eyebrow = meta.get("eyebrow", "Levin Contracting, Inc.")
    h1 = meta["h1"]
    sub = meta.get("sub", "")
    bullets = meta.get("bullets", [])
    bullets_html = ""
    if bullets:
        bullets_html = '<ul class="check-list check-list--light">' + "".join(
            f"<li>{b}</li>" for b in bullets) + "</ul>"
    crumbs = breadcrumb_html(meta, slug)
    ctas = f"""<div class="hero__ctas">
      <a class="btn btn--solid" href="/contact/">Request a Free Estimate</a>
      <a class="btn btn--ghost" href="tel:{NAP['phone_tel']}">Call {NAP['phone']}</a>
    </div>"""
    if kind == "form":
        return f"""
<section class="hero hero--form" style="--hero-img:url('{img}')">
  <div class="container hero__grid">
    <div class="hero__copy">
      {crumbs}
      <p class="eyebrow eyebrow--light">{eyebrow}</p>
      <h1>{h1}</h1>
      <p class="hero__sub">{sub}</p>
      {bullets_html}
      {ctas}
    </div>
    <div class="hero__form reveal">{estimate_form(slug.replace('/', '-'))}</div>
  </div>
</section>"""
    return f"""
<section class="hero hero--plain" style="--hero-img:url('{img}')">
  <div class="container">
    {crumbs}
    <p class="eyebrow eyebrow--light">{eyebrow}</p>
    <h1>{h1}</h1>
    <p class="hero__sub">{sub}</p>
    {ctas}
  </div>
</section>"""


def cta_band(meta):
    title = meta.get("cta_title", "Get a straight answer about your roof.")
    sub = meta.get("cta_sub",
                   "Talk to a local expert &mdash; not a call center. Free estimates, honest scopes, and workmanship that has held up across Hampton Roads since 1995.")
    return f"""
<section class="cta-band">
  <div class="container cta-band__grid">
    <div>
      <p class="eyebrow eyebrow--light">Free estimate &middot; No pressure</p>
      <h2>{title}</h2>
      <p>{sub}</p>
    </div>
    <div class="cta-band__actions">
      <a class="btn btn--solid btn--lg" href="/contact/">Request a Free Estimate</a>
      <a class="btn btn--ghost btn--lg" href="tel:{NAP['phone_tel']}">Call {NAP['phone']}</a>
      <p class="cta-band__hours">Mon&ndash;Fri 8am&ndash;5pm &middot; 201 Horace Ave, Virginia Beach</p>
    </div>
  </div>
</section>"""


def parse_fragment(path):
    raw = path.read_text()
    m = re.match(r"\s*<!--META\s*(\{.*?\})\s*-->\s*", raw, re.S)
    if not m:
        raise ValueError(f"{path} missing META front matter")
    meta = json.loads(m.group(1))
    body = raw[m.end():]
    return meta, body


def render(meta, body, slug, template):
    schemas = [business_schema()]
    bc = breadcrumb_schema(meta, slug)
    if bc:
        schemas.append(bc)
    faqs = meta.get("faqs", [])
    if faqs:
        schemas.append(faq_schema(faqs))
    if meta.get("schema_extra"):
        schemas.append(meta["schema_extra"])
    schema_html = "\n".join(
        f'<script type="application/ld+json">{json.dumps(s, separators=(",", ":"))}</script>'
        for s in schemas
    )
    page_url = BASE_URL + ("/" if slug == "index" else f"/{slug}/")
    og_img = BASE_URL + meta.get("og_img", "/assets/img/crew-shingle-installation-hampton-roads.webp")
    content = hero_block(meta, slug) + body
    if faqs:
        content += faq_section(faqs)
    if not meta.get("no_cta"):
        content += cta_band(meta)
    robots = '<meta name="robots" content="noindex, nofollow">' if meta.get("noindex") else ""
    html = template
    repl = {
        "{{TITLE}}": meta["title"],
        "{{DESC}}": meta["desc"],
        "{{URL}}": page_url,
        "{{OG_IMG}}": og_img,
        "{{ROBOTS}}": robots,
        "{{SCHEMA}}": schema_html,
        "{{CONTENT}}": content,
        "{{SERVICES_NAV}}": nav_dropdown("Services", SERVICES_NAV, ("services", "All services")),
        "{{CITIES_NAV}}": nav_dropdown("Service Areas", CITIES_NAV, ("service-areas", "All service areas")),
        "{{PHONE}}": NAP["phone"],
        "{{PHONE_TEL}}": NAP["phone_tel"],
        "{{EMAIL}}": NAP["email"],
        "{{FOOTER_SERVICES}}": "\n".join(f'<li><a href="/{s}/">{t}</a></li>' for s, t in SERVICES_NAV + MORE_SERVICES[:3]),
        "{{FOOTER_CITIES}}": "\n".join(f'<li><a href="/{s}/">{t} Roofing</a></li>' for s, t in CITIES_NAV),
        "{{FOOTER_COMPANY}}": "\n".join(f'<li><a href="/{s}/">{t}</a></li>' for s, t in COMPANY_NAV),
        "{{YEAR}}": "2026",
        "{{BODY_CLASS}}": meta.get("body_class", ""),
    }
    for k, v in repl.items():
        html = html.replace(k, v)
    return html


def main():
    template = (ROOT / "templates" / "base.html").read_text()
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ROOT / "assets", OUT / "assets")

    urls = []
    for path in sorted(CONTENT.rglob("*.html")):
        slug = str(path.relative_to(CONTENT)).removesuffix(".html")
        meta, body = parse_fragment(path)
        html = render(meta, body, slug, template)
        if slug == "index":
            dest = OUT / "index.html"
        elif slug == "404":
            dest = OUT / "404.html"
        else:
            dest = OUT / slug / "index.html"
            dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(html)
        if not meta.get("noindex") and slug != "404":
            loc = BASE_URL + ("/" if slug == "index" else f"/{slug}/")
            urls.append((loc, meta.get("priority", "0.7")))
        print(f"  built /{'' if slug == 'index' else slug + '/'}")

    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for loc, pr in urls:
        sitemap += f"  <url><loc>{loc}</loc><changefreq>monthly</changefreq><priority>{pr}</priority></url>\n"
    sitemap += "</urlset>\n"
    (OUT / "sitemap.xml").write_text(sitemap)
    (OUT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nDisallow: /thank-you/\n\nSitemap: {BASE_URL}/sitemap.xml\n")
    print(f"\nDone: {len(urls)} indexable pages -> {OUT}")


if __name__ == "__main__":
    main()
