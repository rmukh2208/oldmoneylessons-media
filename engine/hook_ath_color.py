"""Attention version of Bea vs Carl: text hook, question, synced crash captions, open loop, count-up bars, rewatch cue."""
from reelkit import *
import reelkit
from matplotlib.patches import Ellipse
from matplotlib.ticker import FuncFormatter
exec(open('ath_data.py').read())
from duo import km, A_C, B_C
A = list(OUT['ATH'][0]); B = list(OUT['Dip20'][0]); DCA = OUT['DCA'][0][-1]
X = [d.year + (d.month - 1) / 12 for d in DATES]; BUY = []
PUT = 500.0 * len(X); T = 36
f, card, BG = setup("navy", "Market History", "", "Shiller S&P 500 monthly data; FRED 3-month T-bill rate")
ov = f.add_axes([0, 0, 1, 1]); ov.set_xlim(0, 1); ov.set_ylim(0, 1); ov.axis("off"); ov.patch.set_alpha(0); ov.set_zorder(3)
# hook beats in the title area
HOOK = ["He", "only\n", "bought", "at\n", "record", "highs.\n", "He", "still", "won."]
hk = f.text(0.07, 0.72, "", fontsize=88, fontweight="bold", color=A_C, va="top", linespacing=1.1)
setup_line = f.text(0.07, 0.832, "", fontsize=44, fontweight="bold", color=INK, va="top", linespacing=1.15)
setup_line2 = f.text(0.07, 0.832 - 0.029, "", fontsize=44, fontweight="bold", color=B_C, va="top")
sub = f.text(0.07, 0.742, "", fontsize=31, color=INK, va="top")
meds = []
for cx, c, letter in ((0.115, A_C, "H"), (0.545, B_C, "D")):
    e = Ellipse((cx, 0.668), 0.075, 0.075 * 1080 / 1920, fc=BG, ec=c, lw=5); ov.add_patch(e)
    meds += [e, ov.text(cx, 0.6675, letter, ha="center", va="center", fontsize=46, family="Lora", color=c)]
nA = f.text(0.175, 0.650, "", fontsize=84, family="Anton", color=A_C); nB = f.text(0.605, 0.650, "", fontsize=84, family="Anton", color=B_C)
lA = f.text(0.175, 0.642, "", fontsize=24, fontweight="bold", color=A_C, va="top"); lB = f.text(0.605, 0.642, "", fontsize=24, fontweight="bold", color=B_C, va="top")
ax = f.add_axes([0.17, 0.43, 0.62, 0.165]); style_ax(ax, BG); ax.set_xlim(X[0], X[-1] + 9)
ax.set_xticks([1990, 2000, 2010, 2020]); ax.set_xticklabels(["1990", "2000", "2010", "2020"])
zoom = ZoomFollow(ax, min_top=PUT * 1.05)
gA, = ax.plot([], [], color=A_C, lw=24, alpha=.15, solid_capstyle="round"); pA, = ax.plot([], [], color=A_C, lw=7, solid_capstyle="round")
gB, = ax.plot([], [], color=B_C, lw=24, alpha=.15, solid_capstyle="round"); pB, = ax.plot([], [], color=B_C, lw=7, solid_capstyle="round")
dots = []
tips = TipLabels(ax, [("Hank", A_C), ("Dina", B_C)], fontsize=28)
bx = f.add_axes([0.17, 0.43, 0.62, 0.165]); bx.set_visible(False); style_ax(bx, BG); bx.set_xlim(-0.6, 1.6)
top = max(A[-1], B[-1]) * 1.22; bx.set_ylim(0, top); bx.set_xticks([0, 1]); bx.set_xticklabels(["Hank", "Dina"], fontsize=30, fontweight="bold")
for tl, c in zip(bx.get_xticklabels(), (A_C, B_C)): tl.set_color(c)
bx.yaxis.set_major_formatter(FuncFormatter(lambda v, _: "$0" if v == 0 else km(v)))
bars = bx.bar([0, 1], [0, 0], width=0.55, color=[A_C, B_C], zorder=3)
vt = [bx.text(i, 0, "", ha="center", va="bottom", fontsize=28, fontweight="bold", color=c, zorder=5) for i, c in ((0, A_C), (1, B_C))]
pl = bx.axhline(PUT, color=INK, lw=3, ls=(0, (5, 4)), zorder=4); pl.set_visible(False)
pt = bx.text(1.62, PUT, "", ha="right", va="center", fontsize=20, fontweight="bold", color=INK, zorder=5, bbox=dict(fc=BG, ec="none", pad=2))
cap = f.text(0.07, 0.398, "", fontsize=34, fontweight="bold", color=INK, va="top", linespacing=1.2)
f.text(0.07, 0.288, __import__('textwrap').fill("Not adjusted for inflation. S&P 500 with dividends, Dec 1986 to Nov 2026. Cash waits in 3-month T-bills. Since 1950, record-high buying beat waiting for a 20% drop in 59% of 40-year periods, and in all starting 1970 or later. No taxes or fees. Past returns don't guarantee future results.", 100), fontsize=16, color=MUTED, va="bottom", linespacing=1.3)

def rd(txt): return max(3.5, 0.6 * len(txt.replace("\n", " ").split()))  # reading time rule
def seg_x(t, keys):
    """keys: list of (time, x). Piecewise linear x(t) so each caption segment gets its own reading time."""
    if t <= keys[0][0]: return keys[0][1]
    for (t0, x0), (t1, x1) in zip(keys, keys[1:]):
        if t <= t1: return x0 + (x1 - x0) * (t - t0) / (t1 - t0)
    return keys[-1][1]
def n_of(x): return max(2, sum(1 for v in X if v <= x + 1e-9))
def show_race(t, x):
    n = n_of(x)
    for o in (gA, pA, gB, pB): o.set_visible(True)
    for g_, p_, P in ((gA, pA, A), (gB, pB, B)): g_.set_data(X[:n], P[:n]); p_.set_data(X[:n], P[:n])
    zoom.update(max(max(A[:n]), max(B[:n]), 1)); tips.update(X[n - 1], [A[n - 1], B[n - 1]])
    nA.set_text(km(A[n - 1])); nB.set_text(km(B[n - 1]))
    return n
def show_bars(p_, labelB_at_put=False):
    for i, v in enumerate((A[-1], B[-1])):
        bars[i].set_height(v * p_); yy = v * p_ + top * .03
        if labelB_at_put and i == 1: yy = PUT * p_ + top * .03
        vt[i].set_position((i, yy)); vt[i].set_text(km(v * p_))
    nA.set_text(km(A[-1] * p_)); nB.set_text(km(B[-1] * p_))
def beats(t, plan):
    """plan: list of (start, end, artist, text, color); sets text on artist if t within."""
    used = set()
    for s0, s1, art, txt, col in plan:
        if s0 <= t < s1: art.set_text(txt); art.set_color(col); used.add(id(art))
    return used

H_END = 5.4
B2 = "Hank only buys at\nrecord highs."; B3 = "Dina waits for\na 20% drop."
T2 = H_END + rd(B2); T3 = T2 + rd(B3)
CAPS = [("1987 crash.\nDina finally buys.", 1988.42, B_C), ("No 20% drop for 13 years.\nDina waits.", 2001.17, B_C),
        ("2000 to 2013: almost no\nrecord highs. Hank waits.", 2013.17, A_C), ("No 20% drop for 11 years.\nDina waits again.", X[-1], B_C)]
keys = [(T3, X[0])]; tt = T3
for txt, xe, _ in CAPS: tt += rd(txt) + 0.2; keys.append((tt, xe))
R1 = tt; OL = "Both put in \\$240K.\nWho came out ahead?"; TB = R1 + rd(OL)
C1 = f"Waiting for the dip cost\nDina {km(A[-1] - B[-1])}.".replace("$", "\\$"); TW = f"Buying every single month\nbeat both: {km(DCA)}.".replace("$", "\\$")
TC1 = TB + 2.0; TW0 = TC1 + 6.5; T = TW0 + 9.0
print("timeline", dict(T2=T2, T3=T3, race_end=round(R1, 1), bars=round(TB, 1), T=round(T, 1)))
def up(t):
    if t < H_END: k = len(HOOK); hk.set_text(" ".join(HOOK[:k]).replace("\n ", "\n"))
    else: hk.set_text("")
    setup_line.set_text(""); setup_line2.set_text("")
    if H_END <= t < T2: setup_line.set_text(B2); setup_line.set_color(A_C)
    elif T2 <= t < T3: setup_line.set_text(B3); setup_line.set_color(B_C)
    elif t >= T3: setup_line.set_text("Hank buys only at record highs."); setup_line.set_color(A_C); setup_line2.set_text("Dina waits for a 20% drop.")
    vis = t >= T2
    for m in meds: m.set_visible(vis)
    bon = t >= TB; ax.set_visible(vis and not bon); bx.set_visible(bon)
    if not vis:
        for o in (nA, nB, lA, lB, cap): o.set_text("")
        return
    if t < T3:
        nA.set_text("?"); nB.set_text("?"); lA.set_text("HANK"); lB.set_text("DINA")
        for o in (gA, pA, gB, pB): o.set_visible(False)
        tips.update(X[0], [0, 0], show=[False, False]); cap.set_text(""); return
    if not bon:
        n = show_race(t, seg_x(t, keys)); lA.set_text(f"HANK, {int(X[n - 1])}"); lB.set_text(f"DINA, {int(X[n - 1])}")
        if t < R1:
            i = sum(1 for k_ in keys[1:] if t >= k_[0]); i = min(i, len(CAPS) - 1); cap.set_text(CAPS[i][0]); cap.set_color(CAPS[i][2])
        else: cap.set_text(OL); cap.set_color(INK)
        return
    show_bars(ease(min((t - TB) / 1.5, 1))); lA.set_text("HANK, 2026"); lB.set_text("DINA, 2026")
    pl.set_visible(t >= TB + 1.6); pt.set_text("put in" if t >= TB + 1.6 else "")
    if t < TC1: cap.set_text("")
    elif t < TW0: cap.set_color(B_C); cap.set_text(C1)
    else: cap.set_color(INK); cap.set_text(TW)
import os; os.environ["MUSIC_SWELL"] = str(TB)
reelkit.save(f, card, BG, up, "REEL_H2C_ATH", T=T, card_at=999, seed=52)
