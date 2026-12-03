#!/usr/bin/env python3
"""Lint Scanifly Proposal Tool page HTML for renderer breakers, readability
problems, and generic AI-design tells.

Usage:
  python3 scripts/lint_page.py page.html [more.html ...]
      [--brand-file proposal-brand.md] [--palette "#123456,#abcdef"]
      [--fonts "Brand Sans,Brand Serif"] [--json]

Exit code 1 when any P0 or P1 finding is present, else 0.

Adapted in spirit from Impeccable's design detector by Paul Bakaus
(github.com/pbakaus/impeccable, Apache-2.0). Rewritten for paginated proposal
HTML pasted into the Scanifly Template Builder. Standard library only.
"""

import argparse
import colorsys
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

SEVERITY_ORDER = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}

OVERUSED_FONTS = {
    "inter", "roboto", "poppins", "montserrat", "open sans", "lato", "raleway",
    "space grotesk", "plus jakarta sans", "dm sans", "outfit", "playfair display",
    "fraunces", "geist", "nunito",
}
GENERIC_FAMILIES = {"sans-serif", "serif", "monospace", "system-ui", "-apple-system",
                    "blinkmacsystemfont", "helvetica", "arial", "segoe ui", "inherit"}

CLICHES = [
    "solar journey", "your journey", "harness the power", "power of the sun", "unlock",
    "brighter tomorrow", "brighter future", "invest in your future", "go green",
    "say goodbye to", "welcome to the", "solar family", "smarter way to power",
    "seamless", "cutting-edge", "cutting edge", "state-of-the-art", "world-class",
    "revolutionary", "empower", "elevate", "supercharge", "game-changing",
    "next-generation", "hassle-free", "peace of mind", "energy independence",
]
BANNED_CLAIMS = ["free solar", "eliminate your", "government program", "guaranteed savings",
                 "limited time", "act now", "spots left", "offer expires"]
STOCK_HOSTS = ["unsplash", "shutterstock", "pexels", "istockphoto", "gettyimages",
               "adobestock", "stock.adobe", "freepik", "pixabay"]

MONEY_WORDS = re.compile(r"(cost|price|savings|saving|payment|amount|bill|incentive|value|due|"
                         r"principal|credit|rebate|total|npv|outlay)", re.I)
ENERGY_WORDS = re.compile(r"(kwh|production|usage|consumption|generation)", re.I)
SIZE_WORDS = re.compile(r"(sizekw|systemsize|kwdc|_kw$|kw$)", re.I)
PERCENT_WORDS = re.compile(r"(offset|percent|pct|rate|escalat|inflation)", re.I)
NOT_MEASURE = re.compile(r"(count|qty|quantity|segments|number|modules|panels|years|html|name|"
                         r"type|mode|label|image|url|text|date|term)", re.I)
TOKEN = re.compile(r"\{\{\s*([^}]+?)\s*\}\}")
HEX = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐⭕✅✔✖"
                   "✨✳✴❇‼⁉™ℹ←-⇿⌀-⏿]")
SECTION_NUM = re.compile(r"^\s*0[1-9]\s*(/|\.|—|-|:)?\s*$")

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
        "source", "track", "wbr"}


def parse_style(text):
    out = {}
    for part in (text or "").split(";"):
        if ":" in part:
            k, v = part.split(":", 1)
            out[k.strip().lower()] = v.strip()
    return out


def hex_to_rgb(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def named_or_hex(value):
    if not value:
        return None
    v = value.strip().lower()
    if v in ("white", "#fff", "#ffffff"):
        return "#ffffff"
    if v in ("black", "#000", "#000000"):
        return "#000000"
    m = HEX.search(v)
    if m and not v.startswith(("linear-gradient", "radial-gradient", "conic-gradient", "url(")):
        return m.group(0).lower()
    m = re.match(r"rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*([\d.]+))?\)", v)
    if m:
        if m.group(4) is not None and float(m.group(4)) < 0.95:
            return None  # translucent: can't judge without compositing
        return "#%02x%02x%02x" % tuple(int(m.group(i)) for i in (1, 2, 3))
    return None


def luminance(h):
    def ch(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = hex_to_rgb(h)
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def saturation(h):
    r, g, b = hex_to_rgb(h)
    _, light, sat = colorsys.rgb_to_hls(r, g, b)
    return sat if 0.06 < light < 0.97 else 0.0


def is_neutral(h):
    r, g, b = hex_to_rgb(h)
    return max(r, g, b) - min(r, g, b) < 0.11  # low chroma: grays and tinted grays


def to_px(value, parent_px):
    if not value:
        return None
    v = value.strip().lower()
    m = re.match(r"([\d.]+)\s*(px|pt|em|rem|%)?", v)
    if not m:
        return None
    n = float(m.group(1))
    unit = m.group(2) or "px"
    return {"px": n, "pt": n * 1.333, "em": n * parent_px, "rem": n * 16,
            "%": n / 100 * parent_px}[unit]


def first_family(value):
    fam = value.split(",")[0].strip().strip("'\"").lower()
    return fam


class Linter(HTMLParser):
    def __init__(self, palette, brand_fonts):
        super().__init__(convert_charrefs=True)
        self.palette = {p.lower() for p in palette}
        self.brand_fonts = {f.lower() for f in brand_fonts}
        self.stack = []  # dicts: tag, style, color, bg, size, weight
        self.findings = []
        self.text_chunks = []
        self.colors_used = {}
        self.signatures = {}
        self.tracked_labels = 0
        self.section_nums = 0
        self.css_tokens = 0
        self.raw = []
        self.never_words = []
        self.flagged_contrast = set()

    # ----- helpers
    def add(self, sev, rule, msg, sample=""):
        self.findings.append({"severity": sev, "rule": rule, "message": msg,
                              "sample": sample[:90]})

    def current(self, key, default=None):
        for el in reversed(self.stack):
            if el.get(key) is not None:
                return el[key]
        return default

    # ----- parser hooks
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        style_text = a.get("style", "") or ""
        st = parse_style(style_text)
        parent_px = self.current("size", 16.0)

        if tag == "svg":
            self.add("P0", "svg-stripped", "Inline <svg> renders blank in the Scanifly renderer. Use styled divs or a Media Library PNG.")
        if tag == "style":
            self.add("P1", "style-block", "<style> blocks are ignored by the Template Builder. Move rules into inline style attributes.")
        if tag == "script":
            self.add("P1", "script", "<script> in page HTML. Template pages should be static markup.")
        if tag == "link" or "@import" in style_text:
            self.add("P1", "external-css", "<link> or @import is removed at render. Custom web fonts can't load; use a font the Proposal Tool loads or the brand fallback.")
        if tag == "iframe":
            self.add("P1", "iframe", "<iframe> is removed at render (including 3D embeds). Link to the 3D view instead.")
        if tag == "img":
            src = (a.get("src") or "").lower()
            if any(h in src for h in STOCK_HOSTS):
                self.add("P2", "stock-photo", "Stock photo host. Prefer the Scanifly design image or the company's own photos.", src)
            if src.startswith("http") and "{{" not in src and "media" not in src:
                self.add("P3", "hotlinked-image", "Hard-coded image URL. Use a Media Library token so it survives export.", src)
            if "?" in src and ("token" in src or "signature" in src or "x-amz" in src):
                self.add("P0", "signed-url", "Image URL looks signed or temporary. It will expire; use a Media Library token.")

        # inline token in style attributes
        seen_props = set()
        for decl in style_text.split(";"):
            if ":" not in decl:
                continue
            prop, val = (x.strip().lower() for x in decl.split(":", 1))
            if TOKEN.search(val) and not prop.startswith("--"):
                if prop not in seen_props:
                    self.add("P1", "css-token-no-default", f"{prop} uses a token with no safe value before it. An unresolved token breaks the rule; write {prop}:0;{prop}:{{{{token}}}}.", val)
                else:
                    self.css_tokens += 1
            seen_props.add(prop)

        size = to_px(st.get("font-size"), parent_px)
        color = named_or_hex(st.get("color"))
        bg = named_or_hex(st.get("background-color") or st.get("background"))
        weight = st.get("font-weight")

        for k, v in st.items():
            for h in HEX.findall(v):
                self.colors_used[h.lower()] = self.colors_used.get(h.lower(), 0) + 1

        if "font-family" in st:
            fam = first_family(st["font-family"])
            if fam in OVERUSED_FONTS and fam not in self.brand_fonts:
                self.add("P3", "overused-font", f"'{fam}' is a default AI font. Fine if it's the brand font; otherwise choose a face with a reason.")

        bc = st.get("background-clip", "") + st.get("-webkit-background-clip", "")
        if "text" in bc:
            self.add("P1", "gradient-text", "Gradient or image-clipped text. Use weight and size for emphasis.")
        if "backdrop-filter" in st:
            self.add("P2", "glass", "backdrop-filter glass effect as decoration. Also unreliable in PDF.")
        bs = st.get("box-shadow", "")
        if bs:
            if re.search(r"(^|,)\s*0(px)?\s+0(px)?\s+\d", bs) and re.search(r"#|rgb", bs) and "inset" not in bs:
                self.add("P2", "glow", "Zero-offset colored shadow (a glow halo). Drop it, or use a real offset shadow.", bs)
            if re.search(r"(^|,)\s*-?\d+px\s+-?\d+px\s+0(px)?\s", bs + " ") and not re.search(r"(^|,)\s*0(px)?\s+0(px)?\s+0", bs):
                self.add("P3", "hard-offset-shadow", "Hard offset shadow. Only if the brand is genuinely that style.", bs)
        ts = st.get("text-shadow", "")
        if ts and re.search(r"0(px)?\s+0(px)?\s+\d", ts):
            self.add("P2", "text-glow", "Glowing text shadow.", ts)
        bgv = (st.get("background") or "") + (st.get("background-image") or "")
        if "radial-gradient" in bgv and "conic" not in bgv:
            self.add("P3", "radial-glow", "Radial gradient background. Often a decorative glow; check it carries meaning.")
        if "repeating-linear-gradient" in bgv:
            self.add("P3", "stripes", "Decorative stripes or grid background. Only behind a real drawing or design image.")
        if re.search(r"(violet|purple|#8b5cf6|#7c3aed|#a855f7|#6d28d9|#9333ea)", bgv, re.I) and "gradient" in bgv:
            self.add("P2", "ai-gradient", "Purple or violet gradient, a classic AI palette tell.")

        # side-tab: one thick side border on a rounded box
        radius = to_px(st.get("border-radius", "0").split()[0], parent_px) or 0
        for side in ("left", "right", "top"):
            bw = st.get(f"border-{side}") or st.get(f"border-{side}-width")
            if bw and radius >= 4 and "border" not in st:
                w = re.search(r"(\d+(?:\.\d+)?)px", bw)
                if w and float(w.group(1)) >= 2:
                    self.add("P2", "side-tab", f"Thick border-{side} on a rounded box (the side-tab). Use a full border, a tint, or nothing.")
                    break

        if st.get("text-align") == "justify":
            self.add("P3", "justified", "Justified text creates rivers. Left-align body copy.")

        lh = st.get("line-height")
        lh_val = float(lh) if lh and re.fullmatch(r"[\d.]+", lh) else None

        ls = st.get("letter-spacing", "")
        m = re.match(r"(-?[\d.]+)\s*(em|px)?", ls)
        if m and ls:
            em = float(m.group(1)) / (size or parent_px) if (m.group(2) == "px") else float(m.group(1))
            if em < -0.04:
                self.add("P3", "crushed-tracking", f"letter-spacing {ls} is tighter than -0.04em.")
            if em >= 0.08 and st.get("text-transform") == "uppercase":
                self.tracked_labels += 1

        # repeated card signature
        if radius >= 4 and (bs or "border" in st) and (bg or st.get("background")):
            sig = (st.get("border-radius"), bs, st.get("border"), st.get("padding"))
            self.signatures[sig] = self.signatures.get(sig, 0) + 1

        el = {"tag": tag, "style": st, "color": color, "bg": bg, "size": size,
              "weight": weight, "lh": lh_val, "upper": st.get("text-transform") == "uppercase"}
        if tag in VOID:
            return
        self.stack.append(el)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i]["tag"] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        self.raw.append(data)
        text = data.strip()
        if not text:
            return
        self.text_chunks.append(text)
        size = self.current("size", 16.0)
        color = self.current("color")
        bg = self.current("bg", "#ffffff")
        weight = self.current("weight") or "400"
        bold = weight in ("bold", "bolder") or (weight.isdigit() and int(weight) >= 600)

        vis = TOKEN.sub("000,000", text)  # tokens render as short numbers
        if size is not None and len(vis) > 2:
            if size < 10:
                self.add("P1", "tiny-text", f"{size:.1f}px text. Nothing under 10px, even legal footnotes.", text)
            elif size < 11 and len(vis) > 40:
                self.add("P2", "small-text", f"{size:.1f}px body-length text. Small text and captions need 11px or more.", text)

        if color and bg:
            ratio = contrast(color, bg)
            large = size >= 24 or (bold and size >= 18.5)
            need = 3.0 if large else 4.5
            key = (color, bg, large)
            if ratio < need and key not in self.flagged_contrast:
                self.flagged_contrast.add(key)
                sev = "P1" if ratio < need - 1 else "P2"
                self.add(sev, "low-contrast", f"Contrast {ratio:.2f}:1 ({color} on {bg}); needs {need}:1.", text)
            if not is_neutral(bg) and is_neutral(color) and color not in ("#ffffff", "#000000") \
                    and 0.15 < luminance(color) < 0.8 and ("gray", color, bg) not in self.flagged_contrast:
                self.flagged_contrast.add(("gray", color, bg))
                self.add("P2", "gray-on-color", f"Gray text {color} on colored field {bg}. Use white, the ink color, or a darker shade of the field's hue.", text)

        lh = self.current("lh")
        if lh is not None and lh < 1.25 and size is not None and size <= 16 and len(text) > 70:
            self.add("P3", "tight-leading", f"line-height {lh} on {size:.0f}px paragraph text. Body needs 1.4 to 1.6.", text)
        if self.current("upper") and len(text) > 60:
            self.add("P3", "all-caps-body", "Long all-caps text is hard to read.", text)
        if EMOJI.search(text):
            self.add("P1", "emoji-icon", "Emoji or symbol characters used as icons. Use drawn icons, a Media Library image, or none.", text)
        if SECTION_NUM.match(text):
            self.section_nums += 1


    # ----- whole-page checks
    def check_units(self):
        raw = re.sub(r"\s+", " ", "".join(self.raw))
        for m in TOKEN.finditer(raw):
            name = m.group(1)
            leaf = name.split(".")[-1]
            if NOT_MEASURE.search(leaf):
                continue
            before = raw[max(0, m.start() - 3):m.start()]
            after = raw[m.end():m.end() + 14].lower()
            context = raw[max(0, m.start() - 20):m.end() + 20].strip()
            if MONEY_WORDS.search(leaf) and "$" not in before and not PERCENT_WORDS.search(leaf) and "%" not in after:
                self.add("P1", "missing-unit", f"{{{{{name}}}}} looks like money but has no $ before it. Tokens render as bare numbers.", context)
            elif ENERGY_WORDS.search(leaf) and "kwh" not in after and "%" not in after:
                self.add("P2", "missing-unit", f"{{{{{name}}}}} looks like energy but no kWh follows it.", context)
            elif SIZE_WORDS.search(leaf) and "kw" not in after:
                self.add("P2", "missing-unit", f"{{{{{name}}}}} looks like system size but no kW follows it.", context)

    def finish(self):
        self.check_units()
        full = " ".join(self.text_chunks)
        low = full.lower()
        for phrase in self.never_words:
            if phrase and phrase in low:
                self.add("P1", "brand-never-word", f"The brand file says never use \"{phrase}\".")
        for phrase in CLICHES:
            if phrase in low:
                self.add("P2", "cliche", f"Solar or marketing cliché: \"{phrase}\". Say the specific thing instead.")
        for phrase in BANNED_CLAIMS:
            if phrase in low:
                self.add("P0", "banned-claim", f"Banned or risky claim: \"{phrase}\".")
        dashes = full.count("—")
        if dashes >= 3:
            self.add("P3", "em-dashes", f"{dashes} em dashes on one page. Use commas, periods, or colons.")
        if re.search(r"not just [^.]{2,40}\.\s+(a|an|the)\s", low) or len(re.findall(r"\bno [a-z ]{2,20}\.", low)) >= 2:
            self.add("P2", "rhythm-trick", "Three-beat or \"Not just X. A Y.\" fragments read as machine-written.")
        if re.search(r"(lorem ipsum|\bn/a\b|\bundefined\b|\bnan\b|#error)", low):
            self.add("P1", "placeholder", "Placeholder, N/A, NaN, undefined, or #ERROR text in the page.")
        if self.section_nums >= 2:
            self.add("P3", "section-number", f"{self.section_nums} labels like 01/02/03. Number sections only when the sequence means something to the reader.")
        if self.tracked_labels >= 3:
            self.add("P2", "eyebrow-labels", f"{self.tracked_labels} tracked uppercase labels. Eyebrows above headings are a generic tell; let headings work alone.")
        for sig, n in self.signatures.items():
            if n >= 4:
                self.add("P2", "card-grid", f"{n} identical rounded containers. Card grids are the lazy structure; group with space, rules, or a table.")
        saturated = {c for c in self.colors_used if not is_neutral(c)}
        if self.palette:
            off = sorted(c for c in saturated if c not in self.palette)
            if off:
                self.add("P2", "off-palette", f"Colors outside the brand palette: {', '.join(off[:8])}.")
        elif len(saturated) > 4:
            self.add("P3", "brand-confetti", f"{len(saturated)} distinct saturated colors on one page. Colors need roles.")
        if self.css_tokens:
            self.add("P3", "token-in-css", f"{self.css_tokens} tokens feed CSS. Values over 999 render with commas and break CSS; use helper cells under 1,000.")
        if re.search(r"\{\{[^}]*$", full) or "{{ }}" in full:
            self.add("P1", "broken-token", "Unclosed or empty {{ token.")


def palette_from_brand_file(path):
    text = Path(path).read_text(encoding="utf-8", errors="ignore")
    colors = [c.lower() for c in HEX.findall(text)]
    fonts = []
    in_type = False
    for line in text.splitlines():
        if line.strip().lower().startswith("### type"):
            in_type = True
            continue
        if in_type and line.startswith("#"):
            break
        if in_type and line.startswith("|") and not set(line) <= set("|- "):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) >= 3 and cells[0].lower() not in ("role",):
                for c in cells[1:3]:
                    for f in c.split(","):
                        f = f.strip().strip("'\"")
                        if f and not f.startswith("["):
                            fonts.append(f)
    never = []
    for line in text.splitlines():
        if "never use" in line.lower():
            body = line.split(":", 1)[-1]
            quoted = re.findall(r'"([^"]+)"', body)
            items = quoted or [x for x in re.split(r"[,;]", body)]
            never += [i.strip(" .*[]").lower() for i in items if 2 < len(i.strip(" .*[]")) < 40]
    return colors, fonts, never


def lint_file(path, palette, fonts, never=()):
    html = Path(path).read_text(encoding="utf-8", errors="ignore")
    lt = Linter(palette, fonts)
    lt.never_words = list(never)
    lt.feed(html)
    lt.close()
    lt.finish()
    merged = {}
    for f in lt.findings:
        key = (f["severity"], f["rule"], f["message"])
        if key in merged:
            merged[key]["count"] += 1
        else:
            merged[key] = dict(f, count=1)
    lt.findings = list(merged.values())
    for f in lt.findings:
        if f["count"] > 1:
            f["message"] += f" (x{f['count']})"
    lt.findings.sort(key=lambda f: SEVERITY_ORDER[f["severity"]])
    return lt.findings


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--brand-file")
    ap.add_argument("--palette", default="")
    ap.add_argument("--fonts", default="")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    palette = [p.strip() for p in args.palette.split(",") if p.strip()]
    fonts = [f.strip() for f in args.fonts.split(",") if f.strip()]
    if args.brand_file:
        bp, bf, never = palette_from_brand_file(args.brand_file)
        palette += bp
        fonts += bf
    else:
        never = []

    results = {f: lint_file(f, palette, fonts, never) for f in args.files}
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for f, findings in results.items():
            counts = {s: sum(1 for x in findings if x["severity"] == s) for s in SEVERITY_ORDER}
            print(f"\n## {f}  ({', '.join(f'{k}: {v}' for k, v in counts.items())})")
            if not findings:
                print("No findings. Still check the page in Present and the PDF.")
            for x in findings:
                sample = f'  [{x["sample"]}]' if x["sample"] else ""
                print(f'- {x["severity"]} {x["rule"]}: {x["message"]}{sample}')
    blocking = any(x["severity"] in ("P0", "P1") for fs in results.values() for x in fs)
    sys.exit(1 if blocking else 0)


if __name__ == "__main__":
    main()
