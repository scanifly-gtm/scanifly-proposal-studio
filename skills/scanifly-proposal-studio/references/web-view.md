# The web proposal view

Scanifly is adding a native web proposal: a private share link the homeowner opens in a browser, with a Download PDF button. It was in staging in December 2026. Once it ships, expect most installers to send the link instead of a PDF, so build and check every template for this view first.

## What the homeowner sees

- A header with the installer's company name and a **Download PDF** button, a "Shared <date>" line, then the template's pages stacked top to bottom.
- Each page is the same rendered Template Builder page the PDF uses, shown in its own sandboxed frame at a fixed page size (a landscape page is 11 x 8.5 in, drawn at 1056 x 816 px) and scaled down to fit the screen. Pages are shrunk, not reflowed.
- Scripts don't run inside a page. Links do, and open in a new tab.

## Rules for templates

1. **One template, two outputs.** There is no separate web layout to build. The pages are the web proposal.
2. **Assume a phone shrinks the page.** The scale is about screen width / page width, so on a 375 px phone a landscape page shows at roughly a third of its size. Keep a page to one point, headline numbers at 28 px or more, body text at 14 px or more, and no dense tables. Check a page at phone width before calling it done.
3. **No interactivity inside a page.** No toggles, sliders, or calculators. Use links for anything interactive: the 3D model (`project.scanifly3dViewUrl`), a lender's application link, a booking link. Whether an embedded `<iframe>` works inside a page hasn't been confirmed; don't rely on it.
4. **Fill the page.** Each page keeps its full fixed height on screen, so a page whose content stops halfway shows a large blank band. Rebalance content across pages instead.
5. **Format money one way.** Whole dollars with a $ sign for every figure the homeowner reads. Don't mix "$42,408" and "83,260.35 USD" on the same proposal.
6. **Plan for unset options.** If a page shows a financing option the rep may not set, include short fallback text for that case ("Select Solar Loan for Option 2 in the proposal Editor to see its figures.") and keep it hidden when the option has figures.

## A page plan that works in this view

From Scanifly's own staging example (7 landscape pages):

1. Cover: title, prepared for, city, one line on what's inside, the design image, three stat cards (system size, year-one production, annual usage).
2. System and energy outlook: offset, equipment, a 12-month solar vs usage table.
3. Financing comparison: one card per option (cash, loan, PPA) with the headline payment, due at signing, key terms, and 25-year net savings.
4. to 6. One page per option: the breakdown, a plain-language "What this means" box, net savings, and that option's fine print.
7. Assumptions and next steps: utility, rate, escalation, service fee, analysis period, usage, production, degradation, three next steps, and the estimate disclaimer.

Not yet confirmed: how a portrait template is framed in this view, and how readable pages are on a real phone.
