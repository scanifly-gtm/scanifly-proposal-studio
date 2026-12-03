# build: make it in Scanifly

`build` turns the page plan and the chosen concept into a working template in the Scanifly Proposal Tool. Read the brand file, the page plan, [craft floor](craft-floor.md), and [anti-patterns](anti-patterns.md) first.

## Before you touch anything

1. **Confirm the target.** The Scanifly account, the preset, the template name, and the test proposal. Say it back in one line.
2. **Work on copies.** Create a new template, or duplicate the existing one and rename it ("[Company] Proposal v2 draft"). Use a saved test proposal. Adding tables or variables to a preset changes it for everyone using that preset: name the preset and get the user's OK before **Update preset**, or work in a duplicated preset.
3. **Keep a local source.** Save every page's HTML and every table's TSV to files in a folder the user can find (for example `proposal-build/page-01-cover.html`). The Proposal Tool is the destination, not the only copy.

## Order of work

1. **Data first.** Find each figure in **Global Settings → Variables**. Copy exact paths; check **Current Project Value**. Build any helper tables (bill comparison, chart scaling, cash flow checkpoints) before the pages that use them. See [variable workflows](variable-workflows.md) and [formulas and tables](formulas-and-tables.md).
2. **One page, end to end.** Build the cover or the system page fully: HTML, tokens, units, fallbacks. Verify it in **Active Proposal → Custom** and Present. Fix the renderer surprises once here, before they repeat on every page.
3. **Duplicate and swap.** Duplicate the finished page for each next page and replace its HTML. Save after every two or three pages.
4. **Verify the whole template** (below), then run `audit`.

## Template Builder steps

- **New page:** **New Template** (or **Add Page**), set the grid to 1×1, click the `+` on the canvas, choose **HTML**, then **Block Editor → Advanced Setup → Raw Code Override**. Paste the page HTML. **Save** (top right).
- **Orientation:** set portrait or landscape per page and check it again after setting the grid. The builder can switch back to portrait during grid setup.
- **Page menu:** the **PAGE** dropdown shows rename, duplicate, move, and delete on hover. **Duplicate** puts the copy right after the source and keeps the grid and HTML block.
- **Saving:** close any open menu before clicking the toolbar **Save**. The first click with a menu open can just close the menu. Wait for the save confirmation, then reopen the template in **Active Proposal → Custom**.
- **Logo and photos:** upload to **Global Settings → Media Library** and use the token on the asset card, for example `{{media.company_logo}}`. Use `{{design.design_image_1}}` (check the exact path in Variables) for the customer's design image.
- **Brand colors in Company Details:** **Global Settings → Company Details → Color Scheme** stores brand colors. Binding page styles to those paths keeps templates in sync if the brand changes. Hard-coded hex values from the brand file are fine for a single-company template.

## What the renderer does to your HTML

These were observed while building templates and may change. Test on one page before relying on them, and record anything new in the brand file.

- **Inline styles only.** A `<style>` block in the page had no effect. Put every style in a `style` attribute.
- **SVG is stripped.** `viewBox`, `fill`, `d`, and similar attributes are removed, so inline SVG renders blank. Build icons, logos, and charts from styled `<div>`s (positioning, border-radius, `conic-gradient`, `clip-path`), or use a PNG from the Media Library. `scripts/generate_chart.py` builds div charts.
- **Tokens render as bare, comma-formatted numbers.** `{{calculations.netSystemCost}}` renders as `69,120`. Type `$`, `kW`, `kWh`, `%` in the HTML. Table cells come through with their column format, and a negative currency cell renders as `$-69,120`. Show a positive helper value with a typed `−$` instead.
- **Commas break CSS.** A token above 999 renders with a comma, which breaks a width or height. Only feed CSS from helper cells that stay under 1,000, such as percentages, and set those helper columns to **Automatic** format.
- **Formulas in the template stay literal.** `CASHFLOW(...)` or `round(...)` typed into page HTML don't evaluate. Compute in a table or custom formula variable and bind the result.
- **Worked:** inline flexbox and grid, `clip-path: inset(calc(100% - {{t}}%) 0 0 0)`, `conic-gradient(... {{t}}% ...)`, `<img src="{{design.design_image_1}}">`, and CSS custom properties with `if(style())` for conditional content in the Chrome viewer.
- **Canvas size:** the HTML block sits inside the page with a small margin, about 758 px wide in portrait. A "full-bleed" band becomes an inset band. Design for that rather than fighting it.
- **Untested:** custom web fonts loaded through `<link>` or `@import`, and `<iframe>` embeds (such as a 3D model embed) in Present and PDF. Test on a throwaway page first.

## Read page HTML

To critique, audit, or `document` an existing template, open it in Template Builder, select the HTML block, open **Advanced Setup → Raw Code Override**, and copy the code. Save each page to a local file so `scripts/lint_page.py` can check it.

## Driving the tool from Claude in Chrome

If Claude in Chrome is connected and the user is signed in to Scanifly, you can work in their browser. Load the Chrome tools in one ToolSearch call. Rules: use the user's own signed-in session, never print page URLs that contain tokens, and get the user's OK before any save that affects a shared preset or template.

- **The tool runs in an iframe.** The Proposal Tool is embedded in the Scanifly portal in a frame from a different domain, so scripts on the portal tab can't reach it. To work on it directly, open the frame's own address in the tab: `const f=[...document.querySelectorAll('iframe')].find(f=>f.offsetWidth>0&&f.src.includes('proposal')); location.href=f.src`. The address carries a session token: never print, copy, or log it.
- **Load data first.** After a fresh load, Variables can say **No preset loaded**. Open a saved proposal from Dashboard (Open → Confirm) to load its preset and data.
- **Set page HTML.** Select the HTML block, open Raw Code Override, then set the textarea with React's native setter and fire input, change, and blur events:
  `const t=[...document.querySelectorAll('textarea')].pop(); Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,'value').set.call(t, html); ['input','change','blur'].forEach(e=>t.dispatchEvent(new Event(e,{bubbles:true})))`. Before overwriting, check that the current HTML contains the expected page title, so you don't overwrite the wrong page.
- **Large pages.** Pass page HTML as gzip plus base64 and unpack it in the page with `new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).text()`.
- **Paste a table.** Click the target cell, then dispatch a paste event on `document.activeElement` with a `DataTransfer` holding the TSV. The grid fills from the selected cell and computes immediately.
- **Formula support observed:** `ROUND`, `SUM(range)`, `MIN(a,b)`, `MAX(a,b)` with listed arguments, `IF`, `POW`, `CASHFLOW(year,"series")`, `$` absolute references, and full variable paths. `MAX(range)` and `CEILING` returned `#ERROR`. List cells as arguments instead, and round up with `ROUND(x/100+0.5,0)*100`.
- **Clicks after menus.** After the page menu closes, the first canvas click can be swallowed. Click the block again and confirm **Advanced Setup** is visible before typing.
- **Output limits.** Chrome tool output can block text that looks like a URL with a query string. Strip URLs before returning page text, and read long lists in chunks.

## Verify before you report done

- In **Active Proposal → Custom**, select the template and scan the rendered text for `{{`, `NaN`, `undefined`, and `#ERROR`. Count pages.
- Step through every page in Present. Check the last line of each page, image loading and crops, and conditional content.
- Reconcile at least one figure per page against **Reports** or a native variable.
- Switch to a second test proposal (different financing or a sparse one) and repeat the scan.
- After any preset change, reload and confirm it persisted.
- Tell the user what you verified and what you couldn't (PDF export, a financing type with no test data).
