#!/usr/bin/env python3
"""Build the Guides section of calcitax.com.

Usage:
    python3 tools/build_guides.py

Each guide lives in content/guides/<slug>.json:
{
  "slug": "rental-income-tax-guide",
  "title": "H1 title",
  "seo_title": "Browser/Google title (site name is added)",
  "description": "Meta description, max ~160 chars",
  "topic": "Short eyebrow label, e.g. Personal tax",
  "audience": "individuals" | "business",
  "updated": "YYYY-MM-DD",                       # date the content was last checked
  "lead": "Intro paragraph",
  "figures_for": "2026" | "",                    # shown as "Figures for 2026"
  "key_points": ["4-6 one-line takeaways"],
  "sections": [{"id": "kebab-id", "heading": "Heading", "html": "<p>...</p>"}],
  "cta_heading": "...", "cta_text": "...",
  "sources": [{"title": "...", "url": "https://..."}],
  "series": "learn-to-invest", "lesson": 1              # optional: a lesson in the Learn to invest course
}
Lessons get "Lesson n" navigation (previous, next, course page). The course page
public/guides/learn-to-invest.html is generated from content/learn-to-invest.json (the lesson plan):
published lessons are linked, the rest show as "Coming soon".
Section html may use p, h3, ul, ol, li, strong, em, a, br, table parts and <div class="callout">.

The script writes public/guides/<slug>.html for every JSON guide, regenerates public/guides/index.html
(which also lists hand-written guides already in public/guides/), the six newest guides on the
home page and the guide entries in public/sitemap.xml. Afterwards run `python3 tools/publish_article.py --rebuild` so News search
picks up the guides.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from publish_article import (HEAD, FOOT, PUBLIC, SITE, esc, nice_date, is_official, sorted_sources,  # noqa: E402
                             replace_block, plain_text)

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content" / "guides"
GUIDES = PUBLIC / "guides"
COURSE = ROOT / "content" / "learn-to-invest.json"
COURSE_SLUG = "learn-to-invest"
ALLOWED = {"p", "h3", "ul", "ol", "li", "strong", "em", "a", "br", "table", "thead", "tbody", "tr", "th", "td", "div"}
FORM_LINK = {"individuals": ("/t1-form.html", "Start your T1 form"),
             "business": ("/business-setup-form.html", "Business setup form")}


def fail(msg):
    sys.exit(f"ERROR: {msg}")


def guides_head(**kw):
    head = HEAD.format(**kw)
    return head.replace('<a href="/news/" aria-current="page">News</a>\n      <a href="/guides/">Guides</a>',
                        '<a href="/news/">News</a>\n      <a href="/guides/" aria-current="page">Guides</a>')


def validate(g, name):
    for key in ("slug", "title", "seo_title", "description", "topic", "audience", "updated", "lead",
                "key_points", "sections", "cta_heading", "cta_text", "sources"):
        if not g.get(key):
            fail(f"{name}: missing '{key}'")
    if g["audience"] not in FORM_LINK:
        fail(f"{name}: audience must be 'individuals' or 'business'")
    for s in g["sections"]:
        tags = {t.lower() for t in re.findall(r"</?\s*([a-zA-Z0-9]+)", s["html"])}
        if tags - ALLOWED:
            fail(f"{name}: section '{s['id']}' uses tags that aren't allowed: {sorted(tags - ALLOWED)}")
        if re.search(r"<\s*(script|style|iframe)|on[a-z]+\s*=|javascript:|style\s*=", s["html"], re.I):
            fail(f"{name}: section '{s['id']}' has scripts, styles or event handlers")
        for cls in re.findall(r'class="([^"]*)"', s["html"]):
            if cls != "callout":
                fail(f"{name}: only class=\"callout\" is allowed (found '{cls}')")
    if not any(is_official(s["url"]) for s in g["sources"]):
        fail(f"{name}: at least one official source is required")
    if g.get("series"):
        if g["series"] != COURSE_SLUG or not isinstance(g.get("lesson"), int):
            fail(f"{name}: series must be '{COURSE_SLUG}' with an integer 'lesson' number")
        if g["lesson"] not in course_titles():
            fail(f"{name}: lesson {g['lesson']} is not in content/learn-to-invest.json")


def load_course():
    return json.loads(COURSE.read_text())


def course_titles():
    return {l["n"]: l["title"] for lv in load_course()["levels"] for l in lv["lessons"]}


LESSONS = {}  # lesson number -> guide dict, filled in main()


def lesson_nav(g, where):
    n = g["lesson"]
    total = len(course_titles())
    prev_g, next_g = LESSONS.get(n - 1), LESSONS.get(n + 1)
    prev = (f'<a class="series-prev" href="/guides/{prev_g["slug"]}.html">← Lesson {n - 1}: {esc(prev_g["title"])}</a>'
            if prev_g else "")
    if next_g:
        nxt = f'<a class="series-next" href="/guides/{next_g["slug"]}.html">Lesson {n + 1}: {esc(next_g["title"])} →</a>'
    elif n < total:
        nxt = f'<span class="series-next muted">Lesson {n + 1}: {esc(course_titles()[n + 1])} (coming soon)</span>'
    else:
        nxt = ""
    head = (f'<p class="series-title"><a href="/guides/{COURSE_SLUG}.html">Learn to invest</a> · Lesson {n} of {total}</p>')
    if where == "top":
        return f'    <nav class="series-nav" aria-label="Course navigation">{head}</nav>\n'
    return f'    <nav class="series-nav series-nav-end" aria-label="Course navigation">{head}<div class="series-links">{prev}{nxt}</div></nav>\n'


def section_html(html):
    # Wrap tables so they scroll sideways on phones; open outside links in a new tab.
    html = re.sub(r"<table>", '<div class="table-scroll guide-table"><table>', html)
    html = html.replace("</table>", "</table></div>")
    html = re.sub(r'<a href="(https?://[^"]+)"(?![^>]*target=)', r'<a href="\1" rel="noopener" target="_blank"', html)
    return html


def guide_page(g):
    url = f"{SITE}/guides/{g['slug']}.html"
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": g["title"],
          "description": g["description"], "datePublished": g.get("published", g["updated"]),
          "dateModified": g["updated"],
          "author": {"@type": "Organization", "name": "Calcitax Advisors"},
          "publisher": {"@type": "Organization", "name": "Calcitax Advisors", "url": SITE + "/"},
          "mainEntityOfPage": url}
    extra = (f'<meta name="calcitax:audience" content="{g["audience"]}">\n'
             '<script type="application/ld+json">\n' + json.dumps(ld, indent=2).replace("</", "<\\/") + "\n</script>\n")
    toc = "\n".join(f'        <li><a href="#{esc(s["id"])}">{esc(s["heading"])}</a></li>' for s in g["sections"])
    keys = "\n".join(f"          <li>{esc(k)}</li>" for k in g["key_points"])
    body = "\n\n".join(f'      <h2 id="{esc(s["id"])}">{esc(s["heading"])}</h2>\n{section_html(s["html"])}'
                       for s in g["sections"])
    sources = "\n".join(
        f'        <li>{"<span class=\"src-badge\">Official</span> " if is_official(s["url"]) else ""}'
        f'<a href="{esc(s["url"])}" rel="noopener" target="_blank">{esc(s["title"])}</a></li>'
        for s in sorted_sources(g["sources"]))
    figures = f" · Figures for {esc(g['figures_for'])}" if g.get("figures_for") else ""
    form_href, form_label = FORM_LINK[g["audience"]]
    series_top = lesson_nav(g, "top") if g.get("series") else ""
    series_end = lesson_nav(g, "end") if g.get("series") else ""
    return (guides_head(title=esc(g["seo_title"]) + " | Calcitax Advisors", description=esc(g["description"]),
                        url=url, og_type="article", og_title=esc(g["title"]), extra_head=extra)
            + f"""
<main id="main">

<article>
<header class="page-hero article-hero">
  <div class="wrap narrow">
    <p class="eyebrow"><a href="/guides/">Guides</a> · {esc(g['topic'])}</p>
    <h1>{esc(g['title'])}</h1>
    <p class="lead">{esc(g['lead'])}</p>
    <p class="news-meta">By Calcitax Advisors · Updated <time datetime="{g['updated']}">{nice_date(g['updated'])}</time>{figures}</p>
  </div>
</header>

<div class="section article-section">
  <div class="wrap narrow">

{series_top}    <div class="key-box">
      <p class="key-title">In short</p>
      <ul>
{keys}
      </ul>
    </div>

    <nav class="toc" aria-label="On this page">
      <p class="toc-title">On this page</p>
      <ol>
{toc}
      </ol>
    </nav>

    <div class="prose article-body guide-body">
{body}
    </div>

{series_end}    <aside class="article-cta">
      <h2>{esc(g['cta_heading'])}</h2>
      <p>{esc(g['cta_text'])}</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="/contact.html">Book a free consultation</a>
        <a class="btn btn-secondary" href="{form_href}">{form_label}</a>
      </div>
      <p class="write-us-line">Want to know something specific about any tax? <a href="mailto:info@calcitax.com?subject=Tax%20question">Write to us</a> and we'll get back to you.</p>
    </aside>

    <div class="article-sources">
      <h2>Sources</h2>
      <p class="src-note">Official government pages are listed first. Click any link to read the original.</p>
      <ul>
{sources}
      </ul>
    </div>
    <p class="notice">This guide is general information based on sources checked on {nice_date(g['updated'])}. It isn't tax, legal or financial advice for your situation. Rules and figures change, so contact us before making decisions.</p>

  </div>
</div>
</article>

</main>
""" + FOOT.format(year=g["updated"][:4]))


def read_guide_meta(path):
    """Card details for any guide page in public/guides/, generated or hand-written."""
    page = path.read_text()
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", page, re.S)
    desc = re.search(r'<meta name="description" content="([^"]*)"', page)
    topic = re.search(r'<p class="eyebrow"><a href="/guides/">Guides</a> · (.*?)</p>', page)
    upd = re.search(r'Updated <time datetime="(\d{4}-\d{2}-\d{2})"', page)
    aud = re.search(r'<meta name="calcitax:audience" content="(\w+)"', page)
    return {"href": f"/guides/{path.name}", "title": plain_text(h1.group(1)) if h1 else path.stem,
            "description": desc.group(1) if desc else "", "topic": plain_text(topic.group(1)) if topic else "Guide",
            "updated": upd.group(1) if upd else "", "audience": aud.group(1) if aud else "individuals"}


def index_card(m):
    upd = f' · <time datetime="{m["updated"]}">Updated {nice_date(m["updated"])}</time>' if m["updated"] else ""
    stem = Path(m["href"]).stem
    return f"""      <a class="card news-card" href="{m['href']}" data-slug="guide-{esc(stem)}" data-aud="{esc(m['audience'])}">
        <p class="news-meta"><span>{esc(m['topic'])}</span>{upd}</p>
        <h3>{esc(m['title'])}</h3>
        <p>{m['description']}</p>
        <span class="more">Read the guide →</span>
      </a>"""


def guides_index(metas):
    def group(aud, heading, hid):
        items = [m for m in metas if m["audience"] == aud]
        if not items:
            return ""
        return (f'<section class="section guide-group{" tint" if aud == "business" else ""}" data-aud="{aud}" aria-labelledby="{hid}">\n  <div class="wrap">\n'
                f'    <h2 class="h2" id="{hid}">{heading}</h2>\n    <div class="grid-3 news-grid">\n'
                + "\n".join(index_card(m) for m in items) + "\n    </div>\n  </div>\n</section>\n")
    return (guides_head(title="Guides: Tax &amp; Savings Explained | Calcitax Advisors",
                        description="Plain-language guides from Calcitax Advisors on Canadian tax, savings accounts and running a small business.",
                        url=f"{SITE}/guides/", og_type="website", og_title="Guides | Calcitax Advisors", extra_head="")
            + """
<main id="main">

<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Guides</p>
    <h1>Tax &amp; savings, explained</h1>
    <p class="lead">In-depth, plain-language guides to help you make better decisions about your taxes, savings and business. For the latest updates, see our <a href="/news/">news</a>.</p>
  </div>
</section>

<section class="section guide-finder-wrap">
  <div class="wrap">
    <div class="news-finder" role="search">
      <label class="sr-only" for="guide-q">Search guides</label>
      <div class="search-box">
        <svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="M20 20l-4-4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
        <input id="guide-q" type="search" placeholder="Search guides, e.g. rental, RRSP, payroll, India" autocomplete="off">
      </div>
      <div class="chips" aria-label="Filter guides">
        <button type="button" class="chip" data-aud="" aria-pressed="true">All guides</button>
        <button type="button" class="chip" data-aud="individuals" aria-pressed="false">For individuals and families</button>
        <button type="button" class="chip" data-aud="business" aria-pressed="false">For small businesses</button>
      </div>
      <p class="news-count muted" id="guide-count" role="status" aria-live="polite"></p>
    </div>
    <div class="news-empty" id="guide-empty" hidden>
      <p><b>No guides match your search.</b> Try a shorter word, search our <a href="/news/">news</a>, or <a href="mailto:info@calcitax.com?subject=Tax%20question">write to us</a> with your question.</p>
    </div>
  </div>
</section>

<section class="section course-banner-wrap">
  <div class="wrap">
    <a class="course-banner" href="/guides/learn-to-invest.html">
      <span class="eyebrow">New · Free course</span>
      <b>Learn to invest</b>
      <span>Plain-language lessons on the stock market and investing in Canada, from the basics to tax and reporting.</span>
      <span class="more">Start the course →</span>
    </a>
  </div>
</section>

""" + group("individuals", "For individuals and families", "for-individuals")
            + group("business", "For small businesses", "for-business") + """
</main>
<script src="/assets/guides-search.js" defer></script>
""" + FOOT.format(year=max((m["updated"] for m in metas if m["updated"]), default="2026")[:4]))


def course_page():
    c = load_course()
    updated = max((g["updated"] for g in LESSONS.values()), default="2026-11-29")
    url = f"{SITE}/guides/{COURSE_SLUG}.html"
    levels = []
    for lv in c["levels"]:
        items = []
        for l in lv["lessons"]:
            g = LESSONS.get(l["n"])
            if g:
                items.append(f'        <li class="lesson-item"><a href="/guides/{g["slug"]}.html"><span class="lesson-n">Lesson {l["n"]}</span>'
                             f' <b>{esc(g["title"])}</b></a><span class="muted"> {esc(l["blurb"])}</span></li>')
            else:
                items.append(f'        <li class="lesson-item lesson-soon"><span class="lesson-n">Lesson {l["n"]}</span>'
                             f' <b>{esc(l["title"])}</b> <span class="soon">Coming soon</span><span class="muted"> {esc(l["blurb"])}</span></li>')
        levels.append(f'    <h2>{esc(lv["name"])}</h2>\n    <ol class="lesson-list">\n' + "\n".join(items) + "\n    </ol>")
    first = LESSONS.get(min(LESSONS)) if LESSONS else None
    start = (f'<p><a class="btn btn-primary" href="/guides/{first["slug"]}.html">Start with Lesson {first["lesson"]}</a></p>'
             if first else "")
    extra = '<meta name="calcitax:audience" content="individuals">\n'
    return (guides_head(title=esc(c["title"]) + " | Calcitax Advisors", description=esc(c["description"]),
                        url=url, og_type="website", og_title=esc(c["title"]), extra_head=extra)
            + f"""
<main id="main">

<header class="page-hero article-hero">
  <div class="wrap narrow">
    <p class="eyebrow"><a href="/guides/">Guides</a> · Learn to invest</p>
    <h1>{esc(c['title'])}</h1>
    <p class="lead">{esc(c['lead'])}</p>
    <p class="news-meta">By Calcitax Advisors · Updated <time datetime="{updated}">{nice_date(updated)}</time></p>
    {start}
  </div>
</header>

<div class="section article-section">
  <div class="wrap narrow">
    <div class="prose article-body course-body">
{chr(10).join(levels)}
    </div>

    <aside class="article-cta">
      <h2>Investing and tax questions? Ask us.</h2>
      <p>We're accountants, not investment sellers. We can help you understand how your investments are taxed, track your cost base, report U.S. and foreign holdings correctly, and plan withdrawals from your TFSA, RRSP and other accounts.</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="/contact.html">Book a free consultation</a>
        <a class="btn btn-secondary" href="mailto:info@calcitax.com?subject=Investing%20question">Email a question</a>
      </div>
    </aside>
    <p class="notice">These lessons are general education, not investment, tax or legal advice for your situation. We don't recommend specific investments. Investing involves risk, including the loss of money you invest.</p>
  </div>
</div>

</main>
""" + FOOT.format(year=updated[:4]))


def main():
    built = []
    guides = []
    for path in sorted(CONTENT.glob("*.json")):
        g = json.loads(path.read_text())
        validate(g, path.name)
        if g.get("series"):
            if g["lesson"] in LESSONS:
                fail(f"{path.name}: lesson {g['lesson']} is already used by {LESSONS[g['lesson']]['slug']}")
            LESSONS[g["lesson"]] = g
        guides.append(g)
    for g in guides:
        (GUIDES / f"{g['slug']}.html").write_text(guide_page(g))
        built.append(g["slug"])
    (GUIDES / f"{COURSE_SLUG}.html").write_text(course_page())
    pages = [p for p in sorted(GUIDES.glob("*.html")) if p.name != "index.html"]
    metas = [read_guide_meta(p) for p in pages]
    metas.sort(key=lambda m: (m["updated"], m["title"]), reverse=False)
    order = {f"{COURSE_SLUG}.html": 0, "rrsp-tfsa-fhsa.html": 1}
    metas.sort(key=lambda m: order.get(Path(m["href"]).name, 2))
    (GUIDES / "index.html").write_text(guides_index(metas))

    sitemap = PUBLIC / "sitemap.xml"
    last = max((m["updated"] for m in metas if m["updated"]), default="")
    entries = [f"  <url><loc>{SITE}/guides/</loc><lastmod>{last}</lastmod></url>"]
    entries += [f"  <url><loc>{SITE}{m['href']}</loc><lastmod>{m['updated']}</lastmod></url>" for m in metas]
    sitemap.write_text(replace_block(sitemap.read_text(), "<!-- GUIDES:START -->", "<!-- GUIDES:END -->",
                                     "\n" + "\n".join(entries) + "\n  ", sitemap))
    # Home page: the six most recently published or updated guides.
    home = PUBLIC / "index.html"
    newest = sorted(metas, key=lambda m: (m["updated"], m["title"]), reverse=True)[:6]
    home.write_text(replace_block(home.read_text(), "<!-- GUIDES:START -->", "<!-- GUIDES:END -->",
                                  "\n" + "\n".join(index_card(m) for m in newest) + "\n      ", home))
    print(f"OK: built {len(built)} guide(s); index lists {len(metas)}.")
    import build_service_links
    build_service_links.main()


if __name__ == "__main__":
    main()
