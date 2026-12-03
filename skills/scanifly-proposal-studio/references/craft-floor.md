# Craft floor for proposal pages

Read this before writing or editing page HTML. Build to it without announcing the checklist. The brand file overrides anything here except the bans in [anti-patterns](anti-patterns.md). The floor holds the mechanics. It never picks the direction.

Sizes are px on the Template Builder canvas. A portrait HTML block is about 758 px wide and clips at about 1,000 px tall, inside a fixed 20 px white page frame. 1 pt is roughly 1.2 px.

## Page

- **One dominant element per page.** Blur your eyes (the squint test). You should still find the focal element, then the headline, then the groups. If three things compete, demote two.
- **Margins and frame are the same on every page.** Header, footer, logo size, and page number sit in the same place throughout. Section openers may break the frame on purpose, all of them the same way.
- **Design inside the frame.** Every page has a white 20 px border, so a cover can't bleed to the paper edge. Make the border part of the design (a framed cover) rather than fighting it.
- **Nothing clips, nothing hangs.** The last line of every page is fully visible in Present and in the PDF. A table that doesn't fit gets fewer rows, a smaller but legal size, or its own page. Never let it run off the edge.
- **Page breaks are logical.** A chart and its caption stay together. A table's header stays with its first rows. No page ends on a heading.
- **Every page has a reason to exist.** If its question is answered on another page, merge them.

## Type

- **Sizes:** body 13 to 15 px. Small text and captions 11 px minimum. Legal footnotes 10 px minimum, never smaller to make something fit.
- **Scale:** each step up the hierarchy is at least 1.25 times the one below. Use weight and space as well as size. If the section label and the body text look nearly the same, the hierarchy is flat.
- **Families:** two at most. Custom web fonts don't load in Scanifly, so use fonts the tool already loads or the brand's fallback, recorded in the brand file.
- **Measure:** body text 50 to 75 characters per line. A full-width paragraph across a portrait page is too long. Use a column.
- **Leading:** body line-height 1.4 to 1.6. Headlines 1.05 to 1.2. Light text on a dark field gets a little more leading and one step more weight.
- **Tracking:** headlines no tighter than -0.03em. Body at 0. Uppercase labels may open up to 0.06em, and use them sparingly.
- **Line breaks:** no headline with one word alone on its last line. Shorten the headline or adjust its width. `text-wrap: balance` on headlines where the renderer supports it.
- **Alignment:** left-aligned body. Never justified. Centered text only for short display lines on a cover.

## Numbers

- **Tabular figures** in any column of numbers (`font-variant-numeric: tabular-nums`). Right-align numbers in tables so the digits line up.
- **Units are always visible.** Scanifly tokens render as bare numbers, so type `$`, `kW`, `kWh`, `%`, `/mo`, and `years` in the HTML beside each token. Set units a little lighter or smaller than the number.
- **Same figure, same value, same format** everywhere it appears. If page 2 says 9.6 kW and page 5 says 9.60 kW DC, pick one.
- **Rounding fits the claim.** Headline money to the dollar. Monthly payments to the cent if the lender quotes cents. Production to the nearest 10 or 100 kWh in headlines, exact in tables.
- **Assumptions sit next to the figure** they qualify: horizon, rate escalation, whether savings include payments or incentives. Not in a footnote three pages later.
- **Negative and missing are different.** A missing value shows a fallback message, never `$0`, `0 kWh`, `NaN`, or a blank.

## Color

- **Use the brand file's roles.** Primary, accent, ink, paper, rule, data. Don't spread every brand color evenly across every page.
- **Contrast:** body and small text at least 4.5:1 against what's behind it. Large headlines at least 3:1. Check text on photos and on color fields too.
- **No gray text on a colored field.** Use white, Ink, or a darker shade of the field's own hue.
- **Survives grayscale.** Many homeowners print on a black-and-white office printer. Chart series and comparison states must be distinguishable by label, position, or pattern, not color alone. Direct labels beat legends.
- **One accent moment per page.** If everything is highlighted, nothing is.

## Imagery

- **The design image leads.** Use the live Scanifly design image token on the cover or page two. Keep the roof edges and arrays inside the crop.
- **Resolution:** a full-width print image needs about 1,600 px of width to stay sharp. Check the PDF, not just the builder.
- **Missing images fall back to a panel.** Put the design image over a panel carrying "Roof layout pending your final design" so a missing image never shows a broken-image icon. See [build in Scanifly](build-in-scanifly.md#renderer-rules).
- **Label what isn't this house.** A portfolio photo or product image that could be mistaken for the customer's home gets a caption.
- **No text over busy photos.** Put text on a solid field next to the image, or on a calm area of the photo with contrast checked.

## Charts and tables

- **Every chart answers one question** written as its title or headline. It has a unit, a period, and labeled series.
- **One scale** for series compared in the same chart. Bars start at zero.
- **Safe defaults for tokens in CSS:** `height:0;height:{{t}}%`, so a missing value draws nothing instead of a full bar.
- **Direct labels** on bars or line ends where there's room. A legend only when labels won't fit, placed next to the chart.
- **Tables:** hairline rules or zebra tint, not both, and not a box around every cell. Header row distinct by weight. Comparable options in aligned columns with the same row order.
- **Native chart limits:** native Scanifly charts may label a dollar series as kWh. Use an HTML chart (see `scripts/generate_chart.py`) when the unit matters.

## Copy

- **Plain homeowner language.** "Monthly payment", "your bill", "panels". Explain a term the first time if it's needed (kW versus kWh, net metering, PPA).
- **Say each thing once.** A headline doesn't restate the paragraph under it. A label doesn't repeat inside every card.
- **Fallbacks are sentences.** "Add your utility details to see the bill comparison." Not "N/A" or "—".
- **The next step names an action, a person, and a time** where those are known.

## Coverage

Every requirement in the page plan is present and findable within seconds: the roof, system size, production, price, the payment for each option, the next step, and the required disclosures.
