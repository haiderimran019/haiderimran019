"""Builds the profile header and project cards as SVG.

Text is drawn as outlines so it looks the same everywhere, in the fonts of my portfolio site.

Run:     pip install fonttools brotli && python scripts/build_visuals.py
Figures: islamabad-pm25-analysis, cod-failures-pakistan (dashboard/data/q6_*.csv),
         Sales-Data-Dashboard (warehouse/results/discount_bands.csv),
         Gpt2-ioi-Mechinterp (results/rerun/heads.csv, prompt set D0)
"""
import csv
import random
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
NAVY, SKY, PALE, ORANGE, WHITE = "#0e3d7e", "#8fb8ee", "#dbe7f8", "#f98a4b", "#ffffff"
THEMES = {
    "light": dict(bg="#ffffff", line="#d5deea", ink="#142238", soft="#4d5b70", grid="#d5deea", empty="#eef1f5",
                  blue="#1b66c9", orange="#e0601f", mid="#eef1f5", ramp=["#fde8da", "#f6b088", "#e0601f", "#6e2407"]),
    "dark": dict(bg="#0d1117", line="#30363d", ink="#f0f6fc", soft="#a3adb8", grid="#3d444d", empty="#1b2129",
                 blue="#4f94ea", orange="#f0803f", mid="#1b2129", ramp=["#35190d", "#8a3c19", "#f0803f", "#ffe3d1"]),
}


class Face:
    """One font at one weight, with its outlines and pair kerning."""

    def __init__(self, name, weight):
        font = instantiateVariableFont(TTFont(HERE / "fonts" / f"{name}-latin-wght-normal.woff2"), {"wght": weight})
        self.glyphs, self.cmap, self.upm = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm
        gpos = font["GPOS"].table
        used = {i for f in gpos.FeatureList.FeatureRecord if f.FeatureTag == "kern" for i in f.Feature.LookupListIndex}
        self.pairs = [getattr(t, "ExtSubTable", t) for i in sorted(used) for t in gpos.LookupList.Lookup[i].SubTable]
        self.pairs = [t for t in self.pairs if t.LookupType == 2]

    def kern(self, a, b):
        for t in self.pairs:
            if a not in t.Coverage.glyphs:
                continue
            if t.Format == 1:
                for pair in t.PairSet[t.Coverage.glyphs.index(a)].PairValueRecord:
                    if pair.SecondGlyph == b:
                        return getattr(pair.Value1, "XAdvance", 0) or 0
            else:
                rec = t.Class1Record[t.ClassDef1.classDefs.get(a, 0)].Class2Record[t.ClassDef2.classDefs.get(b, 0)]
                return getattr(rec.Value1, "XAdvance", 0) or 0
        return 0

    def shape(self, s):
        names = [self.cmap[ord(ch)] for ch in s]
        return [(a, self.glyphs[a].width + (self.kern(a, b) if b else 0)) for a, b in zip(names, names[1:] + [None])]

    def width(self, s, size):
        return sum(a for _, a in self.shape(s)) * size / self.upm


SERIF, TEXT, MEDIUM, BOLD = Face("gelasio", 400), Face("figtree", 400), Face("figtree", 500), Face("figtree", 650)


class Canvas:
    def __init__(self, w, h, title):
        self.w, self.h, self.title, self.body, self.defs, self.ids, self.css = w, h, title, [], [], {}, ""

    def add(self, s):
        self.body.append(s)

    def text(self, x, y, s, size, fill, face=TEXT, anchor="start", limit=None):
        width = face.width(s, size)
        assert limit is None or width <= limit, f"{s!r} is {width:.0f} wide, limit {limit}"
        x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
        k, at, out = size / face.upm, 0, []
        for name, advance in face.shape(s):
            key = (id(face), name)
            if key not in self.ids:
                pen = SVGPathPen(face.glyphs, ntos=lambda v: f"{v:.0f}")
                face.glyphs[name].draw(pen)
                self.ids[key] = f"g{len(self.ids)}" if pen.getCommands() else None
                if self.ids[key]:
                    self.defs.append(f'<path id="{self.ids[key]}" d="{pen.getCommands()}"/>')
            if self.ids[key]:
                out.append(f'<use href="#{self.ids[key]}" x="{at}"/>')
            at += advance
        self.add(f'<g fill="{fill}" transform="translate({x:.1f} {y}) scale({k:.5f} {-k:.5f})">{"".join(out)}</g>')
        return width

    def wrap(self, x, y, s, size, fill, limit, lead, face=TEXT, max_lines=2):
        lines, line = [], ""
        for word in s.split():
            if line and face.width(f"{line} {word}", size) > limit:
                lines.append(line)
                line = word
            else:
                line = f"{line} {word}".strip()
        lines.append(line)
        assert len(lines) <= max_lines, lines
        for i, one in enumerate(lines):
            self.text(x, y + i * lead, one, size, fill, face)

    def save(self, name):
        style = f"<style>{self.css}</style>" if self.css else ""
        (ASSETS / name).write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
            f'role="img" aria-label="{self.title}">{style}<defs>{"".join(self.defs)}</defs>{"".join(self.body)}</svg>\n')


# ---------------------------------------------------------------- header
TRACKS = [("49,856 air readings", "2,124 timestamps corrected", "Forecast error cut by 17%"),
          ("9,994 sales lines", "1 duplicate, 449 zip codes fixed", "Discounts over 20% lost $135K"),
          ("584,524 order rows", "408,782 clean orders", "Cash orders: 1.71× the returns")]
MOTION = ("@media (prefers-reduced-motion:no-preference){"
          ".p{animation:in 1.1s cubic-bezier(.2,.7,.2,1) both}"
          "@keyframes in{from{transform:translate(-46px,var(--j));opacity:0}}"
          ".l{animation:draw 1s ease-out 1.5s both;transform-box:fill-box;transform-origin:left}"
          "@keyframes draw{from{transform:scaleX(0)}}}")


def track(c, x0, x1, x2, y, seed):
    """Scattered points that settle onto a line: raw data on the left, an answer on the right."""
    rnd = random.Random(seed)
    n = int((x1 - x0) / 5.2)
    for i in range(n):
        t = i / n
        spread = 13 * (1 - t) ** 1.4
        x, off = x0 + (x1 - x0) * t + rnd.uniform(-2, 2) * (1 - t), rnd.uniform(-spread, spread)
        c.add(f'<circle class="p" cx="{x:.1f}" cy="{y + off:.1f}" r="{1.9 - .3 * t:.1f}" fill="{SKY}" '
              f'style="--j:{rnd.uniform(-26, 26):.0f}px;animation-delay:{t * .9:.2f}s"/>')
    c.add(f'<rect class="l" x="{x1}" y="{y - 1.5}" width="{x2 - x1}" height="3" rx="1.5" fill="{ORANGE}"/>')
    c.add(f'<circle cx="{x2}" cy="{y}" r="6" fill="{ORANGE}"/>')


def header_wide():
    c = Canvas(1000, 424, "Haider Imran, junior data engineer and data scientist")
    c.css = MOTION
    c.add(f'<rect width="1000" height="424" rx="14" fill="{NAVY}"/>')
    c.text(44, 92, "Haider Imran", 62, WHITE, SERIF)
    c.text(46, 130, "Junior data engineer and data scientist, Islamabad", 21, PALE, MEDIUM)
    for x, s in ((46, "What came in"), (372, "What I fixed"), (690, "What it showed")):
        c.text(x, 186, s, 16, SKY, MEDIUM)
    for i, (a, b, d) in enumerate(TRACKS):
        y = 214 + i * 72
        track(c, 46, 660, 954, y, i + 3)
        c.text(46, y + 35, a, 19, WHITE, BOLD, limit=310)
        c.text(372, y + 35, b, 19, PALE, TEXT, limit=305)
        c.text(690, y + 35, d, 19, WHITE, BOLD, limit=272)
    c.save("header.svg")


def header_narrow():
    c = Canvas(400, 452, "Haider Imran, junior data engineer and data scientist")
    c.css = MOTION
    c.add(f'<rect width="400" height="452" rx="12" fill="{NAVY}"/>')
    c.text(24, 62, "Haider Imran", 42, WHITE, SERIF)
    c.text(25, 92, "Junior data engineer and data scientist", 17, PALE, MEDIUM, limit=350)
    for i, (a, b, d) in enumerate(TRACKS):
        y = 138 + i * 106
        track(c, 25, 230, 372, y, i + 3)
        c.text(25, y + 34, a, 16, PALE, TEXT, limit=350)
        c.text(25, y + 57, d, 18, WHITE, BOLD, limit=350)
    c.save("header-narrow.svg")


# ---------------------------------------------------------------- project cards
W, H, PAD = 414, 330, 22


def card(t, title, finding, stack, label):
    c = Canvas(W, H, label)
    c.add(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="10" fill="{t["bg"]}" stroke="{t["line"]}"/>')
    c.text(PAD, 41, title, 23, t["ink"], SERIF, limit=W - 2 * PAD)
    c.wrap(PAD, 67, finding, 15, t["soft"], W - 2 * PAD, 21)
    c.text(PAD, H - 19, stack, 14, t["soft"], MEDIUM, limit=W - 2 * PAD)
    return c


def mix(ramp, x):
    x = min(max(x, 0), 1) * (len(ramp) - 1)
    i = min(int(x), len(ramp) - 2)
    a, b = ([int(h[k:k + 2], 16) for k in (1, 3, 5)] for h in ramp[i:i + 2])
    return "#" + "".join(f"{round(p + (q - p) * (x - i)):02x}" for p, q in zip(a, b))


def sales(t):
    data = [("None", 320988), ("Up to 10%", 9029), ("11 to 20%", 91756), ("21 to 40%", -35805), ("Over 40%", -99558)]
    c = card(t, "Sales warehouse and dashboard", "Discounts over 20% lost $135K. The pipeline also caught 32 product ids shared by two products.",
             "dbt, DuckDB, Dagster, SQL, React", "Profit by discount level: no discount $321K, over 40% off minus $100K")
    zero, scale, y0 = 196, 142 / 320988, 134
    c.text(PAD, 121, "Profit by discount", 13, t["soft"], MEDIUM)
    c.add(f'<path d="M{zero} {y0 - 4}V{y0 + 5 * 30 - 4}" stroke="{t["grid"]}"/>')
    for i, (name, v) in enumerate(data):
        y, w = y0 + i * 30, abs(v) * scale
        c.text(PAD, y + 15, name, 14, t["ink"])
        x = zero if v > 0 else zero - w
        r = min(4, w)
        d = (f"M{x:.1f} {y}h{w - r:.1f}a{r:.1f} {r:.1f} 0 0 1 {r:.1f} {r:.1f}v{20 - 2 * r:.1f}a{r:.1f} {r:.1f} 0 0 1-{r:.1f} {r:.1f}h-{w - r:.1f}z" if v > 0 else
             f"M{zero} {y}h-{w - r:.1f}a{r:.1f} {r:.1f} 0 0 0-{r:.1f} {r:.1f}v{20 - 2 * r:.1f}a{r:.1f} {r:.1f} 0 0 0 {r:.1f} {r:.1f}h{w - r:.1f}z")
        c.add(f'<path d="{d}" fill="{t["blue"] if v > 0 else t["orange"]}"/>')
        c.text(zero + (w if v > 0 else 0) + 8, y + 15, f"{'−' if v < 0 else ''}${abs(v) / 1000:.0f}K", 14, t["ink"], BOLD)
    return c


def air(t):
    c = card(t, "Islamabad air quality forecast", "Next-day forecasts with 17% less error than assuming tomorrow will be like today.",
             "Python, SQL, DuckDB, scikit-learn", "Heatmap of monthly PM2.5 in Islamabad, 2019 to 2026. Winters are worst.")
    rows = list(csv.DictReader((ASSETS / "data/islamabad_pm25_year_month.csv").open()))
    c.text(PAD, 121, "Monthly PM2.5. January 2024 was worst, at 175 µg/m³", 13, t["soft"], MEDIUM)
    x0, y0, cw, ch = 62, 146, 27.5, 17.5
    for j, m in enumerate("JFMAMJJASOND"):
        c.text(x0 + j * cw + cw / 2 - 1, 141, m, 12, t["soft"], anchor="middle")
    for i, r in enumerate(rows):
        c.text(PAD, y0 + i * ch + 12.5, r["year"], 12, t["soft"])
        for j, v in enumerate(list(r.values())[1:]):
            c.add(f'<rect x="{x0 + j * cw:.1f}" y="{y0 + i * ch:.1f}" width="{cw - 2}" height="{ch - 2}" rx="2.5" '
                  f'fill="{mix(t["ramp"], float(v) / 175) if v else t["empty"]}"/>')
    return c


def cod(t):
    c = card(t, "Why cash-on-delivery orders fail", "They come back 2.55 times as often as prepaid orders. Among similar orders, it’s 1.71 times.",
             "SQL, SQLite, Python, scikit-learn", "Return rates. All orders: COD 25.4%, prepaid 9.9%. Similar orders: COD 25.2%, prepaid 14.8%.")
    c.text(PAD, 121, "Orders returned", 13, t["soft"], MEDIUM)
    y = 140
    for group, a, b in (("All orders", 25.4, 9.9), ("Similar orders", 25.2, 14.8)):
        c.text(PAD, y + 11, group, 14, t["ink"], BOLD)
        for k, (name, v, fill) in enumerate((("Cash on delivery", a, t["orange"]), ("Prepaid", b, t["blue"]))):
            yy, w = y + 20 + k * 24, v / 25.4 * 190
            c.text(PAD, yy + 14, name, 14, t["soft"])
            c.add(f'<path d="M140 {yy}h{w - 4:.1f}a4 4 0 0 1 4 4v10a4 4 0 0 1-4 4h-{w - 4:.1f}z" fill="{fill}"/>')
            c.text(148 + w, yy + 14, f"{v}%", 14, t["ink"], BOLD)
        y += 78
    return c


def gpt2(t):
    c = card(t, "Inside GPT-2: how it picks a name", "I repeated my study with a second implementation. The scores matched to within 0.0005.",
             "Python, PyTorch, Hugging Face", "Effect of each of GPT-2 Small's 144 attention heads. The strongest is layer 8, head 6, at 37.9%.")
    s = {(int(r["layer"]), int(r["head"])): float(r["patch"]) for r in csv.DictReader((ASSETS / "data/gpt2_head_scores.csv").open())}
    c.text(PAD, 121, "What each of the 144 attention heads contributes", 13, t["soft"], MEDIUM)
    x0, y0, cw, ch = PAD, 132, 18.5, 13
    for (l, h), v in s.items():
        # Square root keeps the many small effects visible.
        fill = mix([t["mid"], t["orange"] if v > 0 else t["blue"]], (abs(v) / 0.483) ** .5)
        c.add(f'<rect x="{x0 + h * cw:.1f}" y="{y0 + l * ch}" width="{cw - 2}" height="{ch - 2}" rx="2" fill="{fill}"/>')
    px, py = x0 + 6 * cw, y0 + 8 * ch
    c.add(f'<rect x="{px - 1.5:.1f}" y="{py - 1.5}" width="{cw + 1}" height="{ch + 1}" rx="3" fill="none" stroke="{t["ink"]}" stroke-width="1.5"/>')
    c.add(f'<path d="M{px + cw} {py + 5}H258" stroke="{t["ink"]}"/>')
    c.text(264, py + 1, "Layer 8, head 6", 14, t["ink"], BOLD)
    c.text(264, py + 19, "37.9% of the effect", 14, t["soft"])
    for i, (fill, name) in enumerate(((t["orange"], "Helps"), (t["blue"], "Works against"))):
        c.add(f'<rect x="264" y="{146 + i * 21}" width="12" height="12" rx="2" fill="{fill}"/>')
        c.text(283, 157 + i * 21, name, 14, t["soft"])
    return c


if __name__ == "__main__":
    header_wide()
    header_narrow()
    for mode, theme in THEMES.items():
        for make in (sales, air, cod, gpt2):
            make(theme).save(f"card-{make.__name__}-{mode}.svg")
