# shape: plan the pages

`shape` produces a page plan before anything is built. It writes no HTML and changes nothing in Scanifly. The plan is what `build` follows.

## 1. Find the decision

Answer these from the brand file and the request. Ask only what you can't infer, three questions at most.

- **Who reads it, and when?** A couple sitting with the rep during the appointment, a spouse reading the emailed PDF alone that night, a business owner forwarding it to an accountant.
- **What are they deciding?** Yes or no on one system, which of three payment options, solar only versus solar plus battery, which of two designs.
- **What would make them hesitate?** Price, trust in the savings, what it looks like on the house, roof condition, what happens if they move.
- **What happens next if they say yes?** Sign today, a design review, a site survey, a deposit.

Write a one-line job statement: "Help [reader] decide [decision] by showing [evidence], then [next step]."

## 2. Order the pages

Start with the evidence that answers the biggest hesitation. A sensible default for one residential design:

1. **Cover.** The customer's home and the company. The design image can be the cover.
2. **Your system.** The design image large, with system size, panel count, and year-one production from the same design.
3. **Energy.** Production against usage by month on one kWh scale.
4. **Your bill.** First-year utility bill without and with solar, same period, same units.
5. **Your options.** Cash, loan, PPA, or packages, compared on aligned rows.
6. **Equipment and warranty.** What's on the roof and who stands behind it.
7. **Next steps.** What happens after yes, who to call, and any real deadline.

Move economics forward when the payment choice is the main decision. Add a storage page when backup is a goal. Cut any page whose question nobody asked. A seven-page proposal that gets read beats a twenty-page one that gets skimmed. See [page patterns](page-patterns.md) for storage, commercial, and multi-option sequences.

If the user supplied a current proposal, map its pages first by physical order and visible heading, and mark each one keep, fix, merge, or cut. Keep the order the team is used to unless it hides the decision.

## 3. Write the plan

For each page, write one block. Keep build notes out of the customer copy.

```
Page 3 · Your bill · mode: Compare
Question:   How will my electric bill change?
Headline:   "Your first-year electric bill, with and without solar"  (neutral, because some projects go up)
Focal:      Two bills side by side, same 12 months, same currency
Copy:       One sentence: what the with-solar bill still includes (service fee, any charges after credits).
Data:       Without solar: CASHFLOW(1,"costWithoutSolar") · With solar: reconciled bill after export credit
            Source: helper table billCompare.B2 / B5, Reports → Utility Configuration
Fallback:   If either is missing: "Bill comparison pending your utility details."
Not here:   Lifetime savings (page 5), environmental equivalents (cut)
```

Modes come from the main SKILL file: Persuade, Compare, Explain, Act. A page's mode sets how expressive it can be.

Headline rules:

- State the answer, not the topic. "Your system covers about 96% of the electricity you use" beats "Energy Analysis". When the answer varies by project (a bill can go up), use a neutral but specific headline instead of a claim that could be wrong.
- Use the reader's words: "your bill", "your roof", "monthly payment". Not "utility expenditure offset analysis".
- Bind numbers in headlines only when the source is reliable for every project the template will serve.

## 4. Decide the data

For every number and chart, write the source, the period, the unit, and the fallback. Mark each variable path "verify in build": `build` confirms it in **Insert Variable** before writing HTML, because paths differ between accounts. Use [chart patterns](chart-patterns.md) to pick the visual from the question. Flag anything that needs a new variable or table so `build` can plan it. If the user wants a figure Scanifly can't produce (lifetime savings past the report horizon, a seasonal tariff), say so in the plan and propose either a labeled estimate built in a table or a different figure.

## 5. Confirm

Show the plan as a compact list: page, mode, question, headline. Put data and fallbacks in a second table below. Ask the user to confirm or change the order and headlines before `build` or `explore`.
