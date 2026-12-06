"""Reel: $1 in stocks since 1928, with vs without the 10 best years (True or False)."""
from reelkit import *
from build3 import R
N = len(R); Y = list(range(1927, 1928 + N))
best = set(sorted(range(N), key=lambda i: -R[i])[:10])
def path(skip=False):
    v = [1.0]
    for i, r in enumerate(R): v.append(v[-1] * (1 if (skip and i in best) else 1 + r / 100))
    return v
A, B = path(), path(True)
lost = (1 - B[-1] / A[-1]) * 100
print(dict(A=round(A[-1]), B=round(B[-1]), lost=round(lost, 1)))
assert round(A[-1]) == 11576 and round(B[-1]) == 370
f, card, BG = setup("plum", "True or False", "$1 in stocks in 1928. What if\nyou missed the 10 best years?", "Damodaran (NYU Stern), S&P 500 with dividends, 1928–2025")
ax = f.add_axes([0.17, 0.405, 0.67, 0.235]); style_ax(ax, BG); ax.set_yscale("log"); ax.set_xlim(1927, 2049); ax.set_ylim(0.15, 4e4)
ax.set_yticks([1, 10, 100, 1000, 10000]); ax.set_yticklabels(["$1", "$10", "$100", "$1K", "$10K"]); ax.minorticks_off(); ax.set_xticks([1930, 1960, 1990, 2025])
gA, = ax.plot([], [], color=INK, lw=24, alpha=.12, solid_capstyle="round"); lA, = ax.plot([], [], color=INK, lw=7, solid_capstyle="round")
gB, = ax.plot([], [], color=RED, lw=24, alpha=.16, solid_capstyle="round"); lB, = ax.plot([], [], color=RED, lw=7, solid_capstyle="round")
nA = f.text(0.07, 0.68, "", fontsize=84, family="Anton", color=INK); nB = f.text(0.48, 0.68, "", fontsize=84, family="Anton", color=RED)
f.text(0.07, 0.672, "Stayed invested", fontsize=26, fontweight="bold", color=INK, va="top"); labB = f.text(0.48, 0.672, "", fontsize=26, fontweight="bold", color=RED, va="top")
tips = TipLabels(ax, [("Stayed\ninvested", INK), ("Missed\n10 best", RED)])
yr = ax.text(0.97, 0.06, "", fontsize=36, fontweight="bold", color=MUTED, ha="right", transform=ax.transAxes)
f.text(0.07, 0.385, "Year-end values, dividends reinvested, before inflation.", fontsize=21, color=MUTED, va="top")
e1 = f.text(0.07, 0.355, "", fontsize=34, fontweight="bold", color=RED, va="top")
e2 = f.text(0.07, 0.322, "", fontsize=30, fontweight="bold", color=INK, va="top")
money = lambda v: f"${v:,.0f}" if v >= 10 else f"${v:.2f}"
def up(t):
    a = ease(min(t / 5, 1)); n = max(2, int(a * (N + 1)))
    gA.set_data(Y[:n], A[:n]); lA.set_data(Y[:n], A[:n]); nA.set_text(money(A[n - 1]))
    if t >= 5.5:
        b = ease(min((t - 5.5) / 4, 1)); m = max(2, int(b * (N + 1)))
        gB.set_data(Y[:m], B[:m]); lB.set_data(Y[:m], B[:m]); nB.set_text(money(B[m - 1])); labB.set_text("Missed the 10 best years"); yr.set_text(str(Y[m - 1]))
        tips.update([Y[n - 1], Y[m - 1]], [A[n - 1], B[m - 1]], show=[True, True])
    else:
        gB.set_data([], []); lB.set_data([], []); nB.set_text(""); labB.set_text(""); yr.set_text(str(Y[n - 1]))
        tips.update([Y[n - 1], Y[0]], [A[n - 1], 1.0], show=[True, False])
    e1.set_text(f"Missing 10 of {N} years cost {lost:.0f}% of the money." if t >= 10 else "")
    e2.set_text("Several best years came right after losing ones." if t >= 10 else "")
hk = make_hook(f, BG, [(f"${A[-1]:,.0f}", "STAYED INVESTED", INK), (f"${B[-1]:,.0f}", "MISSED 10 BEST YEARS", RED)], "Same $1, same 98 years.\nThe difference: 10 years.")
save(f, card, BG, up, "REEL_H_bestyears", seed=6, hook=hk)
