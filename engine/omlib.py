"""Chart-first editorial prototypes. 1px == 1pt (dpi 72), rendered at 2x."""
import math, statistics as st
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from pathlib import Path
from playwright.sync_api import sync_playwright
from build3 import R

for f in ["Inter-Regular.otf", "Inter-Medium.otf", "Inter-SemiBold.otf", "Inter-Bold.otf"]:
    fm.fontManager.addfont("/usr/share/fonts/opentype/inter/" + f)
plt.rcParams.update({"font.family": "Inter", "font.size": 24})

OUT = Path("/home/claude/v2/final"); OUT.mkdir(exist_ok=True)
THEMES = {
 "navy":  dict(BG="radial-gradient(1300px 900px at 85% -10%,#22335F 0%,#0B1020 60%) #0B1020", INK="#F4EDE1", MUTED="#9AA3B5", GRID="#26314F", RED="#FF6B5B", GREEN="#3FB27F", GOLD="#F2C14E", DARK="#0B1020", DEK="#C9CEDA"),
 "green": dict(BG="radial-gradient(1300px 900px at 85% -10%,#1B4A37 0%,#0A1C15 62%) #0A1C15", INK="#EFE9DC", MUTED="#9FB3A9", GRID="#21402F", RED="#FF7A66", GREEN="#8FE0B5", GOLD="#E9C46A", DARK="#0A1C15", DEK="#C6D2CB"),
 "oxblood": dict(BG="radial-gradient(1300px 900px at 85% -10%,#5A2230 0%,#1E080D 62%) #1E080D", INK="#F7EDE4", MUTED="#C7ABA8", GRID="#4A2430", RED="#FF8A70", GREEN="#8FD6B0", GOLD="#F2C14E", DARK="#1E080D", DEK="#E6D2CC"),
 "plum":  dict(BG="radial-gradient(1300px 900px at 85% -10%,#3B2A66 0%,#120C22 62%) #120C22", INK="#F2EEF8", MUTED="#ABA3C6", GRID="#2F2650", RED="#FF6B7A", GREEN="#5FD3A6", GOLD="#F2C14E", DARK="#120C22", DEK="#D2CBE6"),
 "slate": dict(BG="radial-gradient(1300px 900px at 85% -10%,#3D3A35 0%,#11100E 62%) #11100E", INK="#F4EFE6", MUTED="#B3ABA0", GRID="#2E2B27", RED="#FF7A66", GREEN="#7FD8A8", GOLD="#F2C14E", DARK="#11100E", DEK="#D6CFC4"),
 "steel": dict(BG="radial-gradient(1300px 900px at 85% -10%,#1E3A52 0%,#09131C 62%) #09131C", INK="#EEF3F7", MUTED="#9FB0BF", GRID="#203242", RED="#FF7A66", GREEN="#7FD8A8", GOLD="#F2C14E", DARK="#09131C", DEK="#CAD6E0"),
 "moss":  dict(BG="radial-gradient(1300px 900px at 85% -10%,#2A4630 0%,#0C150E 62%) #0C150E", INK="#F0F4EE", MUTED="#A9B8A6", GRID="#22331F", RED="#FF7A66", GREEN="#7FD8A8", GOLD="#F2C14E", DARK="#0C150E", DEK="#D2DECF"),
 "graphite": dict(BG="radial-gradient(1300px 900px at 85% -10%,#34363F 0%,#0E0F13 62%) #0E0F13", INK="#F2F2F4", MUTED="#AAACB5", GRID="#26272E", RED="#FF7A66", GREEN="#7FD8A8", GOLD="#F2C14E", DARK="#0E0F13", DEK="#D3D4DA"),
 "teal":  dict(BG="radial-gradient(1300px 900px at 85% -10%,#1C4F52 0%,#071718 62%) #071718", INK="#EEF5F2", MUTED="#A3BDB8", GRID="#1E3B3C", RED="#FF7A66", GREEN="#7FE3B8", GOLD="#F2C14E", DARK="#071718", DEK="#CCE2DD"),
}
BG = INK = MUTED = GRID = RED = GREEN = GOLD = DARK = DEK = None
PAPER = None
def set_theme(name):
    g = globals(); g.update(THEMES[name]); g["PAPER"] = THEMES[name]["DARK"]
    plt.rcParams.update({"axes.edgecolor": g["INK"], "xtick.color": g["MUTED"], "ytick.color": g["MUTED"], "text.color": g["INK"]})
    return dict(THEMES[name])
set_theme("navy")
YEARS = list(range(1928, 2026))

def fig(w, h):
    f = plt.figure(figsize=(w / 72, h / 72), dpi=72)
    f.patch.set_alpha(0)
    return f

def style(ax, ygrid=True):
    ax.set_facecolor("none")
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(MUTED); ax.spines["bottom"].set_linewidth(2.5)
    ax.tick_params(length=0, labelsize=24, pad=10)
    if ygrid:
        ax.grid(axis="y", color=GRID, linewidth=2); ax.set_axisbelow(True)

def save(f, name):
    p = OUT / f"{name}_chart.png"
    f.savefig(p, dpi=144, transparent=True); plt.close(f)
    return p

HOURGLASS = """<svg width="30" height="38" viewBox="0 0 30 38" style="vertical-align:-9px"><rect x="2" y="1" width="26" height="3" rx="1.5" fill="currentColor"/><rect x="2" y="34" width="26" height="3" rx="1.5" fill="currentColor"/><path d="M5 5 H25 C25 13 17 16 17 19 C17 22 25 25 25 33 H5 C5 25 13 22 13 19 C13 16 5 13 5 5 Z" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M9 9 H21 C20 13 16 15 15 17 C14 15 10 13 9 9 Z M8 32 C9 27 13 25 15 24 C17 25 21 27 22 32 Z" fill="currentColor"/></svg>"""
def css():
    return f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden;background:{BG};color:{INK};font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased}}
.frame{{position:absolute;inset:24px;border:2px solid {GOLD};opacity:.55;border-radius:4px;pointer-events:none}}
.frame2{{position:absolute;inset:32px;border:1px solid {GOLD};opacity:.28;border-radius:2px;pointer-events:none}}
.orn{{position:absolute;color:{GOLD};font-size:18px;opacity:.8}}
.tag{{position:absolute;left:72px;right:72px;top:62px;display:flex;justify-content:space-between;align-items:baseline;font-size:21px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:{GOLD}}}
.tag b{{font-family:Lora;font-style:italic;font-weight:700;letter-spacing:.02em;text-transform:none;font-size:26px;color:{GOLD}}}
h1{{font-family:Lora;font-weight:700;font-size:60px;line-height:1.08;letter-spacing:-.01em;text-wrap:balance}}
body div{{text-wrap:pretty}}
h1 em{{font-style:italic;color:{GOLD}}}
.head{{position:absolute;left:72px;right:72px;top:128px}}
.dek{{margin-top:16px;font-size:28px;line-height:1.38;color:{DEK}}}
.chart{{position:absolute;left:40px}}
.foot{{position:absolute;left:72px;right:72px;bottom:52px;display:flex;justify-content:space-between;align-items:center;gap:30px;font-size:20px;color:{MUTED};border-top:1.5px solid {GOLD};padding-top:14px}}
.foot span{{max-width:600px;line-height:1.3}}
.seal{{display:flex;align-items:center;gap:12px;color:{GOLD};white-space:nowrap}}
.seal i{{font-family:Lora;font-style:normal;font-weight:700;font-size:25px;letter-spacing:.04em;color:{INK};font-variant:small-caps}}
.grain{{position:absolute;inset:0;pointer-events:none;mix-blend-mode:screen;opacity:.35}}
.foot b{{color:{INK}}}"""

css_ = None
SERIES_RENAME = {"The Long View": "Market History", "Investor Files": "Famous Investors", "History Rhymes": "News vs. History",
                 "Sounds Wrong. It's True.": "True or False", "FIRE, Tested": "Early Retirement (FIRE)", "Freedom Math": "Early Retirement (FIRE)",
                 "The Mix": "Asset Allocation", "Rates, Explained": "Interest Rates"}
def plain_series(s):
    """Owner rule (Dec 6): print only plain series labels."""
    for a, b in SERIES_RENAME.items(): s = s.replace(a, b)
    return s
def page(series, num, headline, dek, dek_top, chart_png, chart_top, chart_w, source, extra="", css=""):
    img = f'<img class=chart src="{chart_png.name}" style="top:{chart_top}px;width:{chart_w}px">' if chart_png else ""
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{css_()}{css}</style></head><body>
<div class=frame></div><div class=frame2></div><span class=orn style="left:19px;top:13px">✦</span><span class=orn style="right:19px;top:13px">✦</span><span class=orn style="left:19px;bottom:13px">✦</span><span class=orn style="right:19px;bottom:13px">✦</span>
<div class=tag><span>✦ {plain_series(series)}</span><b>No. {num}</b></div>
<div class=head><h1>{headline}</h1><div class=dek>{dek}</div></div>
{img}{extra}
<div class=foot><span>Source: {source}</span><div class=seal>{HOURGLASS}<i>Old Money Lessons</i></div></div>{GRAIN}</body></html>"""

def render(name, html):
    p = OUT / f"{name}.html"; p.write_text(html)
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        pg.goto(p.as_uri()); pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT / f"{name}.png")); b.close()


css_ = css
GRAIN = """<svg class="grain" width="1080" height="1350"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 0.07 0"/></filter><rect width="100%" height="100%" filter="url(#n)"/></svg>"""
def gline(ax, x, y, c, lw=7, z=3):
    ax.plot(x, y, color=c, lw=lw * 3.2, alpha=.14, solid_capstyle="round", zorder=z)
    ax.plot(x, y, color=c, lw=lw, solid_capstyle="round", solid_joinstyle="round", zorder=z + 1)

def end_labels(ax, items, x_pad=0.6, fontsize=26):
    """Owner rule (Dec 6): name every line at its end, in its color, so no legend is needed.
    items: list of (name, color, x_last, y_last). Labels sit just right of each line's last point;
    if two would overlap vertically they are nudged apart. Leave room with ax.set_xlim(..., x_last + ~8% of span)."""
    ys = sorted(((y, i) for i, (_, _, _, y) in enumerate(items)), reverse=True)
    lo, hi = ax.get_ylim(); log = ax.get_yscale() == "log"
    import math
    tr = (lambda v: math.log10(v)) if log else (lambda v: v); inv = (lambda v: 10 ** v) if log else (lambda v: v)
    minsep = (tr(hi) - tr(lo)) * 0.07; placed = []
    for y, i in ys:
        ty = tr(y)
        for p in placed:
            if abs(ty - p) < minsep: ty = p - minsep
        placed.append(ty); name, c, x, _ = items[i]
        try: xx = x + x_pad
        except TypeError:
            from datetime import timedelta; xx = x + timedelta(days=365 * x_pad)
        ax.text(xx, inv(ty), name, color=c, fontsize=fontsize, fontweight="bold", va="center", ha="left", clip_on=False)
