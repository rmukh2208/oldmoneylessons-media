"""Reel: $1 in U.S. vs international stocks, 1970-2025 (Asset Allocation)."""
from reelkit import *
from intl_data import SP, EAFE, Y0
N = len(SP); yrs = list(range(Y0 - 1, Y0 + N))
def path(r):
    v = [1.0]
    for x in r: v.append(v[-1] * (1 + x / 100))
    return v
pU, pI = path(SP), path(EAFE)
k10 = 2010 - Y0 + 1
lead_I = sum(pI[k] > pU[k] for k in range(1, k10 + 1))
us_since = next(Y0 - 1 + k for k in range(1, N + 1) if all(pU[j] > pI[j] for j in range(k, N + 1)))
assert (lead_I, us_since) == (31, 2011)
print(dict(endU=round(pU[-1]), endI=round(pI[-1]), at2010=(round(pU[k10], 1), round(pI[k10], 1)), lead_I=lead_I))
f, card, BG = setup("slate", "Asset Allocation", "$1 in U.S. stocks vs\n$1 in international, 1970...", "MSCI EAFE and S&P 500 total returns in USD, via Novel Investor")
ax = f.add_axes([0.17, 0.405, 0.67, 0.235]); style_ax(ax, BG); ax.set_yscale("log"); ax.set_xlim(Y0 - 1, 2026); ax.set_ylim(0.6, 600)
ax.set_yticks([1, 10, 100]); ax.set_yticklabels(["$1", "$10", "$100"]); ax.minorticks_off(); ax.set_xticks([1970, 1990, 2010]); ax.text(Y0, 330, "Log scale", color=MUTED, fontsize=22)
gI, = ax.plot([], [], color=BLUE, lw=24, alpha=.15, solid_capstyle="round"); lI, = ax.plot([], [], color=BLUE, lw=7, solid_capstyle="round")
gU, = ax.plot([], [], color=GOLD, lw=24, alpha=.15, solid_capstyle="round"); lU, = ax.plot([], [], color=GOLD, lw=7, solid_capstyle="round")
nU = f.text(0.07, 0.68, "", fontsize=84, family="Anton", color=GOLD); nI = f.text(0.48, 0.68, "", fontsize=84, family="Anton", color=BLUE)
f.text(0.07, 0.672, "U.S. (S&P 500)", fontsize=26, fontweight="bold", color=GOLD, va="top"); f.text(0.48, 0.672, "International (EAFE)", fontsize=26, fontweight="bold", color=BLUE, va="top")
tU = ax.text(0, 1, "U.S.", color=GOLD, fontsize=24, fontweight="bold", va="bottom", ha="center"); tI = ax.text(0, 1, "Intl.", color=BLUE, fontsize=24, fontweight="bold", va="top", ha="center")
yr = ax.text(0.97, 0.06, "", fontsize=36, fontweight="bold", color=MUTED, ha="right", transform=ax.transAxes)
note = f.text(0.07, 0.385, "Year-end values, with dividends, in U.S. dollars.", fontsize=21, color=MUTED, va="top")
e1 = f.text(0.07, 0.355, "", fontsize=32, fontweight="bold", color=BLUE, va="top")
e2 = f.text(0.07, 0.322, "", fontsize=32, fontweight="bold", color=GOLD, va="top")
money = lambda v: f"${v:,.0f}" if v >= 10 else f"${v:.2f}"
def up(t):
    n = max(2, int(ease(t / 9) * len(yrs)))
    for g, l, p in ((gU, lU, pU), (gI, lI, pI)): g.set_data(yrs[:n], p[:n]); l.set_data(yrs[:n], p[:n])
    nU.set_text(money(pU[n - 1])); nI.set_text(money(pI[n - 1])); yr.set_text(str(yrs[n - 1]))
    x = yrs[n - 1]; hiU = pU[n - 1] >= pI[n - 1]
    tU.set_position((x, pU[n - 1] * (1.35 if hiU else 1 / 1.35))); tU.set_va("bottom" if hiU else "top")
    tI.set_position((x, pI[n - 1] * (1 / 1.35 if hiU else 1.35))); tI.set_va("top" if hiU else "bottom")
    e1.set_text(f"International led in {lead_I} of the first 41 years." if t >= 9.0 else ""); e2.set_text(f"The U.S. has led every year since {us_since}." if t >= 9.0 else "")
save(f, card, BG, up, "REEL_X_intl", seed=5)
