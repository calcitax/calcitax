# "Money tips" Instagram post rules (Mondays and Thursdays)

The owner asked on December 2, 2026 for text-only "money thoughts" posts twice a week, in addition to the
daily news/guide post, inspired by popular "money tips" images but genuine. Since December 3, 2026 they are
drafted the evening before (Sunday and Wednesday) for the owners' review and posted on Monday and Thursday
morning with the daily post.

## Rules
- Authentic only. Every tip in Calcitax's OWN words. NEVER attribute a quote to a real person (most viral
  money quotes are misattributed), never invent quotes, no photos of people.
- Government sources: every tip backed by an official government or regulator page read that day (FCAC pages
  on canada.ca first; also CRA, ESDC, Service Canada, cmhc-schl.gc.ca, osfi-bsif.gc.ca, gov.bc.ca, cdic.ca,
  bcfsa.ca, bcsc.bc.ca, getsmarteraboutmoney.ca, securities-administrators.ca, ciro.ca, the Office of the
  Superintendent of Bankruptcy at ised-isde.canada.ca). Any number must appear on that page. If a tip can't be
  confirmed, drop it.
- Plain language: short everyday words, grade 6-8, each tip at most 2 short lines.
- No personalised advice, no named stocks, funds or products, no promises of returns or predictions.

## Theme
Pick a theme not used in the last 90 days of `content/social/tips-log.json`, and don't repeat a tip used in
the last 90 days. Rotate across everyday-money and tax themes: budgeting, saving and emergency funds, credit
cards and credit scores, paying down debt, avoiding scams and fraud (CRA scams, phishing), buying a first home
(FHSA, Home Buyers' Plan, down payment), TFSA vs RRSP basics, investing basics (diversification, fees, risk),
tax-time habits (keep receipts, file on time even if you can't pay, check CRA My Account), benefits people miss
(file a return to get benefits), small-business money habits (separate bank account, set aside tax, keep
records), newcomers' first-year money tips, retirement basics (CPP, OAS). Tie it to the season when it fits
(RRSP deadline in February, tax filing in March-April, back to school in August, holiday spending in December).

## Image
1080x1350 PNG with Python Pillow, using `tools/social/tips_template.py` as the starting point (copy it to a
scratch folder, change the title, subtitle, tips and Source line; run it with an output path). Title like
"6 MONEY HABITS", "5 WAYS TO SPOT A CRA SCAM", "4 FIRST-HOME TIPS" (big, bold, accent colour), a short
subtitle, a gold divider, then 4-6 tips, each a bold uppercase "ON <TOPIC>" (or a short heading) plus 1-2 plain
lines; a grey "Source: <agency name(s)>" line; footer band with gold "Read more at calcitax.com" and
"General information, not personal advice · @calcitax".

Colours: ALWAYS a light background (never dark, green or gold). Rotate each post in this order, using the
last "colours" value in tips-log.json: cream RGB(250,246,236) with green RGB(15,92,77) accents; sage
RGB(220,235,230) with green; sky RGB(226,237,247) with navy RGB(22,43,72); peach RGB(252,236,224) with green;
lavender RGB(237,232,245) with plum RGB(74,38,84). Top bar and footer band in the accent colour with gold
RGB(240,190,70) lines; tip text dark grey RGB(60,60,60); Source grey RGB(110,110,110). For a scam/fraud theme,
headings may use alert red RGB(200,50,50). Check with code that all text fits within x 90-990 and ends above
the footer; look at the PNG with Read and fix any overflow, contrast or wording problem.

## Caption
Under 600 characters (count with code): a hook line with one emoji; 1-2 short lines teasing the tips; "Save
this post and share it with someone who needs it 💚" (or similar); "Source: <agency> (canada.ca)";
"🔗 Free plain-language money guides with links to the official rules: tap the link in our bio → calcitax.com"
and on the next line the most relevant existing page address (a matching guide in public/guides/, or
calcitax.com/guides/); 5-6 hashtags (#SurreyBC #PersonalFinanceCanada #MoneyTips plus topic tags).
One-sentence alt text.

## Log
`content/social/tips-log.json` entries: date, title, tips (short list), colours, image, official_sources
(URLs), buffer_post_id, posted. The image is published as `public/social/tips-<YYYY-MM-DD>.png`.
