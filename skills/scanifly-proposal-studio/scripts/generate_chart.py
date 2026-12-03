"""Generate an inline HTML chart from values or Scanifly variable tokens."""

import argparse
import html
import json
import math
from pathlib import Path
import re


TOKEN = re.compile(r"\{\{[A-Za-z_]\w*(?:\.[A-Za-z0-9_]\w*)*\}\}")
HEX_COLOR = re.compile(r"#[A-Fa-f0-9]{6}")


DEFAULT_THEME = {
    "ink": "#1d2433", "muted": "#4a5260", "grid": "#e3e3e0", "axis": "#8a8f98",
    "background": "#ffffff", "border": "#e3e3e0", "radius": 0, "font": "Arial, sans-serif",
}


def escape(value):
    return html.escape(str(value), quote=True)


def percentage(value):
    if isinstance(value, str) and TOKEN.fullmatch(value):
        return value
    if type(value) in (int, float) and math.isfinite(value) and 0 <= value <= 100:
        return f"{value:.6f}".rstrip("0").rstrip(".")
    raise ValueError(f"Expected a number from 0 to 100 or a variable token, got {value!r}")


def color(value):
    if isinstance(value, str) and (HEX_COLOR.fullmatch(value) or TOKEN.fullmatch(value)):
        return value
    raise ValueError(f"Expected a six-digit hex color or a variable token, got {value!r}")


def bar_markup(series, bar, group_name, unit):
    height = bar["height"]
    bottom = bar.get("bottom", 0)
    height_css, bottom_css = percentage(height), percentage(bottom)
    if isinstance(height, (int, float)) and isinstance(bottom, (int, float)):
        if height + bottom > 100.00001:
            raise ValueError(f"Bar exceeds the plot in {group_name!r} for {series['label']!r}")
    value_with_unit = f"{bar['value']} {unit}".rstrip()
    label = escape(f"{group_name} · {series['label']}: {value_with_unit}")
    return (
        '<div style="flex:1;min-width:0;position:relative;height:100%">'
        f'<div title="{label}" style="position:absolute;left:0;right:0;'
        f'bottom:0;height:0;bottom:{bottom_css}%;height:{height_css}%;background:{series["color"]}"></div>'
        "</div>"
    )


def build_chart(spec):
    title = escape(spec["title"])
    unit = spec.get("unit", "")
    plot_height = spec.get("plotHeight", 220)
    if type(plot_height) is not int or not 60 <= plot_height <= 800:
        raise ValueError("plotHeight must be an integer from 60 to 800")

    series = [
        {"label": item["label"], "color": color(item["color"])}
        for item in spec["series"]
    ]
    groups = spec["groups"]
    if not series or not groups:
        raise ValueError("Provide at least one series and one group")

    t = dict(DEFAULT_THEME, **spec.get("theme", {}))
    for key in ("ink", "muted", "grid", "axis", "background", "border"):
        t[key] = color(t[key])
    font = escape(t["font"])

    grid = []
    for tick in spec["ticks"]:
        grid.append(
            '<div style="position:absolute;left:0;right:0;'
            f'bottom:{percentage(tick["at"])}%;border-top:1px solid {t["grid"]};height:0">'
            '<span style="position:absolute;right:100%;margin-right:7px;'
            f'transform:translateY(-50%);white-space:nowrap;font-size:11px;color:{t["muted"]}">'
            f'{escape(tick["label"])}</span></div>'
        )

    columns, labels = [], []
    for group in groups:
        if len(group["bars"]) != len(series):
            raise ValueError(f"Group {group['name']!r} must supply a bar for each series")
        bars = "".join(
            bar_markup(entry, bar, group["name"], unit)
            for entry, bar in zip(series, group["bars"])
        )
        columns.append(
            '<div style="flex:1;min-width:0;display:flex;gap:2px;height:100%">'
            f"{bars}</div>"
        )
        labels.append(
            '<span style="flex:1;min-width:0;text-align:center;white-space:nowrap">'
            f'{escape(group.get("label", group["name"]))}</span>'
        )

    legend = []
    for entry in series:
        legend.append(
            '<span style="display:flex;align-items:center;gap:5px;white-space:nowrap">'
            f'<span style="width:11px;height:11px;background:{entry["color"]}"></span>'
            f'{escape(entry["label"])}</span>'
        )

    gap = "5px" if len(groups) <= 12 else "2px"
    baseline = percentage(spec.get("zero", 0))
    return f'''<div role="img" aria-label="{title}" style="width:100%;min-width:0;box-sizing:border-box;padding:13px 16px 11px;background:{t["background"]};border:1px solid {t["border"]};border-radius:{t["radius"]}px;font-family:{font};color:{t["ink"]}">
  <div style="display:flex;justify-content:space-between;gap:12px;margin-bottom:10px">
    <strong style="font-size:15px">{title}</strong>
    <span style="font-size:11px;white-space:nowrap">{escape(unit)}</span>
  </div>
  <div style="position:relative;height:{plot_height}px;margin:0 2px 0 54px;border-left:1px solid {t["axis"]}">
    {"".join(grid)}
    <div style="position:absolute;inset:0;display:flex;gap:{gap};padding:0 4px">{"".join(columns)}</div>
    <div style="position:absolute;left:0;right:0;bottom:{baseline}%;height:0;border-top:1px solid {t["axis"]}"></div>
  </div>
  <div style="display:flex;gap:{gap};margin:4px 2px 0 54px;padding:0 4px;font-size:11px;color:{t["muted"]}">{"".join(labels)}</div>
  <div style="display:flex;justify-content:center;gap:16px;margin-top:7px;font-size:11px">{"".join(legend)}</div>
</div>
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec", type=Path, help="JSON chart specification")
    parser.add_argument("--output", required=True, type=Path, help="Destination HTML file")
    args = parser.parse_args()
    try:
        spec = json.loads(args.spec.read_text(encoding="utf-8-sig"))
        markup = build_chart(spec)
        args.output.write_text(markup, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"Unable to generate chart: {error}\n")


if __name__ == "__main__":
    main()
