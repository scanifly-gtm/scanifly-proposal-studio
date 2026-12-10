"""Build the Ashgrove Solar pages (page order modeled on a real installer's 14-page proposal, landscape 998 x 760).

Run: python3 src/build.py  -> writes pages/NN-name.html (needs Pillow: pip install pillow)
Tokens are written literally as {{...}}; no f-strings in the page bodies.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from assets import EQUIP, PHOTOS

OUT = os.path.join(os.path.dirname(__file__), '..', 'pages')
os.makedirs(OUT, exist_ok=True)

TOTAL = 14
INK = '#1B2430'
NAVY = '#0F2233'
TEAL = '#0B7A75'
TEAL_L = '#3FB8B1'
PANEL = '#EDF0F2'
RULE = '#D5DBE0'
MUTED = '#55606B'
PH = '#C9D1D8'
PH_DARK = '#2A3A4A'
CORAL = '#C8553D'
FONT = "font-family:Lato,Arial,Helvetica,sans-serif"
NUM = 'font-variant-numeric:tabular-nums'

LOGO = ('<div style="display:flex;align-items:center;gap:10px">'
        '<div style="width:0;height:0;border-left:11px solid transparent;border-right:11px solid transparent;border-bottom:19px solid %s"></div>'
        '<div style="%s;color:#FFFFFF;line-height:1"><div style="font-weight:900;font-size:%dpx;letter-spacing:0.06em">ASHGROVE</div>'
        '<div style="font-weight:700;font-size:%dpx;letter-spacing:0.06em;margin-top:3px">SOLAR</div></div></div>')


def logo(big=False):
    return LOGO % (TEAL_L, FONT, 20 if big else 15, 11 if big else 10)


def photo(key, h='100%', pos='center'):
    return ('<div style="width:100%%;height:%s;border-radius:6px;overflow:hidden;background:%s">'
            '<img src="%s" alt="" style="display:block;width:100%%;height:100%%;object-fit:cover;object-position:%s"></div>') % (h, PANEL, PHOTOS[key], pos)


def video(key, h, title, length):
    return ('<div style="position:relative;width:100%%;height:%s;border-radius:6px;overflow:hidden;background:%s">'
            '<img src="%s" alt="" style="display:block;width:100%%;height:100%%;object-fit:cover">'
            '<div style="position:absolute;inset:0;background:rgba(15,34,51,0.38)"></div>'
            '<div style="position:absolute;left:50%%;top:50%%;margin:-40px 0 0 -40px;width:80px;height:80px;border-radius:40px;background:%s;display:flex;align-items:center;justify-content:center">'
            '<div style="width:0;height:0;border-top:15px solid transparent;border-bottom:15px solid transparent;border-left:24px solid #FFFFFF;margin-left:7px"></div></div>'
            '<div style="position:absolute;left:0;right:0;bottom:0;padding:14px 18px;background:rgba(15,34,51,0.82);display:flex;justify-content:space-between;color:#FFFFFF;font-weight:700">'
            '<span>%s</span><span style="%s">%s</span></div></div>') % (h, NAVY, PHOTOS[key], TEAL, title, NUM, length)


def seal(top, mid, bottom):
    return ('<div style="height:96px;background:%s;border-radius:6px;display:flex;align-items:center;justify-content:center">'
            '<div style="width:80px;height:80px;border-radius:40px;border:2px solid %s;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;line-height:1.1">'
            '<div style="font-size:8px;letter-spacing:0.08em;color:%s;font-weight:700">%s</div>'
            '<div style="font-size:13px;font-weight:900;color:%s;margin:2px 0">%s</div>'
            '<div style="font-size:8px;letter-spacing:0.08em;color:%s;font-weight:700">%s</div></div></div>') % (
        PANEL, TEAL, MUTED, top, NAVY, mid, MUTED, bottom)


def store_btn(small, big):
    return ('<div style="flex:1;height:54px;background:#000000;border-radius:10px;display:flex;flex-direction:column;justify-content:center;padding:0 16px;color:#FFFFFF;line-height:1.1">'
            '<div style="font-size:10px">%s</div><div style="font-size:19px;font-weight:700">%s</div></div>') % (small, big)


def frame(slug, num, title, body):
    return ('<div data-ag-page="%s" style="position:relative;width:100%%;height:760px;overflow:hidden;box-sizing:border-box;background:#FFFFFF;color:%s;%s;font-size:14px;line-height:1.5">'
            '<div style="height:64px;background:%s;display:flex;align-items:center;padding:0 32px"><h1 style="margin:0;color:#FFFFFF;font-weight:700;font-size:26px;line-height:1.1">%s</h1></div>'
            '<div style="position:absolute;top:64px;left:0;right:0;bottom:40px;padding:24px 32px;box-sizing:border-box">%s</div>'
            '<div style="position:absolute;left:0;right:0;bottom:0;height:40px;background:%s;display:flex;align-items:center;justify-content:space-between;padding:0 32px">%s'
            '<div style="color:#FFFFFF;font-size:11px;letter-spacing:0.06em;%s">ASHGROVESOLAR.COM&nbsp;&nbsp;&nbsp;%02d / %d</div></div></div>') % (
        slug, INK, FONT, NAVY, title, body, NAVY, logo(), NUM, num, TOTAL)


def dot_list(items):
    return ''.join('<div style="display:flex;gap:10px;align-items:baseline;margin:0 0 6px 0"><span style="flex:0 0 8px;width:8px;height:8px;border-radius:4px;background:%s;display:inline-block"></span><span style="min-width:0">%s</span></div>' % (TEAL, i) for i in items)


def h2(t, top=0):
    return '<h2 style="margin:%dpx 0 8px 0;font-size:17px;font-weight:700;line-height:1.2">%s</h2>' % (top, t)


def zero_swap(var, prop, shown, zero_text):
    """Show `shown` unless the token renders 0, then zero_text."""
    return ('<span style="--%s:{{%s}}"><span style="display:inline;display:if(style(--%s: 0): none; else: inline)">%s</span>'
            '<span style="display:none;display:if(style(--%s: 0): inline; else: none)">%s</span></span>') % (prop, var, prop, shown, prop, zero_text)


pages = {}

# 01 Cover -----------------------------------------------------------------
pages['01-cover'] = (
    '<div data-ag-page="cover" style="position:relative;width:100%%;height:760px;overflow:hidden;display:flex;background:#FFFFFF;color:%s;%s;font-size:14px;line-height:1.5">'
    '<div style="flex:0 0 300px;background:%s;padding:36px 32px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between">%s'
    '<div><div style="color:#FFFFFF;font-weight:700;font-size:32px;line-height:1.1">Proposal for</div>'
    '<div style="width:64px;height:3px;background:%s;margin:14px 0 16px 0"></div>'
    '<div style="color:#FFFFFF;font-weight:700;font-size:16px">{{customer.name}}</div>'
    '<div style="color:#FFFFFF;font-size:13px;margin-top:4px">{{customer.address}}</div></div></div>'
    '<div style="flex:1;min-width:0;position:relative">%s'
    '<div style="position:absolute;top:28px;right:28px;width:300px;background:%s;border-radius:6px;padding:20px 22px;box-sizing:border-box;color:#FFFFFF;font-size:12px;line-height:1.55">'
    '<div>Ashgrove Solar · License #00000</div><div>Licensed by the state electrical board</div>'
    '<div style="height:1px;background:%s;margin:12px 0"></div>'
    '<div>100 Example Street, Austin, Texas 78701</div>'
    '<div style="color:%s;font-weight:700;letter-spacing:0.06em;margin-top:12px">PREPARED BY</div><div>Ashgrove Solar</div></div></div></div>'
) % (INK, FONT, NAVY, logo(True), TEAL_L,
     photo('cover', '760px', '40% center').replace('border-radius:6px;',''), NAVY, MUTED, TEAL_L)

# 02 Welcome ---------------------------------------------------------------
pages['02-welcome'] = frame('welcome', 2, 'Welcome to Ashgrove Solar', (
    '<div style="display:flex;gap:24px;height:100%%">'
    '<div style="flex:1;min-width:0;display:flex;flex-direction:column">%s'
    '<div style="margin-top:14px;font-size:14px"><span style="font-weight:700">To watch our welcome video, go to:</span> '
    '<span style="color:%s;font-weight:700">youtube.com/@ashgrovesolar</span></div>'
    '<div style="font-size:12px;color:%s">Or search YouTube for "Ashgrove Solar welcome video".</div></div>'
    '<div style="flex:0 0 250px;display:grid;grid-template-columns:1fr 1fr;gap:10px;align-content:start">%s%s%s%s'
    '<div style="grid-column:1 / 3">%s</div></div></div>') % (
    video('crew', '470px', 'Meet the Ashgrove Solar crew', '2:14'), TEAL, MUTED,
    seal('NABCEP', 'CERTIFIED', 'INSTALLERS'), seal('BBB', 'A+', 'ACCREDITED'),
    seal('TESLA', 'CERTIFIED', 'INSTALLER'), seal('ENPHASE', 'INSTALLER', 'NETWORK'),
    '<div style="height:120px;background:%s;border-radius:6px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#FFFFFF">'
    '<div style="font-size:38px;font-weight:900;line-height:1;%s">4.9</div>'
    '<div style="color:%s;font-size:18px;letter-spacing:3px;margin-top:4px">&#9733;&#9733;&#9733;&#9733;&#9733;</div>'
    '<div style="font-size:12px;margin-top:2px">418 Google reviews</div></div>'
    '<div style="margin-top:10px;height:128px;box-sizing:border-box;background:%s;border-radius:6px;padding:14px 16px;font-size:13px;line-height:1.45">'
    '"The crew showed up on time, kept the yard clean, and walked us through the app before they left."'
    '<div style="font-weight:700;margin-top:6px;font-size:12px">Dana R., Ashgrove Solar customer</div></div>' % (NAVY, NUM, TEAL_L, PANEL)))

# 03 Your system -------------------------------------------------------------
adders_total = zero_swap('calculations.visibleAddersCost', 'ag-add', '${{calculations.visibleAddersCost}}', 'None')
pages['03-system'] = frame('system', 3, 'Your Ashgrove Solar System', (
    '<div style="display:flex;gap:24px;height:100%%">'
    '<div style="flex:0 0 400px">%s</div>'
    '<div style="flex:1;min-width:0;background:%s;border-radius:6px;padding:22px 26px;box-sizing:border-box;display:flex;flex-direction:column">'
    '%s%s%s%s%s'
    '<div style="--ag-add0:{{calculations.visibleAddersCost}};background:#FFFFFF;border-radius:6px;padding:10px 14px;font-size:13px;flex:1;min-height:0;overflow:hidden">'
    '<div style="display:block;display:if(style(--ag-add0: 0): none; else: block)">{{calculations.selectedAddersVisibleHtml}}</div>'
    '<div style="display:none;display:if(style(--ag-add0: 0): block; else: none)">No adders on this proposal.</div></div>'
    '<div style="margin-top:12px;background:%s;color:#FFFFFF;border-radius:6px;padding:12px 16px;display:flex;justify-content:space-between;font-weight:700;%s">'
    '<span>Total adders</span><span>%s</span></div></div></div>') % (
    photo('clamp'), PANEL,
    h2('Materials'),
    dot_list(['{{calculations.numPanels}} × {{project.importedDesignData.moduleTypes}} panels, {{calculations.panelWattage}} W each',
              'Inverters: {{calculations.inverterDisplayDetail}}',
              '{{calculations.actualSystemSizeKw}} kW system']),
    h2('Roof', 8),
    dot_list(['Pitch: {{project.importedDesignData.averageTilt}}°',
              '{{project.importedDesignData.totalSegments}} roof planes · panels cover {{project.importedDesignData.roofCoverage}}% of the roof']),
    h2('Adders', 8), NAVY, NUM, adders_total))

# 04 Storage -----------------------------------------------------------------
pages['04-storage'] = frame('storage', 4, 'Your Energy Storage System', (
    '<div style="display:flex;gap:24px;height:100%%">'
    '<div style="flex:0 0 400px">%s</div>'
    '<div style="flex:1;min-width:0;background:%s;border-radius:6px;padding:22px 26px;box-sizing:border-box;display:flex;flex-direction:column">'
    '%s%s%s'
    '<p style="margin:0;max-width:440px">A battery stores the extra energy your panels make during the day so you can use it in the evening, '
    'during an outage, or whenever your utility charges the most. It keeps your most important circuits running and gets more value from every panel.</p>'
    '<div style="flex:1"></div>'
    '<div style="background:%s;color:#FFFFFF;border-radius:6px;padding:12px 16px;display:flex;justify-content:space-between;font-weight:700">'
    '<span>Storage system price</span><span>Quoted when you add a battery</span></div></div></div>') % (
    photo('battery'), PANEL,
    h2('Battery hardware and capacity'),
    dot_list(['Tesla Powerwall 3, our standard home battery', '13.5 kWh of storage per battery',
              'Battery warranty: 10 years from Tesla']),
    h2('Why add storage?', 10), NAVY))

# 05 Production -----------------------------------------------------------------
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
tile = lambda label, val, accent=False: (
    '<div style="flex:1;background:%s;border-radius:6px;padding:12px 18px">'
    '<div style="font-size:12px;color:%s">%s</div><div style="font-size:30px;font-weight:700;line-height:1.15;color:%s;%s">%s</div></div>') % (
    TEAL if accent else PANEL, '#FFFFFF' if accent else INK, label, '#FFFFFF' if accent else INK, NUM, val)
mtable = ('<div style="display:grid;grid-template-columns:110px repeat(12,1fr);font-size:12px;%s">' % NUM
          + '<div style="background:%s;color:#FFFFFF;font-weight:700;padding:6px 8px">Month</div>' % NAVY
          + ''.join('<div style="background:%s;color:#FFFFFF;font-weight:700;padding:6px 4px;text-align:right">%s</div>' % (NAVY, m) for m in months)
          + '<div style="padding:6px 8px;border-bottom:1px solid %s">Production, kWh</div>' % RULE
          + ''.join('<div style="padding:6px 4px;text-align:right;border-bottom:1px solid %s">{{project.importedDesignData.monthlyProduction[%d]}}</div>' % (RULE, i) for i in range(12))
          + '</div>')
drow = lambda k, v: '<div style="display:flex;justify-content:space-between;gap:12px;padding:9px 0;border-bottom:1px solid %s"><span>%s</span><span style="font-weight:700;text-align:right;%s">%s</span></div>' % (RULE, k, NUM, v)
pages['05-production'] = frame('production', 5, 'Your Solar Production*', (
    '<div style="display:flex;gap:14px">%s%s%s</div>'
    '<div style="margin-top:14px">%s</div>'
    '<div style="margin-top:6px;font-size:12px"><span style="color:%s;font-weight:700">{{calculations.currentOffset}}%%</span> of your yearly electricity use, based on the usage in this proposal</div>'
    '<div style="display:flex;gap:24px;margin-top:14px">'
    '<div style="flex:0 0 290px"><div style="font-size:13px;font-weight:700;margin-bottom:6px">Your design</div>'
    '<div style="position:relative;width:290px;height:290px;background:%s;border-radius:6px;display:flex;align-items:center;justify-content:center;text-align:center">'
    '<span style="font-size:13px;padding:20px">Roof layout pending your final design</span>'
    '<img src="{{design.design_image_1}}" alt="" style="position:absolute;inset:0;width:100%%;height:100%%;object-fit:contain;border-radius:6px"></div></div>'
    '<div style="flex:1;min-width:0">'
    '<div style="background:%s;color:#FFFFFF;font-weight:700;padding:8px 12px;border-radius:6px 6px 0 0">System details</div>'
    '<div style="padding:0 12px">%s%s%s%s</div>'
    '<p style="font-size:11px;color:%s;margin:12px 0 0 0;max-width:440px">*Production is modeled from your Scanifly design using weather station {{project.importedDesignData.weatherStation}}. '
    'Actual output varies with weather and how you use energy.</p></div></div>') % (
    tile('Annual electricity use', '{{customer.annualUsageKwh}} <span style="font-size:15px">kWh</span>'),
    tile('Estimated annual production', '{{calculations.estimatedYearlyProduction}} <span style="font-size:15px">kWh</span>'),
    tile('Annual offset', '{{calculations.currentOffset}}%', True),
    mtable, TEAL, PANEL, NAVY,
    drow('System size', '{{calculations.actualSystemSizeKw}} kW'),
    drow('Annual energy production', '{{calculations.estimatedYearlyProduction}} kWh'),
    drow('Panel model', '{{project.importedDesignData.moduleTypes}}'),
    drow('Number of panels', '{{calculations.numPanels}}'), MUTED))

# 06 Savings -----------------------------------------------------------------
stile = lambda label, val, accent=False: (
    '<div style="background:%s;border-radius:6px;padding:16px 20px;margin-bottom:12px">'
    '<div style="font-size:13px;font-weight:700">%s</div><div style="font-size:40px;font-weight:700;line-height:1.1;color:%s;%s">%s</div></div>') % (
    PANEL, label, TEAL if accent else INK, NUM, val)
pages['06-savings'] = frame('savings', 6, 'Your Solar Savings', (
    '<div style="display:flex;gap:24px;height:100%%">'
    '<div style="flex:0 0 340px;display:flex;flex-direction:column">%s%s%s'
    '<p style="font-size:11px;color:%s;margin:2px 0 0 0">Savings are estimates over 25 years based on your utility\'s current rates, the yearly rate increase used in this proposal, '
    'and your design\'s modeled production. They are not a guarantee of future savings.</p></div>'
    '<div style="flex:1;min-width:0">%s</div></div>') % (
    stile('25-year electricity savings', '${{calculations.total25YearSavings}}', True),
    stile('Estimated payback period', '{{calculations.paybackYear}} <span style="font-size:20px">years</span>'),
    stile('Return on investment', '{{calculations.roiPercent}}%'),
    MUTED, photo('aerial')))

# 07 Price -------------------------------------------------------------------
def prow(label, var, prop, zero='Included', hide_zero=False):
    if hide_zero:
        return ('<div style="--%s:{{%s}};display:none;display:if(style(--%s: 0): none; else: flex);justify-content:space-between;gap:10px;padding:10px 14px;border-bottom:1px solid %s">'
                '<span>%s</span><span style="text-align:right;%s">%s</span></div>') % (prop, var, prop, RULE, label, NUM, '−${{%s}}' % var if 'iscount' in var else '${{%s}}' % var)
    return ('<div style="display:flex;justify-content:space-between;gap:10px;padding:10px 14px;border-bottom:1px solid %s"><span>%s</span><span style="text-align:right;%s">%s</span></div>') % (
        RULE, label, NUM, zero_swap(var, prop, '${{%s}}' % var, zero))
col = lambda head, rows, total_label, total_val: (
    '<div style="flex:1;min-width:0;display:flex;flex-direction:column">'
    '<div style="background:%s;color:#FFFFFF;font-weight:700;padding:10px 14px;border-radius:6px 6px 0 0">%s</div>'
    '<div style="background:%s;flex:1">%s</div>'
    '<div style="background:%s;color:#FFFFFF;font-weight:700;padding:12px 14px;border-radius:0 0 6px 6px;display:flex;justify-content:space-between;gap:10px;%s"><span>%s</span><span>%s</span></div></div>') % (
    NAVY, head, PANEL, rows, TEAL, NUM, total_label, total_val)
inc_rows = ('<div style="--ag-inc:{{calculations.totalIncentivesValue}};padding:10px 14px;font-size:13px">'
            '<div style="display:block;display:if(style(--ag-inc: 0): none; else: block)">{{calculations.selectedIncentivesHtml}}</div>'
            '<div style="display:none;display:if(style(--ag-inc: 0): block; else: none)">No incentives or rebates are applied to this proposal.</div></div>')
pages['07-price'] = frame('price', 7, 'Your Solar Price', (
    '<div style="display:flex;gap:18px;height:520px">%s%s%s</div>'
    '<p style="font-size:11px;color:%s;margin:14px 0 0 0;max-width:640px">Incentives are estimates. Your eligibility for tax credits and rebates depends on your own situation; check with a tax professional.</p>') % (
    col('Cost breakdown',
        prow('Solar system', 'calculations.baseCost', 'ag-p1')
        + prow('Equipment', 'calculations.equipmentCost', 'ag-p2')
        + prow('Adders', 'calculations.addersCost', 'ag-p3', zero='None')
        + prow('Ground mount', 'calculations.groundMountCost', 'ag-p4', hide_zero=True)
        + prow('Discount', 'calculations.appliedDiscountAmount', 'ag-p5', hide_zero=True),
        'Total system price', '${{calculations.grossSystemCost}}'),
    col('Incentives and rebates', inc_rows, 'Total incentives',
        zero_swap('calculations.totalIncentivesValue', 'ag-p6', '${{calculations.totalIncentivesValue}}', 'None')),
    '<div style="flex:1;min-width:0;display:flex;flex-direction:column">'
    '<div style="background:%s;color:#FFFFFF;font-weight:700;padding:10px 14px;border-radius:6px 6px 0 0">Total investment price</div>'
    '<div style="background:%s;flex:1;padding:16px 14px;font-size:13px">What you pay for the system after the incentives applied to this proposal.</div>'
    '<div style="background:%s;color:#FFFFFF;border-radius:0 0 6px 6px;padding:16px 14px"><div style="font-weight:700">Net investment price</div>'
    '<div style="font-size:36px;font-weight:700;line-height:1.1;%s">${{calculations.netSystemCost}}</div></div></div>' % (NAVY, PANEL, TEAL, NUM),
    MUTED))

# 08 Payment options (cash + up to two Climate First Bank loans) ---------------------
def pay_row(k, v, prop=None):
    return ('<div style="display:flex;justify-content:space-between;gap:10px;padding:8px 0;border-bottom:1px solid %s;font-size:13px">'
            '<span>%s</span><span style="font-weight:700;text-align:right;%s">%s</span></div>') % (RULE, k, NUM, v)


def pay_card(n, pre):
    """One payment option column. pre = '' | 'financing2.' | 'financing3.'. Hidden when the option is not cash or loan."""
    v = 'ag-ft%d' % n
    promo = ('<div style="--ag-pm%d:{{%scalculations.loanPromoMonths}};display:none;display:if(style(--ag-pm%d: 0): none; else: block);'
             'background:%s;color:#FFFFFF;border-radius:4px;padding:6px 10px;font-size:12px;font-weight:700;margin-top:10px;text-align:center">'
             'No payments for the first {{%scalculations.loanPromoMonths}} months</div>') % (n, pre, n, TEAL, pre)
    down = zero_swap(pre + 'calculations.upfrontCost', 'ag-up%d' % n, '${{%scalculations.upfrontCost}}' % pre, 'No money down')
    loan = (
        '<div style="display:none;display:if(style(--%s: loan): flex; else: none);flex-direction:column;height:100%%">'
        '<div style="background:#FFFFFF;border-radius:6px;padding:10px 12px;display:flex;align-items:center;gap:10px;min-height:58px;box-sizing:border-box">'
        '<img src="{{media.climate_first_bank_logo}}" alt="Climate First Bank" style="height:34px;width:auto;display:block">'
        '<div style="font-size:12px;line-height:1.3;min-width:0"><div style="font-weight:700">Solar loan</div><div>{{%sproject.loanProviderName}}</div></div></div>'
        '<div style="margin-top:14px;font-size:12px;color:%s">Monthly payment</div>'
        '<div style="font-size:36px;font-weight:900;line-height:1.05;%s">${{%scalculations.monthlyLoanPayment}}<span style="font-size:15px;font-weight:700">/mo</span></div>'
        '%s<div style="margin-top:10px">%s%s%s%s%s</div></div>') % (
        v, pre, MUTED, NUM, pre, promo,
        pay_row('Rate and term', '{{%sproject.loanInterestRate}}%% · {{%sproject.loanTermYears}} years' % (pre, pre)),
        pay_row('Due at signing', down),
        pay_row('Amount financed', '${{%scalculations.loanPrincipal}}' % pre),
        pay_row('Total of payments', '${{%scalculations.totalLoanCost}}' % pre),
        pay_row('Savings over {{%scalculations.analysisYears}} years' % pre, '<span style="color:%s">${{%scalculations.netSavings}}</span>' % (TEAL, pre)))
    cash = (
        '<div style="display:none;display:if(style(--%s: cash): flex; else: none);flex-direction:column;height:100%%">'
        '<div style="background:#FFFFFF;border-radius:6px;padding:10px 12px;min-height:58px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:center">'
        '<div style="font-size:16px;font-weight:700">Pay cash</div><div style="font-size:12px">Own it outright from day one</div></div>'
        '<div style="margin-top:14px;font-size:12px;color:%s">Net price after incentives</div>'
        '<div style="font-size:36px;font-weight:900;line-height:1.05;%s">${{%scalculations.netSystemCost}}</div>'
        '<div style="margin-top:10px">%s%s%s</div></div>') % (
        v, MUTED, NUM, pre,
        pay_row('Due at signing', '${{%scalculations.upfrontCost}}' % pre),
        pay_row('Payback', '{{%scalculations.paybackYear}} years' % pre),
        pay_row('Savings over {{%scalculations.analysisYears}} years' % pre, '<span style="color:%s">${{%scalculations.netSavings}}</span>' % (TEAL, pre)))
    return ('<div style="--%s:{{%scalculations.financingType}};flex:1;min-width:0;display:none;display:if(style(--%s: loan): flex; style(--%s: cash): flex; else: none);flex-direction:column">'
            '<div style="background:%s;color:#FFFFFF;font-weight:700;font-size:13px;letter-spacing:0.06em;padding:8px 16px;border-radius:6px 6px 0 0">OPTION %d</div>'
            '<div style="flex:1;background:%s;border-radius:0 0 6px 6px;padding:14px 16px">%s%s</div></div>') % (
        v, pre, v, v, NAVY, n, PANEL, loan, cash)


pages['08-financing'] = frame('financing', 8, 'Your Payment Options', (
    '<div style="font-size:14px;max-width:820px;margin-bottom:14px">Same system, different ways to pay. Loans are through our lending partner, Climate First Bank. '
    'Pick the option that fits your budget; your Ashgrove Solar rep can walk you through each one.</div>'
    '<div style="display:flex;gap:16px;height:470px">%s%s%s</div>'
    '<p style="font-size:11px;color:%s;margin:12px 0 0 0;max-width:860px">Loan terms come from Climate First Bank and can change until you sign. Savings compare what you would pay your utility with no solar '
    'against your system cost (cash) or all loan payments (loan) over the years shown.</p>') % (
    pay_card(1, ''), pay_card(2, 'financing2.'), pay_card(3, 'financing3.'), MUTED))

# 09 Cumulative cost (needs helper table agCost; built after preset OK) -------
years = [1, 5, 10, 15, 20, 25]
bars = ''
for i, y in enumerate(years):
    bars += ('<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%%">'
             '<div style="display:flex;gap:6px;align-items:flex-end;height:100%%;width:100%%;justify-content:center">'
             '<div style="width:38px;display:flex;flex-direction:column;justify-content:flex-end;height:100%%"><div style="font-size:11px;text-align:center;%s">${{agCost.H%d}}k</div><div style="background:%s;height:0;height:{{agCost.F%d}}%%;border-radius:3px 3px 0 0"></div></div>'
             '<div style="width:38px;display:flex;flex-direction:column;justify-content:flex-end;height:100%%"><div style="font-size:11px;text-align:center;%s">${{agCost.I%d}}k</div><div style="background:%s;height:0;height:{{agCost.G%d}}%%;border-radius:3px 3px 0 0"></div></div></div>'
             '<div style="font-size:12px;margin-top:6px;border-top:1px solid %s;width:100%%;text-align:center;padding-top:4px">Year %d</div></div>') % (
        NUM, i + 2, CORAL, i + 2, NUM, i + 2, TEAL, i + 2, RULE, y)
pages['09-cost-comparison'] = frame('costs', 9, 'Cumulative Cost Comparison', (
    '<div style="font-size:14px">Your total cost over 25 years with solar, compared with doing nothing.</div>'
    '<div style="display:flex;gap:18px;margin:10px 0 0 0;font-size:12px">'
    '<span style="display:flex;align-items:center;gap:6px"><span style="width:12px;height:12px;background:%s;display:inline-block;border-radius:2px"></span>Utility cost (no solar)</span>'
    '<span style="display:flex;align-items:center;gap:6px"><span style="width:12px;height:12px;background:%s;display:inline-block;border-radius:2px"></span>Solar cost</span></div>'
    '<div style="background:%s;border-radius:6px;padding:20px 24px;margin-top:10px;height:440px;box-sizing:border-box;display:flex;gap:10px">%s</div>'
    '<p style="font-size:11px;color:%s;margin:10px 0 0 0;max-width:800px">Utility cost is what you would pay your utility over the years shown with no solar. Solar cost is your net investment price '
    'plus the electric bills you would still pay after going solar. Utility cost grows with the yearly rate increase in this proposal. Solar cost follows the first payment option in this proposal.</p>') % (
    CORAL, TEAL, PANEL, bars, MUTED))

# 10 Equipment (new) -------------------------------------------------------------
def spec(rows):
    return ''.join('<div style="display:flex;justify-content:space-between;gap:10px;padding:4px 0;border-bottom:1px solid %s;font-size:12px"><span style="color:%s">%s</span><span style="font-weight:700;text-align:right;%s">%s</span></div>' % (RULE, MUTED, k, NUM, v) for k, v in rows)


def ecard(title, maker, img, body, warranty):
    return ('<div style="background:%s;border-radius:6px;padding:14px 18px;display:flex;flex-direction:column;min-width:0;overflow:hidden">'
            '<div style="display:flex;justify-content:space-between;align-items:baseline;gap:12px"><div style="font-size:17px;font-weight:700">%s</div>'
            '<div style="font-size:12px;text-align:right">%s</div></div>'
            '<div style="display:flex;gap:14px;margin-top:10px;flex:1;min-height:0">'
            '<div style="flex:0 0 156px;background:#FFFFFF;border-radius:6px;display:flex;align-items:center;justify-content:center;padding:8px;box-sizing:border-box">'
            '<img src="%s" alt="" style="max-width:100%%;max-height:100%%;display:block"></div>'
            '<div style="flex:1;min-width:0;overflow:hidden">%s</div></div>'
            '<div style="font-size:12px;margin-top:10px;padding-top:8px;border-top:1px solid %s"><span style="font-weight:700;color:%s">Manufacturer warranty:</span> %s</div></div>') % (
        PANEL, title, ('Made by <span style="font-weight:700">%s</span>' % maker) if maker else '', img, body, RULE, TEAL, warranty)


tbl = lambda v: '<div style="background:#FFFFFF;border-radius:6px;padding:2px 8px;font-size:12px;margin-bottom:6px">{{%s}}</div>' % v
pages['10-equipment'] = frame('equipment', 10, 'Your Equipment', (
    '<div style="font-size:14px;max-width:820px;margin-bottom:12px">Every major component in your system, who makes it, and the warranty that comes from the manufacturer. '
    'Full manufacturer spec sheets come with your signed contract. Keep this page with your records.</div>'
    '<div style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:14px;height:560px">%s%s%s%s</div>') % (
    ecard('Solar panels', None, EQUIP['panel'],
          '<div style="font-size:14px;font-weight:700;margin-bottom:4px">{{project.importedDesignData.moduleTypes}}</div>'
          + spec([('Panels', '{{calculations.numPanels}}'), ('Power per panel', '{{calculations.panelWattage}} W'),
                  ('System size', '{{calculations.actualSystemSizeKw}} kW'), ('Frame', 'Black anodized aluminum')]),
          '25-year product and 25-year performance warranty'),
    ecard('Inverters', 'Enphase Energy', EQUIP['micro'],
          tbl('calculations.selectedInverterOptimizersHtml')
          + spec([('Peak output', '300 VA'), ('CEC efficiency', '97%'), ('Enclosure', 'IP67, outdoor rated')]),
          '25-year limited warranty'),
    ecard('Racking and other equipment', 'IronRidge (racking)', EQUIP['rail'],
          tbl('calculations.selectedBosItemsHtml')
          + spec([('Rails', 'XR100, 6000-series aluminum'), ('Listing', 'UL 2703 bonding and grounding')]),
          '25-year limited warranty on IronRidge XR rails'),
    ecard('Battery storage', 'Tesla', EQUIP['battery'],
          '<div style="font-size:14px;font-weight:700;margin-bottom:4px">Tesla Powerwall 3</div>'
          + spec([('Usable energy', '13.5 kWh'), ('Continuous output', '11.5 kW'), ('Solar inverter', 'Built in'),
                  ('Install', 'Indoor or outdoor'), ('Included', 'When you add storage')]),
          '10-year limited warranty')))

# 11 Warranties -----------------------------------------------------------------
wrow = lambda k, v: '<div style="display:flex;justify-content:space-between;gap:12px;padding:9px 0;border-bottom:1px solid %s"><span>%s</span><span style="font-weight:700;text-align:right">%s</span></div>' % (RULE, k, v)
pages['11-warranties'] = frame('warranties', 11, 'Warranties', (
    '<div style="display:flex;gap:24px;height:100%%">'
    '<div style="flex:0 0 380px">%s</div>'
    '<div style="flex:1;min-width:0;background:%s;border-radius:6px;padding:22px 26px;box-sizing:border-box">'
    '%s%s%s%s%s%s%s%s'
    '<p style="font-size:12px;margin:16px 0 0 0;max-width:460px">Product warranties come from each manufacturer and cover the equipment installed on this proposal (see Your Equipment). '
    'Workmanship and roof leak warranties come from Ashgrove Solar. Questions? Ask your Ashgrove Solar rep.</p></div></div>') % (
    ('<div style="height:100%%;background:%s;border-radius:6px;padding:14px;box-sizing:border-box">'
     '<div style="height:100%%;border:2px solid %s;border-radius:4px;box-sizing:border-box;padding:28px 26px;color:#FFFFFF;display:flex;flex-direction:column;align-items:center;text-align:center">'
     '%s<div style="height:1px;width:80px;background:%s;margin:26px 0 22px 0"></div>'
     '<div style="font-size:12px;letter-spacing:0.12em;color:%s;font-weight:700">CERTIFICATE OF</div>'
     '<div style="font-size:30px;font-weight:900;line-height:1.1;margin-top:6px">WORKMANSHIP<br>WARRANTY</div>'
     '<div style="font-size:13px;margin-top:22px">Issued to</div><div style="font-size:17px;font-weight:700">{{customer.name}}</div>'
     '<div style="font-size:12px;margin-top:4px">{{customer.address}}</div>'
     '<div style="flex:1"></div>'
     '<div style="width:96px;height:96px;border-radius:48px;background:%s;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1">'
     '<div style="font-size:36px;font-weight:900">10</div><div style="font-size:11px;font-weight:700;letter-spacing:0.08em;margin-top:2px">YEARS</div></div></div></div>') % (
     NAVY, TEAL_L, logo(True), TEAL_L, TEAL_L, TEAL), PANEL,
    h2('Product warranty'), wrow('Solar panels', '25 years'), wrow('Inverters', '25 years · Enphase IQ8'),
    wrow('Battery', '10 years · Tesla Powerwall 3'),
    h2('Workmanship warranty', 16), wrow('Ashgrove Solar installation', '10 years'),
    h2('Roof leak warranty', 16), wrow('Roof penetrations from your install', '5 years')))


# 12 Portal and app ---------------------------------------------------------------
def phone(inner, offset=0):
    return ('<div style="flex:0 0 196px;height:400px;margin-top:%dpx;background:%s;border-radius:30px;padding:9px;box-sizing:border-box">'
            '<div style="height:100%%;background:#FFFFFF;border-radius:22px;overflow:hidden;display:flex;flex-direction:column;font-size:11px">'
            '<div style="background:%s;color:#FFFFFF;padding:16px 14px 12px 14px"><div style="font-size:9px;letter-spacing:0.08em;color:%s;font-weight:700">ASHGROVE SOLAR</div>%s</div>'
            '<div style="padding:12px 14px;flex:1">%s</div></div></div>') % (offset, NAVY, TEAL, '#D9F2F0', inner[0], inner[1])


step = lambda t, state: ('<div style="display:flex;align-items:center;gap:8px;padding:6px 0;border-bottom:1px solid %s">'
                         '<span style="flex:0 0 14px;width:14px;height:14px;border-radius:7px;box-sizing:border-box;%s"></span><span style="%s">%s</span></div>') % (
    RULE, {'done': 'background:%s' % TEAL, 'now': 'border:3px solid %s' % TEAL, 'next': 'border:2px solid %s' % RULE}[state],
    'font-weight:700' if state == 'now' else '', t)
bars_h = [38, 52, 61, 74, 88, 96, 92, 84, 70, 55, 41, 34]
app_bars = ''.join('<div style="flex:1;background:%s;height:%d%%;border-radius:2px 2px 0 0"></div>' % (TEAL if i == 5 else '#9FD9D5', v) for i, v in enumerate(bars_h))
PHONES = ('<div style="display:flex;gap:18px;justify-content:center;height:430px">%s%s</div>') % (
    phone(('<div style="font-size:15px;font-weight:700;margin-top:4px">Your project</div>',
           '<div style="font-size:10px;color:%s;font-weight:700;letter-spacing:0.06em;margin-bottom:4px">STEP 4 OF 6</div>' % MUTED
           + step('Site survey', 'done') + step('Design approved', 'done') + step('Permit submitted', 'done')
           + step('Permit approved', 'now') + step('Installation', 'next') + step('Utility approval', 'next')
           + '<div style="margin-top:12px;background:%s;border-radius:8px;padding:9px 10px"><div style="font-weight:700">Next up</div><div>We will call to schedule your install day.</div></div>' % PANEL)),
    phone(('<div style="font-size:15px;font-weight:700;margin-top:4px">Energy</div>',
           '<div style="color:%s">Made today</div><div style="font-size:26px;font-weight:900;line-height:1.1;%s">28.4 <span style="font-size:13px">kWh</span></div>' % (MUTED, NUM)
           + '<div style="display:flex;gap:3px;align-items:flex-end;height:110px;margin-top:12px;border-bottom:1px solid %s">%s</div>' % (RULE, app_bars)
           + '<div style="display:flex;justify-content:space-between;color:%s;font-size:9px;margin-top:3px"><span>6 AM</span><span>NOON</span><span>6 PM</span></div>' % MUTED
           + '<div style="display:flex;gap:8px;margin-top:12px"><div style="flex:1;background:%s;border-radius:8px;padding:8px"><div style="color:%s">This month</div><div style="font-weight:700;font-size:13px">612 kWh</div></div>'
             '<div style="flex:1;background:%s;border-radius:8px;padding:8px"><div style="color:%s">Saved</div><div style="font-weight:700;font-size:13px">$96</div></div></div>' % (PANEL, MUTED, PANEL, MUTED)), 30))
feat = lambda t, d: '<div style="margin-bottom:14px"><div style="font-size:16px;font-weight:700">%s</div><div style="max-width:400px">%s</div></div>' % (t, d)
pages['12-portal'] = frame('portal', 12, 'Your Solar Portal and App', (
    '<div style="display:flex;gap:28px;height:100%%">'
    '<div style="flex:0 0 420px;display:flex;flex-direction:column;gap:12px">'
    '<div style="background:%s;color:#FFFFFF;font-weight:700;font-size:20px;border-radius:30px;padding:12px 22px;text-align:center;letter-spacing:0.03em">APP.ASHGROVESOLAR.COM</div>'
    '<div style="display:flex;gap:10px">%s%s</div>%s</div>'
    '<div style="flex:1;min-width:0;padding-top:4px">%s%s%s%s%s</div></div>') % (
    TEAL, store_btn('Download on the', 'App Store'), store_btn('GET IT ON', 'Google Play'), PHONES,
    feat('Project tracking', 'See where your install stands, what is done, and what comes next.'),
    feat('Energy monitoring', 'After your system is on, the same app shows your production and use.'),
    feat('Referrals', 'Refer a friend or family member who goes solar with us and get a thank-you from Ashgrove Solar.'),
    feat('Customer support', 'Reach our support team in the app, find your contacts and documents, and open a ticket.'),
    feat('Add-on shop', 'Add batteries, EV chargers, and other upgrades when you are ready.')))

# 13 Care plan ---------------------------------------------------------------------
bcard = lambda t, d: '<div style="flex:1;min-width:0;background:%s;border-radius:6px;padding:18px 20px"><div style="font-size:16px;font-weight:700;margin-bottom:6px">%s</div><div style="font-size:13px">%s</div></div>' % (PANEL, t, d)
pages['13-care-plan'] = frame('care', 13, 'Save More, Worry Less with the Ashgrove Care Plan', (
    '<div style="display:flex;gap:24px;align-items:stretch">'
    '<div style="flex:0 0 250px;background:%s;border-radius:6px;padding:22px;color:#FFFFFF;display:flex;flex-direction:column;justify-content:center">'
    '<div style="font-size:13px;font-weight:700;color:%s;letter-spacing:0.06em">ASHGROVE</div><div style="font-size:34px;font-weight:900;line-height:1">CARE PLAN</div></div>'
    '<div style="flex:1;min-width:0;background:%s;border-radius:6px;padding:20px 24px">'
    '<p style="margin:0 0 14px 0;max-width:560px">The Ashgrove Care Plan keeps your system in top shape for less: discounted labor, lower repair costs, and priority service. '
    'Protect your solar investment and skip the hassle of finding someone when something needs attention.</p>'
    '<div style="display:inline-block;background:%s;color:#FFFFFF;font-weight:700;border-radius:24px;padding:10px 22px">Sign up today</div></div></div>'
    '%s<div style="display:flex;gap:16px">%s%s%s</div>') % (
    NAVY, TEAL_L, PANEL, TEAL, h2('Key benefits', 22),
    bcard('Open to every homeowner', 'Whether you are a longtime customer, new to solar, or your installer no longer supports your system.'),
    bcard('Labor protection upgrade', 'Coverage for service on your Ashgrove-installed equipment, including smart panels and EV chargers.'),
    bcard('Full service support', 'Help with communication, firmware, and other system issues so everything keeps running smoothly.')))

# 14 Tier levels ------------------------------------------------------------------
def tier(name, sub, fee, rate, save, std):
    return ('<div style="display:flex;align-items:center;gap:24px;background:%s;border-radius:6px;padding:18px 24px">'
            '<div style="flex:1;min-width:0"><div style="font-size:19px;font-weight:700">%s</div><div style="font-size:13px;margin-bottom:6px">%s</div>'
            '<div style="font-size:13px;%s">%s annual fee · %s service rate for up to 4 hours on site</div></div>'
            '<div style="flex:0 0 260px;text-align:center"><div style="display:inline-block;background:%s;color:#FFFFFF;font-weight:700;font-size:17px;border-radius:24px;padding:8px 18px">%s</div>'
            '<div style="font-size:12px;margin-top:6px">Standard service rate: %s</div></div></div>') % (
        PANEL, name, sub, NUM, fee, rate, TEAL, save, std)


pages['14-tiers'] = frame('tiers', 14, 'Ashgrove Care Plan Tier Levels', (
    '<div style="display:flex;flex-direction:column;gap:14px">%s%s%s</div>'
    '<p style="font-size:11px;color:%s;margin:14px 0 0 0">Plan fees and service rates shown are sample values for this demo.</p>') % (
    tier('Tier 1: Solar only', 'Solar panels only', '$300', '$75', '$95 saved at the first visit', '$470'),
    tier('Tier 2: Solar and storage', 'Up to 3 batteries', '$500', '$100', '$70 saved at the first visit', '$670'),
    tier('Tier 3: Large solar and storage', '4 or more batteries, or a 320 A meter base', '$650', '$125', '$440 saved by the second visit', '$1,340 for 2 visits'),
    MUTED))

for name, html in pages.items():
    with open(os.path.join(OUT, name + '.html'), 'w') as f:
        f.write(html)
print('\n'.join(sorted(pages)))
