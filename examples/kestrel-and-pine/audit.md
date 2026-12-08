# Audit: Kestrel & Pine · Studio Test (run 3)

Template "Kestrel & Pine · Studio Test" (7 pages), preset "Kestrel & Pine · Studio Test", a Scanifly test account. Checked on two saved test proposals (no sample data used):

- **A. "Kestrel & Pine test · cash + loan"**: a test project / Remote Design 2, 11.44 kW, 104 × 110 W, 12,874 kWh, monthly usage entered (12,000 kWh, test values), option 1 cash, option 2 Test Lender loan, $5,000 down. Offset 107%, so year one ends in credit.
- **B. "Kestrel & Pine test · cash"**: a test project / Remote Design w/ SunStyle 2, 13.97 kW, 127 × 110 W, 15,360 kWh, annual usage only (20,000 kWh), cash only, no customer name. Offset 77%, so year one ends with a bill.

Lint: `lint_page.py --brand-file proposal-brand.md` on all 7 pages: 0 P0, 0 P1, 0 P2, 2 P3 (token-in-css notes on pages 3 and 5; every CSS token already has a safe default). See `lint-results.txt`.

## Verdict

**18 / 20, ship it after two small fixes** (page 7 contact copy, a re-check of the credit figure in the PDF). Safe to show a homeowner today on Present. The design image doesn't load in this environment (a Scanifly issue: it is broken on the Standard Proposal too); the fallback panel covers it.

| Dimension | Score | Reason |
| --- | --- | --- |
| Data integrity | 4 | Every figure reconciled to Reports on both proposals. No `{{`, NaN, undefined, #ERROR, null. No missing-variable warning in Custom. |
| Robustness | 3 | Cash-only setup message, bill and credit branches, image fallback, and empty-phone fallback all verified. Page 7 fallback copy reads awkwardly; a small broken-image icon shows in browser views; long names not tested. |
| Print and Present | 3 | 7 pages, nothing clipped (content ends 16 to 32 px above the 980 px block). Save PDF to Portal checked page by page. Print / Save PDF opens the browser print dialog and was not exported. |
| Readability | 4 | Body 15 px, legal 11 px, contrast from the brand file. Grayscale render: chart series and the yellow marker still read. |
| Brand fidelity | 4 | Palette only, no green, one yellow marker per page, Arial 800 / Public Sans as recorded. Logo is the HTML wordmark (no Media Library logo). |

## Reconciliation

| Page | Figure | A (cash + loan) | Reports A | B (cash) | Reports B |
| --- | --- | --- | --- | --- | --- |
| 2 | System size, panels, production | 11.44 kW, 104 × 110 W, 12,874 kWh | same | 13.97 kW, 127 × 110 W, 15,360 kWh | same |
| 3 | Bill without solar, yr 1 | $3,060 | $3,060.00 | $4,980 | $4,980.00 |
| 3 | Bill with solar, yr 1 | −$30 credit (charges $180, export credit $210) | $-29.76 (fees $180, credit $209.76) | $1,294 | $1,293.60 |
| 3 | Difference | $3,090 | Year 1 savings $3,089.76 | $3,686 | $3,686.40 |
| 4 | Cash due / cost / net savings 25 yr | $34,320 / $34,320 / $78,330 | $34,320 / $34,320 / $78,330.38 | $41,910 / $41,910 / $92,493 | $41,910 / $41,910 / $92,493.43 |
| 4 | Loan due at signing | $5,000 | $5,000.00 | setup message | n/a |
| 4 | Financed | $29,320 | Loan amount $29,320.00 | n/a | |
| 4 | Payment | $247/mo | $247.26/mo | n/a | |
| 4 | Rate and term | 5.99% for 15 years | 15 yr @ 5.99% | n/a | |
| 4 | Loan net savings 25 yr | $63,143 | $63,143.50 | n/a | |
| 5 | Production / use, year | 12,874 / 12,000 kWh (monthly bars sum 12,873.6 / 12,000) | 12,874 / 12,000 | 15,360 / 20,000 kWh | 15,360 / 20,000 |
| 5 | Monthly production bars | Jan 782 … Dec 620 (kpEnergy B2:B13) | matches monthly table | Jan 903 … Dec 715 | matches |

## Findings

1. **P2, page 7 (empty Company Details).** With phone and email empty, the block reads "…or reach Kestrel & Pine here:" followed by the fallback "Your rep's direct number is on the front of your agreement." Expected: a sentence that works whether or not the tokens fill. Fix: change the lead-in to "Questions before you decide? Call or text your rep." (`clarify`). On a real account, fill Company Details.
2. **P2, pages 1 and 2 (design image).** `{{design.design_image_1}}` resolves to an image URL that returns 403 in a test account. The fallback panel shows, but Chrome draws a small broken-image icon in its top-left corner in the builder, Custom, and Present (not in the PDF). The Standard Proposal's image is broken the same way, so this is an environment problem. Fix: report to Scanifly; recheck on a production account with a loading image (crop and sharpness still unverified).
3. **P3, page 3 PDF.** In the Save-to-Portal PDF, "−$30" rendered with the minus and dollar sign touching. A 4 px gap was added after the minus; not re-exported to avoid another portal attachment.
4. **P3, page 4.** Round to whole numbers turns the $247.26 payment into $247. That's acceptable on an estimate page, but it differs from Reports by 26 cents. Turn the checkbox off on page 4 if the rep quotes cents.
5. **P3, page 5 (annual usage only).** An annual total is split evenly (1,667 kWh × 12 = 20,004), so the use bars are flat. The page totals use `customer.annualUsageKwh` and `calculations.estimatedYearlyProduction`, so they match Reports; the note under the chart explains the flat bars.

## Patterns

- Money from tables must be rounded in the table (`ROUND(x,0)`): the block's Round checkbox doesn't touch table cells, and 2-decimal cells drop trailing zeros ("$1,293.6").
- Use one source for each total: native tokens for annual figures, table cells only for bar heights.

## What passed

Token scan on both proposals; 7 pages on both; conditional loan column (`if(style())`) in Custom, Present, and the PDF; bill/credit branch on both signs; safe CSS defaults; fallback panels; no clipping; grayscale legibility; preset persisted after save (checked through the API).

## Not checked

Print / Save PDF output (it calls `window.print()`, the browser print dialog); a design image that actually loads (crop, sharpness); long customer names and long module names; a PPA option; tiered rates; the Kestrel & Pine logo from the Media Library; a real company's Company Details.

## Recommended order

`clarify` (page 7 lead-in) → re-export one PDF → `harden` (long names, a loading design image on a production account) → `polish` (empty lower halves on pages 4, 6, 7 from the earlier critique).

## Production rebuild (Dec 8, 2026)

Rebuilt in a production account as "Studio Test · Kestrel & Pine" and checked against Reports on both proposals. Two fixes came out of it, both now in this folder:

- **Credit bar.** `kpBill.C2` and `C5` scaled against the larger of the bill and the displayed amount, so a $30 credit drew a 78% bar. They now scale against the bill without solar and cap at 100.
- **Page 7 contact block.** The overlay now spans the full width (`left:0;right:0`), so the fallback sentence no longer shows beside the phone number.

Fonts, page size, the loan and credit branches, and every figure matched. Save PDF to Portal worked; Print / Save PDF wasn't tested (its dialog blocks browser automation).

