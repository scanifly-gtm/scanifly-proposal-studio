# explore: distinct concepts from the company's own world

`explore` produces two or three genuinely different directions for a cover or a key page, so the user chooses a look instead of accepting the first one a model reaches for. Use it after `shape` for a redesign, or when the user says "show me some options".

If the brand file says **refine**, explore stays inside the current look: alternatives for hierarchy and composition, same colors and type. If it says **redesign**, concepts can change the whole visual treatment within the brand guide.

## 1. List the company's world

Write down seven concrete things from this installer's and this customer's world, from at least three kinds of material. Examples:

- **The site:** the Scanifly design image, the 3D model, roof measurements, the shade report, the panel layout drawn over the roof.
- **The trade:** plan sets and line drawings, a site survey clipboard, a crew truck's door lettering, conduit runs, a racking spec sheet.
- **The place:** the region's landscape, local architecture, the utility's own bill format, a town's main street.
- **The company:** crew photos, the warehouse, hand-written job notes, the company's yard sign, the way their website talks.

Cross out the look every solar proposal already ships (stock array under blue sky, green and yellow, icons in circles) and its predictable opposite (dark, glossy, "premium tech"). Also cross out the converged looks in [anti-patterns](anti-patterns.md#converged-tasteful-looks) unless the brand guide genuinely points there.

## 2. Build each concept from one item

Each concept takes one item from the list as its organizing idea, and states:

- **Thesis:** one sentence. "The proposal reads like our crew's site survey: measured, drawn, and signed."
- **Focal point:** what the eye hits first on the cover and on the key page.
- **Type and color move:** how the brand's own fonts and color roles express the idea.
- **What stays the same:** the verified data, page plan, and required content. Only hierarchy and treatment change between concepts.

Starting points that have worked in Scanifly templates (adapt them to the brand, don't copy them):

| Concept | Focal point | Supporting layout |
| --- | --- | --- |
| Project drawing | The design image presented as a technical drawing, with dimensions and callouts | System facts set as a title block in the corner; payment choices in a compact strip below |
| Framed print | The design image as a large framed photo | Bill figures in a plain comparison alongside it; other text kept level and calm |
| Utility-first | The first-year bill before and after, set large | The design image second; solar payments in their own row so the bill isn't overstated |
| Energy scorecard | Annual production as a share of annual use, with both kWh totals | Monthly production and usage below on one scale; the design image beside the system facts |
| Company field report | A real crew photo or the company's own lettering | The customer's design and numbers presented as "what we found and what we recommend" |

A newspaper or editorial edition can work for a brand that already writes that way. Build it from the company's own name and region (a local paper's masthead), not from generic broadsheet styling.

## 3. Show them

- Build each concept as one page of HTML, using the brand file's fonts and colors and live tokens or clearly marked sample values. Follow [craft floor](craft-floor.md) and run `scripts/lint_page.py` on each.
- Present them side by side (screenshots, an artifact, or a test template per concept in Scanifly, never over the team's live template).
- Add a fourth option: **the straight version**, the standard proposal done cleanly in the brand. Don't recommend it, but make it available. Some teams want exactly that.
- For each concept, give one line on who it suits ("strong for referral-heavy, design-proud teams; less so for price-led door-to-door sales").
- Ask the user to pick one, or to combine specific parts. Then carry the chosen concept into `build`.
