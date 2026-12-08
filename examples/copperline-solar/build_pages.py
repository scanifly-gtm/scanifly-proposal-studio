#!/usr/bin/env python3
"""Build the Copperline Solar demo template pages (6 pages, one HTML file each)."""
from pathlib import Path

INK, PAPER, TEAL, COPPER, SAND, MUTED, WHITE = "#23272B", "#FAF6F0", "#1E5A64", "#B8562A", "#EADFCF", "#5B6168", "#FFFFFF"
FONT = "'Public Sans',Arial,sans-serif"
OUT = Path(__file__).parent / "pages"
R = 12  # one corner radius for every box on every page
DISCLOSURE = "Estimates are based on your utility's current rates and your design's modeled production. Actual results vary."


def mark(w):
    return (f'<span style="display:inline-block;width:{w}px;height:{w // 2}px;background:{COPPER};'
            f'border-radius:{w}px {w}px 0 0;vertical-align:middle"></span>')


def page(slug, name, body, money=False):
    legal = (f'<p style="font-size:11px;line-height:1.45;color:{MUTED};margin:22px 0 0 0;max-width:560px">{DISCLOSURE}</p>'
             if money else "")
    footer = (f'<div style="position:absolute;left:48px;right:48px;bottom:28px;border-top:1px solid {SAND};padding-top:10px;'
              f'display:flex;justify-content:space-between;align-items:center;font-size:11px;color:{MUTED}">'
              f'<span style="display:flex;align-items:center;gap:8px">{mark(16)}Copperline Solar</span><span>{name}</span></div>')
    return (f'<div data-cl-page="{slug}" style="position:relative;width:100%;max-width:758px;min-height:980px;box-sizing:border-box;'
            f'background:{PAPER};color:{INK};font-family:{FONT};font-size:15px;line-height:1.55">'
            f'<div style="padding:44px 48px 90px 48px">{body}{legal}</div>{footer}</div>')


def h1(text, sub=None):
    s = (f'<h1 style="font-weight:800;font-size:30px;line-height:1.15;letter-spacing:-0.015em;color:{TEAL};margin:0 0 10px 0;'
         f'max-width:620px;text-wrap:balance">{text}</h1>')
    if sub:
        s += f'<p style="margin:0 0 26px 0;max-width:560px;color:{INK}">{sub}</p>'
    return s


def card(inner, bg=WHITE, extra=""):
    return f'<div style="background:{bg};border-radius:{R}px;padding:20px 22px;min-width:0;{extra}">{inner}</div>'


def stat(label, value, color=INK, size=30):
    return (f'<div style="font-size:13px;color:{MUTED};margin-bottom:4px">{label}</div>'
            f'<div style="font-weight:800;font-size:{size}px;line-height:1.1;letter-spacing:-0.01em;color:{color};'
            f'font-variant-numeric:tabular-nums;white-space:nowrap">{value}</div>')


def design_image(px, caption):
    return (f'<div style="position:relative;width:{px}px;height:{px}px;max-width:100%;border-radius:{R}px;overflow:hidden;background:{SAND};'
            f'display:flex;align-items:center;justify-content:center;text-align:center">'
            f'<span style="font-size:13px;color:{INK};padding:0 20px">{caption}</span>'
            f'<img src="{{{{design.design_image_1}}}}" alt="" style="position:absolute;top:0;left:0;width:100%;height:100%;object-fit:contain;background:{SAND}"></div>')


# 1. Cover: type-led. The only design image Scanifly exposes is a 400x400 thumbnail whose framing
# varies by project, so it lives on page 2 at its own size instead of being blown up here.
cover_body = (
    f'<div style="display:flex;align-items:center;gap:12px">{mark(30)}'
    f'<span style="font-weight:800;font-size:22px;letter-spacing:-0.01em">Copperline Solar</span></div>'
    f'<h1 style="font-weight:800;font-size:68px;line-height:1;letter-spacing:-0.025em;color:{TEAL};margin:96px 0 0 0;max-width:600px;text-wrap:balance">'
    f'Your home, powered by the sun</h1>'
    f'<p style="font-size:18px;margin:24px 0 0 0"><span style="font-weight:700">{{{{customer.name}}}}</span><br>{{{{customer.address}}}}</p>'
    f'<div style="margin-top:56px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px">'
    + card(stat("System size", "{{calculations.actualSystemSizeKw}} kW", INK, 26))
    + card(stat("Yearly production", "{{calculations.estimatedYearlyProduction}} kWh", INK, 26))
    + card(stat("Net savings over {{calculations.analysisYears}} years", "${{calculations.netSavings}}", COPPER, 26), bg=SAND)
    + '</div>'
)
# A large copper half-sun rises off the teal band: the logo mark at cover scale.
cover_sun = (f'<div style="position:absolute;right:48px;bottom:120px;width:300px;height:150px;background:{COPPER};'
             f'border-radius:150px 150px 0 0"></div>')
cover_band = (f'<div style="position:absolute;left:0;right:0;bottom:0;height:120px;background:{TEAL};color:{WHITE};padding:26px 48px;box-sizing:border-box;'
              f'display:flex;justify-content:space-between;align-items:flex-end;gap:24px">'
              f'<div style="font-size:11px;line-height:1.45;max-width:380px">{DISCLOSURE}</div>'
              f'<div style="text-align:right;font-size:13px"><div style="font-weight:800;font-size:16px">Copperline Solar</div>Central Texas</div></div>')
pages = {"01-cover": (f'<div data-cl-page="cover" style="position:relative;width:100%;max-width:758px;min-height:980px;box-sizing:border-box;overflow:hidden;'
                      f'background:{PAPER};color:{INK};font-family:{FONT};font-size:15px;line-height:1.55">'
                      f'<div style="position:relative;z-index:1;padding:44px 48px 300px 48px">{cover_body}</div>{cover_sun}{cover_band}</div>')}

# 2. Your system
system_body = (
    h1("Your system", "Every panel is placed on your roof in your Scanifly design, so the size and production below come straight from that layout.")
    + f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">'
    + card(stat("Panels", "{{calculations.numPanels}} &times; {{calculations.panelWattage}} W"))
    + card(stat("System size", "{{calculations.actualSystemSizeKw}} kW"))
    + card(stat("Estimated yearly production", "{{calculations.estimatedYearlyProduction}} kWh", TEAL))
    + card(stat("Your yearly electricity use", "{{customer.annualUsageKwh}} kWh"))
    + '</div>'
    + f'<div style="margin-top:16px">' + card(
        '<div style="display:flex;justify-content:center">' + design_image(400, "Your roof layout appears here from your Scanifly design") + '</div>'
        + f'<div style="font-size:13px;color:{MUTED};text-align:center;margin-top:10px">Your panel layout, from your Scanifly design</div>') + '</div>'
)
pages["02-your-system"] = page("system", "Your system", system_body)

# 3. Energy, month by month
bars = ""
for i, m in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]):
    r = i + 2
    bars += (f'<div style="flex:1;display:flex;flex-direction:column;align-items:center">'
             f'<div style="height:260px;width:100%;display:flex;align-items:flex-end;justify-content:center;gap:3px">'
             f'<div title="Production" style="width:38%;height:0;height:{{{{kpEnergy.D{r}}}}}%;background:{TEAL}"></div>'
             f'<div title="Use" style="width:38%;height:0;height:{{{{kpEnergy.E{r}}}}}%;background:{SAND};border:1px solid {MUTED};border-bottom:0;box-sizing:border-box"></div>'
             f'</div><div style="font-size:12px;margin-top:6px;color:{MUTED}">{m}</div></div>')
legend = (f'<div style="display:flex;gap:10px;font-size:13px;margin:0 0 14px 0">'
          f'<span style="display:flex;align-items:center;gap:8px;background:{PAPER};border-radius:{R}px;padding:4px 12px">'
          f'<span style="display:inline-block;width:12px;height:12px;background:{TEAL}"></span>Your panels make</span>'
          f'<span style="display:flex;align-items:center;gap:8px;background:{PAPER};border-radius:{R}px;padding:4px 12px">'
          f'<span style="display:inline-block;width:12px;height:12px;background:{SAND};border:1px solid {MUTED};box-sizing:border-box"></span>You use</span></div>')
energy_body = (
    h1("What your panels make each month, next to what you use",
       "In sunnier months your panels can make more than you use, and your utility credits the extra toward winter. Both bars use the same scale; the top line is {{kpEnergy.H5}} kWh.")
    + card(legend + f'<div style="border-top:1px dashed {SAND};border-bottom:1px solid {INK}"><div style="display:flex;gap:4px">{bars}</div></div>')
    + '<div style="margin-top:16px;display:grid;grid-template-columns:1fr 1fr;gap:16px">'
    + card(stat("Your panels make in a year", "{{calculations.estimatedYearlyProduction}} kWh", TEAL))
    + card(stat("You use in a year", "{{customer.annualUsageKwh}} kWh"), bg=SAND)
    + '</div>'
)
pages["03-your-energy"] = page("energy", "Your energy", energy_body, money=False)

# 4. Your bill (kpBill: B2 without, B7 with (absolute), B8 bill/credit flag, B6 difference)
with_solar = (f'<span style="display:block;display:if(style(--cl-sign: credit): none; else: block)">${{{{kpBill.B7}}}}</span>'
              f'<span style="display:none;display:if(style(--cl-sign: credit): block; else: none)"><span style="margin-right:4px">&minus;</span>${{{{kpBill.B7}}}}'
              f'<span style="font-weight:400;font-size:14px;line-height:1.4;letter-spacing:0;display:block;margin-top:6px">credit on your account</span></span>')
bill_body = (
    h1("Your first-year electric bill", "Both numbers cover the same first 12 months at your utility's current rates. The with-solar bill still includes your utility's monthly service charge.")
    + f'<div style="--cl-sign:{{{{kpBill.B8}}}}">'
    + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">'
    + card(f'<div style="font-size:14px;font-weight:700;margin-bottom:10px">Without solar</div>'
           f'<div style="font-weight:800;font-size:46px;line-height:1;letter-spacing:-0.02em;font-variant-numeric:tabular-nums">${{{{kpBill.B2}}}}</div>'
           f'<div style="font-size:13px;color:{INK};margin-top:8px">in year one</div>'
           f'<div style="margin-top:22px;height:14px;background:{WHITE}"><div style="height:100%;width:0;width:{{{{kpBill.C2}}}}%;background:{INK}"></div></div>', bg=SAND, extra="padding:26px")
    + card(f'<div style="font-size:14px;font-weight:700;margin-bottom:10px">With solar</div>'
           f'<div style="font-weight:800;font-size:46px;line-height:1;letter-spacing:-0.02em;font-variant-numeric:tabular-nums">{with_solar}</div>'
           f'<div style="font-size:13px;margin-top:8px">in year one</div>'
           f'<div style="margin-top:22px;height:14px;background:rgba(255,255,255,0.25)"><div style="height:100%;width:0;width:{{{{kpBill.C5}}}}%;background:{WHITE}"></div></div>', bg=TEAL, extra=f"padding:26px;color:{WHITE}")
    + '</div>'
    + f'<p style="display:none;display:if(style(--cl-sign: credit): block; else: none);margin:16px 0 0 0;max-width:600px">In this estimate your export credit (${{{{kpBill.B4}}}}) is larger than your year of utility charges (${{{{kpBill.B3}}}}), so you finish year one with a credit.</p>'
    + '</div>'
    + f'<div style="margin-top:20px;display:flex;align-items:center;justify-content:space-between;gap:16px;background:{WHITE};border-radius:{R}px;padding:12px 14px 12px 24px">'
    + f'<span style="font-weight:700">Difference in year one</span>'
    + f'<span style="background:{COPPER};color:{WHITE};border-radius:{R}px;padding:8px 20px;font-weight:800;font-size:26px;font-variant-numeric:tabular-nums">${{{{kpBill.B6}}}}</span></div>'
    + f'<p style="margin:22px 0 0 0;max-width:600px;font-size:13px;color:{MUTED}">Without solar: what your utility would charge for your usage, including its monthly service charge. With solar: your utility charges after the credit for power your panels send to the grid. A loan payment, if you choose one, is on the next page and isn\'t included here.</p>'
)
pages["04-your-bill"] = page("bill", "Your bill", bill_body, money=True)

# 5. Ways to pay (Option 1 cash, Option 2 loan via financing2)
def row(label, value, color=INK):
    return (f'<div style="display:flex;justify-content:space-between;gap:12px;padding:11px 0;border-top:1px solid {SAND}">'
            f'<span>{label}</span><span style="font-weight:700;font-variant-numeric:tabular-nums;color:{color};text-align:right;white-space:nowrap">{value}</span></div>')

cash_card = card(
    f'<div style="font-weight:800;font-size:26px;margin:0 0 14px 0">Pay cash</div>'
    + stat("Your cost after incentives", "${{calculations.netSystemCost}}", TEAL, 38)
    + '<div style="margin-top:16px">'
    + row("Due at signing", "${{calculations.upfrontCost}}")
    + row("Monthly payment", "None")
    + row("Net savings over {{calculations.analysisYears}} years", "${{calculations.netSavings}}", COPPER)
    + '</div>', extra="padding:24px")
loan_card = card(
    f'<div style="font-weight:800;font-size:26px;margin:0 0 14px 0">Solar loan</div>'
    + stat("Monthly payment", "${{financing2.calculations.monthlyLoanPayment}}/mo", TEAL, 38)
    + '<div style="margin-top:16px">'
    + row("Due at signing", "${{financing2.calculations.upfrontCost}}")
    + row("Amount financed", "${{financing2.calculations.loanPrincipal}}")
    + row("Rate and term", "{{financing2.project.loanInterestRate}}% for {{financing2.project.loanTermYears}} years")
    + row("Net savings over {{calculations.analysisYears}} years", "${{financing2.calculations.netSavings}}", COPPER)
    + '</div>', extra=f"padding:24px;outline:2px solid {TEAL};outline-offset:-2px")
no_loan = card(
    f'<div style="font-weight:800;font-size:26px;margin:0 0 10px 0">Solar loan</div>'
    f'<p style="margin:0">Ask your Copperline rep to add a loan option to see a monthly payment next to the cash price.</p>', bg=SAND, extra="padding:24px")
pay_body = (
    h1("Two ways to pay for the same system", "Same panels and the same first-year bill. The difference is whether you pay at signing or make a monthly payment.")
    + '<div style="--cl-fin2:{{financing2.calculations.financingType}};display:grid;grid-template-columns:1fr 1fr;gap:16px;align-items:start">'
    + cash_card
    + f'<div style="display:none;display:if(style(--cl-fin2: loan): block; else: none)">{loan_card}</div>'
    + f'<div style="display:block;display:if(style(--cl-fin2: loan): none; else: block)">{no_loan}</div>'
    + '</div>'
    + f'<p style="margin:22px 0 0 0;max-width:600px;font-size:13px;color:{MUTED}">Net savings: what you keep over {{{{calculations.analysisYears}}}} years after the system cost or all loan payments, compared with staying on your utility bill alone. Loan terms come from your lender quote and can change until you sign.</p>'
)
pages["05-ways-to-pay"] = page("pay", "Ways to pay", pay_body, money=True)

# 6. Next steps
steps = [("Sign your agreement", "Your rep walks through it with you. Nothing is due until you sign."),
         ("Site visit", "A Copperline technician checks your roof, attic, and electrical panel against your design."),
         ("Permits and utility approval", "We file the paperwork with your city and your utility."),
         ("Install and turn-on", "We install your system. Your utility inspects it and gives permission to turn it on.")]
step_cards = "".join(card(
    f'<div style="display:inline-flex;align-items:center;justify-content:center;width:34px;height:34px;border-radius:{R}px;background:{TEAL};color:{WHITE};font-weight:800;font-size:16px">{n}</div>'
    f'<div style="font-weight:800;font-size:18px;margin:12px 0 4px 0">{t}</div><div>{d}</div>', extra="padding:22px")
    for n, (t, d) in enumerate(steps, 1))
contact = card(
    f'<div style="font-weight:700;margin-bottom:8px">Questions before you decide?</div>'
    f'<div style="position:relative;min-height:62px"><div>Call or text your Copperline rep. Their number is on the front of your agreement.</div>'
    f'<div style="position:absolute;top:0;left:0;right:0;background:{SAND}">'
    f'<div style="font-weight:800;font-size:26px;color:{TEAL};font-variant-numeric:tabular-nums">{{{{settings.companyPhone}}}}</div>'
    f'<div>{{{{settings.companyEmail}}}}</div></div></div>', bg=SAND, extra="padding:24px")
next_body = (h1("What happens next")
             + f'<div style="margin-top:20px;display:grid;grid-template-columns:1fr 1fr;gap:16px">{step_cards}</div>'
             + f'<div style="margin-top:16px">{contact}</div>')
pages["06-next-steps"] = page("next", "Next steps", next_body)

OUT.mkdir(exist_ok=True)
for name, html in pages.items():
    (OUT / f"{name}.html").write_text(html)
    print(name, len(html))
