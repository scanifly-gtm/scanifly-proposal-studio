# Scanifly Proposal Studio

Build your solar proposal in the [Scanifly](https://scanifly.com) Proposal Tool with Claude, and make it look like your company's brand instead of every other AI-generated proposal.

Give Claude your brand guidelines and your current proposal. It writes a brand file, plans the pages around the homeowner's decision, builds the template, variables, and tables in your Scanifly account, then checks every page against design rules written for solar proposals: readable numbers, honest savings figures, your colors used with purpose, and none of the stock-sunset, four-icon-tile, "Your Solar Journey" look.

## Install

**Claude app (web or desktop)**

1. Download [scanifly-proposal-studio.zip](https://github.com/scanifly-gtm/scanifly-proposal-studio/releases/latest/download/scanifly-proposal-studio.zip).
2. In Claude, open **Settings → Capabilities**, find **Skills**, and upload the zip.
3. To build inside Scanifly, connect Claude in Chrome and sign in to Scanifly in that browser.

**Claude Code**

```bash
claude plugin marketplace add scanifly-gtm/scanifly-proposal-studio
claude plugin install scanifly-proposal-studio@scanifly-proposal-studio
```

Or inside a Claude Code session: `/plugin marketplace add scanifly-gtm/scanifly-proposal-studio`, then `/plugin install scanifly-proposal-studio`.

**Cursor, Codex, and other agents**

```bash
npx skills add scanifly-gtm/scanifly-proposal-studio
```

You need access to the Scanifly Proposal Tool, and a login that can see **Template Builder** under Global Settings (template-manage permission), to build in Scanifly. Without it, the skill can still write your brand file, a page plan, a design critique, and the page HTML.

## Get started

Attach your brand guide (a PDF, a link, or just your logo, colors, and fonts) and your current proposal, then say:

> Run teach.

Claude reads both, asks a few questions, and saves `proposal-brand.md`. Keep that file: in the Claude app, add it to a Project; in Claude Code, keep it in your working folder. Every later command reads it.

Then:

> Shape a proposal for a homeowner choosing between cash and a loan.
>
> Build it in Scanifly on a copy.
>
> Audit it, then polish.

In Claude Code you can also type the command directly: `/scanifly-proposal-studio critique`.

## Commands

| Command | What it does |
| --- | --- |
| `teach` | Reads your brand guide and current proposal, asks a few questions, writes `proposal-brand.md` |
| `document` | Writes the brand file from a Scanifly template you already like |
| `shape` | Plans each page: the question it answers, the headline, the main visual, the data, and what shows when data is missing |
| `explore` | Two or three distinct looks built from your company's own world, plus a clean standard version |
| `build` | Creates the template, variables, and tables in Scanifly on a copy, and verifies them |
| `critique` | Scored design review (out of 40) read through six homeowner types, with the top fixes |
| `audit` | Technical check (out of 20): numbers against Scanifly Reports, missing data, print, contrast, brand match |
| `polish` | Final pass inside the current design |
| `bolder`, `quieter`, `distill` | Turn a page up, turn it down, or cut what doesn't help the decision |
| `typeset`, `colorize`, `layout` | Fix type, color roles, or spacing and hierarchy |
| `clarify` | Rewrite headlines, labels, and fallback messages in plain homeowner language |
| `harden` | Make the template work for cash-only, loan, PPA, annual-only usage, long names, and missing images |
| `adapt` | Fit to a tablet presentation, a printed PDF, landscape pages, or a web page |

## What it won't do

- Change a preset or template your team shares without asking you first. It builds on copies and test proposals.
- Invent testimonials, review scores, install counts, certifications, or savings figures. Every number comes from your proposal, a Scanifly report, or an assumption written next to it.
- Show or save your Scanifly session details.

## See a full example

[examples/kestrel-and-pine](examples/kestrel-and-pine) shows every step for a made-up installer: the brand file, the page plan, the seven pages, the helper tables, and the audit (18/20 against two test proposals).

[examples/copperline-solar](examples/copperline-solar) is a second made-up installer with a different look (light, rounded, type-led). It has six pages, reuses the same helper tables, and includes notes on what changed after review.

[examples/ashgrove-solar](examples/ashgrove-solar) follows a real installer's 14-page landscape proposal page for page: payment options with cash and two lender loans side by side, an equipment page with spec-sheet drawings, a cumulative cost chart, and finished-looking demo photos and media.

## Check a page yourself

The skill includes a page checker you can run on any template HTML:

```bash
python3 skills/scanifly-proposal-studio/scripts/lint_page.py page.html --brand-file proposal-brand.md
```

It flags things the Scanifly renderer drops (SVG, `<style>` blocks), numbers missing their `$` or kWh, text that's too small or low contrast, colors outside your brand, and common solar clichés.

## Credits

The design method is adapted from [Impeccable](https://github.com/pbakaus/impeccable) by Paul Bakaus, used under the Apache License 2.0. See [NOTICE.md](NOTICE.md).

Licensed under the Apache License 2.0. Questions about the Proposal Tool: [help.scanifly.com](https://help.scanifly.com).
