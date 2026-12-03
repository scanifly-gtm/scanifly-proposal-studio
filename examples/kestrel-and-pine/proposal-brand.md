# Kestrel & Pine Energy proposal brand

Last updated: 2026-12-03. Written by the Scanifly Proposal Studio skill from: brand-guide.pdf (3 pages, 2026 edition; HTML source used to confirm hex values), customer interview answers (customer-answers.md). No current proposal file was supplied; the customer uses Scanifly's Standard Proposal today.

## Company truth

- **Company:** Kestrel & Pine Energy, Hudson Valley and the Catskills, New York. 40 people, founded 2011 by two electricians. Crews are employees, never subcontractors.
- **What we sell:** residential solar and batteries.
- **Who reads the proposal:** homeowners, many of them retirees (brand guide: "we sell to a lot of retirees"). Often a couple; one may read the PDF later alone.
- **How it's seen:** presented on an iPad during the in-home appointment, then emailed as a PDF. Many customers print it (assume black-and-white office printers).
- **Financing offered:** cash and a solar loan. PPA is rarely sold; show it only on request. Order shown: Option 1 = Cash, Option 2 = Loan.
- **Proof on hand (approved to use):**
  - Approved quote: "They showed us exactly where every panel would go before anyone climbed a ladder." Ruth M., Kingston NY (brand guide 2026)
  - Google rating 4.9 from 312 reviews, as of Nov 2026
  - NABCEP-certified installers on every crew
  - 25-year workmanship warranty on every install
  - Founded 2011, 40 people, own crews (facts from the brand guide)
- **Proof NOT on hand (never fabricate):** no awards, no install count, no customer photos approved, no other testimonials.
- **Required disclosures:** "Estimates are based on your utility's current rates and your design's modeled production. Actual results vary." Must appear on every page that shows savings, bills, or payback.
- **Words we use:** plain electrician's language: "panels", "your roof", "your bill", "monthly payment", "real numbers".
- **Words we never use:** "free solar", "zero bill" or any promise the bill will be zero, "eliminate your bill", hype words.

## Visual system

### Direction
- **Refine or redesign:** full redesign (customer: "we don't love [Standard Proposal]; it looks like everyone else's").
- **Thesis (one sentence):** A job-site brief from the crew that will do the work: the customer's own roof drawn and measured up front, the money set plainly like an electrician's estimate, with one hi-vis yellow marker on what matters.
- **Color strategy:** Committed. Cobalt owns the cover field and a top band on section openers; everything else is Paper and Night with Fieldstone rules; Signal Yellow appears as one shape per page.

### Logo
- Files: none uploaded. `{{settings.companyLogoUrl}}` exists but returns the portal company's logo (not Kestrel & Pine in the test account). Fallback during the test: the wordmark built in HTML (yellow diamond shape + "Kestrel & Pine Energy" in Archivo/Arial 800), matching the brand guide's own construction.
- Placement: cover top left, wordmark about 260 px wide; inner pages footer, diamond alone at 12 px plus company name in small text.
- Clear space and don'ts (guide): clear space equal to the diamond's width on all sides. Never recolor the diamond. Never put the logo on a photo without a solid band behind it. Diamond alone is fine in small spaces.

### Color roles
| Role | Hex | Use | Contrast checked on |
| --- | --- | --- | --- |
| Ink (Night) | #1D2433 | Body text, numbers | Paper 14.88:1, Fieldstone 10.7:1, Signal Yellow 9.27:1 |
| Paper | #FBFAF7 | Page background | |
| Primary (Cobalt) | #1F4FA3 | Headlines, cover field, section band | Paper 7.44:1; white on Cobalt 7.76:1 |
| Accent (Signal Yellow) | #F2C230 | One marker shape per page, highlight field behind Night text | Paper 1.61:1 (FAILS as text: shapes only, never text on light). Night on Yellow 9.27:1. Yellow on Cobalt 4.63:1 (large display only) |
| Rule (Fieldstone) | #D9D6CF | Dividers, table lines, quiet fills | |
| Data: production | #1F4FA3 | Chart series | |
| Data: usage | #D9D6CF (with Night outline label) | Chart series | |
| Data: without solar | #D9D6CF | Bill and cost comparisons | |
| Data: with solar | #1F4FA3 | Bill and cost comparisons | |

No gradients. No green anywhere.

### Type
| Role | Font | Fallback | Size (px) | Weight | Notes |
| --- | --- | --- | --- | --- | --- |
| Display | Archivo | Arial, sans-serif | 48 to 56 | 800 | letter-spacing -0.01em ("tight but not crushed") |
| Page headline | Archivo | Arial, sans-serif | 28 to 30 | 800 | |
| Section | Archivo | Arial, sans-serif | 18 to 20 | 800 | |
| Body | Public Sans | Arial, sans-serif | 15 | 400 | line-height 1.55; 15 not 13 because readers skew older |
| Numbers | Archivo (big numbers), Public Sans (tables) | Arial | | 800 / 600 | tabular figures, right-aligned in tables |
| Small / captions | Public Sans | Arial | 12 | 400 | |
| Legal | Public Sans | Arial | 11 | 400 | 11 not 10: older readers, printed |

Never a serif. Brand guide: "If those fonts aren't available, use Arial for both."

Renderer test (2026-12-03, Template Builder canvas, Preview, and Active Proposal → Custom): Archivo did NOT load: inline `font-family:Archivo` falls back, and `<link>`, `<style>`/`@import` are stripped at render (they are kept in the saved HTML but removed from the DOM). Public Sans DOES render, because the Proposal Tool app itself loads it. Decision: display = Arial 800 (the brand guide's own fallback), body = 'Public Sans', Arial. PDF not tested.

### Imagery
- Order: Scanifly design image first, then our own crew photos (none supplied yet), then product photos.
- Photo treatment: framed on Paper, with a thin Fieldstone rule; no text over photos. Crop rule: arrays and roof edges stay visible.
- Never: stock solar sunsets, families on lawns, clip-art icons, a house that isn't the customer's. Gray skies are fine.

### Page frame
- Margins: 48 px left/right, 44 px top.
- Header: none on inner pages except the section band (6 px Cobalt rule at top edge).
- Footer: diamond + "Kestrel & Pine Energy" left, page name right, Fieldstone hairline above, 11 px.
- Section openers: cover is a full Cobalt field; inner pages use the 6 px top band.

### Shape and depth
- Corner radius: 0 (square, like a job-site placard).
- Grouping: space and Fieldstone hairline rules. Tinted Fieldstone field only for the comparison table header.
- Shadows: none.

### Named rules
- **The Roof First Rule.** The customer's Scanifly design image is on the cover and again large on page two, before any price.
- **The One Marker Rule.** Signal Yellow appears once per page, as a shape behind or beside Night text, marking the single number that matters.
- **The Electrician's Estimate Rule.** Money is set in aligned rows with units and a basis next to every figure, never as a hero number on its own.
- **The Own Crew Rule.** Any photo of people is our own crew in work gear; otherwise no people photos.
- **The No Green Rule.** Nothing green, ever, including chart series.

### Brand overrides of the skill's defaults
- Body 15 px and legal 11 px (skill floor allows 13 and 10): raised for older readers and printing.
- Square corners (0 radius) chosen for the brand's hi-vis/job-site character.

## Current proposal inventory
| # | Page | Purpose | Keep / fix / cut |
| --- | --- | --- | --- |
| - | Scanifly Standard Proposal (not supplied) | Generic default | Replace (redesign). Keep: roof design image up front |

## Scanifly setup
- Account: a Scanifly test account (test account; Company Details phone/email are empty).
- Preset: Kestrel & Pine · Studio Test (new blank preset, Dec 3 2026). Utility "Test Flat Utility (test values)" $0.24/kWh, 3% inflation, $15/mo (default). Loan provider "Test Lender" 5.99%, 15 years. Tables kpBill (first-year bill, whole dollars, sign flag) and kpEnergy (monthly bars).
- Template: Kestrel & Pine · Studio Test (7 pages). Page 3 and 4 blocks have Round to whole numbers on (affects native money tokens only, not table cells).
- Test proposals: "Kestrel & Pine test · cash + loan" (a test project, Remote Design 2, monthly usage, cash + Test Lender loan with $5,000 down) and "Kestrel & Pine test · cash" (a test project, Remote Design w/ SunStyle 2, annual usage only, cash only, no customer name).
- Branding variables: settings.companyName/Phone/Email/LogoUrl return the signed-in company (the test account's company), so the template hard-codes the Kestrel & Pine name and colors. Page 7 lays the phone/email tokens over a fallback sentence, so empty Company Details still read correctly.
- Design image: `design.design_image_1` ("Design Thumbnail" in Variables) resolves to an image URL that returned 403 in a test account, so the fallback panel shows everywhere (also broken on the Standard Proposal).
