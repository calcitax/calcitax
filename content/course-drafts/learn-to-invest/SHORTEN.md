# Brief: shorten Learn to invest lessons (calcitax.com)

The owners read all 19 lessons and found them useful but too long for today's readers. Rewrite each lesson that doesn't yet have a
"quick_version" key into this shorter, layered shape.

Inputs: Lesson 1 = content/guides/stock-market-basics-how-it-works-canada.json (live);
Lessons 2-19 = content/course-drafts/learn-to-invest/lesson-NN.json (drafts).
Every fact in these files was checked against official sources on November 29, 2026. Use ONLY facts, figures and sources already in
the input file: do not add new facts, numbers or claims, and do not web-search. You may drop anything.
Keep all worked-example numbers exactly as computed (or drop that example); if you change an example, recompute it
with Python.

New shape (same JSON format and keys as the input; keep slug, series, lesson, topic, audience, updated, published,
figures_for, seo_title unless clearly needed):
- "quick_version" (NEW key): "The 1-minute version": 3-4 plain sentences, at most 70 words, that answer the lesson's
  main question on their own.
- "key_points": 3-4 short bullets (no repetition of quick_version wording).
- "lead": 1-2 sentences, at most 40 words.
- Main sections (normal sections): 3-5 sections, 650-950 words in total. One idea per section, short paragraphs, plain
  Grade 7-8 language, every term explained once. Must include ONE worked example (the clearest one from the input)
  and end with a short "Checklist" or "Common mistakes" section of at most 6 bullets. Cut repetition, side topics,
  "a later lesson covers..." asides (keep at most one pointer to another lesson), and anything a beginner doesn't need.
- "Go deeper" sections: add "deeper": true to 1-2 sections holding the technical detail people need only for their own
  situation (form and line numbers, rate tables, penalties, edge cases, second examples). At most 500 words in total.
  Their heading should say what's inside, e.g. "Tax details: gross-up and credit rates for 2026".
- Keep 1 callout at most in the main sections (a warning or a key tip), none needed in deeper sections.
- Tables only if they replace more words than they add.
- Links: keep the link to the previous lesson (/guides/<slug>.html), the course page (/courses/learn-to-invest.html)
  and 1-3 other links from the input. Never add links to pages not already linked in the input.
- Call to action: "cta_heading" at most 10 words, and "cta_text" at most 50 words, direct and tied to the reader's
  situation, e.g. heading "Own U.S. shares? Make sure they're reported right" and text naming the specific problems
  Calcitax (accountants, not investment advisers) handles and inviting a free consultation. Never offer investment picks.
  Where the body mentions a situation that gets complicated (several accounts, foreign holdings, frequent trading,
  a corporation), one sentence can say that's where personal help is worth it.
- "description": at most 155 characters. "sources": keep only sources still used by the shortened text (at least one
  canada.ca / gov.bc.ca / bcsc.bc.ca or other government source must remain).
- Section html may only use p, h3, ul, ol, li, strong, em, a, br, table/thead/tbody/tr/th/td, <div class="callout">.

Check each output with a short Python script: main-section words 650-950, deeper words <= 500, quick_version <= 70
words, valid JSON. Overwrite the input file in place (Lesson 1 keeps its live file; don't change its "published" date,
set "updated" to the day of the rewrite). Done already (use as models): lessons 6, 7, 8, 11, 12.
