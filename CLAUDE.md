# Calcitax Advisors website (calcitax.com)

Static site in `public/` served by a Cloudflare Worker (`src/worker.js`, `wrangler.jsonc`).
Every push to `main` deploys automatically through Cloudflare's Git integration (about 1-2 minutes).
The site belongs to Calcitax Advisors, a small accounting and tax practice in Surrey, BC,
run by Varun Arora and Priyanka Puri (both qualified Chartered Accountants in India, ICAI).

Do not change the forms, the Worker or other pages unless the task asks for it.

## Publishing a news article

1. Write the article as JSON (see the docstring in `tools/publish_article.py` for the format)
   in a scratch location outside `public/`.
2. Run `python3 tools/publish_article.py path/to/article.json`. It validates the article and
   regenerates `public/news/` (including the `search.json` index used by the News page search), the RSS feed, the home page "Latest news" block and the sitemap.
   Never hand-edit those generated files; change `content/news.json` and run `--rebuild` instead.
3. Commit with a clear message and push to `main`.
4. After 2-3 minutes, confirm `https://calcitax.com/news/<slug>.html` returns the new article.

## Owners' review before publishing (owners' request, December 3, 2026)

The owners review each day's pieces in the evening, and they are published the next morning.
- **Evening draft run (about 3:45 pm Vancouver time).** Researches and writes the NEXT day's news article, guide
  and daily Instagram post (plus a "money tips" post on Sundays and Wednesdays, for Monday and Thursday), dated
  for the next day, and saves them in `content/review/<publish-date>/`: `article.json`, `guide.json` (or
  `lesson.json`), `instagram.png`, `instagram.json` (caption, alt text, style, colours, page link, source),
  optionally `tips.png` and `tips.json`, `sources-checked.md` (every fact with its official URL) and
  `status.json`. It sends the owners PDF previews and a notification. `content/` is not served, so nothing in a
  review folder is public. Nothing is added to `content/guides/`, `content/news.json` or `public/` at this stage.
- **Review (7-9 pm).** The owners reply in that run's conversation: "OK", changes, or "don't publish <piece>".
  Changes are made in the review folder (re-checked against official sources), previews are re-sent, and
  `status.json` records each piece as `approved`, `changed-approved` or `hold`, with a note.
- **Morning publish run (about 5:41 am).** Publishes every piece not marked `hold`. If nobody replied, the drafts are
  published as written (owners' choice). Before publishing, it re-reads each official source page and corrects or
  drops any fact that has changed. Held pieces stay in their folder and are listed in the report. After
  publishing, it sets `status.json` to `published`. Files in a review folder's `held/` subfolder are never published.
- Instagram image and caption rules: `tools/social/daily-post-spec.md`. Money tips rules: `tools/social/tips-post-spec.md`.
- When choosing topics, treat pieces in unpublished review folders as already covered.
- **January 1, 2027 posts (owner's request, December 31, 2026).** (1) Make the January 1 daily Instagram post
  more eye-catching and engaging than usual, to grow reach: a strong first-line hook, one big bold number or
  short phrase, and a closing question in the caption that invites comments (for example "Will you use your
  new TFSA room this year?"). All the usual spec and official-source rules still apply. (2) A separate "Happy
  New Year 2027" greeting post (`public/social/newyear-2027.png`) is handled outside the daily run, so the
  daily post should not be a greeting and should not repeat its facts (TFSA $7,500, RRSP $35,390, crypto
  reporting). Remove this item after January 1, 2027.

## Editorial rules (these matter: articles go out under the firm's name)

**Audience.** Individuals, families, newcomers and small-business owners in Metro Vancouver.
Plain, friendly Canadian English. Explain jargon. No hype, no clickbait.

**Topic choice, in priority order.**
1. News from the last few days that changes something for Canadian taxpayers or small businesses:
   CRA announcements, federal or BC budget and tax measures, Bank of Canada decisions,
   inflation or jobs data that affects borrowers, new limits (TFSA, RRSP, CPP, EI), deadlines.
2. Major world finance or accounting news only when it clearly affects Canadians
   (for example US tariffs, global rates, IFRS or accounting-standard changes for businesses).
3. If nothing new and solid happened, write a timely, evergreen piece tied to the calendar
   (an upcoming deadline, year-end planning, an often-missed credit). Never pad or invent news.

**Rebates, grants and incentives (create awareness).** Government money people can claim is a core
topic, not filler. Treat a new or changed federal, B.C. or utility incentive (for example heat pump and
home-energy rebates, CleanBC/BC Hydro/FortisBC programs, benefit top-ups, small-business grants, hiring
credits) as priority-1 news. Also cover incentives that are **upcoming** (announced, portal not yet open)
and ones **closing soon** (a deadline in the next 30 days). Always state: who qualifies, how much,
key dates (start, retroactive date, deadline), how to apply, what records to keep, whether it stacks
with other programs (only if a source says so), and any tax effect (for example a rebate on rental
property reduces its capital cost). Use the category "Rebates & incentives". When an incentive article
is more than 60 days old and the program has changed, publish an update that links the earlier one.

**Questions from clients and visitors.** Questions people send to Calcitax are a strong signal of what
others are searching for. If a recent question (passed on by Varun or Priyanka) isn't already covered,
it moves to the top of the topic list for news (if it's about something current) or the guide backlog
(if it's evergreen). Never name or identify the person who asked.
Check `content/news.json` first and don't repeat a topic covered in the last 14 days unless
there is a genuinely new development (then say what changed and link the earlier article).

**Accuracy.**
- Every fact, number, rate, limit and date must come from a source you actually read today.
  Prefer primary sources: canada.ca (CRA, Finance Canada), bankofcanada.ca, statcan.gc.ca,
  gov.bc.ca, laws-lois.justice.gc.ca, then reputable news outlets.
- If sources disagree or a measure is only proposed (not law yet), say so plainly
  ("proposed", "announced but not yet passed").
- Never guess figures. If you can't confirm something, leave it out.
- No personalised investment advice and no predictions presented as fact.
- **Government source for every fact (owners' rule, December 1, 2026).** Everything published (news,
  guides, course lessons, Instagram images and captions, infographics) must be backed by an official
  government or government-agency page read that day: canada.ca/gc.ca (CRA, Finance Canada, FCAC, ESDC),
  bankofcanada.ca, statcan.gc.ca, gov.bc.ca, laws-lois.justice.gc.ca, parl.ca, cmhc-schl.gc.ca,
  osfi-bsif.gc.ca, worksafebc.com, and public regulators and Crown agencies (cdic.ca, bcfsa.ca, bcsc.bc.ca,
  securities commissions, ciro.ca). News outlets, banks and blogs may be used only to find a story or add
  context, never as the only support for a number, rate, limit, date or rule. If a fact can't be confirmed
  on an official page that day, leave it out; if a whole piece can't be, don't publish it and say why.
  Before publishing, check each fact in the piece against its official source and list those sources.
  Instagram posts use only facts from the published page that have an official source.
- **Official pages that disagree (owners' rule, December 3, 2026).** Before drafting, read every official page
  the piece relies on, including the program's main page, overview, Q&A and lists, and note each page's
  "Date modified". If two official pages disagree on a fact the piece depends on (an amount, date, limit or
  rule), drop that piece and choose another topic. Don't pick one page over the other, and don't publish it
  with a note about the conflict. The morning run applies the same check before publishing, and holds any
  piece whose sources now disagree.

**Originality and copyright.** Write in your own words. No copying of sentences from sources;
at most one short quotation (under 15 words) per article, in quotation marks with attribution.
List every source used in `sources` with its real URL. At least one source must be an official government
page (canada.ca, bankofcanada.ca, statcan.gc.ca, gov.bc.ca and similar); the publishing tool
rejects articles without one and labels official links on the page.

**Shape.** 500-900 words. A headline that says what happened (max ~90 characters).
`description` is one or two sentences (max 160 characters). Structure:
- an opening paragraph with the news in one or two sentences,
- `<h2>` sections such as "What happened", "What it means for you",
  "What it means for small businesses", "What to do now" (use the ones that fit),
- short paragraphs and bullet lists; dates written like "March 2, 2027".
Do not add a disclaimer or contact box in the body: the template adds both.

**Examples and further reading (owners' request, every article and guide).**
- Include at least one simple worked example showing what the news or rule means in dollars or dates for
  a typical reader (for example "a single person with no children could get up to $339"). Use round
  numbers, figures from today's sources, and words such as "for example" so it reads as an illustration.
- Link 2-4 related pages on our own site in the body where readers would want more detail: guides
  (`/guides/<slug>.html`) and earlier news (`/news/<slug>.html`). Link only pages that exist in `public/`,
  and use short descriptive link text, for example "our guide to the Home Buyers' Plan". Guides should do
  the same with related guides and news.

**Expiry date.** If an article is tied to a deadline, an offer window or a period that ends (for example
"apply by November 30", "payment dates for November and December"), add `"expires": "YYYY-MM-DD"` with the
last day it is useful.

**Archive.** Out-of-date articles move automatically to `/news/archive.html` on the next rebuild: an
article whose `expires` date has passed, a "Deadlines" article with no `expires` that is over 45 days
old, or any article over a year old. They stay online (Google links keep working) with an "Archived
article" note at the top, leave the News list, home page, related articles and Services reading lists,
and still show up in News search. The rule is `is_archived()` in `tools/build_service_links.py`.

**Categories.** Use one of: Personal tax, Business tax, CRA updates, Economy, Deadlines,
Payroll, GST/HST, Newcomers, Accounting, Rebates & incentives.

**Slug.** Lowercase words joined by hyphens, describing the topic, ending with month and year,
for example `bank-of-canada-raises-rate-october-2026`.

## Services page reading lists

Each service on `public/services.html` has an auto-generated "Helpful reading" list (guides first, then
the newest matching news from the last 180 days). `tools/build_service_links.py` refreshes it and runs
automatically at the end of `build_guides.py` and `publish_article.py`. Never hand-edit the lists
between the `<!-- READING:... -->` markers; to link a new kind of article to a service, add a keyword
or category to `SERVICES` in that script. Each list shows 3 guides and the 3 newest news articles up front; the rest sit under a "More reading"
toggle. The best-matching guide stays first and the other guides rotate weekly; news is always newest-first.

**Check the lists.** On the first run of each month, read the reading lists on the Services page. If a
link is only loosely related to its service, or an out-of-date article is still listed, fix it the same
day: adjust the keywords in `SERVICES`, or add or correct the article's `expires` date in
`content/news.json` and run `--rebuild`. Mention the fix in the commit message.

## Guides

Evergreen guides live in `content/guides/<slug>.json` (format in the docstring of `tools/build_guides.py`).
After adding or editing one, run `python3 tools/build_guides.py` (it also refreshes the six newest guides on the home page) and then
`python3 tools/publish_article.py --rebuild` (so News search includes it). The same accuracy and
originality rules as news apply; set `updated` to the date the content was re-checked.

**Guide shape (shorter pages, owners' request November 29, 2026).** Readers don't stay long, so every new guide and
lesson is layered: a `quick_version` ("The 1-minute version": 3-4 plain sentences, at most 70 words, that answer the
main question on their own), 3-4 `key_points`, a lead of at most 40 words, then 3-5 main sections of 650-950 words in
total (one idea each, one worked example, a closing "Checklist" or "Common mistakes" of at most 6 bullets), plus 1-2
`"deeper": true` sections (at most 500 words in total) for technical detail such as form and line numbers, rate
tables, penalties and edge cases; these show folded as "Go deeper" and open on click. Grade 7-8 reading level, every
term explained the first time it appears, at most one main-section callout, a table only where it replaces more
words than it adds. `cta_heading` at most 10 words and `cta_text` at most 50, direct and tied to the reader's
situation. Pages show an "n-minute read" automatically. Older long guides keep working; when one is refreshed
(backlog empty), rewrite it into this shape at the same time.
`audience` is `individuals` or `business`. Year-specific figures must name the year, and `figures_for`
says which year. Simple made-up examples are fine if they use round numbers and are clearly illustrations.
Link to related guides with relative links (`/guides/<slug>.html`) where helpful.

**Choosing a guide topic.** Check `content/guides/` first and never duplicate a guide. Pick the backlog
topic people are most likely searching for right now: the backlog below is ordered by estimated
Google search demand in Canada, but move a topic up when it is seasonal (for example T4A/T5018 slips in
January-February, tax filing and benefits topics in February-April, RRSP and year-end planning in
November-February). If a keyword-research connector (such as Semrush, Ahrefs or Ubersuggest) is
available in the run, use its Canadian search volumes to confirm the order. A topic suggested by current
news can also jump the queue. Remove the chosen topic from the backlog in the same commit. If the backlog
is empty, refresh the guide with the oldest `updated` date instead: re-check every figure against
today's sources and update it.

**News tie-breaker.** When two news topics are equally solid and new, choose the one more people are
likely to search for (benefit payments, CPP/OAS, TFSA/RRSP limits and deadlines usually draw the most).

**Everyday money topics (public awareness).** The owners want guides and timely news pieces on everyday
personal-finance questions as well as tax: buying a home, mortgages, saving accounts, budgeting, credit and
debt. Popular social-media "money rules" (for example "a house should cost 3 times your income") are a good
starting point, but always give the Canadian rules from official sources (FCAC, CMHC, OSFI, CRA, gov.bc.ca)
instead. Label any shorthand as our own (not an official name), and make any table of figures a clearly
labelled illustration with its assumptions listed. Never give personalised investment advice.

**Guide backlog** (ordered by estimated search demand, highest first):
- (empty: refresh the guide with the oldest `updated` date, as described above)

## Courses (the "Courses" tab)

The owners want a Courses tab for practical, step-by-step knowledge. A course is a numbered series of guides. Each
course has a lesson plan in `content/courses/<course-slug>.json` (format in the docstring of `tools/build_courses.py`):
numbers, fixed slugs, titles and levels. `build_guides.py` generates `/courses/` (all courses) and
`/courses/<course-slug>.html` (published lessons linked, the rest "Coming soon"). Each lesson is a normal guide JSON in
`content/guides/` with `"series": "<course-slug>"`, `"lesson": <n>`, the slug from the lesson plan and `topic`
"<Course name> · Lesson <n>". Lessons are published at `/guides/<slug>.html`, get previous/next navigation, and are
listed on their course page instead of the Guides list. Links to planned lessons that aren't published yet are shown as
plain text until they are, so drafts can link every lesson by its fixed slug. To add a future course, add a lesson plan
file (only when the owners ask for one) and a line about its rules and schedule below.

**Learn to invest course (owners' request, November 2026).** A numbered series of guides on the stock market and
investing in Canada, from beginner to advanced, including tax, benefits of each account and reporting. Lesson plan:
`content/courses/learn-to-invest.json`; course page `/courses/learn-to-invest.html`. Publish lessons in order (the
lowest unpublished number), and only edit the lesson plan to fix or add a topic.
- **Drafts.** Drafts of Lessons 2-19, written and source-checked on November 29, 2026 (the owners have read them as a
  Word file), are in `content/course-drafts/learn-to-invest/lesson-NN.json`. They are being rewritten into the shorter
  shape (instructions in `content/course-drafts/learn-to-invest/SHORTEN.md`); a draft without a `quick_version` must
  be rewritten that way before it is published. `tools/course_docx/` builds a Word file of all lessons for the owners
  (`python3 prep.py && node build.js <out.docx>`, run inside that folder). When a lesson is due, start from its draft:
  re-check every figure, date, limit and rule against sources read that day, update or remove anything that changed
  (for example a new year's limits, a proposal that became law), set `updated` and `published` to that day, save it as
  `content/guides/<slug>.json` and delete the draft in the same commit. Drafts are never built or published as they are.
- **One lesson every 3 days (owners' request, December 2, 2026: release lessons one by one with a gap of a few days, so
  visitors' curiosity stays and they come back for the next one).** A lesson is due when the newest published lesson's
  `published` date is 3 or more days before today (Vancouver date); then today's daily guide is the next lesson (only
  one lesson per day, never two). On other days the daily guide comes from the guide backlog (in the Guides section),
  or, if the backlog is empty, the usual guide refresh. The course page already lists unpublished lessons as "Coming
  soon"; at the end of a lesson, one plain sentence may name the next lesson's topic ("Next: ...") without a date. At this pace Lessons 2-19 run until about late January 2027.
- **Content rules.** General education only: never recommend specific stocks, funds, ETFs, brokers or products, never
  predict markets, and never present past returns as future returns. Use made-up companies ("Maple Bakery Inc.") and
  round numbers, clearly labelled as illustrations, computed with code. Explain the risks of every product or strategy.
  Cover the Canadian tax treatment, account choice and reporting wherever relevant, as that is the firm's expertise.
  Sources: securities regulators and investor-education sites first (bcsc.bc.ca, investright.org,
  securities-administrators.ca, ciro.ca, getsmarteraboutmoney.ca, cipf.ca), plus canada.ca (CRA, FCAC) for tax and
  accounts; at least one official source as for every guide. Link the previous lesson and 2-4 related guides or news.
- **Call to action ("Where we can help").** Each lesson's `cta_heading` and `cta_text` must be written for that lesson's
  topic and name the specific tax or reporting problems Calcitax can help with (for example tracking adjusted cost base,
  U.S. withholding tax and the T1135, choosing between TFSA and RRSP, investing through a corporation), inviting readers
  to book a free consultation or write in. Where a rule gets complicated for some readers (several accounts, foreign
  holdings, frequent trading, corporate investing), say so honestly in the body and mention that this is where personal
  help is worth it. Teach the topic fully: never hold back the key information to force a call. Calcitax is not a
  registered investment adviser or dealer, so offer tax, accounting and reporting help, never investment picks.

## Weekly infographic (Sundays)

On Sunday runs, also make one shareable image for Instagram, Facebook and WhatsApp from the most useful guide
or article of the past 7 days (prefer one with clear rules and numbers). Copy the layout, colours and
branding of `tools/infographic-example.html`: 1080x1350 px, "CALCITAX ADVISORS · SURREY, BC" at the top,
4-6 key numbers, a small labelled illustration table if it helps, sources named at the bottom, a
"Full guide" link and the line "General information, not personal advice." Use only figures that appear in
the published page. Build the HTML in a scratch folder (not in `public/`) and render it to PNG with
Playwright at deviceScaleFactor 2. Look at the PNG to check nothing overflows, then send it to the owner
with a ready-to-paste caption (2-3 sentences, plus the page link and 3-5 hashtags).
