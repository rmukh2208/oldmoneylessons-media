"""Reel: $1 in 1927, small value vs big growth (Fama-French research portfolios). Asset Allocation."""
from reelkit import *
import sys; sys.path.insert(0, "data")
from ffload import block
h6, r6 = block("data/ff/6_Portfolios_2x3.csv", "Average Value Weighted Returns -- Annual"); P = {y: dict(zip(h6, v)) for y, v in r6}
Y = sorted(P); Y0 = Y[0]
def path(col):
    v = [1.0]
    for y in Y: v.append(v[-1] * (1 + P[y][col] / 100))
    return v
SV, BG_ = path("SMALL HiBM"), path("BIG LoBM"); X = [Y0 - 1] + Y
def cagr(col, ys):
    v = 1.0
    for y in ys: v *= 1 + P[y][col] / 100
    return (v ** (1 / len(ys)) - 1) * 100
win = []
for k in range(len(Y) - 9):
    ys = Y[k:k + 10]; win.append((ys[0], cagr("SMALL HiBM", ys) > cagr("BIG LoBM", ys)))
sv_wins = sum(w for _, w in win); n_win = len(win)
since = next(y for y, _ in win if all(not w2 for y2, w2 in win if y2 >= y))
print(dict(SV=round(SV[-1]), BG=round(BG_[-1]), sv_wins=sv_wins, n_win=n_win, growth_every_window_since=since, last=Y[-1]))
f, card, BG = setup("slate", "Asset Allocation", f"$1 from {Y0} to {Y[-1]}: small value\nvs big growth stocks", "Fama-French research portfolios (Ken French Data Library)")
ax = f.add_axes([0.17, 0.435, 0.67, 0.205]); style_ax(ax, BG); ax.set_yscale("log"); ax.set_xlim(Y0 - 1, Y[-1] + 24); ax.set_ylim(0.1, 3e6)
ax.set_yticks([1, 100, 10000, 1000000]); ax.set_yticklabels(["$1", "$100", "$10K", "$1M"]); ax.minorticks_off(); ax.set_xticks([1930, 1960, 1990, 2025])
gS, = ax.plot([], [], color=GREEN, lw=24, alpha=.15, solid_capstyle="round"); lS, = ax.plot([], [], color=GREEN, lw=7, solid_capstyle="round")
gG, = ax.plot([], [], color=BLUE, lw=24, alpha=.15, solid_capstyle="round"); lG, = ax.plot([], [], color=BLUE, lw=7, solid_capstyle="round")
tips = TipLabels(ax, [("Small\nvalue", GREEN), ("Big\ngrowth", BLUE)])
nS = f.text(0.07, 0.68, "", fontsize=84, family="Anton", color=GREEN); nG = f.text(0.52, 0.68, "", fontsize=84, family="Anton", color=BLUE)
f.text(0.07, 0.672, "Small value stocks", fontsize=26, fontweight="bold", color=GREEN, va="top"); f.text(0.52, 0.672, "Big growth stocks", fontsize=26, fontweight="bold", color=BLUE, va="top")
yr = ax.text(0.97, 0.06, "", fontsize=32, fontweight="bold", color=MUTED, ha="right", transform=ax.transAxes)
ax.set_xticks([1930, 1960, 1990])
f.text(0.07, 0.398, "Value = low price vs. book value; growth = high. Research portfolios with\ndividends, before fees and costs; not investable. Not adjusted for inflation.\nLog scale. Past performance doesn't predict future returns.", fontsize=17, color=MUTED, va="top", linespacing=1.2)
e1 = f.text(0.07, 0.338, "", fontsize=31, fontweight="bold", color=GREEN, va="top"); e2 = f.text(0.07, 0.308, "", fontsize=31, fontweight="bold", color=BLUE, va="top")
money = lambda v: f"${v:,.0f}" if v >= 10 else f"${v:.2f}"
def up(t):
    n = max(2, int(ease(min(t / 8, 1)) * len(X)))
    for g, l, p in ((gS, lS, SV), (gG, lG, BG_)): g.set_data(X[:n], p[:n]); l.set_data(X[:n], p[:n])
    nS.set_text(money(SV[n - 1])); nG.set_text(money(BG_[n - 1])); yr.set_text(str(X[n - 1])); tips.update(X[n - 1], [SV[n - 1], BG_[n - 1]])
    e1.set_text(f"Small value won {sv_wins} of {n_win} rolling 10-year stretches." if t >= 9 else "")
    e2.set_text(f"But big growth won every one starting {since} or later." if t >= 9 else "")
kfmt = lambda v: f"${v/1000:,.0f}K"
hk = make_hook(f, BG, [(kfmt(SV[-1]), "SMALL VALUE", GREEN), (kfmt(BG_[-1]), "BIG GROWTH", BLUE)], f"Same $1. Same {len(Y)} years.\nBut watch the last 20.")
save(f, card, BG, up, "REEL_SV", seed=8, hook=hk)
