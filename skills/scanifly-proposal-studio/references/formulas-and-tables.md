# Formulas and variable tables

> Field notes from building and testing templates in the Scanifly Proposal Tool. Menu labels, limits, and renderer behavior can differ by account and release. When something here doesn't match what you see, trust the screen and tell the user.

## Find the source

Open **Global Settings → Variables**. Search by name, path, or category. Read **Current Project Value**, **Type**, **Source**, and **Formula / Prompt**, and expand any row that offers details. Use the variable path or the token supplied by the picker. Compare current values in Editor or Reports to distinguish a proposal override from a preset default.

| Surface | Behavior |
| --- | --- |
| Custom (Formula) | A named result from an expression. Start with `=`, use full variable paths, and quote text literals. Check Current Project Value or Preview Value when present. `ROUND(value, digits)` changes the number. Unit and format settings affect display. The template token is `{{variableName}}`. |
| Input | A proposal field. Supports text, number, dropdown, and multiselect, plus defaults, categories, and a required flag. The token is `{{input.variableName}}`. |
| AI | A generated value exposed as `{{ai.variableName}}`. Use the configured prompt order when values depend on one another. Preview and generation depend on AI Configuration. |
| Adders | Reusable flat, per-watt, and percentage costs. Adders can be selected in Editor. Import Adders apply conditionally when design data is imported. |
| Incentives | Flat, per-watt, or percentage credits. Confirm value limits and timing. An at-signing credit affects the initial cost and financed amount. A later credit enters that year's cash flow. Check how the selected financing mode treats it. |
| Tables | Cells hold numbers, text, or formulas. Name key outputs for templates and exports. Charts can read a column. A native Table block can read `tableName.rows`. |

See [Variable and pricing workflows](variable-workflows.md) when a result must affect native totals or drive an import rule.

## Enter and verify a table

1. Create or open the table. Enable **Row 1 is a header** when that row provides labels for the destination chart or native Table block. Some existing models store year-zero values in row 1. Inspect the formulas and consumers before switching the setting. A prior editor version allowed up to 480 rows and 26 columns per table. Check the active limit before building a longer schedule.
2. For a rectangular update, click the target cell, confirm the address in **Contents of …**, and paste the TSV with the grid focused. If sending the paste shortcut to the cell times out, target the focusable grid region while the cell remains selected. For a single cell, edit **Contents of …** and press Enter. Resize with **Apply size** when that control appears. Use the existing table's formula source or an exported backup when preserving formulas outside the target area matters.
3. Select a range including its first formula row, then use **Fill down** to copy relative references. A fixed reference such as `$B$1` stays fixed. Press Enter or **Save name** in the cell name field. Verify the token under **Named cells**. Naming is optional: any cell address works as a token (`{{kpEnergy.H2}}`), and the table's **Using this table** panel lists them.
4. Set column formats such as integer, currency, percent, or kWh as needed. Check the first, middle, and final rows, sign changes, and any `#ERROR` values. Confirm formatting in the destination. In an audit page, a table cell displayed as kWh in the grid resolved as a plain numerical value in raw HTML. Put units in visible labels and use chart helper cells that resolve to plain numbers for CSS percentages.

Verified examples from the tested editor builds:

| Formula or token | Use |
| --- | --- |
| `=SUM($C$2:C2)` | Running sum. Fill down to extend the end of the range. |
| `=SUM(paymentModel.G2:G13)` | Sum a range from another table. Qualify the starting reference. |
| `=SUM(production.C)` | Sum a table's whole column. Use `production.C` for chart data and `{{production.C2}}` for a specific value. |
| `=customer.monthlyUsage[0]` | January consumption in a table formula. Imported design production uses `project.importedDesignData.monthlyProduction[0]` through `[11]`. Verify indexing in the destination field because template token syntax can differ. |
| `=POW(1+settings.discountRate/100,A2)` | Discount denominator for the year in A2. `POW` worked in table cells. Verify functions before assuming spreadsheet parity. |
| `=CASHFLOW(A2,"yearlySavings")` | Native yearly savings for the main financing option. An extra option argument returned the same main series in testing. |
| `=CASHFLOW(1,"costWithoutSolar")` | Native utility cost before solar. Also verified `utilityBillWithSolar`, `netMeteringCredit`, `totalCostWithSolar`, `production`, `loanBalance`, and `cumulativeSavings`. Check the report for units and what is included. |

For a reconciliation table, put year numbers in column A starting at A2. Use `=CASHFLOW(A2,"costWithoutSolar")` in B2 and `=CASHFLOW(A2,"utilityBillWithSolar")` in C2 for the report years needed. Determine how C2 treats export credits before calculating utility savings. Use the difference between the before-solar bill and the reconciled net with-solar bill. Put signed project payments and incentives in separate columns. Start cumulative cash flow at the signed year-zero outlay. The utility series can be shared by financing scenarios with the same usage, generation, and utility assumptions.

## Keep formulas responsive

- Make dependencies flow from project inputs and native report outputs to shared table cells, then to display helpers and template blocks. Check for self-references and loops across tables and named variables. Use the same computed cells wherever a figure appears.
- Start with the report checkpoints needed by the deliverable, such as year zero, year one, and the final year. If the template needs every year, reuse the checkpoints and fetch the minimum extra series required. One working layout queried native cumulative cash flow once for each additional year and used adjacent differences for annual net cash flow. A net cash-flow figure can stand in for bill savings only when no project payments or credits affect that year. Reconcile representative years against Reports, especially incentive years and financing changes.
- Add formula groups incrementally when diagnosing a freeze. Check the grid, then repeat the import or Generate step that originally stalled. A small formula table can be expensive if each row repeatedly calls the report engine. A valid preview alone can miss a slowdown during design import.

## Utility inputs

- In manual mode (`project.utilitySourceMode == "manual_override"`), use `project.manualUtilityRate`, `project.manualUtilityInflationRate`, and `project.manualUtilityServiceFee`. A configured zero can be meaningful. Use the source mode to choose the inputs.
- In preset mode, verify the selected utility against **Reports → Variables & Assumptions → Utility Configuration**. The global fields `settings.avgUtilityRate` and `settings.utilityInflationRate` are defaults. They can differ from the selected utility or a manual override.
- For the years covered by the native report, its `costWithoutSolar` and `utilityBillWithSolar` series can anchor the model. For a longer custom horizon, extend the stated utility assumptions. In one tested build, `CASHFLOW` returned zero past the native horizon. Check the horizon in Reports. A projection using a blended rate for a tiered tariff is an estimate. Label it and check the first-year bill against the native result.
- Use the active annual consumption or the active monthly usage series as appropriate. Verify that usage, production degradation, service fee, and rate assumptions match when comparing forecasts. Compare dollar amounts at the same horizon and with the same treatment of upfront costs and credits.

### Reconcile first-year utility bills

Compare the year-one snapshot, energy charges, service fees, and net metering credit in **Reports**. In a tested tiered-rate case, `utilityBillWithSolar` returned the bill before the year-end export credit, and `netMeteringCredit` returned that credit as a positive amount. When the active report follows that convention, a small helper table can drive a reusable bill comparison.

| Cell | Formula | Display meaning |
| --- | --- | --- |
| B2 | `=ROUND(CASHFLOW(1,"costWithoutSolar"),2)` | First-year bill without solar |
| B3 | `=ROUND(CASHFLOW(1,"utilityBillWithSolar"),2)` | First-year with-solar utility charges before export credit |
| B4 | `=ROUND(CASHFLOW(1,"netMeteringCredit"),2)` | Export credit |
| B5 | `=ROUND(B3-B4,2)` | First-year with-solar utility bill after export credit |
| B6 | `=ROUND(B2-B5,2)` | Utility bill savings or increase, with sign preserved |

Bind the customer-facing bill to the reconciled result for the selected tariff and option. Apply export credits once. Compare the native report’s components if a different option includes a solar payment. The report’s total cost or modeled cash flow can also incorporate payments or incentives, so use those figures for the appropriate financing comparison. A display headline can use the sign of B6 to choose between savings and an increase. Confirm the result and the currency format in Present.

**The with-solar bill can be negative** when the export credit is larger than the charges (offset near or over 100%). Reports then shows something like "TOTAL COST (WITH SOLAR) $-29.76". Don't bind the signed cell as money. Add display helpers:

| Cell | Formula | Use |
| --- | --- | --- |
| B7 | `=MAX(B5,0-B5)` | The amount to display, always positive |
| B8 | `=IF(B5<0,"credit","bill")` | Drives the wording through `if(style())` |
| B9 | `=MAX(B5,0)` | Bar width basis, never negative |

Scale bars against the bill without solar, not against the larger of the two values: `=MIN(ROUND(MAX(B5,0)/MAX(B2,1)*100,1),100)`. Scaling against `MAX(B2,B7)` makes a credit look like a bill (a $30 credit drew a 78% bar in one production test). A credit gets a zero-width bar and its own wording.

On the page, set `--sign:{{table.B8}}` on a wrapper and show "−$B7 credit" or "$B7" with `if(style(--sign: credit))`. Round display cells in the table (`ROUND(x,0)`) and compute differences from the rounded cells so the page adds up: the block's **Round to whole numbers** checkbox doesn't touch table cells, and a 2-decimal cell like 1293.60 renders as `1,293.6`.

### Configure and verify tiered utility profiles

1. Read the source tariff and the proposal's assumptions. Record the effective date, monthly customer charge, tier cutoffs and rates, any separate per-kWh import rider, and forecast escalation. Treat an example's schedule as historical when reproducing it. For a current quote, verify the applicable tariff and rider from the utility.
2. In **Global Settings → Defaults and Assumptions → Utilities Library**, add named profiles to the intended preset. Expand the utility and enable **Use tiered rates**. Enter contiguous monthly blocks from 0 with each next minimum equal to the preceding maximum. Leave the last maximum blank for an open-ended tier. A flat season can use one tier. Add a fixed per-kWh rider to each affected import tier if the library has no separate rider field. Keep monthly charges in the service fee. Confirm the applied precision after leaving the field or exporting. The tested editor stored rates rounded to $0.001/kWh.
3. The tested Editor accepts one utility profile for the full forecast. If a reference has summer and winter schedules, offer separate profiles when the salesperson should choose, and show both original schedules and the active profile on the template. State that the selected profile applies to all 12 months. Label a blended or simplified forecast as an estimate. Keep taxes, variable riders, and export compensation distinct from import prices unless the model explicitly supports them.
4. Save the intended preset and confirm the profiles appear under **Editor → Utility & Rate Info → Use Preset**. In **Reports → Utility Configuration**, check the selected profile, escalation, and service fee. Use **Monthly Tiered Utility Detail (Year 1)** when present to check a month below and above a cutoff and any carried solar credit. For a before-solar check, compute each month's fee plus the sum of usage in each block times its stored rate. Sum the monthly amounts and compare with the native annual report. Compare with the original PDF only under matching usage, season, tax, and credit rules. See [persistence](proposal-tool.md#persistence-and-portability) for temporary selections.

In a test draft, a profile with $0.20/kWh through 1,700 kWh, $0.32 above that, and a $15 monthly fee produced a $4,307.20 Year 1 before-solar bill on 20,000 kWh of monthly usage inputs. The 12 months contained 1,060 kWh above their monthly cutoffs. The with-solar monthly detail implied $456.20 before a $222.04 year-end credit, matching the $234.16 Year 1 bill. Compare the detailed inputs and credits when a report summary appears lower than the sum of the displayed monthly bills.

### Model a seasonal tariff in a table

When the request needs an annual forecast with both summer and winter schedules, verify whether the target Editor supports switching by month. The tested one-profile Editor applies the selected schedule for all 12 months. Use separate native profiles for single-schedule scenarios. Use a custom monthly table for season changes within one annual forecast, and label the native Reports and custom forecast with the assumptions each one uses.

1. Give each month a row with season, baseline use, modeled billed imports, monthly service charge, and applicable tier rates. Get the season from the tariff calendar and the billed imports from the stated netting or export method. If the actual tariff depends on interval usage or credit carry, include that data and logic where available and label any simplification.
2. For a tier with a finite upper limit, bill `MAX(0, MIN(importKwh, upperLimit) - lowerLimit) × rate`. For the last open-ended tier, use `MAX(0, importKwh - lowerLimit) × rate`. Add the service charge and all tier charges. Compute the before-solar and with-solar bills separately, then take their difference. For example, with a $15 charge, a 500 kWh cutoff, $0.20 in the first tier, and $0.32 thereafter, 650 kWh of imports costs $163 before other adjustments. At 500 kWh it costs $115.
3. Verify the last month of one season, the first month of the next, zero imports, and values at and above a tier boundary. Sum the months and reconcile year one. In a custom financing chart, combine the custom bill difference with separately identified payments and credits to avoid counting the native utility savings twice.

## Financing

### Bind a cash, loan, and PPA comparison

Use the main `project.*` and `calculations.*` paths for Option 1. Prefix these paths with `financing2.` or `financing3.` for the corresponding options. Confirm the draft’s selected order in **Editor** and **Reports → Financing Options Comparison**. Gate each card or detail page by its scoped `calculations.financingType`. For the tested order, the expected values were `cash`, `loan`, and `ppa`. The Editor-level `project.financingMode` returned `tpo` for PPA. See [conditional HTML](template-builder.md#style-raw-html-and-show-conditional-content) for handling missing or different options.

| Figure | Paths verified on a Cash, Loan, and PPA test draft |
| --- | --- |
| Due at signing | `calculations.upfrontCost` with the relevant option prefix. This is the signing payment. For cash, use `calculations.netSystemCost` for the cost after modeled incentives. Compare `calculations.atSigningIncentivesValue` with `calculations.totalIncentivesValue` before describing incentive timing. |
| Loan terms and payment | `financing2.project.loanInterestRate`, `financing2.project.loanTermYears`, `financing2.calculations.monthlyLoanPayment`, and `financing2.calculations.loanPrincipal`. The same scope exposes `adminFeeAmount`, `loanPromoMonths`, `year1BalloonPaymentApplied`, and `totalLoanCost` under `calculations`. Compare terms and modeled total paid with Reports. |
| PPA terms and payment | `financing3.project.tpoInitialRate`, `financing3.project.tpoEscalatorRate`, `financing3.project.tpoTermYears`, `financing3.calculations.monthlyTpoPayment`, and `financing3.calculations.totalTpoCost`. Label the PPA payment as the year-one average and the initial rate in dollars per kWh. Use PPA-specific totals because a purchase-cost path can still resolve under the PPA option. |
| Net savings over the analysis period | `calculations.netSavings`, `financing2.calculations.netSavings`, and `financing3.calculations.netSavings` matched the report row for all three options. Use `calculations.analysisYears` for the horizon. In the observed case, the cumulative and total 25-year savings paths produced different results for cash and loan because the net values account for signing payments. Preserve signs and distinguish financing payments from the remaining utility bill. |

A populated draft and a cash-only draft were used to verify the comparison and the three detail pages. With cash only, loan and PPA headings showed setup messages in place of financial figures. Use the conditional branch that reflects the proposal’s actual order when adapting the template.

### Model or check a longer forecast

- Build annual cash flow from the year-zero outlay, utility savings, scheduled payments, and any modeled credits or balloon. When cash and loan share the same utility and incentive treatment, the cash utility benefit can be the starting point for both series. Reconcile any difference in incentives or signing treatment first.
- A monthly schedule handles no-payment promo months, accrued interest, final partial payments, financed fees, and an applied balloon. Confirm whether the input term counts repayment years or includes promo months. Sum each year's actual payments and use zero after payoff. Report any balance remaining at the final chart year.
- Keep annual positive cash flow, cumulative payback, and loan payoff distinct. Sustained payback is the first year cumulative cash flow reaches zero or better and stays there through the stated horizon. A model with no qualifying year should say so.
- Validate at least one meaningful change when introducing new model logic. Useful cases include a different utility rate or term, zero interest, a promo/balloon, and a term or payback beyond the chart horizon. Compare the native report and an independent calculation when their assumptions match.

The [synthetic 30-year model](../scripts/forecast_example.py) uses an illustrative flat tariff, annual net usage, production degradation, and a loan with optional deferred payment. It emits a yearly CSV and annual and cumulative chart specs. It models the repayment term as starting after the promo months. Its fixed example omits credits, financed fees, and balloons. Use it for independent checks under comparable assumptions. Verify live outputs with the active proposal and its Reports.
