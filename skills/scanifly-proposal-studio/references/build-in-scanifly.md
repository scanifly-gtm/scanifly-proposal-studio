# build: make it in Scanifly

`build` turns the page plan and the chosen concept into a working template in the Scanifly Proposal Tool. Read the brand file, the page plan, [craft floor](craft-floor.md), and [anti-patterns](anti-patterns.md) first. This file is the checklist; the longer tool references are only for tables, pricing, and troubleshooting.

## Step 0: preflight

Before building anything, confirm in one line with the user:

1. **The right company is loaded.** The Proposal Tool shows the company you're signed in as. Check **Global Settings → Company Details** shows the user's company. If it shows another company, stop and tell the user. Don't switch companies yourself. After the user switches, reload the portal and reopen the Proposal Tool. If it still shows the old company, ask them to confirm the switch in the portal, or sign out and back in.
2. **You can manage templates.** **Global Settings** must list **Template Builder**. It only shows for users with template-manage permission (a demo or sales login may not have it). If it's missing, stop before creating anything and ask the user for an admin login or to have their admin grant the permission.
3. **A preset exists** (**Global Settings → Presets**). Helper tables and variables live in a preset. If there's none, you can still build pages with built-in tokens, but bill comparisons and custom charts need a preset. Ask the user to create one or pick one.
4. **A test proposal exists** (**Saved Proposals**). Ideally one complete (cash and loan, monthly usage, design image) and one sparse. If there's none, the builder's **Preview Template** and **Active Proposal → Custom** still render with the tool's built-in sample data. Say which figures you checked against sample data only.
5. **Where you'll work.** A new template, or a duplicate of the team's template renamed as a draft. For a new preset, use **Duplicate** on the team's preset from the Presets list: it copies without editing the original. Duplicate makes the copy the active preset, so **Load** the original back when you finish.

Keep a local copy of every page's HTML and every table's TSV in a folder the user can find (for example `proposal-build/`). The Proposal Tool is the destination, not the only copy.

## Verified UI facts

These were confirmed in a live build (Dec 2026). If the screen differs, trust the screen and tell the user.

- **Page frame:** every page has a fixed 20 px white padding. The HTML block is about 758 px wide in the builder and 760 px in Custom, and the page clips at about 1,000 px tall. A full-bleed color cover isn't possible: design covers to sit inside a white border, and keep content at least 16 px above the bottom of a 980 px block.
- **Saving:** renaming a template saves itself. Grids, blocks, and HTML exist only in the open tab until you click the toolbar **Save**. Save after every page. A closed tab loses unsaved pages.
- **Insert Variable:** the HTML block's **Advanced Setup** has a searchable **Insert Variable** list (roughly 300 to 400 tokens with labels, depending on account, grouped by Customer, Project, Settings, Calculations, financing2, and so on). It works even with no preset. Use it to confirm every path before writing HTML. A path that isn't in the list will most likely stay literal.
- **Round to whole numbers:** a checkbox on the HTML block (with a sub-option, **Include rates & percentages**). It rounds native money variables only, including a loan payment ($247.26 shows as $247). It does **not** round table cells: round those in the table with `ROUND(x,0)`.
- **Up to three financing options per proposal.** Editor → Financing Options → **Add option** stops at three. Their tokens are the main set, `financing2.*`, and `financing3.*`. Choosing a lender program in **Loan Provider** fills the rate, term, promo months, and payment. Save the proposal with **Generate Proposal**.
- **Pasting HTML resets table column settings.** When a block uses an equipment or adder table, replacing its HTML ticks every column back on (Cost included). Untick the columns again after every paste, then save.
- **Session tokens expire quietly.** The tool's top-level address carries a session token. After it expires, **Save** still looks successful but nothing reaches the server, and a reload lands in an empty company. Before trusting a long session's saves, re-open the tool from the portal (the iframe step below), reload the saved proposal, and check the page in Custom.
- **Duplicates need renaming:** duplicating a page names it "Page 1 (Copy)". Rename pages to match their headline so the page list stays readable.
- **The builder's AI panel** says it supports SVG charts. In raw HTML, SVG is stripped (see below). Trust the renderer, not the panel text.
- **The builder canvas shows live data.** With a saved proposal active, the Template Builder canvas renders that proposal's figures, so it's a quick check before Custom. Only an account with no proposals falls back to sample data.
- **Builder tabs.** The HTML block's editor has an **AI Page Generator** tab next to Advanced Setup. It needs the account's own OpenAI key; without one, use Raw Code Override.
- **Preview and Edit Mode.** **Preview Template** swaps the canvas for a read-only view; the **Edit Mode** button at top right brings the builder back.
- **Renaming a page** is an inline field in the page dropdown. It commits only with the ✓ button next to the field; pressing Enter does not. Rename one page at a time and re-read the list before the next, because the list order can change under you.
- **Duplicate** inserts the copy right after the original, so later page numbers shift by one.
- **Opening a saved proposal loads its preset.** **Load Proposal** makes that proposal's preset the active one. Note the active preset before you test, and load it back when you finish.
- **Templates are saved on the server.** The Presets page may say templates stay "on this device"; that text is stale. A saved template shows for every user of the company.
- **Save PDF to Portal takes about 15 seconds.** Wait for the confirmation before clicking again, or you get two copies.
- **Two PDF buttons, two different files.** **Save PDF to Portal** attaches a PDF to the project on every click: letter size, one high-resolution image per page, no selectable text, the 20 px frame visible as a margin. Export once per test. **Print / Save PDF** opens the browser print dialog, which blocks Chrome automation; ask the user to print one copy if the text-based PDF matters.

## Renderer rules

- **Inline styles only.** `<style>` blocks are removed at render, including `@import`.
- **No custom web fonts.** `<link>` and `@import` are saved in the HTML but removed at render. An inline `font-family` only works for fonts the Proposal Tool already loads: Public Sans and Lato were confirmed, Inter is listed. Everything else falls back. Use the brand's fallback (often Arial or Helvetica at a heavy weight for headlines) and record the choice in the brand file.
- **No iframes.** `<iframe>`, including a 3D model embed, is removed at render. Link to the 3D view instead.
- **No inline SVG.** Attributes like `viewBox`, `fill`, and `d` are stripped. Build icons, logos, and charts from styled `<div>`s, or use a PNG from the Media Library. `scripts/generate_chart.py` builds div charts. An SVG file *as an image* works: `<img src="data:image/svg+xml;base64,...">` rendered in the builder, Custom, and Present (Dec 2026). Use base64, not URL-encoding: an unencoded `#` in a color code ends the URL and the image comes up blank.
- **Images can be embedded.** Base64 JPEG data URIs in `<img>` saved and rendered; pages up to about 290 KB saved fine. Resize photos to the slot (about 1,000 px wide at quality 70 to 75) before encoding.
- **Tokens render as bare, comma-formatted numbers.** Type `$`, `kW`, `kWh`, `%` in the HTML. A negative currency table cell renders as `$-69,120`; show a positive helper value with a typed `−$` instead.
- **Unknown tokens stay literal** (`{{project.name}}` shows as typed). Known groups with no data render empty (`financing2.*` on a cash-only proposal).
- **Tokens in CSS need a default.** An unresolved `width:{{t}}%` is invalid, so a bar shows full width or disappears. Always write the safe value first: `width:0;width:{{t}}%`. Feed CSS only from helper cells under 1,000 (commas break CSS), with the column format set to **Automatic**.
- **Formulas typed into page HTML stay literal.** Compute in a table or custom formula variable and bind the result.
- **Conditional content works** with a CSS custom property and `if(style())`, with the hidden state declared first:

  ```html
  <div style="--fin2:{{financing2.calculations.financingType}}">
    <div style="display:none;display:if(style(--fin2: loan): block; else: none)">Loan: ${{financing2.calculations.monthlyLoanPayment}}/mo</div>
    <p style="display:block;display:if(style(--fin2: loan): none; else: block)">Ask your rep to add the loan option.</p>
  </div>
  ```

- **Missing images show a broken-image icon.** Put the design image over a panel that carries the fallback text, with `alt=""`, so a missing image shows the panel instead:

  ```html
  <div style="position:relative;height:360px;background:#D9D6CF;display:flex;align-items:center;justify-content:center">
    <span style="font-size:14px;color:#1D2433">Roof layout pending your final design</span>
    <img src="{{design.design_image_1}}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:contain">
  </div>
  ```

  Confirm the design image token in Insert Variable or on a real proposal: it may not exist in sample data.
- **The design image is small.** `design.design_image_1` is about 400 × 400 px. Don't stretch it across a full-width spot; keep it at roughly its own size, or use a larger image from the Media Library.
- **Don't crop it, and don't make it the cover hero.** The thumbnail is square and its framing varies by project: on some designs the array sits in a corner next to a road or trees. Show the whole square with `object-fit:contain` in a square frame at 400 px or less. `object-fit:cover` in a non-square box cuts off panels. It is the only design image the Proposal Tool exposes (no full-size version), so a cover built around it looks soft and badly framed on many projects. Lead the cover with type and the key numbers, and put the design image on the system page.
- **A token that resolves isn't an image that loads.** `design.design_image_1` is the design *thumbnail*, appears only after a design is imported, and can point at a URL that fails (403 in one account, on the Standard Proposal too, which makes it an account or storage issue for Scanifly support). In Custom, check `img.naturalWidth > 0`, and check sharpness in the PDF before using it full-page.
- **Empty text tokens need a fallback too.** An unfilled `settings.companyPhone` renders as nothing. Put the tokens in an absolutely positioned block with the page background (`position:absolute;top:0;left:0;right:0`), laid over a fallback sentence: when the tokens are empty the block collapses and the sentence shows. Set both `left:0` and `right:0`: a block sized to its text leaves the end of the fallback sentence showing beside a short phone number. Write the lead-in so it reads with or without them.
- **Flex children with text need `min-width:0`,** or long text runs past the page edge.

## Which variable paths to use

Confirm everything in Insert Variable, but start from these:

| Figure | Use | Notes |
| --- | --- | --- |
| System size | `calculations.actualSystemSizeKw` | `project.systemSizeKw` can differ (9.60 vs 9.72 in one test). Use one path everywhere |
| Panel count and wattage | `calculations.numPanels`, `calculations.panelWattage` | The `project.importedDesignData.*` versions stayed blank in sample data |
| Year-one production | `calculations.estimatedYearlyProduction` | |
| Offset | `calculations.currentOffset` | Can exceed 100% |
| Cash price and savings | `calculations.upfrontCost`, `calculations.netSystemCost`, `calculations.netSavings`, `calculations.analysisYears` | See [formulas and tables](formulas-and-tables.md#bind-a-cash-loan-and-ppa-comparison) |
| Loan figures | `financing2.calculations.*` | Gate on `financing2.calculations.financingType`. `calculations.loanPrincipal` fills in even on cash proposals |
| Company name, phone, email | `settings.companyName`, `settings.companyPhone`, `settings.companyEmail` | Come from **Company Details** of the signed-in company. Fill those in, or type them into a single-company template |
| Customer name and address | `customer.name`, `customer.address` | Empty when not entered; give them a fallback |
| Annual usage | `customer.annualUsageKwh` | Matches Reports. With annual-only usage, `customer.monthlyUsage[i]` is an even split (1,667 × 12 = 20,004), so show annual totals from native tokens and use table cells only for bar heights |
| Design image | `design.design_image_1` | A thumbnail; check that it loads (see Renderer rules) |

## Order of work

1. **Renderer check on page 1.** Before the real cover, paste a test into the new template's first page: the brand fonts as inline `font-family`, each brand color as text and as a fill, the logo token, one money token, one missing token in CSS with a default. Check it in **Active Proposal → Custom**. Record what rendered in the brand file. Then overwrite the page with the cover. No delete needed.
2. **Data.** Confirm paths with Insert Variable. If the plan needs helper tables (bill comparison, chart scaling, cash flow checkpoints), build them in the user's preset or a new one, and get the user's OK before **Update preset**. See [variable workflows](variable-workflows.md) and [formulas and tables](formulas-and-tables.md).
3. **One page end to end.** Build the cover or system page fully, lint it with `scripts/lint_page.py --brand-file proposal-brand.md`, paste, **Save**, and check it in Custom and Present. Fix renderer surprises here, before they repeat.
4. **Duplicate and swap.** Duplicate the finished page, rename it, replace its HTML, **Save**. One page at a time.
5. **Verify the whole template** (below), then run `audit`.

## Template Builder steps

- **New page:** **New Template** (or **Add Page**), set the grid to 1×1, click the `+` on the canvas, choose **HTML**, then **Block Editor → Advanced Setup → Raw Code Override**. Paste the page HTML. **Save**.
- **Orientation:** set portrait or landscape per page and check it again after setting the grid.
- **Templates menu:** saved templates are listed under **SAVED TEMPLATES** with icons for rename (pencil), duplicate (copy), and delete (trash).
- **Page menu:** the **PAGE** dropdown shows rename, duplicate, move up and down, and delete as icons on hover. Escape doesn't close it; click elsewhere.
- **Logo and photos:** upload to **Global Settings → Media Library** and use the token on the asset card, such as `{{media.company_logo}}`.

## Driving the tool from Claude in Chrome

Use the user's own signed-in session. Never print page URLs (they can carry session tokens), and get the user's OK before any save that affects a shared preset or template.

- **The tool runs in an iframe** from a different domain, so scripts on the portal tab can't reach it. Open the frame's own address in the tab, matching the host so you don't pick a payment frame: `const f=[...document.querySelectorAll('iframe')].find(f=>{try{return new URL(f.src).host.startsWith('proposals')}catch(e){return false}}); location.href=f.src`. Never print `f.src`.
- **Buttons are icons.** Select them by their `title` attribute: `[title="Add HTML"]`, `[title="Duplicate"]`, `[title="Rename"]`, and so on.
- **Selecting a block** needs a real click on the canvas (the `computer` click action), not a scripted `.click()`. After the page menu closes, click the block again and confirm **Advanced Setup** is visible.
- **Set page HTML.** Open Raw Code Override, then set the textarea with React's native setter and fire events:
  `const t=[...document.querySelectorAll('textarea')].pop(); Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,'value').set.call(t, html); ['input','change','blur'].forEach(e=>t.dispatchEvent(new Event(e,{bubbles:true})))`. Before overwriting, check that the current HTML contains the expected page title.
- **Getting HTML into the page.** Fetching from a local server can hang on Chrome's local-network permission prompt; if it doesn't answer within a few seconds, put the page HTML directly into the script instead (gzip plus base64 for long pages). In Claude Code you can try serving the local `proposal-build/` folder on `http://127.0.0.1` with `Access-Control-Allow-Origin` and `Access-Control-Allow-Private-Network: true` headers and `fetch` each page from the tab. That was more reliable than pasting long payloads. Without a local server, gzip plus base64 works but check the decoded length.
- **Reading HTML back.** The Chrome tool blocks output containing `=` with quotes or URLs. Compare the page HTML to your local file inside the page and return only "match" or the first differing position, instead of returning the HTML.
- **Check what landed.** After setting the HTML, hash the textarea value (SHA-256 with `crypto.subtle`) and compare it with the local file's hash. If you build a page in the script by filling in placeholders, use markers that can't appear in HTML, like `%N%`: replacing `#` once broke every color code on a chart page in one test.
- **Paste a table.** Click the target cell, then dispatch a paste event on `document.activeElement` with a `DataTransfer` holding the TSV.
- **Password manager pop-ups.** After typing in a field, a password manager's inline menu can block clicks, screenshots, and scripts. Move focus to another part of the page to clear it.
- **Leave the grid before typing elsewhere.** Typing into the Variables search while a table cell is selected types into the cell. Press Escape and click outside the grid first.
- **Verify saved HTML through the tool's own API** when your environment allows it (some permission settings block it; then compare in the Template Builder textarea instead): compare each page's saved HTML to your local file inside the page and return only "match" or the first difference. The Chrome tool can truncate long `innerText` output.
- **Local server ports.** An earlier run's server may still hold the port. Pick an unused one and confirm it serves your folder before fetching.
- **Formula quirks.** `=$K$2*(POW(1+$L$2,A2)-1)/$L$2` and `=IF($L$2=0,...)` returned `#ERROR` where `=(POW(1+$L$2,A2)-1)/$L$2*$K$2` worked. If a formula errors, test its parts in separate cells and reorder it. `CASHFLOW(n,"cumulativeSavings")` is the signed year-zero outlay plus the summed yearly savings, so cumulative solar cost = cumulative utility cost minus cumulative savings.
- **Formula support observed:** `ROUND`, `SUM(range)`, `MIN(a,b)`, `MAX(a,b)` with listed arguments, `IF`, `POW`, `CASHFLOW(year,"series")`, `$` absolute references, full variable paths. `MAX(range)` and `CEILING` returned `#ERROR`.

## Read page HTML

To critique, audit, or `document` an existing template, select its HTML block, open **Advanced Setup → Raw Code Override**, and save the code to a local file so `scripts/lint_page.py` can check it.

## Verify before you report done

- In **Active Proposal → Custom**, select the template. Read the warning about variables not in the preset. Scan the rendered text for `{{`, `NaN`, `undefined`, and `#ERROR`. Count pages.
- Step through every page in Present. Check the last line of each page, images and their fallbacks, and conditional content.
- Reconcile at least one figure per page against **Reports** or a native variable.
- Switch to a second test proposal (different financing or a sparse one) and repeat.
- After any preset change, reload and confirm it persisted.
- Tell the user what you verified, what you checked only against sample data, and what you couldn't check (PDF export, a financing type with no data).
