# Template Builder and charts

> Field notes from building and testing templates in the Scanifly Proposal Tool. Menu labels, limits, and renderer behavior can differ by account and release. When something here doesn't match what you see, trust the screen and tell the user.

## Recreate a reference PDF

1. Render the requested pages and use the physical PDF order for a page list. Record each page's purpose, orientation, and data sources. Printed page numbers can exclude the cover, separators, and inserted reports. Render rotated inserts upright to confirm their intended orientation.
2. Mark fields that should come from the current draft, reusable static media, and values tied to the supplied reference. Use live customer, design, equipment, price, and incentive values where available. If a source letter, chart, or exhibit disagrees with the design, schedule, or totals, record the discrepancy and resolve it against the owning input or report before reusing the value. Keep names, contact details, and site images in project bindings for reusable templates. For equipment and incentives, verify the selected item by model, stable key, or type where possible. A first-item binding needs a verified selection or ordering rule.
3. Build a separate template when asked. Duplicate a compatible layout if it saves work, then check the copy is selected before editing. In the tested builder, duplicating a page inserts it after the source page and carries its orientation and blocks. Confirm the page list and switch orientation as needed. One full-page HTML block with inline styles worked for mixed portrait and landscape proposals. Save after a small group of pages and keep source files when the layout is intended for reuse.
4. Verify the assembled proposal with the intended draft. When only another draft is available, use it to check layout and bindings, and reconcile the requested proposal's reference figures separately. Identify which draft supplied the preview and which values remain tied to the reference.

For a mixed proposal and agreement packet, identify which pages need live fields and which intact documents need to retain their approved order. Use [PDF Content Pages](settings-and-libraries.md#pdf-content-pages) for beginning and end inserts when that routing matches the reference. If the reference interleaves fixed and dynamic pages, verify the target's assembly order before choosing how to preserve it. Check exhibit titles, payment milestone totals, and the final pagination, including any signature pages supplied for the workflow.

## Find and edit the intended page

- The template selector manages templates. The page selector manages pages within the selected template. Both expose Rename and Duplicate. The page menu also exposes Add Page and reordering.
- Match the request to the page's visible content and rendered order. A page named “Page 3” can appear fourth in Present because the template has a duplicate before it. PDF Content Pages can also affect the assembled order.
- The canvas uses a configurable grid and a page orientation. Select a block to edit it. To add a block, click an empty grid cell and, when shown, use **Add Block**. The observed picker offered Text, Number, HTML, Table, Image, Spacer, Heading, Divider, Button, Chart, and List. The grid menu offered 12×10, 2×6, 1×1, and custom dimensions. An inserted Table initially spanned both cells on a 2×1 page. Use its resize handles or a separate page when you need more room.
- **Add Background** sets an image or PDF as the current page's background. Use a background when content should overlay the asset. Use [PDF Content Pages](settings-and-libraries.md#pdf-content-pages) when intact collateral belongs before or after the assembled proposal.
- For custom HTML, select an HTML block and open **Block Editor → Advanced Setup → Raw Code Override**. For a new page designed as one full-page HTML block, a 1×1 grid is a convenient starting point. On an existing page, check other blocks and their spans before changing the grid. Save and confirm the content after reopening it.
- The manual editor accepts markup and template tokens even when AI Page Generator is unavailable. The generator includes Generate and Refine, prompt presets, Magic Page mode, branding, and style settings when enabled.

## Expand a saved template

1. Confirm the named template and record the current page order. Keep the original page block intact when the request is to expand it. Retain its raw source for comparison during verification. A tested seven-page financing proposal placed the original comparison after a cover and system overview, followed by Cash, Loan, PPA, and an assumptions and next steps page.
2. Use **Add Page** for each new page. For a full-page HTML layout, choose the 1×1 grid, then set and verify orientation. The observed builder could return to Portrait during grid setup. Select the cell, add HTML, and fill **Advanced Setup → Raw Code Override**. Save after a small batch of pages when the build is substantial.
3. Use the page menu to rename and reorder. The inline **Save** commits the page name. Close the menu before using the toolbar **Save** for the template. The toolbar can read **Save Unsaved changes**. Wait for the named template’s save confirmation and reopen it in **Active Proposal → Custom**. A first click with a menu open can dismiss the menu without committing the template.
4. Check the assembled page order and count in **Present**. Step through each page and check the last line, image loading, and conditional content. For a financing proposal, verify a populated draft against **Reports → Financing Options Comparison** and a draft with a missing option against the setup message.

## Build and reuse creative layouts

- To make a set of one-page alternatives, save one full-width page with verified live bindings, duplicate the template, then update the copy’s layout. The duplication dialog accepted a new template name and carried the page grid, orientation, and HTML block into the copy. Confirm which template is selected and verify each variant in **Custom → Present**. Use the preset that supplies its chart and bill helpers.
- A portrait 1×1 HTML block worked for the newspaper front page and its supporting pages. Use the current canvas dimensions to size the composition. Verify the photo crop and the final lines of the longest column. If a big title wraps with one word on the last line, shorten the headline or adjust the type before saving. Check the compact chart and the rate comparison labels at presentation size.
- Use [preset and bundle portability](proposal-tool.md#persistence-and-portability) when transferring the actual templates to another setup. The instruction files describe how to build them. Reusable table bindings travel with the matching preset and template bundle when supported by the target build.

## Style raw HTML and show conditional content

Use inline `style` attributes for reusable page layout. A page-level `<style>` block had no effect in the builder, while inline grid, spacing, and conditional styles rendered in Builder, Custom, and Present.

Prefer direct tokens for display and table or custom formula outputs for calculations. A tested page resolved monthly array fields and formatted currency cells. Inline `CASHFLOW(...)` and a nested `round(...)` expression remained literal in one build. Evaluate those expressions in Variables and bind their result cells. Verify currency formatting after the preset is saved and check that the rendered value contains exactly one currency symbol.

In the Chrome viewer, a CSS custom property and an inline `if(style())` expression hid inapplicable figures and showed a setup message. Use the option-scoped `calculations.financingType` value for the comparison. For example, Option 2 can use:

```html
<div style="--financing-kind:{{financing2.calculations.financingType}}">
  <div style="display:none;display:if(style(--financing-kind: loan): block; else: none)">
    Modeled monthly loan payment: ${{financing2.calculations.monthlyLoanPayment}}
  </div>
  <p style="display:block;display:if(style(--financing-kind: loan): none; else: block)">
    Add a solar loan to compare this option.
  </p>
</div>
```

The earlier `display` declarations keep the figures hidden and the message visible when the conditional syntax is unavailable. Verify both states in the destination viewer and any requested export. If the viewer requires a simpler conditional style, use a preset formula or table cell to return a vetted `display` value, as in the shade-report example below. See [financing bindings](formulas-and-tables.md#bind-a-cash-loan-and-ppa-comparison) for the exact mode and value paths.

## Choose a block for the content

| Content | Block or layout |
| --- | --- |
| Headings, explanatory copy, and individual metrics | Heading, Text, or Number. Bind inline variables and keep their units visible. |
| Project photos, sample photos, and company assets | Image, using the current design path or an explicit Media Library key. Check the crop in the destination. |
| Itemized cost, equipment, or forecast rows | Table, bound to a supported structured list or a variable table. Use the visible-only source where appropriate and check page fit. |
| Production, cost, and financing series | Chart for a supported native series. Use HTML and deterministic table helpers for multiple series, a shared scale, signed bars, or precise layout. |
| Bullets, separators, spacing, and links | List, Divider, Spacer, and Button where supported. Inspect any customer-facing link in the rendered format. |
| Branded full-page layout or combined graphic | HTML in one grid cell. Bind data separately from layout and inspect the rendered result with populated and missing inputs. |

For the native editor controls and block list, see [Scanifly's block guide](https://help.scanifly.com/template-builder-block-types-and-building-a-page).

## Live images and shade reports

- In Variables, verify the live design image token, such as `{{design.design_image_1}}`, against the current import. Use it in an Image block or HTML. Use Media Library assets for reusable logos and portfolio images. Check that the live image actually loads and crops correctly in Present. Keep temporary asset URLs out of the template source.
- The system overview can bind `{{project.importedDesignData.monthlyProduction[0]}}` and `{{customer.monthlyUsage[0]}}` directly in an HTML table. Use indexes 0–11 for January through December. These bindings worked without preset-specific helper variables in the tested template. Check the current draft’s usage source and display placeholders or a labeled estimate when monthly data is missing.
- Check which shade values the import exposes. These paths fill in only on a proposal with an imported design (they stay blank in sample data). The tested build resolved `project.importedDesignData.totalModuleCount`, `estimatedProduction`, `asaAverage`, and `tsrfAverage` under the same prefix, along with values such as `segments[0].moduleQty`, `.azimuth`, `.tilt`, `.asa`, and `.tsrf`. Confirm the populated segment indexes. Roof segments can include faces with no modules. Check any available shade report and model links in the current draft before using them.
- If a path is absent, a formula can resolve it as `0`. Probe a known populated field alongside any candidate path and compare with the supplied report before treating zero as a measurement. Monthly solar access, per-array annual production, and tilt and orientation factor (TOF) were available in one supplied study but absent from the tested import. Prefer the live report where available. If the user requests a reproduction with reference-only data, label the study and date, and show those figures only for the matching project and design. Check the imported totals or study version too when a design can be revised under the same ID.
- Give other designs a short message pointing to their own shade report. For a reference block controlled by a display token, use a hidden default such as `display:none;display:{{shadeReport.B2}}` so an unresolved token leaves the block hidden. Check the matching design and the fallback display when representative drafts are available. Verify the shade page orientation and the cover image in Present.

## Choose the chart or table

Use a native **Chart** block for a single numerical series. Choose Bar, Line, Area, or Pie as appropriate. For a table column, set a path such as `production.C` and use a matching label column such as `production.A`. Confirm the printed unit. Native Bar, Line, and Area charts showed a kWh axis when bound to a dollar series, and the panel exposed no axis-unit field. The same charts worked for energy data. Use a custom HTML chart when currency or another unit needs explicit labeling.

For a native **Table** block, choose **Table Type → tableName (whole table)** or enter `tableName.rows`. The whole-table picker populated the header text, data keys, and row limit from the table in testing. Verify the headings, keys, **Max Rows**, and how many rows fit in the available space. The picker also offers selected adders, visible-only adders, incentives, inverters, and BOS items.

Use HTML for side-by-side monthly comparisons, paired bill projections, or signed cash-flow bars with precise layout. Compute bar coordinates in the table and use them in inline styles. This keeps the chart compatible with the raw HTML editor and print preview.

1. Group production and consumption by month on one kWh scale. Use the actual monthly series when present. If the proposal only supplies annual consumption, label any monthly allocation as an estimate.
2. For signed values, choose a minimum and maximum that include zero. Use a nonzero span even when every value is zero. Set `height = abs(value) / span × 100`, `bottom = (min(value, 0) - axis minimum) / span × 100`, and the zero line at `(0 - axis minimum) / span × 100`. Use a shared scale for series compared within the same chart.
3. Bind a loan caption and any payment callout to the selected financing option. Separate the chosen program's interest rate from any example APR or fees. Use a visible empty state for a missing loan or missing data.
4. Use plain-number helper cells for percentages. Set the label and units independently of the values. When borrowing an existing chart table, inspect the column letters and numeric values for each axis tick. Spacer columns can shift a value beyond its neighboring text label. Verify the final CSS and axis labels with resolved variables, and keep tick labels on one line.

## Generate a reusable HTML block

Use [generate_chart.py](../scripts/generate_chart.py) to make inline HTML for a grouped or signed bar chart. The JSON input describes axis labels and chart series. Each bar takes a value label, height, and optional bottom position. These can be literals or Scanifly tokens that resolve from a table.

```text
python scripts/generate_chart.py assets/monthly-chart-spec.json --output monthly-chart.html
python scripts/forecast_example.py --rate 0.40 --inflation 4 --loan-years 20 --promo-months 6 --output-dir forecast
python scripts/generate_chart.py forecast/cash-flow-chart.json --output cash-flow-chart.html
python scripts/generate_chart.py forecast/annual-cash-flow-chart.json --output annual-cash-flow-chart.html
```

Run the examples from the skill folder or use absolute paths. The [monthly spec](../assets/monthly-chart-spec.json) binds to rows 2–13 of an `energyChart` table. Adapt the tokens to the destination preset before pasting.

1. Use month labels in column A, production in B, and consumption in C. Start with `=project.importedDesignData.monthlyProduction[0]` and `=customer.monthlyUsage[0]` in the January row. Use index 11 in December. Increment the literal array index in the TSV because Fill down shifts cell references.
2. Set H5 to a shared axis ceiling at or above the largest monthly value. Use a positive ceiling for all-zero data. Put 25%, 50%, and 75% of the ceiling in H2:H4 as kWh labels. Use `=B2/$H$5*100` in D2 and `=C2/$H$5*100` in E2. Fill down and check that the maximum bar stays within the plot.
3. Generate the HTML and paste it into Raw Code Override. Verify both series for at least January and December and compare their yearly totals with Reports.

Use the synthetic forecast for an independent numerical check and standalone annual and cumulative chart examples. For a live chart, bind its values and coordinates to the active proposal table.

## Check the rendered result

- Check **Preview Template** for the block layout, then **Active Proposal → Custom → Present** with the intended preset and a representative draft. Review the template chooser's missing-variable warning. When the deliverable includes PDF, inspect it at the intended paper size as well.
- For a new design or a redesign, read the assembled pages in order. Check what draws the eye first and whether the roof, results, and payment choices can be found and understood. Look at contrast, alignment of comparable amounts, picture crops, and footnote size at normal viewing scale. Inspect relevant long or missing values and conditional sections with representative drafts when available.
- Triage broken bindings, misleading values, and missing required content before adjusting typography or spacing. Group the fixes from one review and recheck the affected pages in context after saving. See [polish](refine.md#polish).
- When a number is missing, compare the rendered token and **Current Project Value**. For a test page, print the token value inside brackets. A literal token points to substitution or availability, empty brackets call for checking the input or financing mode, and `[0]` is a numeric output whose source still warrants checking. An audit page resolved live Option 2 loan and Option 3 PPA payments. An inapplicable loan-provider field on the PPA option appeared as a literal token in Custom. Use a suitable condition or fallback when building a page that must work across modes.
- Check the number of bars, visible titles and units, alignment to zero, first and last values, and the axis labels. In a cash/loan chart, check signing, a negative year if present, payoff, and the horizon.
- Compare figures with the relevant table or **Reports**, including the rate, financing option, and horizon.
- For tiered rates, label any monthly allocation of annual bill totals as an estimate. Use native monthly tier details when available and verify the displayed yearly totals against Reports.
