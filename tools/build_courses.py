#!/usr/bin/env python3
"""Build the Courses section of calcitax.com (called by build_guides.py; not run on its own).

A course is a numbered series of guides. Each course has a lesson plan in content/courses/<course-slug>.json:
{
  "slug": "learn-to-invest", "name": "Learn to invest", "order": 1,      # order on the Courses page
  "title": "H1 of the course page", "description": "Meta description", "lead": "Intro paragraph",
  "card_text": "One or two sentences for the card on /courses/",
  "levels": [{"name": "Level 1: The basics",
              "lessons": [{"n": 1, "slug": "fixed-guide-slug", "title": "Planned title", "blurb": "One line"}]}]
}
Links to a planned lesson that isn't published yet are shown as plain text until it is (see unlink_unpublished).
A lesson is a normal guide in content/guides/<slug>.json with "series": "<course-slug>" and "lesson": <n>.
It is still published at /guides/<slug>.html, gets previous/next navigation, and is left out of the
Guides list (the course page lists it). The script writes public/courses/index.html (all courses),
public/courses/<course-slug>.html (published lessons linked, the rest "Coming soon") and returns
sitemap entries.
"""
import json
import re
from pathlib import Path

from publish_article import HEAD, FOOT, SITE, esc, nice_date

ROOT = Path(__file__).resolve().parent.parent
COURSES_DIR = ROOT / "content" / "courses"
PUBLIC = ROOT / "public"
OUT = PUBLIC / "courses"


def courses_head(**kw):
    head = HEAD.format(**kw).replace('<a href="/news/" aria-current="page">News</a>', '<a href="/news/">News</a>')
    return head.replace('<a href="/courses/">Courses</a>', '<a href="/courses/" aria-current="page">Courses</a>')


def load_courses():
    courses = {}
    for p in sorted(COURSES_DIR.glob("*.json")):
        c = json.loads(p.read_text())
        for key in ("slug", "name", "title", "description", "lead", "card_text", "levels"):
            if not c.get(key):
                raise SystemExit(f"ERROR: {p.name}: missing '{key}'")
        c["titles"] = {l["n"]: l["title"] for lv in c["levels"] for l in lv["lessons"]}
        c["slugs"] = {l["n"]: l.get("slug") for lv in c["levels"] for l in lv["lessons"]}
        c["lessons"] = {}   # lesson number -> guide dict, filled by build_guides
        courses[c["slug"]] = c
    return courses


def unlink_unpublished(html, courses):
    """Turn links to planned-but-unpublished lessons into plain text; they become links once published."""
    planned = {l["slug"] for c in courses.values() for lv in c["levels"] for l in lv["lessons"] if l.get("slug")}
    done = {g["slug"] for c in courses.values() for g in c["lessons"].values()}
    pending = planned - done

    def fix(m):
        return m.group(2) if m.group(1) in pending else m.group(0)
    return re.sub(r'<a href="/guides/([a-z0-9-]+)\.html"[^>]*>(.*?)</a>', fix, html, flags=re.S)


def lesson_nav(c, g, where):
    n, total, done = g["lesson"], len(c["titles"]), c["lessons"]
    prev_g, next_g = done.get(n - 1), done.get(n + 1)
    prev = (f'<a class="series-prev" href="/guides/{prev_g["slug"]}.html">← Lesson {n - 1}: {esc(prev_g["title"])}</a>'
            if prev_g else "")
    if next_g:
        nxt = f'<a class="series-next" href="/guides/{next_g["slug"]}.html">Lesson {n + 1}: {esc(next_g["title"])} →</a>'
    elif n + 1 in c["titles"]:
        nxt = f'<span class="series-next muted">Lesson {n + 1}: {esc(c["titles"][n + 1])} (coming soon)</span>'
    else:
        nxt = ""
    head = (f'<p class="series-title"><a href="/courses/{c["slug"]}.html">{esc(c["name"])}</a> · '
            f'Lesson {n} of {total}</p>')
    if where == "top":
        return f'    <nav class="series-nav" aria-label="Course navigation">{head}</nav>\n'
    return (f'    <nav class="series-nav series-nav-end" aria-label="Course navigation">{head}'
            f'<div class="series-links">{prev}{nxt}</div></nav>\n')


def updated_of(c):
    return max((g["updated"] for g in c["lessons"].values()), default="")


def course_page(c):
    updated = updated_of(c)
    levels = []
    for lv in c["levels"]:
        items = []
        for l in lv["lessons"]:
            g = c["lessons"].get(l["n"])
            if g:
                items.append(f'        <li class="lesson-item"><a href="/guides/{g["slug"]}.html"><span class="lesson-n">Lesson {l["n"]}</span>'
                             f' <b>{esc(g["title"])}</b></a><span class="muted"> {esc(l["blurb"])} · {g["minutes"]}-minute read</span></li>')
            else:
                items.append(f'        <li class="lesson-item lesson-soon"><span class="lesson-n">Lesson {l["n"]}</span>'
                             f' <b>{esc(l["title"])}</b> <span class="soon">Coming soon</span><span class="muted"> {esc(l["blurb"])}</span></li>')
        levels.append(f'    <h2>{esc(lv["name"])}</h2>\n    <ol class="lesson-list">\n' + "\n".join(items) + "\n    </ol>")
    first = c["lessons"].get(min(c["lessons"])) if c["lessons"] else None
    start = (f'<p><a class="btn btn-primary" href="/guides/{first["slug"]}.html">Start with Lesson {first["lesson"]}</a></p>'
             if first else "")
    upd = (f'<p class="news-meta">By Calcitax Advisors · Updated <time datetime="{updated}">{nice_date(updated)}</time></p>'
           if updated else "")
    cta = c.get("cta") or {
        "heading": "Questions about this course? Ask us.",
        "text": "We're accountants. We can help with the tax, accounting and reporting side of everything in this course."}
    return (courses_head(title=esc(c["title"]) + " | Calcitax Advisors", description=esc(c["description"]),
                         url=f"{SITE}/courses/{c['slug']}.html", og_type="website", og_title=esc(c["title"]),
                         extra_head="")
            + f"""
<main id="main">

<header class="page-hero article-hero">
  <div class="wrap narrow">
    <p class="eyebrow"><a href="/courses/">Courses</a> · {esc(c['name'])}</p>
    <h1>{esc(c['title'])}</h1>
    <p class="lead">{esc(c['lead'])}</p>
    {upd}
    {start}
  </div>
</header>

<div class="section article-section">
  <div class="wrap narrow">
    <div class="prose article-body course-body">
{chr(10).join(levels)}
    </div>

    <aside class="article-cta">
      <h2>{esc(cta['heading'])}</h2>
      <p>{esc(cta['text'])}</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="/contact.html">Book a free consultation</a>
        <a class="btn btn-secondary" href="mailto:info@calcitax.com?subject={esc(c['name']).replace(' ', '%20')}%20question">Email a question</a>
      </div>
    </aside>
    <p class="notice">{esc(c.get('notice', 'These lessons are general education, not advice for your situation.'))}</p>
  </div>
</div>

</main>
""" + FOOT.format(year=(updated or "2026")[:4]))


def courses_index(courses):
    cards = []
    for c in sorted(courses.values(), key=lambda c: (c.get("order", 99), c["name"])):
        n_done, n_all = len(c["lessons"]), len(c["titles"])
        status = (f"{n_done} of {n_all} lessons published" if n_done < n_all else f"{n_all} lessons")
        cards.append(f"""      <a class="card news-card" href="/courses/{c['slug']}.html">
        <p class="news-meta"><span>Free course</span> · {status}</p>
        <h3>{esc(c['name'])}</h3>
        <p>{esc(c['card_text'])}</p>
        <span class="more">Open the course →</span>
      </a>""")
    last = max((updated_of(c) for c in courses.values()), default="") or "2026"
    return (courses_head(title="Free Courses: Money, Tax &amp; Investing | Calcitax Advisors",
                         description="Free step-by-step courses from Calcitax Advisors on practical money, tax and investing topics for Canadians.",
                         url=f"{SITE}/courses/", og_type="website", og_title="Courses | Calcitax Advisors", extra_head="")
            + """
<main id="main">

<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Courses</p>
    <h1>Free courses, step by step</h1>
    <p class="lead">Practical knowledge in plain language, one lesson at a time. Each course starts with the basics and builds up, with Canadian tax rules explained along the way. For single topics, see our <a href="/guides/">guides</a>.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="grid-3 news-grid">
""" + "\n".join(cards) + """
    </div>
  </div>
</section>

</main>
""" + FOOT.format(year=last[:4]))


def build(courses):
    OUT.mkdir(exist_ok=True)
    (OUT / "index.html").write_text(courses_index(courses))
    entries = [f"  <url><loc>{SITE}/courses/</loc><lastmod>{max((updated_of(c) for c in courses.values()), default='')}</lastmod></url>"]
    for c in courses.values():
        (OUT / f"{c['slug']}.html").write_text(course_page(c))
        entries.append(f"  <url><loc>{SITE}/courses/{c['slug']}.html</loc><lastmod>{updated_of(c)}</lastmod></url>")
    return entries
