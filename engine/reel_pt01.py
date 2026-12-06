"""Population Trends No. 01 Reel: share of Americans 65+ vs under 15, 1960-2025 (World Bank via FRED)."""
import csv
from reelkit import *
g = lambda s: {int(r["observation_date"][:4]): float(r[s]) for r in csv.DictReader(open(f"data/{s}.csv")) if r[s] not in (".", "")}
O, K = g("SPPOP65UPTOZSUSA"), g("SPPOP0014TOZSUSA"); Y = sorted(set(O) & set(K))
cross = next(y for y in Y if O[y] > K[y])
print(dict(first=Y[0], last=Y[-1], cross=cross, o0=round(O[Y[0]], 1), k0=round(K[Y[0]], 1), oc=round(O[cross], 1), kc=round(K[cross], 1), oL=round(O[Y[-1]], 1), kL=round(K[Y[-1]], 1)))
assert cross == 2024
f, card, BG = setup("moss", "Population Trends", "Kids under 15 vs Americans\n65 and older, as a share of people", "World Bank via FRED; Social Security Trustees 2026")
ax = f.add_axes([0.15, 0.435, 0.69, 0.205]); style_ax(ax, BG); ax.set_xlim(Y[0] - 1, Y[-1] + 13); ax.set_ylim(0, 35)
ax.set_yticks([0, 10, 20, 30]); ax.set_yticklabels(["0%", "10%", "20%", "30%"]); ax.set_xticks([1960, 1980, 2000, 2025])
gK, = ax.plot([], [], color=BLUE, lw=24, alpha=.15, solid_capstyle="round"); lK, = ax.plot([], [], color=BLUE, lw=7, solid_capstyle="round")
gO, = ax.plot([], [], color=GOLD, lw=24, alpha=.15, solid_capstyle="round"); lO, = ax.plot([], [], color=GOLD, lw=7, solid_capstyle="round")
tips = TipLabels(ax, [("Under\n15", BLUE), ("65 and\nolder", GOLD)], log=False) if "log" in TipLabels.__init__.__code__.co_varnames else TipLabels(ax, [("Under\n15", BLUE), ("65 and\nolder", GOLD)])
nK = f.text(0.07, 0.68, "", fontsize=84, family="Anton", color=BLUE); nO = f.text(0.48, 0.68, "", fontsize=84, family="Anton", color=GOLD)
f.text(0.07, 0.672, "Kids under 15", fontsize=26, fontweight="bold", color=BLUE, va="top"); f.text(0.48, 0.672, "Age 65 and older", fontsize=26, fontweight="bold", color=GOLD, va="top")
yr = ax.text(0.97, 0.05, "", fontsize=32, fontweight="bold", color=MUTED, ha="right", va="bottom", transform=ax.transAxes)
star = ax.scatter([], [], s=420, facecolors="none", edgecolors=INK, lw=3, zorder=8)
note = f.text(0.07, 0.398, "Share of the total U.S. population, by year.", fontsize=19, color=MUTED, va="top")
e1 = f.text(0.07, 0.360, "", fontsize=31, fontweight="bold", color=GOLD, va="top"); e2 = f.text(0.07, 0.328, "", fontsize=29, fontweight="bold", color=INK, va="top")
W = {int(r["year"]): int(r["covered_workers_thousands"]) / int(r["oasdi_beneficiaries_thousands"]) for r in csv.DictReader(open("data/ssa_workers_per_beneficiary.csv"))}
w0, w1 = f"{W[1960]:.1f}", f"{W[2025]:.1f}"; print("workers per beneficiary", w0, w1); assert (w0, w1) == ("5.1", "2.6")
e3 = f.text(0.07, 0.300, "", fontsize=27, fontweight="bold", color=INK, va="top")
pct = lambda v: f"{v:.1f}%"
def up(t):
    n = max(2, int(ease(min(t / 8, 1)) * len(Y)))
    xs = Y[:n]
    for gg, ll, d in ((gK, lK, K), (gO, lO, O)): gg.set_data(xs, [d[y] for y in xs]); ll.set_data(xs, [d[y] for y in xs])
    nK.set_text(pct(K[xs[-1]])); nO.set_text(pct(O[xs[-1]])); yr.set_text(str(xs[-1])); tips.update(xs[-1], [K[xs[-1]], O[xs[-1]]])
    star.set_offsets([[cross, O[cross]]] if xs[-1] >= cross else [[None, None]])
    why = t >= 12.5
    note.set_visible(not why)
    for e, a, b in ((e1, 0.392, 0.360), (e2, 0.352, 0.328), (e3, 0.325, 0.300)): e.set_y(a if why else b)
    if why:
        e1.set_text("Why it matters: fewer workers per retiree"); e2.set_fontsize(27)
        e2.set_text("Workers paying Social Security tax for"); e3.set_text(f"each person on benefits: {w0} in 1960, {w1} in 2025.")
    else:
        e2.set_fontsize(29); e3.set_text("")
        e1.set_text(f"In {cross}, older Americans outnumbered kids" if t >= 9 else ""); e2.set_text(f"for the first time in records back to {Y[0]}." if t >= 9 else "")
save(f, card, BG, up, "REEL_PT01", T=19, card_at=17.0, seed=10)
