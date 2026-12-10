# Solar proposal page patterns

Choose pages that support this buyer’s decision. The supplied examples included compact quotes, sales decks, and detailed investment reports. The sequences below are starting points.

## Common sequences

| Situation | Useful sequence | Details to add when they affect the decision |
| --- | --- | --- |
| Residential, one recommended design | Cover or summary, site design and expected output, price and modeled bill impact, scope and next step | Monthly energy comparison, equipment and warranty details, or a forecast appendix |
| Several payment plans | Recommended system, shared utility baseline, option matrix, comparison over the same horizon, next step | Separate option detail for lender terms, PPA escalator, cash-flow assumptions, and years when payments change |
| Solar and storage packages | Site plan and shared PV facts, backup goals, battery options and price differences, selected scope, next step | Backed-up loads, power and usable capacity, modeled autonomy, and a labeled configuration diagram |
| Commercial, institutional, or agricultural | Executive summary with modeled economics, site and meter scope, production and utility assumptions, incentives and scenario economics, due diligence and decision | Current versus modeled tariff tables, demand impacts where modeled, supporting cash-flow schedule, landscape details, engineering attachments |
| Branded sales walkthrough | Identity or relevant credibility, project design and outcome, scoped offer, next steps | Approved testimonials, portfolio photo, short process illustration, or linked model if they answer a buyer question |
| Quote followed by contract or disclosures | Customer-facing summary, confirmed price and scope, payment milestones if applicable, then the requested documents in their approved order | Keep page and exhibit order, the revision date, applicability, and any signature fields traceable to their sources |

## Example from a short request

**Request**

> I want a generic proposal that shows what the roof would look like, how much energy we’d produce, and the bill before and after solar.

**Recommended proposal**

Assume a homeowner evaluating one solar design. Use three pages. Place each page’s build notes alongside the handoff so they stay out of the customer copy.

| Page and customer-facing copy | Layout and build handoff |
| --- | --- |
| **1. Your home’s solar plan**. “The roof layout shows where the proposed panels would go. Review the placement with us before final design.” Show `[Property address]`, `[System size] kW DC`, and `[Module count] panels`. | Put `[Proposed roof layout]` next to the metrics from the same imported design. If the design image is missing, show “Roof layout pending” beside the available project facts. |
| **2. How much energy could your system produce?** “The proposed system is estimated to generate `[Year-one production]` kWh in its first year.” Label the chart **Monthly solar production and electricity use** with **Production** and **Usage** in kWh. | Use the design’s January–December production and the proposal’s comparable usage data. If only annual use is available, show the annual totals side by side. If use is unavailable, show production with its own chart title. |
| **3. Your estimated utility bill with solar**. Show **Without solar** and **With solar** for the first year. “The with-solar estimate includes utility charges that still apply after installation.” Close with “Review your roof layout and bill estimate with your installer to confirm the proposed scope.” | Use first-year utility totals from the same scenario with a visible currency and period. If either amount is unavailable, show “Bill comparison pending utility inputs.” Show any requested financing payment with its own label. |

For a request that calls for a different comparison, write the copy around that decision. For example, comparing solar-only and solar-plus-storage calls for the same base PV facts on each offer and explicit rows for backup scope, storage capacity, and price. A payback question calls for a cumulative cash-flow visual and its assumptions.

## Reusable page components

- **Cover and system overview.** Use a current project aerial, roof rendering, or annotated site plan. Pair it with the proposed DC system size, module count, year-one production, and offset when supported. Label a portfolio photo or concept rendering as such. Keep roofs, building outlines, and array boundaries visible after cropping.
- **Scope and equipment.** Name the selected equipment, quantities, and scope affecting price or feasibility. A photo helps identify the product. An approved spec sheet supplies exact technical detail in an appendix. Keep modeled design and final installation scope consistent. When roofing, trenching, service upgrades, or EV charging change the price, show what is included and where it enters the total.
- **Price and incentives.** Show the installed or contract price with included options and discounts, then the rebates or credits and timing used to arrive at any modeled net figure. Follow the source model’s order and terminology. Distinguish price due from projected benefits, amounts financed, and payments. List the jurisdiction, eligibility assumptions, and who receives material incentives where applicable. A template’s historical incentive assumptions stay attached to that reference.
- **Financing comparison.** Keep common design and utility assumptions together. Show normalized rows for relevant terms, such as up-front cost, payment period, ongoing utility charges, and horizon totals. Cash calls for purchase price and timing. Loans call for term, payment and change dates, and applicable rate or fees. PPA or lease pages call for the actual charging basis, term, and escalation or buyout terms when supplied. Keep inapplicable cells explicit or omit the affected row. If offers also change hardware, show what differs before comparing costs.
- **Storage.** Use a product image or diagram that identifies the proposed configuration. Show usable energy capacity in kWh, continuous power in kW, and the loads or circuits covered when known. For runtime or whole-home claims, specify the load, reserve, and recharge conditions that support the estimate. Compare storage add-ons separately when buyers can choose them independently of financing.
- **Payment options (side by side).** One card per option, built from each option's `financingType` (`cash` or `loan`) so a two-option proposal shows two cards and a three-option proposal shows three. Hide a card by default and show it with `if(style(--ft: loan): flex; style(--ft: cash): flex; else: none)`. A loan card carries the lender logo from the Media Library (`{{media.<name>}}`), the program name from `project.loanProviderName` (lenders like Climate First Bank name loans by program, such as "Solar+Add-ons 20.5 Year"; no variable holds the bank's name), the monthly payment large, a promo row from `calculations.loanPromoMonths` hidden at 0, then rate and term, due at signing, amount financed, total of payments, and savings over the analysis horizon. A cash card carries net price, due at signing, payback, and savings. Prefix tokens with `financing2.` and `financing3.` for options 2 and 3. [Ashgrove Solar](../../../examples/ashgrove-solar) page 8 is a worked example.
- **Your equipment.** A 2×2 grid of cards: panels, inverters, racking and other equipment, battery. Each card names the maker, shows a spec-sheet style image (a line drawing with dimension lines, or the maker's approved product photo), lists key specs and quantity, and ends with the manufacturer warranty. Pull the panel model and count from the design and inverter and BOS rows from the equipment tables; untick the Cost columns in the block settings so part prices stay hidden. Write the battery card as static text when the battery isn't in the equipment library, and say so to the user.
- **Impact and credibility.** Use an environmental equivalent, warranty, rating, or case study when it adds useful context. Tie impact figures to the underlying energy estimate and a known factor. Use applicable, approved warranty terms and dated claims. A supporting graphic or photo needs a caption when it could be mistaken for the project or selected equipment.
- **Closing and attachments.** State the next action and any actual decision date, payment milestone, or prerequisite. Explain when a design or estimate is preliminary. Add approved disclosures, contracts, datasheets, and study outputs in the requested order. Check that references to exhibit names, scope, pricing, and milestone totals match the packet. When only illustrations or snapshots of technical material are available, describe their source and project scope.
