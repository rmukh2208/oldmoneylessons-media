"""Attention version of Bea vs Carl: text hook, question, synced crash captions, open loop, count-up bars, rewatch cue."""
from reelkit import *
import reelkit
from matplotlib.patches import Ellipse
from matplotlib.ticker import FuncFormatter
exec(open('reel_c1_bea.py').read().split('make("REEL')[0].replace('from duo import make, km, A_C, B_C', 'from duo import km, A_C, B_C'))
PUT = IN[-1]; T = 34
f, card, BG = setup("navy", "Market History", "", "Damodaran (NYU Stern) S&P 500 and T-bill returns; BLS CPI")
ov = f.add_axes([0, 0, 1, 1]); ov.set_xlim(0, 1); ov.set_ylim(0, 1); ov.axis("off"); ov.patch.set_alpha(0); ov.set_zorder(3)
# hook beats in the title area
HOOK = ["The", "worst\n", "investor", "in\n", "history", "still\n", "won."]
hk = f.text(0.07, 0.70, "", fontsize=96, fontweight="bold", color=INK, va="top", linespacing=1.1)
setup_line = f.text(0.07, 0.832, "", fontsize=44, fontweight="bold", color=INK, va="top", linespacing=1.15)
sub = f.text(0.07, 0.742, "", fontsize=31, color=INK, va="top")
meds = []
for cx, c, letter in ((0.115, A_C, "B"), (0.545, B_C, "C")):
    e = Ellipse((cx, 0.668), 0.075, 0.075 * 1080 / 1920, fc=BG, ec=c, lw=5); ov.add_patch(e)
    meds += [e, ov.text(cx, 0.6675, letter, ha="center", va="center", fontsize=46, family="Lora", color=c)]
nA = f.text(0.175, 0.650, "", fontsize=84, family="Anton", color=A_C); nB = f.text(0.605, 0.650, "", fontsize=84, family="Anton", color=B_C)
lA = f.text(0.175, 0.642, "", fontsize=24, fontweight="bold", color=A_C, va="top"); lB = f.text(0.605, 0.642, "", fontsize=24, fontweight="bold", color=B_C, va="top")
ax = f.add_axes([0.17, 0.43, 0.62, 0.165]); style_ax(ax, BG); ax.set_xlim(X[0], X[-1] + 9)
ax.set_xticks([1985, 1995, 2005, 2015, 2025]); ax.set_xticklabels(["1985", "1995", "2005", "2015", "2025"])
zoom = ZoomFollow(ax, min_top=PUT * 1.05)
gA, = ax.plot([], [], color=A_C, lw=24, alpha=.15, solid_capstyle="round"); pA, = ax.plot([], [], color=A_C, lw=7, solid_capstyle="round")
gB, = ax.plot([], [], color=B_C, lw=24, alpha=.15, solid_capstyle="round"); pB, = ax.plot([], [], color=B_C, lw=7, solid_capstyle="round")
dots = [ax.plot([y], [A[X.index(y)]], "o", ms=16, color=RED, mec=BG, mew=3, zorder=6)[0] for y in BUY]
tips = TipLabels(ax, [("Bea", A_C), ("Carl", B_C)], fontsize=28)
bx = f.add_axes([0.17, 0.43, 0.62, 0.165]); bx.set_visible(False); style_ax(bx, BG); bx.set_xlim(-0.6, 1.6)
top = max(A[-1], B[-1]) * 1.22; bx.set_ylim(0, top); bx.set_xticks([0, 1]); bx.set_xticklabels(["Bea", "Carl"], fontsize=30, fontweight="bold")
for tl, c in zip(bx.get_xticklabels(), (A_C, B_C)): tl.set_color(c)
bx.yaxis.set_major_formatter(FuncFormatter(lambda v, _: "$0" if v == 0 else km(v)))
bars = bx.bar([0, 1], [0, 0], width=0.55, color=[A_C, B_C], zorder=3)
vt = [bx.text(i, 0, "", ha="center", va="bottom", fontsize=28, fontweight="bold", color=c, zorder=5) for i, c in ((0, A_C), (1, B_C))]
pl = bx.axhline(PUT, color=INK, lw=3, ls=(0, (5, 4)), zorder=4); pl.set_visible(False)
pt = bx.text(1.62, PUT, "", ha="right", va="center", fontsize=20, fontweight="bold", color=INK, zorder=5, bbox=dict(fc=BG, ec="none", pad=2))
cap = f.text(0.07, 0.398, "", fontsize=34, fontweight="bold", color=INK, va="top", linespacing=1.2)
f.text(0.07, 0.288, __import__('textwrap').fill(f"Real returns {S} to {E}, in 2025 dollars. Both hold 3-month Treasury bills. Bea moves it all into the S&P 500 at the end of 2001, 2007 and 2021. Since 1928, the crash buyer beat T-bills in {wins} of {len(res)} forty-year periods. No taxes or fees. Past returns don't guarantee future results.", 92), fontsize=17, color=MUTED, va="bottom", linespacing=1.3)

def rd(txt): return max(2.5, 0.4 * len(txt.replace("\n", " ").split()))  # reading time rule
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

H_END = 2.8
B2 = "Bea bought stocks right\nbefore three crashes."; B3 = "Carl played it safe with\nTreasury bills."
T2 = H_END + rd(B2); T3 = T2 + rd(B3)
CAPS = [("Bea waits in Treasury bills...", 2000.99, INK), ("2001: Bea buys.\nThen 2002: crash.", 2006.99, RED),
        ("2007: Bea buys.\nThen 2008: crash.", 2020.99, RED), ("2021: Bea buys.\nThen 2022: crash.", X[-1], RED)]
keys = [(T3, X[0])]; tt = T3
for txt, xe, _ in CAPS: tt += rd(txt) + 0.2; keys.append((tt, xe))
R1 = tt; OL = "Now look at what\nCarl put in."; TB = R1 + rd(OL)
C1 = "Carl put in \\$240K.\nHe has \\$224K."; TK = "Terrible timing still beat\nTreasury bills, almost 4 to 1."; RW = "Rewatch it: Bea bought right\nbefore 2008 and still won."
TC1 = TB + 1.6; TK0 = TC1 + rd(C1) + 0.5; RW0 = TK0 + 6.0; T = RW0 + 8.0
print("timeline", dict(T2=T2, T3=T3, race_end=round(R1, 1), bars=round(TB, 1), T=round(T, 1)))
def up(t):
    if t < H_END: k = min(len(HOOK), 2 + int(t / 0.25)); hk.set_text(" ".join(HOOK[:k]).replace("\n ", "\n"))
    else: hk.set_text("")
    setup_line.set_text("")
    if H_END <= t < T2: setup_line.set_text(B2); setup_line.set_color(A_C)
    elif T2 <= t < T3: setup_line.set_text(B3); setup_line.set_color(B_C)
    elif t >= T3: setup_line.set_text("Bea buys right before crashes.\nCarl holds Treasury bills."); setup_line.set_color(INK)
    vis = t >= T2
    for m in meds: m.set_visible(vis)
    bon = t >= TB; ax.set_visible(vis and not bon); bx.set_visible(bon)
    if not vis:
        for d in dots: d.set_visible(False)
        for o in (nA, nB, lA, lB, cap): o.set_text("")
        return
    if t < T3:
        nA.set_text("?"); nB.set_text("?"); lA.set_text("BEA"); lB.set_text("CARL")
        for o in (gA, pA, gB, pB, *dots): o.set_visible(False)
        tips.update(X[0], [0, 0], show=[False, False]); cap.set_text(""); return
    if not bon:
        n = show_race(t, seg_x(t, keys))
        for y, d in zip(BUY, dots): d.set_visible(X[n - 1] >= y)
        lA.set_text(f"BEA, {X[n - 1]}"); lB.set_text(f"CARL, {X[n - 1]}")
        if t < R1:
            i = sum(1 for k_ in keys[1:] if t >= k_[0]); i = min(i, len(CAPS) - 1); cap.set_text(CAPS[i][0]); cap.set_color(CAPS[i][2])
        else: cap.set_text(OL); cap.set_color(INK)
        return
    show_bars(ease(min((t - TB) / 1.5, 1)), labelB_at_put=True); lA.set_text("BEA, 2025"); lB.set_text("CARL, 2025")
    pl.set_visible(t >= TC1); pt.set_text("put in" if t >= TC1 else "")
    if t < TC1: cap.set_text("")
    elif t < TK0: cap.set_color(RED); cap.set_text(C1)
    elif t < RW0: cap.set_color(INK); cap.set_text(TK)
    else: cap.set_color(A_C); cap.set_text(RW)
import os; os.environ["MUSIC_SWELL"] = str(TB)
reelkit.save(f, card, BG, up, "REEL_H1_BEA", T=T, card_at=999, seed=51)
