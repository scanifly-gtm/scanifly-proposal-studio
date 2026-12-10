# Ashgrove Solar proposal brand

Last updated: 2026-12-09. Written by the Scanifly Proposal Studio skill as a test: recreate a real installer's 14-page landscape proposal almost page for page, under a fictitious company with its own colors and logo.

## Company truth

- **Company:** Ashgrove Solar (fictitious demo company), Texas
- **What we sell:** residential solar, battery storage, a yearly service plan
- **Who reads the proposal:** homeowners, presented on a tablet or laptop in the appointment, then emailed as a PDF
- **Financing offered:** cash plus Climate First Bank loans. The payment options page shows one card per option on the proposal (up to three), each loan with the lender logo and program name
- **Standard equipment:** panels from the Scanifly design, Enphase IQ8 microinverters, IronRidge XR racking, Tesla Powerwall 3 batteries
- **Proof on hand:** none. This is a fictitious company. Photos, video, badges, reviews and the app screens are made up to look finished (demo content, never labeled as placeholders)
- **Sample terms (replace before real use):** license number 00000, office address, workmanship 10 years, roof leak 5 years, Ashgrove Care Plan fees
- **Proof NOT on hand (never fabricate):** years in business, review count or rating, install count, awards, certifications
- **Words we use:** panels, battery, monthly payment, your design, net investment price
- **Words we never use:** free solar, eliminate your bill, government program

## Visual system

### Direction
- **Refine or redesign:** recreate that proposal's layout (landscape, dark title bar on top, dark footer bar with logo and page number) with Ashgrove colors
- **Thesis:** a clean spec-sheet proposal: dark bars frame every page, light gray panels hold the facts, teal marks the one number that matters on each page
- **Color strategy:** Restrained

### Logo
- Built from styled divs (no SVG): a teal triangle mark and the ASHGROVE / SOLAR wordmark, white on the navy bars
- Placement: cover top left; footer left on every inner page

### Color roles
| Role | Hex | Use |
| --- | --- | --- |
| Ink | #1B2430 | Body text, numbers |
| Paper | #FFFFFF | Page background |
| Primary | #0F2233 | Title bar, footer bar, cover column, dark totals |
| Accent | #0B7A75 | One highlight per page: totals rows, offset, key figure |
| Accent light | #3FB8B1 | Logo mark and labels on the navy bars only |
| Panel | #EDF0F2 | Fact panels and tiles |
| Rule | #D5DBE0 | Table lines |
| Muted | #55606B | Captions on white |
| Data: without solar | #C8553D | Utility cost series |
| Data: with solar | #0B7A75 | Solar cost series |
| White | #FFFFFF | Text on Primary and Accent |

### Type
| Role | Font | Size (px) | Weight |
| --- | --- | --- | --- |
| Page title (bar) | Lato | 26 | 700 |
| Section | Lato | 17 | 700 |
| Body | Lato | 14 | 400, line-height 1.5 |
| Big numbers | Lato | 34 to 44 | 700, tabular figures |
| Captions | Lato | 11 to 12 | 400 |

Lato is loaded by the Proposal Tool (confirmed in the webinar builds).

### Page frame
- Landscape, one full-page HTML block, 998 x 760 px
- Top bar 64 px, Primary, white title
- Footer bar 40 px, Primary, logo left, ASHGROVESOLAR.COM and page number right
- Corner radius: 6 px everywhere

### Named rules
- **The Finished Media Rule.** Fill every media slot with made-up content that looks real: install photos (src/assets.py), a video thumbnail with a play button, drawn badges, a review card, a phone mockup. Never print "dummy" or "placeholder" on the page. Equipment images are spec-sheet line drawings with dimensions and no maker logos.
- **The Manufacturer Rule.** The homeowner sees who makes every component (panels, inverters, racking, battery) and the manufacturer warranty, on its own page.
- **The No Zero Rule.** A $0 line shows "Included" or "None" instead.

## Scanifly setup
- Account: Scanifly nashville (portal-beta)
- Preset: Webinar Demo · Kestrel & Pine + Copperline
- Template: Ashgrove Solar · Full Proposal with Equipment (demo)
- Test proposals: "Webinar Demo · cash + CFB loan" (cash + loan, design, inverter + racking selected); Bosal Circle loan-only
