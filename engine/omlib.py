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

def css():
    return f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden;background:{BG};color:{INK};font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased}}
.tag{{position:absolute;left:72px;right:72px;top:60px;display:flex;justify-content:space-between;font-size:22px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;border-top:4px solid {GOLD};padding-top:16px;color:{INK}}}
.tag b{{color:{GOLD}}}
h1{{font-family:Lora;font-weight:700;font-size:60px;line-height:1.08;letter-spacing:-.01em}}
.head{{position:absolute;left:72px;right:72px;top:128px}}
.dek{{margin-top:16px;font-size:28px;line-height:1.38;color:{DEK}}}
.chart{{position:absolute;left:40px}}
.foot{{position:absolute;left:72px;right:72px;bottom:50px;display:flex;justify-content:space-between;font-size:22px;color:{MUTED};border-top:2px solid {GRID};padding-top:16px}}
.grain{{position:absolute;inset:0;pointer-events:none;mix-blend-mode:screen;opacity:.35}}
.foot b{{color:{INK}}}"""

css_ = None
def page(series, num, headline, dek, dek_top, chart_png, chart_top, chart_w, source, extra="", css=""):
    img = f'<img class=chart src="{chart_png.name}" style="top:{chart_top}px;width:{chart_w}px">' if chart_png else ""
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{css_()}{css}</style></head><body>
<div class=tag><span>{series}</span><b>No. {num}</b></div>
<div class=head><h1>{headline}</h1><div class=dek>{dek}</div></div>
{img}{extra}
<div class=foot><span>Source: {source}</span><b>@oldmoneylessons</b></div>{GRAIN}</body></html>"""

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
