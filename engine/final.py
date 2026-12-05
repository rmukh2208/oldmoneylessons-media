"""Month of chart-first posts, Dec 15 – Jan 14."""
import math, statistics as st
import omlib
from omlib import fig, style, save, page, render, gline, OUT, plt, YEARS
import matplotlib
def theme(n):
    globals().update(omlib.set_theme(n))
theme('navy')
from build3 import R

SW, LV, IF, HR = "Sounds Wrong. It's True.", "The Long View", "Investor Files", "History Rhymes"

# ---- reuse prototype charts A–D with final series/numbers ----
body = open("/home/claude/v2/proto_body.py").read()
for a, b in [('page("The Long Way Back", "07",', 'page(LV, "02",'),
             ('page("Sounds Wrong. It\'s True.", "03",', 'page(LV, "01",'),
             ('page("Sounds Wrong. It\'s True.", "04",', 'page(SW, "03",'),
             ('page("History Rhymes", "01",', 'page(HR, "03",')]:
    assert a in body, a; body = body.replace(a, b)
body = "theme('navy')\n" + body.replace('# ---------- C.', "theme('plum')\n# ---------- C.").replace('# ---------- D.', "theme('oxblood')\n# ---------- D.")
body = body.replace('color="white" if c != GOLD else INK', 'color="white" if c == RED else DARK').replace('#C08A1E', '#F2C14E').replace('#B23A2E', '#FF6B6B')
body = body.replace('ax.plot(xs, ys, color=INK, lw=4)', 'gline(ax, xs, ys, INK, 6)').replace('alpha=.18, interpolate=True', 'alpha=.28, interpolate=True')
exec(body)

def ann_ax(ax, xy, xytext, t, ha="left", color=None):
    ax.annotate(t, xy, xytext, fontsize=24, fontweight="bold", color=color or INK, ha=ha, va="center",
                arrowprops=dict(arrowstyle="-", color=INK, lw=1.5))

theme('green')
# ---- IF01 Buffett ----
BRK = [49.5,-3.4,13.3,77.8,19.4,-4.6,80.5,8.1,-2.5,-48.7,2.5,129.3,46.8,14.5,102.5,32.8,31.8,38.4,69.0,-2.7,93.7,14.2,4.6,59.3,84.6,-23.1,35.6,29.8,38.9,25.0,57.4,6.2,34.9,52.2,-19.9,26.6,6.5,-3.8,15.8,4.3,0.8,24.1,28.7,-31.8,2.7,21.4,-4.7,16.8,32.7,27.0,-12.5,23.4,21.9,2.8,11.0,2.4,29.6,4.0,15.8,25.5,10.9]
SPB = [10.0,-11.7,30.9,11.0,-8.4,3.9,14.6,18.9,-14.8,-26.4,37.2,23.6,-7.4,6.4,18.2,32.3,-5.0,21.4,22.4,6.1,31.6,18.6,5.1,16.6,31.7,-3.1,30.5,7.6,10.1,1.3,37.6,23.0,33.4,28.6,21.0,-9.1,-11.9,-22.1,28.7,10.9,4.9,15.8,5.5,-37.0,26.5,15.1,2.1,16.0,32.4,13.7,1.4,12.0,21.8,-4.4,31.5,18.4,28.7,-18.1,26.3,25.0,17.9]
assert len(BRK) == len(SPB) == 61
yb = list(range(1964, 2026)); vb, vs = [1000], [1000]
for a, b in zip(BRK, SPB): vb.append(vb[-1] * (1 + a / 100)); vs.append(vs[-1] * (1 + b / 100))
lag = sum(1 for a, b in zip(BRK, SPB) if a < b)
f = fig(1000, 760); ax = f.add_axes([0.1, 0.08, 0.76, 0.88]); style(ax)
ax.set_yscale("log"); gline(ax, yb, vb, GOLD, 7); gline(ax, yb, vs, MUTED, 5)
ax.set_yticks([1e3, 1e4, 1e5, 1e6, 1e7, 1e8]); ax.set_yticklabels(["$1k", "$10k", "$100k", "$1M", "$10M", "$100M"])
ax.minorticks_off(); ax.set_xlim(1963, 2026); ax.set_ylim(500, 2e8); ax.set_xticks([1965, 1985, 2005, 2025])
ax.text(2026.5, vb[-1], f"Berkshire\n${vb[-1]/1e6:.0f}M", fontsize=26, fontweight="bold", color=GOLD, va="center", clip_on=False)
ax.text(2026.5, vs[-1], f"S&P 500\n${vs[-1]/1e3:,.0f}k", fontsize=26, fontweight="bold", color=MUTED, va="center", clip_on=False)
ann_ax(ax, (1974, vb[10]), (1979, 2.5e4), "1974: −49%.\nHe kept going.")
ann_ax(ax, (1999, vb[35]), (1985, 3.5e7), "1999: −20% as dot-com\nsoared. Critics wrote him off.", ha="left")
c = save(f, "IF01")
render("IF01_buffett", page(IF, "01",
    f"$1,000 with Warren Buffett in 1965 became ${vb[-1]/1e6:.0f} million.",
    f"Warren Buffett, 1930–2026. Berkshire Hathaway stock vs. the S&P 500 with dividends, 1965–2025, log scale. He lagged the index in {lag} of 61 years, yet ended up with about {vb[-1]/vs[-1]:.0f}× as much money.", 268,
    c, 440, 1000, "Berkshire Hathaway shareholder letters"))

theme('plum')
# ---- SW01 +50/-50 (2 slides) ----
quiz_css = f""".tf{{position:absolute;left:72px;right:72px;top:560px;display:flex;gap:36px}}
.tf div{{flex:1;height:280px;border:5px solid;border-radius:20px;display:flex;align-items:center;justify-content:center;font-family:Anton;font-size:110px}}
.swipe{{position:absolute;left:72px;right:72px;top:900px;font-size:32px;font-weight:700}}"""
quiz = lambda: f"""<div class=tf><div style="border-color:{GREEN};color:{GREEN}">TRUE</div><div style="border-color:{RED};color:{RED}">FALSE</div></div>
<div class=swipe>Comment your answer, then swipe for the data →</div>"""
render("SW01_a", page(SW, "01", "True or false: up 50%, then down 50%, leaves you 25% poorer.",
    "Same size gain, same size loss.", 330, None, 0, 0, "Simple arithmetic", quiz(), quiz_css))
sw = [10, 20, 30, 40, 50, 60, 70, 80]
f = fig(1000, 700); ax = f.add_axes([0.1, 0.12, 0.88, 0.84]); style(ax)
loss = [s * s / 100 for s in sw]
ax.bar(range(len(sw)), loss, color=[RED if s == 50 else INK for s in sw], width=0.62)
for i, (s, l) in enumerate(zip(sw, loss)):
    ax.text(i, l + 1.5, f"−{l:.0f}%", ha="center", fontsize=26, fontweight="bold", color=RED if s == 50 else INK)
ax.set_xticks(range(len(sw))); ax.set_xticklabels([f"±{s}%" for s in sw], fontsize=24, fontweight="semibold", color=INK)
ax.set_yticks([0, 20, 40, 60]); ax.set_yticklabels(["0%", "−20%", "−40%", "−60%"]); ax.set_ylim(0, 72)
c = save(f, "SW01")
render("SW01_b", page(SW, "01", "True. You end up 25% poorer.",
    "Gain a percentage, then lose the same percentage: here's how far below your starting point you end up. Bigger swings dig deeper holes.", 200,
    c, 380, 1000, "Simple math: $100 × 1.5 × 0.5 = $75",
    f"<div style='position:absolute;left:72px;right:72px;top:1110px;font-size:30px;line-height:1.35'>That's why a 50% loss needs a <b style='color:{RED}'>100% gain</b> to get back to even.</div>"))

theme('oxblood')
# ---- HR01 housing ----
P = {1975:(154100,62900),1976:(154800,64900),1977:(161400,66300),1978:(171600,69200),1979:(176600,70200),1980:(170700,67300),1981:(164200,65400),1982:(160100,65700),1983:(159800,65000),1984:(160500,68500),1985:(165000,69300),1986:(176000,71600),1987:(183400,73600),1988:(187800,74100),1989:(189200,74700),1990:(184300,72100),
1991:(178500,70300),1992:(177800,69700),1993:(176800,68200),1994:(178300,68300),1995:(178200,70700),1996:(178300,71300),1997:(179700,73000),1998:(186800,75800),1999:(194400,77800),2000:(200500,79900),2001:(209300,78900),2002:(222500,78300),2003:(234300,76300),2004:(249600,75900),2005:(265700,75700),2006:(272700,76300),2007:(265700,78100),2008:(233600,75900),2009:(221800,72400),2010:(209700,70500),2011:(192900,68300),2012:(194200,69800),2013:(205300,71200),2014:(213000,72100),2015:(226800,78000),2016:(238800,83500),2017:(249500,84600),2018:(259500,87400),
2019:(269600,92700),2020:(288800,92400),2021:(318400,94200),2022:(331000,92100),2023:(337900,96000),2024:(350000,100900)}
assert len(P) == 50
xs = list(P); pr = [P[y][0] / P[1975][0] * 100 - 100 for y in xs]; inc = [P[y][1] / P[1975][1] * 100 - 100 for y in xs]
f = fig(1000, 740); ax = f.add_axes([0.09, 0.09, 0.72, 0.87]); style(ax)
ax.fill_between(xs, inc, pr, color=RED, alpha=.22, lw=0)
gline(ax, xs, pr, RED, 7); gline(ax, xs, inc, INK, 6)
ax.axhline(0, color=INK, lw=2)
ax.text(2025.3, pr[-1], f"Home price\n+{pr[-1]:.0f}%", fontsize=26, fontweight="bold", color=RED, va="center", clip_on=False)
ax.text(2025.3, inc[-1], f"Under-40\nincome\n+{inc[-1]:.0f}%", fontsize=26, fontweight="bold", va="center", clip_on=False)
ann_ax(ax, (2006, pr[2006 - 1975]), (1986, 95), "2006 bubble peak:\nprice = 3.6× income")
ax.set_yticks([0, 50, 100]); ax.set_yticklabels(["0%", "+50%", "+100%"]); ax.set_ylim(-8, 140); ax.set_xlim(1974, 2025)
ax.set_xticks([1975, 1985, 1995, 2005, 2015, 2024])
c = save(f, "HR01")
render("HR01_housing", page(HR, "01",
    f"Since 1975, home prices have risen about twice as much as young households' incomes.",
    f"After inflation: the median U.S. home price (+{pr[-1]:.0f}%) vs. the median income of households headed by someone under 40 (+{inc[-1]:.0f}%). A home went from {P[1975][0]/P[1975][1]:.1f} years of income to {P[2024][0]/P[2024][1]:.1f}.", 268,
    c, 450, 1000, "Pew Research Center analysis of Census data"))

theme('plum')
# ---- SW02 Santa rally (2 slides) ----
render("SW02_a", page(SW, "02", "True or false: stocks usually rise over the holidays.",
    "The 'Santa Claus rally': the last 5 trading days of the year plus the first 2 of the next. This year: Dec 24 – Jan 5.", 330, None, 0, 0, "Simple arithmetic", quiz(), quiz_css.replace("top:560px", "top:600px").replace("top:900px", "top:940px")))
f = fig(1000, 380); ax = f.add_axes([0.25, 0.08, 0.62, 0.84]); style(ax, ygrid=False)
ax.barh([1, 0], [1.3, 0.2], color=[GREEN, MUTED], height=0.56)
ax.set_yticks([1, 0]); ax.set_yticklabels(["Santa Claus\nrally", "Typical\n7 days"], fontsize=26, fontweight="bold", color=INK)
for y, v in [(1, 1.3), (0, 0.2)]:
    ax.text(v + 0.05, y, f"+{v}%", va="center", fontsize=32, fontweight="bold")
ax.set_xticks([]); ax.spines["bottom"].set_visible(False); ax.set_xlim(0, 1.7)
c = save(f, "SW02")
dots = "".join(f"<i style='display:block;width:72px;height:16px;border-radius:3px;background:{GREEN if i < 78 else RED}'></i>" for i in range(100))
render("SW02_b", page(SW, "02", "Mostly true, but Santa is no sure thing.",
    "S&P 500 since 1950: average return over the 7 trading days, and how often it was positive.", 200,
    c, 380, 1000, "Stock Trader's Almanac; LPL Research (1950–2025)",
    f"""<div style="position:absolute;left:72px;right:72px;top:800px;font-size:30px;font-weight:700">Positive in 78% of years <span style='color:{RED}'>· negative in 22%</span></div>
<div style="position:absolute;left:72px;right:72px;top:855px;display:grid;grid-template-columns:repeat(10,1fr);gap:8px">{dots}</div>
<div style="position:absolute;left:72px;right:72px;top:1150px;font-size:30px;line-height:1.35">And it has failed three years running. Patterns are tendencies, not promises.</div>"""))

theme('navy')
# ---- LV03 asset classes ----
TB = [3.08,3.16,4.55,2.31,1.07,0.96,0.28,0.17,0.17,0.28,0.07,0.05,0.04,0.13,0.34,0.38,0.38,0.38,0.38,0.60,1.05,1.12,1.20,1.52,1.72,1.89,0.94,1.72,2.62,3.22,1.77,3.39,2.87,2.35,2.77,3.16,3.55,3.95,4.86,4.29,5.34,6.67,6.39,4.33,4.06,7.04,7.85,5.79,4.98,5.26,7.18,10.05,11.39,14.04,11.09,8.95,9.92,7.72,6.15,5.96,6.89,8.39,7.75,5.54,3.51,3.07,4.37,5.66,5.15,5.20,4.91,4.78,6.00,3.48,1.64,1.03,1.40,3.22,4.85,4.48,1.40,0.15,0.14,0.05,0.09,0.06,0.03,0.05,0.32,0.95,1.97,2.11,0.36,0.04,2.09,5.28,5.18,4.21]
TBD = [0.84,4.20,4.54,-2.56,8.79,1.86,7.96,4.47,5.02,1.38,4.21,4.41,5.40,-2.02,2.29,2.49,2.58,3.80,3.13,0.92,1.95,4.66,0.43,-0.30,2.27,4.14,3.29,-1.34,-2.26,6.80,-2.10,-2.65,11.64,2.06,5.69,1.68,3.73,0.72,2.91,-1.58,3.27,-5.01,16.75,9.79,2.82,3.66,1.99,3.61,15.98,1.29,-0.78,0.67,-2.99,8.20,32.81,3.20,13.73,25.71,24.28,-4.96,8.22,17.69,6.24,15.00,9.36,14.21,-8.04,23.48,1.43,9.94,14.92,-8.25,16.66,5.57,15.12,0.38,4.49,2.87,1.96,10.21,20.10,-11.12,8.46,16.04,2.97,-9.10,10.75,1.28,0.69,2.80,-0.02,9.64,11.33,-4.42,-17.83,3.88,-1.64,7.80]
RE = [1.49,-2.06,-4.30,-8.15,-10.47,-3.81,2.91,9.77,3.22,2.56,-0.87,-1.30,3.31,-8.38,3.33,11.45,16.58,11.78,24.10,21.26,2.06,0.09,3.64,6.05,4.41,11.52,0.92,0.00,0.91,2.72,0.66,0.11,0.77,0.98,0.32,2.14,1.26,1.66,1.22,2.32,4.13,6.99,8.22,4.24,2.98,3.42,10.07,6.77,8.18,14.65,15.72,13.74,7.40,5.10,0.56,4.75,4.68,7.47,9.61,7.85,7.22,4.39,-0.69,-0.17,0.82,2.16,2.52,1.79,2.43,4.02,6.44,7.68,9.29,6.68,9.56,9.81,13.64,13.51,1.73,-5.40,-12.00,-3.85,-4.12,-3.89,6.44,10.72,4.50,5.19,5.31,6.21,4.52,3.69,10.43,18.86,5.65,5.68,3.96,1.58]
GD = [0.10,-0.15,0.10,-17.38,21.28,27.26,31.75,0.43,0.09,-0.23,0.17,-1.23,-1.66,0.00,0.00,0.00,0.00,2.54,0.00,0.00,0.00,-8.70,9.56,0.00,-0.35,0.69,0.57,-0.03,-0.11,-0.11,0.43,0.00,0.48,-0.06,-0.06,-0.40,0.03,0.06,0.03,-0.51,12.47,5.01,-9.45,16.69,48.78,72.96,66.15,-24.80,-4.10,22.64,37.01,126.55,15.19,-32.60,15.62,-16.80,-19.38,6.00,18.96,24.53,-15.26,-2.84,-3.11,-8.56,-5.73,17.68,-2.17,0.98,-4.59,-21.41,-0.83,0.85,-5.44,0.75,25.57,19.89,4.65,17.77,23.20,31.92,4.32,25.04,29.24,12.02,5.68,-27.61,0.12,-12.11,8.10,12.66,-0.93,19.08,24.17,-3.75,0.55,13.26,25.96,66.22]
for L in (TB, TBD, RE, GD): assert len(L) == 98
def path(rs):
    v = [1.0]
    for r in rs: v.append(v[-1] * (1 + r / 100))
    return v
yy = list(range(1927, 2026))
series = [("Stocks", path(R), INK, 7), ("Gold", path(GD), GOLD, 5), ("10-yr Treasuries", path(TBD), GREEN, 5), ("Home prices", path(RE), "#8FB8FF", 5), ("Cash (T-bills)", path(TB), MUTED, 5)]
f = fig(1000, 800); ax = f.add_axes([0.1, 0.07, 0.62, 0.9]); style(ax); ax.set_yscale("log")
ends = []
for n, v, c, w in series:
    gline(ax, yy, v, c, w); ends.append((n, v[-1], c))
ends.sort(key=lambda e: -e[1]); lasty = None
for n, val, c in ends:
    y = val if lasty is None or val < lasty / 1.75 else lasty / 1.75
    lasty = y
    lab = f"${val:,.0f}" if val >= 10 else f"${val:.2f}"
    ax.text(2027, y, f"{n}  {lab}", fontsize=24, fontweight="bold", color=c, va="center", clip_on=False)
ax.set_yticks([1, 10, 100, 1000, 10000]); ax.set_yticklabels(["$1", "$10", "$100", "$1k", "$10k"])
ax.minorticks_off(); ax.set_xlim(1927, 2026); ax.set_xticks([1930, 1960, 1990, 2025]); ax.set_ylim(0.25, 2.5e4)
c = save(f, "LV03")
sv = path(R)[-1]; gv = path(GD)[-1]
render("LV03_asset_classes", page(LV, "03",
    f"$1 invested in 1928. Stocks made it ${sv:,.0f}. Gold made it ${gv:,.0f}.",
    "Growth of $1, any income reinvested, 1928–2025. Prices rose about 19× over the same years. Home prices exclude rent; gold's price was fixed until the early 1970s. Log scale.", 268,
    c, 440, 1000, "Aswath Damodaran, NYU Stern"))

theme('oxblood')
# ---- HR02 Bitcoin genesis (story) ----
render("HR02_bitcoin", page(HR, "02", "Bitcoin's first block carried a bank-bailout headline.",
    "On Jan 3, 2009, Satoshi Nakamoto embedded that morning's front page of The Times in Bitcoin's 'genesis block.' The 50 bitcoins it created can never be spent.", 268,
    None, 0, 0, "Bitcoin genesis block; The Times, Jan 3, 2009",
    f"""<div style="position:absolute;left:100px;right:100px;top:560px;background:#F7F1E6;color:#141414;border:2px solid #141414;padding:34px 40px 40px;box-shadow:14px 14px 0 {GOLD}">
<div style="display:flex;justify-content:space-between;border-bottom:3px double #141414;padding-bottom:10px;font-family:Lora;font-size:28px;font-weight:700"><span>THE TIMES</span><span>3 JANUARY 2009</span></div>
<div style="font-family:Lora;font-weight:700;font-size:64px;line-height:1.08;margin-top:22px">Chancellor on brink of second bailout for banks</div></div>
<div style="position:absolute;left:100px;right:100px;top:960px;font-family:'DejaVu Sans Mono',monospace;font-size:24px;line-height:1.5;color:{DEK};word-break:break-all">Block #0 · 2009-01-03 18:15:05 UTC<br>hash 000000000019d6689c085ae1658<br>31e934ff763ae46a2a6c172b3f1b60a8ce26f</div>"""))

theme('green')
# ---- IF02 Templeton ----
cells = "".join(f"<i style='display:block;width:58px;height:58px;border-radius:6px;background:{INK if i < 100 else RED}'></i>" for i in range(104))
render("IF02_templeton", page(IF, "02", "1939: with war breaking out, he bought every stock under $1.",
    "John Templeton borrowed $10,000 and bought 100 shares of each of 104 companies trading below $1. 34 were in bankruptcy.", 268,
    None, 0, 0, "Motley Fool; Nasdaq; Templeton biographies",
    f"""<div style="position:absolute;left:72px;top:450px;display:grid;grid-template-columns:repeat(13,58px);gap:8px">{cells}</div>
<div style="position:absolute;left:72px;top:1000px;font-size:28px;font-weight:700">■ 100 made money &nbsp; <span style="color:{RED}">■ 4 went to zero</span></div>
<div style="position:absolute;left:72px;right:72px;top:1060px;display:flex;gap:60px">
<div><div style="font-size:24px;color:{MUTED};font-weight:700">INVESTED</div><div style="font-family:Anton;font-size:80px">$10,000</div></div>
<div><div style="font-size:24px;color:{MUTED};font-weight:700">SOLD NEAR WAR'S END FOR</div><div style="font-family:Anton;font-size:80px;color:{GREEN}">~$40,000</div></div></div>"""))

theme('plum')
# ---- SW04 missing best days ----
f = fig(1000, 620); ax = f.add_axes([0.25, 0.06, 0.6, 0.9]); style(ax, ygrid=False)
labs = ["Stayed invested", "Missed 10\nbest days", "Missed 20", "Missed 30"]; vals = [10.4, 6.1, 3.6, 1.4]
ax.barh(range(4)[::-1], vals, color=[INK, RED, RED, RED], height=0.6)
ax.set_yticks(range(4)[::-1]); ax.set_yticklabels(labs, fontsize=26, fontweight="bold", color=INK)
for y, v, d in zip(range(4)[::-1], vals, ["$71,750", "$32,871", "", ""]):
    ax.text(v + 0.2, y, f"{v}%/yr" + (f"\n{d}" if d else ""), va="center", fontsize=28, fontweight="bold")
ax.set_xticks([]); ax.spines["bottom"].set_visible(False); ax.set_xlim(0, 14)
c = save(f, "SW04")
render("SW04_best_days", page(SW, "04", "Miss the 10 best days, lose over half your gains.",
    "$10,000 in the S&P 500 over 20 years (2005–2024): annual return and ending value.", 268,
    c, 400, 1000, "J.P. Morgan Asset Management, Guide to Retirement",
    f"<div style='position:absolute;left:72px;right:72px;top:1060px;font-size:30px;line-height:1.35;border-left:6px solid {GOLD};padding-left:24px'><b>The catch:</b> 7 of the 10 best days came within two weeks of the 10 worst. Selling in a panic usually means missing the rebound.</div>"))

theme('green')
# ---- IF03 LTCM ----
f = fig(1000, 620); ax = f.add_axes([0.1, 0.12, 0.88, 0.84]); style(ax)
yrs3 = ["1994", "1995", "1996", "1998"]; rv = [21, 43, 41, -92]
ax.bar(range(4), rv, color=[INK, INK, INK, RED], width=0.6)
for i, v in enumerate(rv):
    ax.text(i, v + (4 if v > 0 else -6), f"{v:+d}%" if v > 0 else "−90%+", ha="center", va="bottom" if v > 0 else "top", fontsize=30, fontweight="bold", color=RED if v < 0 else INK)
ax.axhline(0, color=INK, lw=2)
ax.set_xticks(range(4)); ax.set_xticklabels(yrs3, fontsize=26, fontweight="bold", color=INK)
ax.set_yticks([-80, -40, 0, 40]); ax.set_yticklabels(["−80%", "−40%", "0%", "+40%"]); ax.set_ylim(-118, 62); ax.spines["bottom"].set_visible(False)
c = save(f, "IF03")
render("IF03_ltcm", page(IF, "03", "Two Nobel laureates. Huge leverage. A $4.6B collapse.",
    "Long-Term Capital Management's returns after fees in its first three years, then 1998, when it lost more than 90% of its capital in under four months.", 268,
    c, 440, 1000, "Federal Reserve History; Damodaran, NYU Stern",
    f"<div style='position:absolute;left:72px;right:72px;top:1080px;font-size:30px;line-height:1.35'>On Sept 23, 1998, the New York Fed gathered <b>14 banks</b> to put in <b style='color:{RED}'>$3.6 billion</b> and wind it down without a fire sale.</div>"))
print("done; Buffett", round(vb[-1]), round(vs[-1]), lag, "stocks", round(sv), "gold", round(gv))
