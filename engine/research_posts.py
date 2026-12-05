"""Four original-research posts in the dark chart-first style."""
import re, statistics as st
import omlib
from omlib import fig, style, save, page, render, gline, plt
def theme(n): globals().update(omlib.set_theme(n))
from build3 import R as STK

src = open("/home/claude/v2/final.py").read()
def grab(name):
    m = re.search(rf"^{name} = \[(.*?)\]", src, re.M | re.S); return [float(x) for x in m.group(1).replace("\n", "").split(",")]
TB, TBD, GD = grab("TB"), grab("TBD"), grab("GD")
INF = [float(x) for x in re.search(r"^INF = \[(.*?)\]", open("/home/claude/v2/research.py").read(), re.M | re.S).group(1).split(",")]
Y = list(range(1928, 2026)); N = len(Y)
real = lambda rs: [(1 + r / 100) / (1 + i / 100) - 1 for r, i in zip(rs, INF)]
RS, RB, RT, RG = real(STK), real(TBD), real(TB), real(GD)
LV, SW, HR = "The Long View", "Sounds Wrong. It's True.", "History Rhymes"

def path(rs):
    v = [1.0]
    for r in rs: v.append(v[-1] * (1 + r))
    return v
def longest(rs, after=1927):
    v = path(rs); pk, start, best = 0, None, None
    for i, x in enumerate(v):
        yr = 1927 + i
        if yr < after: continue
        if x >= pk:
            if start is not None and (best is None or yr - start > best[2]): best = (start, yr, yr - start)
            pk, start = x, None
        elif start is None: start = yr - 1
    if start is not None and (best is None or 2025 - start > best[2]): best = (start, None, 2025 - start)
    return best

# ================= LV04 safe assets' longest losing streaks =================
theme('navy')
rows = [("Stocks", longest(RS), INK), ("Gold*", longest(RG, after=1975), GOLD), ("10-yr Treasuries", longest(RB), "#8FB8FF"), ("Cash (T-bills)", longest(RT), RED)]
print("LV04", rows)
f = fig(1000, 640); ax = f.add_axes([0.04, 0.12, 0.92, 0.86]); style(ax, ygrid=False)
for i, (n, (a, b, d), c) in enumerate(rows):
    y = 3 - i; end = b or 2025
    ax.barh(y, end - a, left=a, height=0.36, color=c, zorder=3)
    ax.text(a, y + 0.3, n, fontsize=28, fontweight="bold", color=INK, va="bottom")
    right = end < 2005
    ax.text(end + 1.2 if right else a - 1.2, y, f"{d} years", fontsize=34, fontweight="bold", color=c, va="center", ha="left" if right else "right")
    ax.text(end + 1.2 if right else a - 1.2, y - 0.3, f"{a}–{b}" if b else f"{a}–today", fontsize=22, color=MUTED, va="center", ha="left" if right else "right")
ax.set_xlim(1925, 2028); ax.set_ylim(-0.75, 3.85); ax.set_yticks([])
ax.set_xticks([1930, 1950, 1970, 1990, 2010]); ax.grid(axis="x", color=GRID, lw=2); ax.set_axisbelow(True)
c = save(f, "LV04")
render("LV04_safe_streaks", page(LV, "04",
    "After inflation, the “safe” assets had the longest losing streaks.",
    "The longest each asset went being worth less, after inflation, than at an earlier peak, 1928–2025.", 0,
    c, 400, 1000, "Damodaran, NYU Stern; BLS CPI. *Gold measured from 1975, after the dollar's gold peg ended",
    f"<div style='position:absolute;left:72px;right:72px;top:1080px;font-size:30px;line-height:1.35;border-left:6px solid {GOLD};padding-left:24px'>Cash peaked in real terms in 2008 and <b>still hasn't recovered</b>. “Safe” means smaller dips, not keeping up with prices.</div>"))

# ================= LV05 same habit, 5x difference =================
theme('navy')
res = []
for a in range(N - 29):
    w = 0
    for i in range(a, a + 30): w = (w + 1000) * (1 + RS[i])
    res.append(w / 1e3)
starts = Y[:N - 29]; lo, hi = res.index(min(res)), res.index(max(res)); med = st.median(res)
print("LV05", starts[lo], round(res[lo]), starts[hi], round(res[hi]), round(med))
f = fig(1000, 640); ax = f.add_axes([0.1, 0.1, 0.88, 0.86]); style(ax)
cols = [GOLD if i == hi else RED if i == lo else "#5B6B92" for i in range(len(res))]
ax.bar(starts, res, color=cols, width=0.72, zorder=3)
ax.axhline(30, color=INK, lw=2.5, ls=(0, (4, 4)), zorder=4)
ax.text(1997.5, 36, "You put in $30k", fontsize=24, fontweight="bold", color=INK, ha="right", va="bottom", zorder=6, bbox=dict(fc=DARK, ec="none", pad=4))
ax.text(starts[hi] + 1.5, res[hi], f"Started {starts[hi]}\n${res[hi]:.0f}k", fontsize=28, fontweight="bold", color=GOLD, va="top")
ax.annotate(f"Started {starts[lo]}\n${res[lo]:.0f}k", (starts[lo], res[lo] + 2), (1945.6, 92), fontsize=28, fontweight="bold", color=RED, ha="left", va="bottom", arrowprops=dict(arrowstyle="-", color=RED, lw=2.5))
ax.set_xlim(1926, 1998); ax.set_xticks([1930, 1950, 1970, 1990]); ax.set_ylim(0, 245)
ax.set_yticks([0, 50, 100, 150, 200]); ax.set_yticklabels(["$0", "$50k", "$100k", "$150k", "$200k"])
c = save(f, "LV05")
render("LV05_saver_luck", page(LV, "06",
    f"Same habit, {res[hi]/res[lo]:.0f}× the result. It depends when you start.",
    "Ending value of investing $1,000 a year in the S&P 500 for 30 years, in today's dollars. Each bar is a starting year.", 0,
    c, 400, 1000, "Damodaran, NYU Stern; BLS CPI. Dividends reinvested, no fees or taxes",
    f"<div style='position:absolute;left:72px;right:72px;top:1080px;font-size:30px;line-height:1.35;border-left:6px solid {GOLD};padding-left:24px'>The best start was 1970: a decade of bad markets meant <b>buying cheap for years</b>. The lesson isn't timing. It's that bad early years help savers.</div>"))

# ================= SW04 buy the dip loses =================
theme('plum')
def steady(a, b):
    w = 0
    for i in range(a, b): w = (w + 1000) * (1 + STK[i] / 100)
    return w
def dip(a, b):
    w = cash = 0
    for i in range(a, b):
        cash += 1000
        if i > 0 and STK[i - 1] < 0: w += cash; cash = 0
        w *= 1 + STK[i] / 100; cash *= 1 + TB[i] / 100
    return w + cash
diff = [(dip(a, a + 30) / steady(a, a + 30) - 1) * 100 for a in range(N - 29)]
losses = sum(d < 0 for d in diff); print("SW04", losses, len(diff), round(st.median(diff), 1))
f = fig(1000, 600); ax = f.add_axes([0.1, 0.1, 0.88, 0.86]); style(ax)
ax.bar(starts, diff, color=[GREEN if d > 0 else RED for d in diff], width=0.72, zorder=3)
ax.axhline(0, color=INK, lw=2.5, zorder=4)
ax.set_xlim(1926, 1998); ax.set_xticks([1930, 1950, 1970, 1990])
lim = max(abs(min(diff)), max(diff)) * 1.15; ax.set_ylim(-lim, lim * 0.85)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:+.0f}%" if v else "0%"))
ax.text(1927, lim * 0.6, "Dip-buyer ahead", fontsize=26, fontweight="bold", color=GREEN, va="center")
ax.text(1927, -lim * 0.85, "Dip-buyer behind", fontsize=26, fontweight="bold", color=RED, va="center")
c = save(f, "SW04b")
render("SW04_buy_the_dip", page(SW, "05",
    f"Waiting to “buy the dip” lost in {losses} of {len(diff)} periods.",
    "Investor A puts $1,000 into stocks every year. Investor B saves it in cash and invests only after a down year. Each bar is a 30-year stretch, by starting year: how far ahead or behind B finished.", 0,
    c, 450, 1000, "Original analysis of Damodaran (NYU Stern) S&P 500 and T-bill returns",
    f"<div style='position:absolute;left:72px;right:72px;top:1090px;font-size:30px;line-height:1.35;border-left:6px solid {GOLD};padding-left:24px'>Stocks rose in <b>73% of years</b>. Cash waiting for a dip usually missed more gains than the dip saved.</div>"))

# ================= HR02 mortgage burden vs 1981 =================
theme('oxblood')
P = {int(y): (int(p), int(i)) for y, p, i in re.findall(r"(\d{4}):\((\d+),(\d+)\)", src)}
MR = {int(k): float(v) for k, v in re.findall(r"(\d{4}):(\d+\.\d+)", open("/home/claude/v2/proto_body.py").read())}
def pmt(L, r): r = r / 1200; return L * r / (1 - (1 + r) ** -360)
yrs = sorted(y for y in P if y in MR)
b = [pmt(0.8 * P[y][0], MR[y]) * 12 / P[y][1] * 100 for y in yrs]
B = dict(zip(yrs, b)); print("HR02", {y: round(B[y], 1) for y in (1981, 2006, 2012, 2024)})
def card(y, col):
    p, inc = P[y]; m = pmt(0.8 * p, MR[y]); sh = m * 12 / inc * 100
    row = lambda k, v, c=INK: f"<div style='display:flex;justify-content:space-between;padding:12px 0;border-bottom:2px solid {GRID}'><span style='color:{MUTED};font-weight:600'>{k}</span><b style='color:{c}'>{v}</b></div>"
    return f"""<div style='flex:1;background:rgba(255,255,255,.04);border:2px solid {col};border-radius:18px;padding:26px 30px;font-size:27px'>
<div style='font-family:Anton;font-size:64px;color:{col};line-height:1'>{y}</div>
{row('Median home', f'${p/1000:,.0f}k')}{row('Mortgage rate', f'{MR[y]:.1f}%')}{row('Monthly payment', f'${m:,.0f}')}{row('Monthly income', f'${inc/12:,.0f}')}
<div style='margin-top:18px;font-size:24px;color:{MUTED};font-weight:700'>PAYMENT ÷ INCOME</div><div style='font-family:Anton;font-size:96px;color:{col};line-height:1.05'>{sh:.0f}%</div></div>"""
cards = f"<div style='position:absolute;left:72px;right:72px;top:420px;display:flex;gap:32px'>{card(1981, RED)}{card(2024, GOLD)}</div>"
render("HR02_mortgage_burden", page(HR, "02",
    "Same mortgage payment as 1981. A much smaller bite of income.",
    "A median home with 20% down and a 30-year fixed loan, for a typical household headed by someone under 40. All in 2024 dollars.", 0,
    None, 0, 0, "Original analysis of Pew Research price and income data; Freddie Mac rates",
    cards + f"<div style='position:absolute;left:72px;right:72px;top:1010px;font-size:28px;line-height:1.35;border-left:6px solid {GOLD};padding-left:24px'>1981 had cheap homes and 16% rates. Today it's pricey homes and 7% rates. <b>The catch:</b> taxes, insurance and the down payment have all jumped, and they aren't counted here.</div>"))
print("done")
