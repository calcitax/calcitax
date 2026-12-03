# Daily Instagram post: image and caption rules

Owner's rules for the one daily Instagram post that teases the day's news article or guide.
Used by the evening draft run (to make the post for review) and the morning publish run (to post it).

## Which piece
Pick ONE of the day's two pieces (the one more useful to the general public; alternate between news and
guide when equally useful). Don't repeat a topic posted on Instagram in the last 14 days
(`content/social/instagram-log.json`). Use only facts and figures from that page that are backed by an
official government source, and name that agency in the Source line.

## Image
One 1080x1080 PNG (square, so Instagram never crops it) made with Python Pillow and DejaVu Sans /
DejaVu Sans Bold. Keep text minimal: one big fact or at most 3 short points; the details live on the website.

**Layout (owner, December 1, 2026).** ALTERNATE two layouts day by day: use the style (A or B) NOT used in
the most recent log entry that has a style (Style A if none has one).

**Colours (owner, December 2, 2026: "use light background colour"; he likes plain cream best and wants
colours changed now and then; all-green and gold backgrounds don't look good).** ALWAYS a LIGHT background,
never dark, green or gold. Darker colours only for accents (top bar, pill, big number or headline, footer
band). Theme by rotation from the log's "colours" field (ignore entries without one and old values not in
this list): CREAM is the default; after two CREAM posts in a row, use the next accent theme in this fixed
order, cycling: SAGE, SKY, PEACH, LAVENDER (cream, cream, sage, cream, cream, sky, cream, cream, peach, ...).
Record the theme (lowercase) in the log's "colours" field.

Base colours: green RGB(15,92,77), dark green RGB(10,60,50), navy RGB(22,43,72), dark navy RGB(14,28,48),
plum RGB(74,38,84), dark plum RGB(50,24,58), gold RGB(240,190,70), dark grey RGB(60,60,60),
grey RGB(110,110,110); alert red RGB(200,50,50) only for a scam, warning or urgent-deadline pill.

| Theme | Background | Accent | Dark text |
|---|---|---|---|
| CREAM | RGB(250,246,236) | green | dark green |
| SAGE | RGB(220,235,230) | green | dark green |
| SKY | RGB(226,237,247) | navy | dark navy |
| PEACH | RGB(252,236,224) | green | dark green |
| LAVENDER | RGB(237,232,245) | plum | dark plum |

In every theme: a 20px top bar in the accent colour with an 8px gold line directly under it; pill filled with
the accent colour with gold text; big number or headline in the accent colour; gold rounded divider; meaning
lines in the dark text colour; condition line and points in dark grey; Source line in grey; footer band in the
accent colour with a 6px gold line along its top, a gold "Read more" line and a near-white RGB(230,236,240)
"@calcitax" line.

**Style A, "Big number":** the top bar; a rounded pill label at top-left (x=90-~430, y=90-150, radius 30) with a
short uppercase label (DejaVu Sans Bold 36px, e.g. "FHSA TIP", "TAX NEWS", "DEADLINE"); one huge centred key
figure or very short phrase (DejaVu Sans Bold up to 200px, shrink to fit 900px width; e.g. "$8,000", "March 1",
"2.25%"), starting y≈230; a centred gold rounded divider (about 480px wide, 10px tall) about 30px under it; then
1-2 centred bold meaning lines (56px) saying what the number means, worded exactly as the official source allows
(never oversimplify a rule into something untrue); optionally one centred bold condition line (40px) such as
"Not law yet: ..."; a centred line "Source: <agency name>" (DejaVu Sans 34px). If the piece has no single key
number, use Style A with a 2-3 word phrase.

**Style B, "Points":** the top bar; a rounded pill label at top-left (theme pill colours normally; alert red
with white text and "⚠ " only for scams, warnings or urgent deadlines; DejaVu Sans Bold 36px); a bold 2-line
headline (84px, starting y≈210, ~100px line spacing) in the accent colour; up to 3 short bold points (46px,
85px spacing, starting with ✓ or ✗ or •) in dark grey; a grey line "Source: <agency name>" (DejaVu Sans 32px).

**Both styles:** the theme's solid footer band from y=900 to 1080 (with its 6px gold line along the top edge),
containing a centred gold bold "Read more at calcitax.com" (44px, y≈930) and a centred near-white
"@calcitax  ·  Surrey, BC" (30px, y≈1000). Check with code that every line fits within x 90-990 and all content
above the footer ends by y=870. Look at the finished PNG with Read to check layout, contrast and accuracy.

## Caption
Under 600 characters (count with code). Links in Instagram captions aren't clickable, so send people to the
link in the @calcitax bio. Structure: one hook line with one emoji; 1-3 short plain-language lines teasing the
main point (don't give the whole piece away); a short line naming the official source (e.g. "Source: Canada
Revenue Agency (canada.ca)"); then "🔗 Full article/guide with links to the official rules: tap the link in our
bio → calcitax.com" and on the next line the exact page address (calcitax.com/<path>); then 5-6 hashtags
(#SurreyBC #BCTax #CanadianTax plus topic tags). No promises of returns, no individual advice, only officially
sourced facts; label proposed measures as proposed. Also write one-sentence alt text describing the image.

## Log
`content/social/instagram-log.json` entries: date, topic, style (A or B), colours (theme name), image path,
page link, official source, buffer post id, posted yes/no.
