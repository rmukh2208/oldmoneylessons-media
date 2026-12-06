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
diffs = [(Y[k], cagr("SMALL HiBM", Y[k:k + 10]) - cagr("BIG LoBM", Y[k:k + 10])) for k in range(len(Y) - 9)]
since = next(y for y, _ in win if all(not w2 for y2, w2 in win if y2 >= y))
print(dict(SV=round(SV[-1]), BG=round(BG_[-1]), sv_wins=sv_wins, n_win=n_win, growth_every_window_since=since, last=Y[-1]))
f, card, BG = setup("slate", "Asset Allocation", f"$1 from {Y0} to {Y[-1]}: small-cap\nvalue vs large-cap growth", "Fama-French research portfolios (Ken French Data Library)")
ax = f.add_axes([0.17, 0.435, 0.67, 0.205]); style_ax(ax, BG); ax.set_xlim(Y0 - 1, Y[-1] + 24); zoom = ZoomFollow(ax, min_top=2.0)
ax.set_xticks([1930, 1960, 1990, 2025])
gS, = ax.plot([], [], color=GREEN, lw=24, alpha=.15, solid_capstyle="round"); lS, = ax.plot([], [], color=GREEN, lw=7, solid_capstyle="round")
gG, = ax.plot([], [], color=BLUE, lw=24, alpha=.15, solid_capstyle="round"); lG, = ax.plot([], [], color=BLUE, lw=7, solid_capstyle="round")
tips = TipLabels(ax, [("Small-cap\nvalue", GREEN), ("Large-cap\ngrowth", BLUE)])
nS = f.text(0.07, 0.68, "", fontsize=84, family="Anton", color=GREEN); nG = f.text(0.52, 0.68, "", fontsize=84, family="Anton", color=BLUE)
f.text(0.07, 0.672, "Small-cap value", fontsize=26, fontweight="bold", color=GREEN, va="top"); f.text(0.52, 0.672, "Large-cap growth", fontsize=26, fontweight="bold", color=BLUE, va="top")
yr = ax.text(0.03, 0.93, "", fontsize=32, fontweight="bold", color=MUTED, ha="left", va="top", transform=ax.transAxes)
ax.set_xticks([1930, 1960, 1990])
f.text(0.07, 0.398, "Small-cap value: smaller companies priced cheaply vs. their book value.\nLarge-cap growth: big companies priced richly, often fast growers. Research\nportfolios with dividends, before fees; not investable or inflation-adjusted.\nPast performance doesn't predict future returns.", fontsize=17, color=MUTED, va="top", linespacing=1.2)
e1 = f.text(0.07, 0.330, "", fontsize=29, fontweight="bold", color=GREEN, va="top"); e2 = f.text(0.07, 0.301, "", fontsize=29, fontweight="bold", color=BLUE, va="top")
money = lambda v: f"${v:,.0f}" if v >= 10 else f"${v:.2f}"
# lead meter (owner test): after the race, one bar per rolling 10-year stretch
lm = f.add_axes([0.17, 0.435, 0.67, 0.19]); lm.set_facecolor(BG); lm.set_visible(False)
for sp in ("top", "right", "left"): lm.spines[sp].set_visible(False)
lm.spines["bottom"].set_visible(False); lm.axhline(0, color=MUTED, lw=2)
dmax = max(d for _, d in diffs) * 1.18; dmin = min(d for _, d in diffs) * 1.9
lm.set_xlim(Y0 - 1, diffs[-1][0] + 1); lm.set_ylim(dmin, dmax); lm.set_yticks([]); lm.set_xticks([1930, 1960, 1990, 2016])
lm.tick_params(colors=MUTED, labelsize=24, length=0, pad=8)
lbars = lm.bar([y for y, _ in diffs], [0] * len(diffs), width=0.8, color=[GREEN if d > 0 else BLUE for _, d in diffs])
lm.text(Y0, dmax * 0.92, "Small-cap value ahead", color=GREEN, fontsize=22, fontweight="bold", va="top")
lm.text(Y0, dmin * 0.92, "Large-cap growth ahead", color=BLUE, fontsize=22, fontweight="bold", va="bottom")
lmt = f.text(0.07, 0.642, "", fontsize=22, fontweight="bold", color=MUTED, va="top")
def up(t):
    n = max(2, int(ease(min(t / 8, 1)) * len(X)))
    for g, l, p in ((gS, lS, SV), (gG, lG, BG_)): g.set_data(X[:n], p[:n]); l.set_data(X[:n], p[:n])
    nS.set_text(money(SV[n - 1])); nG.set_text(money(BG_[n - 1])); zoom.update(max(max(SV[:n]), max(BG_[:n]))); yr.set_text(str(X[n - 1])); tips.update(X[n - 1], [SV[n - 1], BG_[n - 1]])
    meter = t >= 9.5
    ax.set_visible(not meter); lm.set_visible(meter)
    for g_ in (gS, lS, gG, lG): g_.set_visible(not meter)
    lmt.set_text("Each bar: one 10-year stretch, by start year" if meter else "")
    if meter:
        p = ease(min((t - 9.5) / 3, 1)); cut = Y0 + p * (diffs[-1][0] - Y0 + 1)
        for b_, (y_, d_) in zip(lbars, diffs): b_.set_height(d_ if y_ <= cut else 0)
    e1.set_text(f"Small-cap value won {sv_wins} of {n_win} rolling 10-year stretches." if t >= 9 else "")
    e2.set_text(f"Large-cap growth won every one starting {since} or later." if t >= 9 else "")
kfmt = lambda v: f"${v/1000:,.0f}K"
hk = make_hook(f, BG, [(kfmt(SV[-1]), "SMALL VALUE", GREEN), (kfmt(BG_[-1]), "BIG GROWTH", BLUE)], f"Same $1. Same {len(Y)} years.\nBut watch the last 20.")
save(f, card, BG, up, "REEL_SV", T=17, card_at=15.0, seed=8)
