# Build your proposal with Claude: Scanifly Proposal Studio

*Draft for help.scanifly.com. Category: Proposals.*

Scanifly Proposal Studio is a free skill for Claude, Anthropic's AI assistant. It builds your custom proposal template in the Scanifly Proposal Tool from your own brand guidelines, and it follows design rules made for solar proposals so the result looks like your company, not a generic AI template.

## What you need

- Access to the Scanifly Proposal Tool. If you don't have it yet, contact your account manager.
- A login that can see **Template Builder** under **Global Settings** in the Proposal Tool. If you don't see it, ask your account admin for permission to manage templates.
- A Claude account (the web app, desktop app, or Claude Code).
- Claude in Chrome, connected and signed in to Scanifly, if you want Claude to build the template inside Scanifly for you.
- Your brand guidelines (or your logo, colors, and fonts) and, if you have one, your current proposal as a PDF.

## Install the skill

**Claude web or desktop app**

1. Download the skill: [scanifly-proposal-studio.zip](https://github.com/scanifly-gtm/scanifly-proposal-studio/releases/latest/download/scanifly-proposal-studio.zip).
2. In Claude, open **Settings → Capabilities**, find **Skills**, and upload the zip.

**Claude Code**

Run these two commands in your terminal:

```
claude plugin marketplace add scanifly-gtm/scanifly-proposal-studio
claude plugin install scanifly-proposal-studio@scanifly-proposal-studio
```

Full instructions and source: [github.com/scanifly-gtm/scanifly-proposal-studio](https://github.com/scanifly-gtm/scanifly-proposal-studio).

## Build your first proposal

1. **Set up your brand file.** Start a chat, attach your brand guide and current proposal, and type **Run teach**. Claude asks a few questions (how you present proposals, which financing you offer, what proof you can share, like reviews or warranties) and creates a file called `proposal-brand.md`. Save it to a Claude Project so you don't repeat this step.
2. **Plan the pages.** Type something like **Shape a proposal for a homeowner choosing between cash and a loan.** Claude lists each page with its headline and the numbers it will show. Change anything you want before it builds.
3. **Build it.** Type **Build it in Scanifly on a copy.** Claude creates a new template in Template Builder and checks it against a saved test proposal. It asks before changing any preset or template your team already uses.
4. **Check it.** Type **Audit it, then polish.** Claude compares the numbers on each page with Scanifly's Reports, tests what happens when a proposal has no loan or only annual usage, and cleans up the design.
5. **Use it.** In the Proposal Tool, open **Active Proposal → Custom**, pick your new template, and present or export it.

## Other things you can ask for

- **Critique our current proposal.** A scored review with the top fixes.
- **Make page 3 bolder** or **quieter.**
- **Clarify the headlines.** Plain-language rewrites.
- **Harden the template.** Makes it work for cash-only, loan, PPA, and proposals missing data.

## Good to know

- Claude never makes up reviews, testimonials, install counts, or savings numbers. Figures come from your Scanifly proposal and Reports.
- Test with a saved test proposal, not a live customer's.
- Scanifly templates can't load custom web fonts. If your brand font isn't available, Claude uses the fallback from your brand guide (often Arial) and keeps your look through color, size, and spacing.
- Prefer to have us do it? We'll build your dream proposal in Scanifly for free. Contact your account manager.
