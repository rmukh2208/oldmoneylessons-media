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
ax.axvspan(25, 35, color=SC, alpha=.13, lw=0); ax.text(30, 0.97, "Sam's\n10 years", transform=ax.get_xaxis_transform(), ha="center", va="top", fontsize=20, fontweight="bold", color=SC)
gS, = ax.plot([], [], color=SC, lw=24, alpha=.15, solid_capstyle="round"); pS, = ax.plot([], [], color=SC, lw=7, solid_capstyle="round")
gL, = ax.plot([], [], color=LC, lw=24, alpha=.15, solid_capstyle="round"); pL, = ax.plot([], [], color=LC, lw=7, solid_capstyle="round")
tips = TipLabels(ax, [("Sam", SC), ("Lee", LC)], fontsize=28)
e1 = f.text(0.07, 0.378, "", fontsize=34, fontweight="bold", color=SC, va="top", linespacing=1.2)
e2 = f.text(0.07, 0.325, "", fontsize=25, fontweight="bold", color=INK, va="top", linespacing=1.25)
def up(t):
    n = max(2, int(ease(min(t / 8.5, 1)) * len(X)))
    for g, l, p in ((gS, pS, SAM), (gL, pL, LEE)): g.set_data(X[:n], p[:n]); l.set_data(X[:n], p[:n])
    for g_ in (gL, pL): g_.set_visible(n - 1 >= 10)
    zoom.update(max(max(SAM[:n]), max(LEE[:n]), 1)); tips.update(X[n - 1], [SAM[n - 1], LEE[n - 1]], show=[True, n - 1 >= 10])
    age = X[n - 1]; put_s = C * min(age - 25, 10); put_l = C * max(0, min(age - 35, 30))
    if t < 2.2:
        nS.set_text(km(C * 10)); nL.set_text(km(C * 30)); lS.set_text("SAM PUTS IN"); lL.set_text("LEE PUTS IN")
    else:
        nS.set_text(km(SAM[n - 1])); nL.set_text(km(LEE[n - 1]) if LEE[n - 1] > 0 else "$0"); lS.set_text(f"SAM AT {age}"); lL.set_text(f"LEE AT {age}")
    e1.set_text(f"Sam put in a third as much\nand still ended with more." if t >= 9.3 else "")
    e2.set_text(f"Not always: across every 40-year stretch since 1928,\nSam came out ahead in {sam_wins} of {n_win}." if t >= 10.4 else "")
reelkit.save(f, card, BG, up, "REEL_STOP01", T=24, card_at=999, seed=4)  # owner Dec 6: no brand end card; hold the final chart ~13s
