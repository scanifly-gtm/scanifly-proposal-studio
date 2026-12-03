# critique: scored design review

`critique` judges whether the proposal works for the person deciding. It is a design review, not a data audit (that's `audit`). Read the brand file first so you judge against their brand, not your taste.

## Gather

- Look at the rendered pages: a PDF, screenshots, or **Active Proposal → Custom → Present** with a representative test proposal. If only HTML is available, say the review is from source and may miss rendering problems.
- Read the pages in order, once quickly as a homeowner would (about a minute), then slowly.
- If `scripts/lint_page.py` can run on the page HTML, run it **after** you've formed your own view, so its findings don't steer your judgment. If lint already ran during `build`, still read the pages first, then fold its results into the findings table.

## Score ten proposal heuristics (0 to 4 each)

| # | Heuristic | 4 looks like | 0 looks like |
| --- | --- | --- | --- |
| 1 | **The decision is clear** | The reader knows what they're choosing and what yes means by page 2 | No clear offer or ask anywhere |
| 2 | **The home leads** | The customer's design image is early, large, and legible | Stock photos only, or the design is a thumbnail on page 9 |
| 3 | **Numbers earn trust** | Every figure has a unit, period, and source; assumptions sit beside them; the same figure matches everywhere | Unqualified lifetime savings, mismatched figures, `$0` or raw tokens |
| 4 | **Price and payment are findable** | Price and each option's monthly payment can be found in under ten seconds | Price is buried or split across pages with different totals |
| 5 | **Options compare fairly** | Aligned rows, same horizon, same units, inapplicable cells explicit | Equal cards with a "Most Popular" ribbon and different horizons |
| 6 | **Hierarchy** | One dominant element per page; passes the squint test | Every element competes, or every element is equal |
| 7 | **Brand, specifically** | Brand colors in roles, brand type with real hierarchy, the company's own photos and words | Generic template with a logo dropped in; brand confetti |
| 8 | **Readable on paper and tablet** | Body 13 px or more, contrast passes, survives grayscale, nothing clipped | Tiny footnotes, gray on color, clipped last lines |
| 9 | **Plain language** | Headlines state answers in homeowner words; jargon explained once | Topic headlines, buzzwords, solar clichés, unexplained acronyms |
| 10 | **Flow and next step** | Cover to decision to next step without dead pages; next step names an action and a person | No next step, or it's lost among boilerplate pages |

Use 2 when it works but has clear problems. Use `n/a` for a heuristic that doesn't apply (no options to compare) and rescale the total to 40.

Bands: 36 to 40 Excellent, 28 to 35 Good, 20 to 27 Acceptable, 12 to 19 Poor, under 12 Critical. Most real proposals score 18 to 30. Don't inflate.

## Specificity verdict

One paragraph answering: **with the logo covered, could this belong to any installer?** Name the elements that are generic (from [anti-patterns](anti-patterns.md)) and the ones only this company or this house could have.

## Read it as these people

Walk the proposal as each, and note the first place each one stalls or doubts:

- **The spouse who wasn't there.** Reads the emailed PDF alone at night. Needs the story without the rep.
- **The quote comparer.** Has two other proposals open. Looks for price per watt, total cost, payment, warranty, and whether numbers are comparable.
- **The numbers checker.** Engineer or accountant. Tests whether savings, rates, and escalators are stated and consistent.
- **The skeptic.** Has heard solar scams. Flinches at hype, urgency, and guarantees.
- **The printed-copy reader.** Older homeowner, prints it in black and white, reads with glasses.
- **The rep in the appointment.** Presents on a tablet in the customer's home. Needs each page to make one point fast.

Add a persona from the brand file's "who reads it" when it differs (a farm owner, a church board, a CFO).

## Report format

Lead with the overall impression in two or three sentences. Then:

1. **Score table**: the ten heuristics with scores and a one-line reason each, total, band.
2. **Specificity verdict.**
3. **What's working**: two or three specific strengths to keep.
4. **Priority fixes**: three to five, ordered by impact. Each one:
   `[P1] Page 4, financing cards: What's wrong. Why it matters to the reader. The fix. Command: layout`
5. **Persona notes**: one line per persona where they stall.
6. **Smaller notes**: a short list.
7. **Findings table**: every issue with page, severity, and suggested command.
8. End with one question: which fixes to run first, or whether to go straight to a redesign.

Severity:

- **P0** Blocking: wrong or misleading numbers, raw tokens, missing price, illegible or clipped content, a banned claim.
- **P1** Major: would make a homeowner hesitate or call the rep to ask. Generic hero, buried payment, unfair comparison.
- **P2** Minor: weakens the page but doesn't stop the decision.
- **P3** Polish.

Tiebreak: would the homeowner call to ask about it? If yes, at least P1.

Keep the critique about what the reader experiences. Don't pad it with praise, and don't pile up P3s.
