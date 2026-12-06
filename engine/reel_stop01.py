"""Reel: Sam invests $500/mo from 25 to 35, then stops. Lee invests from 35 to 65. Real S&P 500. All numbers computed here."""
from reelkit import *
import statistics as st, reelkit
from matplotlib.patches import Ellipse
exec(open('research_posts.py').read().split('# ================= LV04')[0])
C = 6000.0
def path(start, dep):
    w, out = 0.0, [0.0]
    for i, k in enumerate(range(start, start + 40)): w = (w + (C if i in dep else 0)) * (1 + RS[k]); out.append(w)
    return out
SAMD, LEED = range(0, 10), range(10, 40)
res = [(Y[s], path(s, SAMD)[-1], path(s, LEED)[-1]) for s in range(N - 39)]
n_win = len(res); sam_wins = sum(a > b for _, a, b in res)
S0 = N - 40; SAM, LEE = path(S0, SAMD), path(S0, LEED); X = list(range(25, 66))
print(dict(n_win=n_win, sam_wins=sam_wins, sam=round(SAM[-1]), lee=round(LEE[-1]), start=Y[S0], lose=[y for y, a, b in res if a <= b]))
SC, LC = GOLD, BLUE
km = lambda v: f"${v/1e6:.2f}M" if v >= 1e6 else f"${v/1e3:,.0f}K"
f, card, BG = setup("navy", "Market History", "Sam invests from 25 to 35.\nLee invests from 35 to 65.", "Damodaran (NYU Stern) S&P 500 returns; BLS CPI")
f.text(0.07, 0.742, "\\$500 a month each in the S&P 500. Who has more at 65?", fontsize=29, color=INK, va="top")
f.text(0.07, 0.719, f"Real returns {Y[S0]} to {Y[-1]}, in 2025 dollars. No taxes or fees.\nPast returns don't guarantee future results.", fontsize=21, color=MUTED, va="top", linespacing=1.3)
ov = f.add_axes([0, 0, 1, 1]); ov.set_xlim(0, 1); ov.set_ylim(0, 1); ov.axis("off"); ov.patch.set_alpha(0); ov.set_zorder(3)
for cx, c, letter in ((0.115, SC, "S"), (0.545, LC, "L")):
    ov.add_patch(Ellipse((cx, 0.654), 0.075, 0.075 * 1080 / 1920, fc=BG, ec=c, lw=5))
    ov.text(cx, 0.6535, letter, ha="center", va="center", fontsize=46, family="Lora", color=c)
nS = f.text(0.175, 0.636, "", fontsize=84, family="Anton", color=SC); nL = f.text(0.605, 0.636, "", fontsize=84, family="Anton", color=LC)
lS = f.text(0.175, 0.628, "", fontsize=24, fontweight="bold", color=SC, va="top"); lL = f.text(0.605, 0.628, "", fontsize=24, fontweight="bold", color=LC, va="top")
ax = f.add_axes([0.17, 0.43, 0.62, 0.155]); style_ax(ax, BG); ax.set_xlim(25, 65 + 9); zoom = ZoomFollow(ax, min_top=60000)
ax.set_xticks([25, 35, 45, 55, 65]); ax.set_xticklabels(["Age 25", "35", "45", "55", "65"])
ax.axvspan(25, 35, color=SC, alpha=.13, lw=0); ax.text(30, 0.97, "Sam\ninvests", transform=ax.get_xaxis_transform(), ha="center", va="top", fontsize=20, fontweight="bold", color=SC)
ax.axvspan(35, 65, color=LC, alpha=.10, lw=0); ax.text(50, 0.97, "Lee invests", transform=ax.get_xaxis_transform(), ha="center", va="top", fontsize=20, fontweight="bold", color=LC)
INS = [C * min(a - 25, 10) for a in X]; INL = [C * max(0, min(a - 35, 30)) for a in X]
dS, = ax.plot([], [], color=SC, lw=3, ls=(0, (4, 4)), alpha=.9); dL, = ax.plot([], [], color=LC, lw=3, ls=(0, (4, 4)), alpha=.9)
ax.text(0.01, -0.24, "Dashed lines: money put in", transform=ax.transAxes, fontsize=20, color=MUTED, va="top")
# bar phase: put in vs growth, side by side
bx = f.add_axes([0.17, 0.43, 0.62, 0.155]); bx.set_visible(False); style_ax(bx, BG); bx.set_xlim(-0.6, 1.6)
top = max(SAM[-1], LEE[-1]) * 1.25; bx.set_ylim(0, top); bx.set_xticks([0, 1]); bx.set_xticklabels(["Sam", "Lee"], fontsize=30, fontweight="bold")
for tl, c in zip(bx.get_xticklabels(), (SC, LC)): tl.set_color(c)
from matplotlib.ticker import FuncFormatter
bx.yaxis.set_major_formatter(FuncFormatter(lambda v, _: "$0" if v == 0 else (f"${v/1e6:g}M" if v >= 1e6 else f"${v/1e3:g}K")))
PUT = (C * 10, C * 30); END = (SAM[-1], LEE[-1])
bp = bx.bar([0, 1], [0, 0], width=0.55, color=["#7A6630", "#4A5D80"], zorder=3)
bg = bx.bar([0, 1], [0, 0], width=0.55, color=[SC, LC], zorder=3)
bt = [bx.text(i + 0.31, 0, "", ha="left", va="center", fontsize=21, fontweight="bold", color=c, zorder=5) for i, c in ((0, SC), (1, LC))]
bw = [bx.text(i, 0, "", ha="center", va="center", fontsize=23, fontweight="bold", color=BG, zorder=5, linespacing=1.15) for i in (0, 1)]
gt = [bx.text(i, 0, "", ha="center", va="bottom", fontsize=24, fontweight="bold", color=c, zorder=5) for i, c in ((0, SC), (1, LC))]
gS, = ax.plot([], [], color=SC, lw=24, alpha=.15, solid_capstyle="round"); pS, = ax.plot([], [], color=SC, lw=7, solid_capstyle="round")
gL, = ax.plot([], [], color=LC, lw=24, alpha=.15, solid_capstyle="round"); pL, = ax.plot([], [], color=LC, lw=7, solid_capstyle="round")
tips = TipLabels(ax, [("Sam", SC), ("Lee", LC)], fontsize=28)
ps = f.text(0.07, 0.383, "", fontsize=30, fontweight="bold", color=SC, va="top"); pl = f.text(0.07, 0.355, "", fontsize=30, fontweight="bold", color=LC, va="top")
e0 = f.text(0.07, 0.383, "", fontsize=34, fontweight="bold", color=LC, va="top")
e1 = f.text(0.07, 0.355, "", fontsize=34, fontweight="bold", color=SC, va="top", linespacing=1.2)
e2 = f.text(0.07, 0.325, "", fontsize=25, fontweight="bold", color=INK, va="top", linespacing=1.25)
def up(t):
    n = max(2, int(ease(min(t / 8.5, 1)) * len(X)))
    for g, l, p in ((gS, pS, SAM), (gL, pL, LEE)): g.set_data(X[:n], p[:n]); l.set_data(X[:n], p[:n])
    for g_ in (gL, pL): g_.set_visible(n - 1 >= 10)
    dS.set_data(X[:n], INS[:n]); dL.set_data(X[:n], INL[:n]); dL.set_visible(n - 1 >= 10)
    bars = t >= 10.0; ax.set_visible(not bars); bx.set_visible(bars)
    for g_ in (gS, pS, dS): g_.set_visible(not bars)
    for g_ in (gL, pL, dL): g_.set_visible(n - 1 >= 10 and not bars)
    if bars:
        p_ = ease(min((t - 10.0) / 1.8, 1))
        for i in (0, 1):
            put, end = PUT[i] * p_, END[i] * p_
            bp[i].set_height(put); bg[i].set_y(put); bg[i].set_height(end - put)
            bt[i].set_position((i + 0.31, max(put / 2, top * .09))); bt[i].set_text(f"{km(PUT[i])}\nput in" if p_ > .9 else "")
            bw[i].set_position((i, put + (end - put) / 2)); bw[i].set_text(f"+{km(END[i] - PUT[i])}\ngrowth" if p_ > .9 else "")
            gt[i].set_position((i, end + top * .02)); gt[i].set_text(f"{km(END[i])}" if p_ > .9 else "")
    zoom.update(max(max(SAM[:n]), max(LEE[:n]), 1)); tips.update(X[n - 1], [SAM[n - 1], LEE[n - 1]], show=[True, n - 1 >= 10])
    age = X[n - 1]; put_s = C * min(age - 25, 10); put_l = C * max(0, min(age - 35, 30))
    if t < 2.2:
        nS.set_text(km(C * 10)); nL.set_text(km(C * 30)); lS.set_text("SAM PUTS IN"); lL.set_text("LEE PUTS IN")
    else:
        nS.set_text(km(SAM[n - 1])); nL.set_text(km(LEE[n - 1]) if LEE[n - 1] > 0 else "$0"); lS.set_text(f"SAM AT {age}"); lL.set_text(f"LEE AT {age}")
    live = 2.2 <= t < 12.0
    ps.set_text(f"Sam has put in {km(INS[n - 1])}" if live else ""); pl.set_text(f"Lee has put in {km(INL[n - 1]) if INL[n - 1] else '$0'}" if live else "")
    e0.set_text("Lee put in 3x as much money." if t >= 12.0 else "")
    e1.set_text("Sam still ended with more." if t >= 12.6 else "")
    e2.set_text(f"Since 1928, Sam ended ahead in {sam_wins} of {n_win}\nforty-year periods." if t >= 13.4 else "")
reelkit.save(f, card, BG, up, "REEL_STOP01", T=26, card_at=999, seed=4)  # owner Dec 6: no brand end card; hold the final chart ~13s
