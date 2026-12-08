# Copperline Solar proposal brand (fictional demo brand)

Last updated: 2026-12-08. A made-up installer for Scanifly demos. Second example template next to Kestrel & Pine Energy. No real proof exists for this brand: no reviews, ratings, awards, install counts, or quotes. Never add any.

## Company truth
- Copperline Solar, Central Texas (fictional). Residential solar and batteries.
- Proposal is presented on a laptop or tablet in the home, then emailed as a PDF.
- Financing: cash and a solar loan. Option 1 = cash, Option 2 = loan.
- Required disclosure on every page with money: "Estimates are based on your utility's current rates and your design's modeled production. Actual results vary."
- Words we never use: "free solar", "zero bill", "eliminate your bill".

## Visual system
- Thesis: a calm, light proposal. The cover leads with a big plain headline, the customer, and three numbers over a copper half-sun rising off a teal band. The roof layout and the math follow in rounded cards.
- Contrast with Kestrel & Pine on purpose: light cover (not a full color field), rounded cards (Kestrel's are square), big headline numbers, Public Sans 800 for display (Kestrel uses Arial 800).

### Color roles
| Role | Hex | Use | Contrast checked on |
| --- | --- | --- | --- |
| Ink | #23272B | Body text, numbers | Paper 13.97:1, Sand 11.42:1 |
| Paper | #FAF6F0 | Page background | |
| Primary (Teal) | #1E5A64 | Headlines, production series, with-solar bar | Paper 7.22:1; white on Teal 7.77:1 |
| Accent (Copper) | #B8562A | Logo mark, one highlight per page, large numbers only | Paper 4.43:1 (large text only); white on Copper 4.77:1 |
| Sand | #EADFCF | Card fills, usage series, without-solar bar | |
| Muted | #5B6168 | Captions, labels | Paper 5.81:1 |
| White | #FFFFFF | Cards on Paper | |

### Type
| Role | Font | Fallback | Size (px) | Weight |
| --- | --- | --- | --- | --- |
| Display (cover) | Public Sans | Arial, sans-serif | 68 | 800 |
| Page headline | Public Sans | Arial, sans-serif | 30 | 800 |
| Body | Public Sans | Arial, sans-serif | 15 | 400 |
| Small | Public Sans | Arial, sans-serif | 12 to 13 | 400 |
| Legal | Public Sans | Arial, sans-serif | 11 | 400 |

### Shape
- One corner radius, 12 px, on every box: cards, image frame, legend chips, the difference badge, step numbers. Bars are square. No pills, no shadows, no gradients.
- Design image: the whole 400 px thumbnail, uncropped (`object-fit:contain`), on page 2 only. It is not on the cover: its framing varies by project.
- Logo: copper half-sun (semicircle) + "Copperline Solar" in Public Sans 800.

## Scanifly setup
- Works on any preset that has the kpBill and kpEnergy tables (in the Scanifly Demo Account: Advanced - Residential, Advanced - Residential - Custom Price Input, and Studio Test · Kestrel & Pine, as of Dec 8 2026).
