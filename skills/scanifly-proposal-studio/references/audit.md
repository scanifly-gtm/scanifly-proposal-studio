# audit: technical check

`audit` checks whether the proposal is correct and robust: numbers, bindings, fallbacks, print output, readability, and brand fidelity. It doesn't judge taste (that's `critique`). Use the Scanifly tool references to trace any figure.

## Set up

1. Name the template, the preset, and the test proposal you're checking. Use at least two test proposals when available: one complete (all financing options, monthly usage, design image) and one sparse (cash only, annual usage only, or a different design). If no saved proposal exists, **Active Proposal → Custom** renders with the tool's built-in sample data: audit with that, and label every figure you checked only against sample data.
2. Open **Active Proposal → Custom**, select the template, and read the missing-variable warning if one appears.
3. Run `scripts/lint_page.py` on each page's HTML when you can get it (see [build in Scanifly](build-in-scanifly.md#read-page-html)).

## Five dimensions (0 to 4 each, total out of 20)

### 1. Data integrity
- Scan the rendered text for `{{`, `NaN`, `undefined`, `#ERROR`, `null`, and internal names. In Claude in Chrome, scan `document.body.innerText` in the Custom view.
- Reconcile at least one figure per page against **Reports** or **Variables → Current Project Value**: system size, year-one production, price, each option's payment, first-year bills, net savings.
- Check that the same figure has the same value and format everywhere it appears.
- Check that savings figures state the horizon and whether they include payments and incentives.
- Look for `$0` or `0` that is really missing data, and for negative values shown with the wrong sign (`$-12,400`).

### 2. Robustness
- Switch to the sparse test proposal. Pages for options that don't exist should show a setup message, not blanks or another option's numbers.
- Long values: a long customer name, a long module model name, a six-figure price, a 40-panel system. Do they fit?
- Missing design image: is there a fallback?
- Conditional PDF content pages: do they appear only when they should?

### 3. Print and Present
- Page count matches the plan. Step through every page in Present.
- Last line of every page visible; no clipped tables or charts.
- Export once with **Save PDF to Portal** (it attaches a new PDF to the project each click) and check page breaks, the frame, image sharpness, and that fonts look as they did on screen. That PDF is images only, with no selectable text. The browser-print PDF needs the user to run **Print / Save PDF** themselves.
- Print preview in grayscale: can chart series and highlighted options still be told apart?

### 4. Readability
- Body 13 px or more, small text 11 px or more, legal 10 px or more.
- Contrast: 4.5:1 for normal text, 3:1 for large headlines, including text on photos and color fields.
- No gray text on colored fields; no justified text; line length under about 75 characters.

### 5. Brand fidelity
- Colors match the brand file's roles. Count off-palette colors.
- Fonts match, or the recorded fallback is used on purpose.
- Logo version, size, and clear space as specified.
- Named rules followed.

Score each dimension: 4 clean, 3 minor issues, 2 issues a homeowner would notice, 1 serious problems, 0 broken. Bands: 18 to 20 ship it, 14 to 17 fix then ship, 10 to 13 needs work, under 10 not ready.

## Report format

1. **Verdict line:** score, band, and whether it's safe to send to a homeowner today.
2. **Score table** with a one-line reason per dimension.
3. **Findings**, most severe first. Each: severity (P0 to P3), page, what you saw, the expected value or behavior, the source you checked against, and the fix or command.
4. **Patterns**: issues that repeat across pages and should be fixed once at the source (a helper table, a shared style).
5. **What passed**: briefly, so the user knows what was checked.
6. **Not checked**: anything you couldn't verify (PDF export, a financing type with no test data, production).
7. **Recommended order**: the commands to run next, ending with `polish`.

P0 means don't send this proposal to a homeowner until it's fixed. Keep P3s few.
