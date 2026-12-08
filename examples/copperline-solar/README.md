# Example: Copperline Solar

A second **fictional** installer (Copperline Solar is made up for demos), built to look clearly different from [Kestrel & Pine](../kestrel-and-pine): a light, rounded, type-led template instead of a square, color-field one.

- `proposal-brand.md`: the brand file: palette with contrast checks, Public Sans, one 12 px corner radius, and the rules for the design image.
- `pages/`: the 6 page HTML files pasted into Template Builder, one full-page HTML block each: cover, your system, your energy, your bill, ways to pay, next steps.
- `build_pages.py`: generates `pages/` from the brand values, so a color or radius change happens in one place.
- `cover.png`, `all-pages.png`: the pages rendered with sample values.

It reads the same helper tables as Kestrel & Pine: [`kpBill.tsv` and `kpEnergy.tsv`](../kestrel-and-pine). Add both to the preset before you use the template. Without them, the bill and energy pages show raw `{{kpBill...}}` text.

What changed after review:
- The cover headline is now "Your home, powered by the sun". The first draft, "Your home, powered by your roof", doesn't make sense when read literally.
- Every box uses one corner radius. The first draft mixed 16 px cards, 12 px images, and pill shapes.
- The design image is off the cover. `design.design_image_1` is a 400 px thumbnail whose framing varies by project, and cropping it into the cover card cut off the array. It now sits uncropped on the system page.
