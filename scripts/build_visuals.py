"""Builds the profile visuals (light and dark) from published project results.

Run: python3 scripts/build_visuals.py
Sources: islamabad-pm25-analysis/reports/tables/year_month_mean.csv,
cod-failures-pakistan/README.md, Sales-Data-Dashboard/README.md
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "assets"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
THEMES = {
    "light": dict(bg="#ffffff", line="#d1d9e0", ink="#1f2328", mute="#59636e", empty="#f0f2f4",
                  accent="#b8431a", rest="#a9b1ba", ramp=["#fdebdf", "#f3b48f", "#d9693a", "#6e210b"]),
    "dark": dict(bg="#0d1117", line="#3d444d", ink="#f0f6fc", mute="#9198a1", empty="#161b22",
                 accent="#ee7f4d", rest="#59636e", ramp=["#3a1c12", "#8c3a1c", "#e0713f", "#ffe0cc"]),
}
VMAX = 175


def shade(ramp, v):
    x = min(max(v / VMAX, 0), 1) * (len(ramp) - 1)
    i = min(int(x), len(ramp) - 2)
    a, b = ([int(c[k:k + 2], 16) for k in (1, 3, 5)] for c in ramp[i:i + 2])
    return "#" + "".join(f"{round(p + (q - p) * (x - i)):02x}" for p, q in zip(a, b))


def text(x, y, s, size, fill, weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{s}</text>')


def svg(w, h, title, desc, body, t):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-labelledby="t d" font-family="{SANS}"><title id="t">{title}</title><desc id="d">{desc}</desc>'
            f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" fill="{t["bg"]}" stroke="{t["line"]}"/>'
            + "".join(body) + "</svg>\n")


def header(t):
    rows = list(csv.DictReader((ROOT / "data/islamabad_pm25_year_month.csv").open()))
    b = [text(44, 122, "Haider Imran", 56, t["ink"], 700),
         text(46, 164, "Junior Data Scientist &amp; Engineer", 24, t["accent"], 600),
         text(46, 204, "I build data pipelines, test what the data", 18, t["mute"]),
         text(46, 229, "says, and publish the code behind it.", 18, t["mute"])]
    x0, y0, cw, ch = 562, 74, 36, 23
    b.append(text(x0, 38, "Islamabad air pollution, monthly average PM2.5", 15, t["ink"], 600))
    for j, m in enumerate("JFMAMJJASOND"):
        b.append(text(x0 + j * cw + cw / 2 - 1, 64, m, 13, t["mute"], anchor="middle"))
    for i, r in enumerate(rows):
        y = y0 + i * ch
        b.append(text(x0 - 10, y + 16, r["year"], 13, t["mute"], anchor="end"))
        for j, v in enumerate(list(r.values())[1:]):
            fill = shade(t["ramp"], float(v)) if v else t["empty"]
            b.append(f'<rect x="{x0+j*cw}" y="{y}" width="{cw-2}" height="{ch-2}" rx="3" fill="{fill}"/>')
    ly = y0 + len(rows) * ch + 14
    b.append(text(x0, ly + 11, "0", 13, t["mute"]))
    for k in range(24):
        b.append(f'<rect x="{x0+14+k*5}" y="{ly}" width="5.3" height="12" fill="{shade(t["ramp"], k/23*VMAX)}"/>')
    b.append(text(x0 + 142, ly + 11, "175 µg/m³", 13, t["mute"]))
    b.append(f'<rect x="{x0+240}" y="{ly}" width="18" height="12" rx="3" fill="{t["empty"]}" stroke="{t["line"]}"/>')
    b.append(text(x0 + 265, ly + 11, "not enough data", 13, t["mute"]))
    return svg(1040, 306, "Haider Imran, Junior Data Scientist and Engineer",
               "Heatmap of monthly average PM2.5 in Islamabad, 2019 to 2026. Winters are worst: "
               "January 2024 averaged 175 micrograms per cubic metre.", b, t)


def bars(x, title, sub, data, vmax, t):
    out = [text(x, 44, title, 18, t["ink"], 600), text(x, 68, sub, 14, t["mute"])]
    for i, (name, v) in enumerate(data):
        y = 94 + i * 38
        w = v / vmax * 235
        out.append(text(x, y + 16, name, 15, t["ink"]))
        c = t["accent"] if i == 0 else t["rest"]
        bx = x + 145
        out.append(f'<path d="M{bx} {y}h{w-4:.1f}a4 4 0 0 1 4 4v14a4 4 0 0 1-4 4h-{w-4:.1f}z" fill="{c}"/>')
        out.append(text(round(bx + w + 8, 1), y + 16, f"{v}%", 15, t["ink"], 600))
    return out


def results(t):
    b = bars(44, "Cash on delivery comes back 2.5× as often", "Orders returned after dispatch, Pakistan 2016 to 2018",
             [("Cash on delivery", 25.8), ("Prepaid", 10.1)], 36, t)
    b.append(f'<path d="M520 28V204" stroke="{t["line"]}"/>')
    b += bars(556, "A sales forecast that beats its baseline", "Monthly revenue error (MAPE) on unseen 2017 data, lower is better",
              [("Selected model", 18.8), ("Seasonal naive", 23.6), ("Linear trend", 35.2)], 36, t)
    return svg(1040, 232, "Two project results",
               "Return rate: cash on delivery 25.8 percent, prepaid 10.1 percent. Forecast error: selected model "
               "18.8 percent, seasonal naive 23.6 percent, linear trend 35.2 percent.", b, t)


for name, theme in THEMES.items():
    (ROOT / f"header-{name}.svg").write_text(header(theme))
    (ROOT / f"results-{name}.svg").write_text(results(theme))
