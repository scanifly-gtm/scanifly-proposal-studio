# Kestrel & Pine Energy: page plan (shape)

Request: "Shape a proposal for a homeowner deciding between cash and a loan."

## The decision

- **Who reads it, and when?** A homeowner couple (often retirees) with the rep and an iPad at the kitchen table; later one of them rereads the emailed PDF, often printed in black and white.
- **What are they deciding?** Pay cash or take the solar loan, for one recommended design.
- **What would make them hesitate?** The up-front amount (cash) versus a monthly payment that adds to what they still pay the utility (loan); whether the savings are real; what the panels will look like on their house.
- **What happens next if they say yes?** Sign the agreement with the rep, then a Kestrel & Pine crew lead does a site visit before install.

**Job statement:** Help a Hudson Valley homeowner decide between paying cash and taking a solar loan by showing their own roof, their first-year bill with and without solar, and both payment paths in aligned rows over the same horizon, then sign with their rep.

Because the payment choice is the main decision, the bill and the options move forward, right after the system page. Energy moves after the money (it supports trust in the savings; it does not decide cash vs loan).

## Pages

| # | Page | Mode | Question | Headline |
| --- | --- | --- | --- | --- |
| 1 | Cover | Persuade | Is this about my house, and who is it from? | "A solar plan for {{customer name}}'s roof" + address |
| 2 | Your system | Persuade | What will it look like on my house? | "{{N}} panels on your roof, drawn from a drone survey of your home" |
| 3 | Your bill | Compare | How will my electric bill change in year one? | "Your first-year electric bill, with and without solar" (neutral; bills can still have fees) |
| 4 | Cash or loan | Compare | Which way of paying is better for us? | "Two ways to pay for the same system" |
| 5 | Energy | Explain | Will it really make enough power? | "What your panels make, month by month, against what you use" |
| 6 | Who does the work | Explain | Who stands behind it? | "Our own electricians install it and stand behind it for 25 years" |
| 7 | Next steps | Act | What happens if we say yes? | "What happens after you sign" |

Cut: environmental equivalents (no decision value), "About us" values page, process circle timeline, PPA page (customer rarely sells PPA; add only on request).

## Data and fallbacks

| Page | Figure | Source (verify path in Variables) | Unit / period | Fallback |
| --- | --- | --- | --- | --- |
| 1 | Customer name, address | customer.* / project.* name and address paths | text | Name missing: "A solar plan for your roof" |
| 1, 2 | Design image | `{{design.design_image_1}}` (verify) | image | "Roof layout pending" panel on Fieldstone |
| 2 | System size | system size kW DC path | kW DC, 1 decimal | none needed on a design |
| 2 | Panel count | `project.importedDesignData.totalModuleCount` | panels | |
| 2 | Year-one production | `project.importedDesignData.estimatedProduction` or calculations equivalent | kWh/yr, rounded in headline | |
| 2 | Offset | calculations offset path | % (can exceed 100%: shown as text, never a donut) | |
| 3 | Bill without solar, yr 1 | table `kpBill.B2` = `ROUND(CASHFLOW(1,"costWithoutSolar"),2)` | $ / first year | "Bill comparison pending your utility details." |
| 3 | Bill with solar, yr 1 | `kpBill.B5` = B3 - B4 (utilityBillWithSolar - netMeteringCredit), after reconciling against Reports | $ / first year | same |
| 3 | Difference | `kpBill.B6` | $ / first year | |
| 3 | Bar heights | `kpBill.C2`, `kpBill.C5` (percent of the larger, under 1,000, Automatic format) | % | |
| 4 | Cash: due at signing / net cost | `calculations.upfrontCost`, `calculations.netSystemCost` | $ | |
| 4 | Cash: net savings over horizon | `calculations.netSavings`, horizon `calculations.analysisYears` | $ over N years | |
| 4 | Loan: due at signing | `financing2.calculations.upfrontCost` | $ | gated by `financing2.calculations.financingType` = loan; else "Ask your rep to add a loan option to compare." |
| 4 | Loan: payment, rate, term | `financing2.calculations.monthlyLoanPayment`, `financing2.project.loanInterestRate`, `financing2.project.loanTermYears` | $/mo, %, years | same gate |
| 4 | Loan: net savings over horizon | `financing2.calculations.netSavings` | $ over N years | same gate |
| 5 | Monthly production / usage | `project.importedDesignData.monthlyProduction[0..11]`, `customer.monthlyUsage[0..11]` via table `kpEnergy` | kWh / month, one scale | Usage missing: production only, retitled |
| 6 | Equipment | module and inverter name paths (verify) | text | "Equipment confirmed at final design." |
| 6 | Proof | brand file (4.9 Google from 312 reviews as of Nov 2026, NABCEP, 25-yr workmanship warranty, Ruth M. quote) | static | |
| 7 | Rep name, phone, email | rep/company contact paths (verify) | text | company main line |

Disclosure on pages 3, 4, 5: "Estimates are based on your utility's current rates and your design's modeled production. Actual results vary."

New preset items needed (on a copied preset only): table `kpBill` (bill comparison + bar heights), table `kpEnergy` (monthly bars).
