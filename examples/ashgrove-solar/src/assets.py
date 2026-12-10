"""Image assets for the Ashgrove pages.

Equipment images are spec-sheet style vector drawings (no maker logos), embedded as
SVG data URIs. Install photos are compressed JPEG data URIs from the Halcyon demo set.
"""
import base64
import io
import os
import urllib.parse

INK = '#1B2430'
DIM = '#55606B'
FONT = 'Lato,Arial,Helvetica,sans-serif'

PHOTO_DIR = os.path.join(os.path.dirname(__file__), '..', 'photos')
SVG_DIR = os.path.join(os.path.dirname(__file__), '..', 'assets')
os.makedirs(SVG_DIR, exist_ok=True)


def _svg_uri(name, svg):
    with open(os.path.join(SVG_DIR, name + '.svg'), 'w') as f:
        f.write(svg)
    return 'data:image/svg+xml;base64,' + base64.b64encode(svg.encode()).decode()


def _dim_h(x1, x2, y, label):
    """Horizontal dimension line with end ticks and a centered label."""
    m = (x1 + x2) / 2
    return ('<g stroke="%s" stroke-width="1" fill="none">'
            '<line x1="%s" y1="%s" x2="%s" y2="%s"/><line x1="%s" y1="%s" x2="%s" y2="%s"/><line x1="%s" y1="%s" x2="%s" y2="%s"/>'
            '<path d="M%s %s l6 -3 v6 z M%s %s l-6 -3 v6 z" fill="%s" stroke="none"/></g>'
            '<rect x="%s" y="%s" width="%s" height="14" fill="#FFFFFF"/>'
            '<text x="%s" y="%s" font-family="%s" font-size="11" fill="%s" text-anchor="middle">%s</text>') % (
        DIM, x1, y, x2, y, x1, y - 5, x1, y + 5, x2, y - 5, x2, y + 5, x1, y, x2, y, DIM,
        m - len(label) * 3.3, y - 7, len(label) * 6.6, m, y + 4, FONT, DIM, label)


def _dim_v(x, y1, y2, label):
    m = (y1 + y2) / 2
    return ('<g stroke="%s" stroke-width="1" fill="none">'
            '<line x1="%s" y1="%s" x2="%s" y2="%s"/><line x1="%s" y1="%s" x2="%s" y2="%s"/><line x1="%s" y1="%s" x2="%s" y2="%s"/>'
            '<path d="M%s %s l-3 6 h6 z M%s %s l-3 -6 h6 z" fill="%s" stroke="none"/></g>'
            '<g transform="translate(%s %s) rotate(-90)"><rect x="%s" y="-7" width="%s" height="14" fill="#FFFFFF"/>'
            '<text x="0" y="4" font-family="%s" font-size="11" fill="%s" text-anchor="middle">%s</text></g>') % (
        DIM, x, y1, x, y2, x - 5, y1, x + 5, y1, x - 5, y2, x + 5, y2, x, y1, x, y2, DIM,
        x, m, -len(label) * 3.3, len(label) * 6.6, FONT, DIM, label)


def _cap(x, y, t):
    return '<text x="%s" y="%s" font-family="%s" font-size="10" letter-spacing="1" fill="%s" text-anchor="middle">%s</text>' % (x, y, FONT, DIM, t)


def _wrap(w, h, body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">'
            '<rect width="%d" height="%d" fill="#FFFFFF"/>%s</svg>') % (w, h, w, h, w, h, body)


# ---------------------------------------------------------------- solar panel
def panel_svg():
    x0, y0, w, h = 70, 26, 150, 250
    cells = []
    cols, rows = 6, 20
    cw, ch = (w - 12) / cols, (h - 12) / rows
    for c in range(cols):
        for r in range(rows):
            cells.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="1" fill="url(#cell)"/>' % (
                x0 + 6 + c * cw + 0.8, y0 + 6 + r * ch + (3 if r >= rows / 2 else 0) - (1.5 if r >= rows / 2 else 0) + 0.6, cw - 1.6, ch - 1.8))
    body = (
        '<defs><linearGradient id="cell" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2B3442"/><stop offset="1" stop-color="#121821"/></linearGradient>'
        '<linearGradient id="sheen" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.16"/><stop offset="0.45" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient></defs>'
        '<rect x="%d" y="%d" width="%d" height="%d" rx="3" fill="#0B0F15"/>' % (x0, y0, w, h)
        + ''.join(cells)
        + '<rect x="%d" y="%d" width="%d" height="%d" rx="3" fill="url(#sheen)"/>' % (x0, y0, w, h)
        # side profile
        + '<rect x="262" y="%d" width="9" height="%d" rx="1.5" fill="#1D2530"/><rect x="263.5" y="%d" width="2" height="%d" fill="#4A5563"/>' % (y0, h, y0 + 2, h - 4)
        + '<rect x="271" y="%d" width="6" height="12" fill="#3A4452"/>' % (y0 + 100)
        + _dim_v(46, y0, y0 + h, 'LENGTH') + _dim_h(x0, x0 + w, y0 + h + 22, 'WIDTH')
        + _cap(x0 + w / 2, 330, 'FRONT') + _cap(268, 330, 'SIDE'))
    return _wrap(320, 340, body)


# ----------------------------------------------------------- microinverter
def micro_svg():
    body = (
        '<defs><linearGradient id="mb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4B5461"/><stop offset="1" stop-color="#262C35"/></linearGradient></defs>'
        # mounting flange
        '<rect x="62" y="70" width="196" height="22" rx="4" fill="#9AA3AD"/><circle cx="76" cy="81" r="5" fill="#FFFFFF"/><circle cx="244" cy="81" r="5" fill="#FFFFFF"/>'
        # body
        '<rect x="86" y="86" width="148" height="128" rx="10" fill="url(#mb)"/>'
        + ''.join('<rect x="98" y="%d" width="124" height="4" rx="2" fill="#5B6573"/>' % (100 + i * 12) for i in range(9))
        + '<rect x="140" y="196" width="40" height="8" rx="3" fill="#1A1F26"/>'
        # DC leads
        '<path d="M110 214 C110 240 84 246 70 262" stroke="#14181E" stroke-width="5" fill="none" stroke-linecap="round"/>'
        '<path d="M126 214 C126 246 106 256 100 272" stroke="#14181E" stroke-width="5" fill="none" stroke-linecap="round"/>'
        '<rect x="58" y="258" width="20" height="12" rx="3" fill="#2A3038" transform="rotate(-40 68 264)"/>'
        '<rect x="90" y="268" width="20" height="12" rx="3" fill="#2A3038" transform="rotate(-20 100 274)"/>'
        # AC connector
        '<path d="M206 214 C206 240 232 250 246 262" stroke="#14181E" stroke-width="6" fill="none" stroke-linecap="round"/>'
        '<rect x="238" y="256" width="30" height="18" rx="5" fill="#2A3038" transform="rotate(30 253 265)"/>'
        + _dim_h(86, 234, 46, '212 mm') + _dim_v(282, 86, 214, '175 mm')
        + _cap(160, 312, 'FRONT · 30.2 MM DEEP'))
    return _wrap(320, 330, body)


# ----------------------------------------------------------------- racking
def rail_svg():
    # XR-style rail profile (rounded top chamber over a slotted base)
    prof = ('<path d="M110 70 C110 40 210 40 210 70 L210 150 L232 150 L232 166 L196 166 L196 158 L124 158 L124 166 L88 166 L88 150 L110 150 Z" '
            'fill="#C3CAD1" stroke="#7A8590" stroke-width="2"/>'
            '<path d="M128 78 C128 60 192 60 192 78 L192 136 L128 136 Z" fill="#FFFFFF" stroke="#7A8590" stroke-width="1.5"/>'
            '<rect x="150" y="136" width="20" height="22" fill="#FFFFFF" stroke="#7A8590" stroke-width="1.5"/>')
    rail = ('<polygon points="30,250 290,214 300,222 40,258" fill="#D3D9DF" stroke="#7A8590" stroke-width="1.5"/>'
            '<polygon points="40,258 300,222 300,234 40,270" fill="#AEB7C0" stroke="#7A8590" stroke-width="1.5"/>'
            # L-feet
            '<path d="M92 262 l0 26 l22 0 l0 -6 l-14 0 l0 -22 z" fill="#8E99A4"/>'
            '<path d="M222 244 l0 26 l22 0 l0 -6 l-14 0 l0 -22 z" fill="#8E99A4"/>'
            '<line x1="20" y1="300" x2="300" y2="300" stroke="#C9D1D8" stroke-width="2"/>')
    body = prof + _dim_h(88, 232, 186, 'PROFILE') + rail + _cap(160, 322, 'RAIL ON L-FEET')
    return _wrap(320, 334, body)


# ----------------------------------------------------------------- battery
def battery_svg():
    body = (
        '<defs><linearGradient id="bf" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#E9EDF0"/></linearGradient></defs>'
        '<ellipse cx="140" cy="306" rx="78" ry="6" fill="#DDE2E6"/>'
        '<rect x="80" y="34" width="120" height="268" rx="12" fill="url(#bf)" stroke="#B9C2CA" stroke-width="2"/>'
        '<rect x="134" y="60" width="12" height="2.5" rx="1.2" fill="#9AA3AD"/>'
        '<rect x="90" y="44" width="100" height="248" rx="8" fill="none" stroke="#EEF1F3" stroke-width="1.5"/>'
        # side profile
        '<rect x="232" y="34" width="22" height="268" rx="6" fill="#F3F5F7" stroke="#B9C2CA" stroke-width="2"/>'
        + _dim_v(56, 34, 302, '1,099 mm') + _dim_h(80, 200, 18, '609 mm')
        + '<text x="243" y="24" font-family="%s" font-size="11" fill="%s" text-anchor="middle">193 mm</text>' % (FONT, DIM)
        + _cap(140, 328, 'FRONT') + _cap(243, 328, 'SIDE'))
    return _wrap(290, 340, body)


EQUIP = {
    'panel': _svg_uri('panel', panel_svg()),
    'micro': _svg_uri('micro', micro_svg()),
    'rail': _svg_uri('rail', rail_svg()),
    'battery': _svg_uri('battery', battery_svg()),
}


# ------------------------------------------------------------------ photos
def _photo(name, width, quality=70):
    from PIL import Image
    im = Image.open(os.path.join(PHOTO_DIR, name)).convert('RGB')
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'JPEG', quality=quality, optimize=True, progressive=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()


PHOTOS = {
    'cover': _photo('1-cover-home.jpg', 1000, 74),
    'crew': _photo('2-crew-roof.jpg', 1100, 72),
    'clamp': _photo('3-clamp-closeup.jpg', 640, 74),
    'battery': _photo('4-battery-garage.jpg', 640, 74),
    'aerial': _photo('5-aerial.jpg', 900, 72),
    'farmhouse': _photo('6-farmhouse.jpg', 760, 72),
}
