# Refine commands

All refine commands work inside the approved design. They read the brand file first, change only what the command covers, and end by suggesting `polish` when other pages still lag. If the concept itself is wrong, say so and recommend a redesign instead of smuggling one in.

Before editing any page, read [craft floor](craft-floor.md) and [anti-patterns](anti-patterns.md). After editing, run `scripts/lint_page.py` on the changed HTML and check the page in Present.

## polish

The last pass before a template goes to the team. Refinement, never a hidden redesign.

1. **Collect evidence.** Step through every page in Present with a complete and a sparse test proposal. If a recent critique or audit exists, use its open P0 and P1 items as the starting list, then do your own pass anyway.
2. **Classify each issue:**
   - *Missing system value:* the brand file needs a rule (a second body size has crept in). Add it, then apply it.
   - *One-off:* a page does something the others do differently. Bring it in line.
   - *Concept mismatch:* the page tells its story in a different structure from its neighbors. Flag it; don't silently rebuild.
   - *Local defect:* a typo, a clipped line, a misaligned number. Fix it.
3. **Fix in this order:** wrong or missing numbers and raw tokens; missing fallbacks; clipping and page fit; hierarchy and alignment; type consistency (same role, same size and weight everywhere); color roles; spacing rhythm; copy tightening.
4. **Check the details:** numbers right-aligned and tabular in every table; units consistent; one radius; headers and footers identical; no headline with a word alone on its last line; captions on images that aren't this house; footnote sizes legal.
5. **Bring the whole proposal to the same level.** Don't perfect page 1 and leave page 6 behind.
6. Report what changed per page and anything you chose not to change.

## bolder

For a page that's correct but forgettable. Scope is sovereign: no new colors, fonts, or effects beyond the brand file. Make the page do more with what the brand already has.

- Find the page's single strongest true thing: the design image, the bill dropping, the monthly payment, a real crew photo. Give it more space and contrast.
- Make the type scale more decisive: a bigger step between headline and body, more weight contrast.
- Use the brand's color strategy at full strength on this page if the brand allows it (a full Primary field on a section opener).
- Reduce everything around the focal element. If every element gets louder, the page gets flatter.
- Skeleton test: remove the copy. Does the structure alone still say what the page is for?

## quieter

For a page that shouts: too many colors, badges, icons, and highlights.

- Remove decoration that isn't information: icon tiles, ribbons, glows, watermarks, extra rules.
- Return colors to their roles. One accent moment per page.
- Step weights down a notch (heavy to semibold) where everything is bold.
- Quiet doesn't mean gray. Keep the brand color doing its job. A quiet page that loses its identity has failed.

## distill

For a proposal that's too long or a page that's too busy.

- List each page's question. Merge pages that answer the same one. Cut pages whose question nobody is asking at this sales stage. Move reference material (full cash flow tables, datasheets) to an appendix or a PDF content page.
- On a page: one primary goal. Turn equal-weight cards into grouped facts or a single comparison. Say each thing once.
- Aim for two brand colors plus neutrals, one or two families, three or four sizes.
- Report what was cut and where it went, so nothing required disappears.

## typeset

- Set the scale from the brand file and apply it to every page: display, page headline, section, body, numbers, small, legal.
- Fix flat hierarchy, wrong measure, tight leading, crushed tracking, all-caps body, and stranded words.
- Make numbers tabular and right-aligned in tables; put units in a lighter weight beside values.
- Check fonts actually render in Custom and in the PDF. If a brand font falls back, use the recorded fallback consistently rather than a mix.

## colorize

For a proposal that's all gray, or that uses brand colors without roles.

- Map every color on every page to a role from the brand file. Remove or replace off-palette colors.
- Decide where color commits at page scale: the cover, section openers, the recommended option's column. Fields of color, not scattered dots.
- Set chart data colors once and reuse them: production is always the same color on every page.
- Check contrast for every text-on-color pair and grayscale legibility for charts.

## layout

- Squint test each page and fix what competes.
- Group by proximity first. Tight spacing inside a group, generous space between groups, more space above a heading than below it.
- Align comparable things on a shared edge: numbers on their right edge, labels on their left.
- Replace card grids with structure that matches the content: a comparison becomes a table, a set of facts becomes a list beside the image, a process becomes a short numbered list.
- Keep the page frame (margins, header, footer) identical across pages.

## clarify

Rewrite the words the homeowner reads.

- Headlines state the answer in the reader's words. Use neutral headlines where the answer varies by project.
- Labels match what the homeowner will see elsewhere (their utility bill, the lender's documents).
- Explain kW versus kWh, net metering, PPA, and escalator the first time they appear, in one plain clause.
- Fallback messages say what's missing and what fills it: "Add a loan option in the proposal editor to compare monthly payments."
- Next step: the action, who does it, and when.
- Remove clichés and buzzwords from [anti-patterns](anti-patterns.md#headlines-and-copy). No em dashes.

## harden

Make the template survive every proposal the team will run through it.

- **Financing:** test with cash only, loan only, PPA only, and all three. Gate each option's figures on its `calculations.financingType` and show a setup message otherwise (see [Template Builder](template-builder.md#style-raw-html-and-show-conditional-content)).
- **Usage data:** monthly versus annual only. Label any monthly allocation as an estimate, or switch the chart to annual totals.
- **Design image:** missing or a different aspect ratio. Fallback text and a crop that keeps the roof.
- **Long and large values:** long names and addresses, long equipment model names, six-figure prices, 50-plus panels, an offset over 100%.
- **Signs:** a bill that goes up after solar, a negative cumulative cash flow in early years.
- **Optional pages:** storage or roofing pages that should appear only when those items are in the proposal.
- Report which cases you tested and which you couldn't.

## adapt

Fit the proposal to how it's seen.

- **Tablet in Present:** each page makes one point fast; numbers readable at arm's length; nothing that only works when printed.
- **Printed PDF:** grayscale-safe charts, legal footnote sizes, image resolution, margins that survive home printers (keep content about 0.4 in from the edge).
- **Landscape pages:** use for wide comparisons and cash flow tables. Keep the frame consistent with portrait pages and check the orientation in the assembled PDF.
- **Web proposal view:** Scanifly's share link shows these same pages, scaled down to fit the screen, with no scripts. Check every page there first: see [web-view](web-view.md).
- **Custom interactive page:** if the user wants sliders, toggles, or a live 3D viewer, keep the brand file and page plan, and treat it as a separate build outside the Proposal Tool.
