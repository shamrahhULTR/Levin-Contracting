# Levin Contracting — Website

Premium static site for Levin Contracting, Inc. (Virginia Beach, VA).
Strategy and SEO documentation: see [STRATEGY.md](STRATEGY.md).

## Structure

```
build.py            Static site generator (no dependencies, Python 3.9+)
templates/base.html Shared shell: head/meta/schema, header, footer, sticky mobile bar
content/*.html      One fragment per page: JSON front matter + unique body HTML
assets/             css/, js/, img/ (real Levin photos, SEO filenames), video/
site/               BUILD OUTPUT — deploy this folder
```

## Build & preview

```bash
python3 build.py
cd site && python3 -m http.server 8080   # http://localhost:8080
```

The build regenerates `site/` from scratch: all pages, sitemap.xml, robots.txt, and copies assets.

## Editing pages

Each file in `content/` starts with JSON front matter controlling title/meta,
hero type (`"form"` = lead-gen hero with estimate form, `"plain"`, `"none"`),
FAQs (rendered + FAQPage schema automatically), and the closing CTA band.
Body HTML below the front matter uses the section/component classes from
`assets/css/main.css`.

## Before launch

1. **Forms** — forms POST to `/thank-you/` with JS handoff. Wire a real endpoint:
   - Netlify: add `data-netlify="true"` to the forms in `build.py:estimate_form()`, or
   - Formspree/CRM webhook: set `data-endpoint="https://..."` on the form (JS already supports it).
2. **Analytics** — paste GA4 snippet at the marked comment in `templates/base.html`.
   Track: thank-you pageview (lead), `tel:` clicks.
3. **Domain** — `BASE_URL` in `build.py` is `https://www.levincontracting.com` (canonicals, schema, sitemap).
4. **Redirects** — 301 old Wix paths: `/about-us → /about/`, `/projects → /gallery/`,
   `/services → /services/`, `/contact → /contact/`, `/blog → /blog/`.
5. **Hosting** — any static host. Netlify/Vercel/Cloudflare Pages serve `/slug/index.html`
   as `/slug/` automatically and will use `404.html`.

## Notes

- All photography and the hero video are real Levin Contracting assets pulled from
  the existing site, renamed for SEO and recompressed (images ≤ ~280 KB, lazy-loaded;
  video 8.5 MB 720p — consider re-encoding to ~3 MB with ffmpeg before launch).
- Verify before publish: "4,000+ projects" figure, GAF certification tier wording
  (Certified™ vs Master Elite), financing partner terms, and review attributions.
