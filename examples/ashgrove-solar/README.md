# Example: Ashgrove Solar

A third **fictional** installer (Ashgrove Solar is made up for demos). This one tests how closely the skill can follow a real installer's existing proposal: 14 landscape pages, in the same order, with a dark title bar and footer on every page, built under Ashgrove's own colors and logo.

![All 14 pages](all-pages.png)

- `proposal-brand.md`: the brand file, including the rule for demo media (made up to look finished, never labeled as a placeholder).
- `pages/`: the 14 page HTML files pasted into Template Builder, one full-page HTML block each (998 x 760, landscape).
- `src/build.py`: generates `pages/` from the brand values. `src/assets.py` draws the spec-sheet equipment images and embeds the photos. Run `python3 src/build.py` (needs Pillow).
- `photos/`, `assets/`: the AI-generated install photos and the equipment drawings (also written out as SVG). Both are embedded in the pages as base64 images, so the template needs no Media Library uploads except the lender logo.
- `agCost.tsv`: the helper table for page 9's cumulative cost chart. Add it to the preset as `agCost` with the header row on.
- `cover.png`, `all-pages.png`: the pages rendered from a test proposal with cash and two Climate First Bank loans. The customer name, address and design image are swapped for sample content.

Pages: cover, welcome (video, badges, review), your system, energy storage, production, savings, price, payment options, cumulative cost comparison, equipment, warranties, portal and app, care plan, care plan tiers.

Before you use it:
- Upload the lender logo to the Media Library as `climate_first_bank_logo`, or change the token on page 8.
- Add `agCost.tsv` to the preset. Without it, page 9 shows an empty chart.
- In page 10's block settings, untick the Cost columns of the equipment tables. Pasting the HTML turns them back on.

What it shows:
- **Payment options (page 8).** One card per financing option on the proposal: cash, or a loan with the lender's logo, program name, monthly payment, a promo-months banner (hidden when there's no promo), and savings. Each card reads its option's `financingType`, so a two-option proposal shows two cards.
- **Equipment (page 10).** Panels, inverters, racking, and battery, each with maker, spec-sheet drawing, key specs, quantity, and manufacturer warranty. Installers asked for this so homeowners know what's on their roof and who backs it.
- **Cumulative cost (page 9).** Utility cost with no solar against solar cost over 25 years, built from `CASHFLOW` in a helper table, drawn with divs because the renderer strips SVG.
- **Finished demo media.** Every photo, the video thumbnail, badges, review card, and app screens are invented for this fictional company. Replace all of them, and the sample license number, address, warranty terms, and care plan prices, before using any of this for a real installer.
