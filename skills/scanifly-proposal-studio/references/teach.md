# teach: set up the brand file

`teach` turns the installer's brand guidelines and current proposal into one file, `proposal-brand.md`, that every later command reads. It has two halves that stay separate:

- **Company truth:** what the company sells, to whom, what proof it actually has, and what it must say. Never visual.
- **Visual system:** logo, color roles, type, imagery, page frame, and named rules.

Save it where the next session will find it: the working folder in Claude Code, or the Project's knowledge in claude.ai. Tell the user where it went and that they should keep it with their proposal work. Start from [the template](../assets/proposal-brand-template.md).

## 1. Read before asking

Read everything supplied before asking a single question. Extract:

- **From a brand guide:** logo versions and clear space, named colors with hex values, fonts and weights, photo style, any "don't" rules, tone of voice notes.
- **From the current proposal:** page list in physical order, what each page is for, recurring elements (header, footer, page numbers), the fonts and colors actually used (they often differ from the guide), the photos used, the financing options shown, the disclosures, and what the company is visibly proud of. Note what is broken: clipped text, inconsistent numbers, unreadable footnotes.
- **From a website (if given a link):** tagline, service area, the language the company uses about itself, real photos of crews and installs.
- **From Scanifly (if signed in):** **Global Settings → Company Details** (name, logo, contact fields, color scheme) and the presets and templates that already exist.

Label anything you inferred rather than read ("inferred from the current proposal").

## 2. Ask what you couldn't read

At most three questions per round, and wait for at least one real answer before writing. Never ask about something already supplied. Good questions:

1. How is the proposal usually seen: presented on a tablet during the appointment, emailed as a PDF, printed, or all three?
2. Which financing options do you offer most (cash, loan, lease, PPA), and which lenders or providers? How should they be laid out: one featured option, or every option side by side? Should the lender's logo and program names show?
3. Do you want an equipment page (maker, model, quantity, warranty, and a spec-sheet image for each component)? Which photos, videos, badges, and app screens do you have, and what should happen to slots with nothing real?
4. What proof do you actually have that we can use: approved customer quotes, review rating and source, certifications, years in business, workmanship warranty? What should we never claim?
5. Is there anything in your current proposal the team loves and wants kept, or anything they hate?
6. Do you want to refine your current look or redesign it?
7. Are there disclosures or legal language your state or lender requires on the proposal?

Don't ask about colors or fonts when a brand guide was supplied. If no brand guide exists, ask for the logo file and whether there's a color the team always uses. Derive the rest and say so.

## 3. Build color roles, not a swatch list

A brand guide gives swatches. A proposal needs roles. Assign each brand color a job:

| Role | Job | Typical source |
| --- | --- | --- |
| Ink | Body text and numbers | The darkest brand neutral, or near-black tinted toward the primary |
| Paper | Page background | White or the lightest brand neutral. Pick from how it's seen (a tablet in a bright room, printed on office paper), not from habit |
| Primary | Headlines, the cover field, one section color | The main brand color |
| Accent | One highlight per page at most: the recommended option, the key number | A secondary brand color with good contrast on Paper |
| Rule | Dividers, table lines, borders | Ink at low strength, or a light brand neutral |
| Data | Chart series: production, usage, cost without solar, cost with solar | Primary and accent first, then neutrals. Never a rainbow |

Pick a color strategy and write it down:

- **Restrained:** neutral pages, one brand color used sparingly. Good for numbers-heavy proposals and conservative markets.
- **Committed:** one brand color owns big regions (a full cover, a band at the top of each section opener) and the rest stays neutral.
- **Full palette:** three or four named roles. Only if the brand guide clearly works this way.

Check contrast for every text role on every background it will sit on: 4.5:1 for body and small text, 3:1 for large headlines. If a brand color fails as text, keep it for fields and shapes and use Ink for text on top of it, or darken it for text use and record the darker value as a separate role.

## 4. Type

- Record the brand's display and body fonts, and a fallback for each. **The Scanifly renderer can't load custom web fonts.** Only fonts the Proposal Tool already loads render (Public Sans and Lato confirmed). Plan on the brand's own fallback (usually Arial or Helvetica) for anything else, and say so in the brand file. Weight, size, and spacing carry the identity when the typeface can't.
- Pick the numbers treatment: tabular figures, right-aligned in tables, the same font as body unless the brand has a specific numeral style.
- Write the size scale in px for the Template Builder canvas (about 758 px wide for a portrait page). Starting point: display 36 to 56, page headline 26 to 32, section 17 to 20, body 13 to 15, small and captions 11 to 12, legal footnotes never under 10.
- If the brand uses one of the over-used fonts listed in [anti-patterns](anti-patterns.md#type), keep it. The brand wins. Make the hierarchy distinctive with weight, size, and spacing instead.

## 5. Imagery and the page frame

- **Imagery order:** the customer's Scanifly design image or 3D view first, then the company's own crew and install photos, then product photos. Stock photos only if the user asks for them, and never of a house that could be mistaken for the customer's.
- **Page frame:** margins, where the logo sits and how big, header and footer content, page numbers with section names, and whether section openers get a full color field.
- **Shape and depth:** corner radius (one value), and whether groups are separated by space, hairline rules, or tinted fields. Pick one elevation method. Most proposals need no shadows at all.

## 6. Renderer check happens in build

Don't build anything in Scanifly during `teach`. The first step of `build` tests the fonts, colors, and logo on the template's first page and writes the results back into this file.

## 7. Write named rules

End the visual section with three to six named rules that capture this brand's character, in the form `**The ___ Rule.** One sentence.` They stick better than adjectives. Examples:

- **The Roof First Rule.** The customer's design image appears on the cover or page two, never after the price.
- **The One Orange Rule.** Safety orange marks the single most important number on a page and nothing else.
- **The Crew Not Stock Rule.** Every photo of people is our own crew.

## 8. Confirm

Show the user a short summary: color roles with hex values, fonts, the named rules, the proof on hand, the proof not on hand, and the refine or redesign decision. Ask them to correct anything wrong, then save the file.

## Document an existing template

When the user already has a Scanifly template that looks right and wants future pages to match, run `document` instead of the interview:

1. Open the template in Template Builder and read each page's HTML (see [build in Scanifly](build-in-scanifly.md#read-page-html)).
2. Pull out the actual colors, fonts, sizes, radii, spacing, header and footer pattern, and chart styling. Count how often each color appears to tell the primary from one-off accents.
3. Write the visual half of `proposal-brand.md` from what is actually there. Ask the user for the company truth half in one short round.
4. Note any drift you found (three slightly different blues, two body sizes) and ask which one is correct before recording it.
