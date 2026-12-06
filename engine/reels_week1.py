import re, math, sys
import numpy as np
from reelkit import *
from build3 import R
src = open("final.py").read()
g = lambda n: [float(x) for x in re.search(rf"^{n} = \[(.*?)\]", src, re.M | re.S).group(1).split(",")]
TB = g("TB"); INF = [float(x) for x in re.search(r"^INF = \[(.*?)\]", open("research.py").read(), re.M | re.S).group(1).split(",")]
which = sys.argv[1:] or ["A", "C", "E", "G"]
log = {}
# ---------- A: Buffett race ----------
if "A" in which:
    BRK, SPB = g("BRK"), g("SPB"); yrs = list(range(1964, 2026))
    pb, ps = [1000.0], [1000.0]
    for a, b in zip(BRK, SPB): pb.append(pb[-1] * (1 + a / 100)); ps.append(ps[-1] * (1 + b / 100))
    lag = sum(a < b for a, b in zip(BRK, SPB)); log["A"] = (round(pb[-1]), round(ps[-1]), lag)
    f, card, BG = setup("green", "Investor Files · In memoriam", "Warren Buffett, 1930–2026.\n$1,000 with him in 1965...", "Berkshire Hathaway shareholder letters; S&P 500 with dividends")
    ax = f.add_axes([0.19, 0.405, 0.65, 0.235]); style_ax(ax, BG); ax.set_yscale("log"); ax.set_xlim(1964, 2026); ax.set_ylim(500, 2e8)
    ax.set_yticks([1e3, 1e4, 1e5, 1e6, 1e7, 1e8]); ax.set_yticklabels(["$1K", "$10K", "$100K", "$1M", "$10M", "$100M"]); ax.minorticks_off(); ax.set_xticks([1965, 1985, 2005, 2025]); ax.text(1965, 1.2e8, "Log scale", color=MUTED, fontsize=24)
    gb, = ax.plot([], [], color=GOLD, lw=24, alpha=.15, solid_capstyle="round"); lb, = ax.plot([], [], color=GOLD, lw=8, solid_capstyle="round")
    gs, = ax.plot([], [], color=INK, lw=24, alpha=.12, solid_capstyle="round"); ls, = ax.plot([], [], color=INK, lw=6, solid_capstyle="round")
    nB = f.text(0.07, 0.68, "", fontsize=84, family="Anton", color=GOLD); nS = f.text(0.48, 0.68, "", fontsize=84, family="Anton", color=INK)
    f.text(0.07, 0.672, "With Buffett", fontsize=26, fontweight="bold", color=MUTED, va="top"); f.text(0.48, 0.672, "S&P 500", fontsize=26, fontweight="bold", color=MUTED, va="top")
    yr = ax.text(0.97, 0.06, "", fontsize=36, fontweight="bold", color=MUTED, ha="right", transform=ax.transAxes)
    e1 = f.text(0.07, 0.355, "", fontsize=36, fontweight="bold", color=INK, va="top", linespacing=1.2)
    money = lambda v: f"${v/1e6:.0f}M" if v >= 1e7 else (f"${v/1e6:.1f}M" if v >= 1e6 else f"${v/1e3:,.0f}K")
    def upA(t):
        n = max(2, int(ease(t / 9) * len(yrs)))
        for gl, l, p in ((gb, lb, pb), (gs, ls, ps)): gl.set_data(yrs[:n], p[:n]); l.set_data(yrs[:n], p[:n])
        nB.set_text(money(pb[n - 1])); nS.set_text(money(ps[n - 1])); yr.set_text(str(yrs[n - 1]))
        e1.set_text(f"He trailed the index in {lag} of 61 years.\nPatience built the gap." if t >= 9.0 else "")
    save(f, card, BG, upA, "REEL_A_buffett", seed=1)
# ---------- C: every year stacks ----------
if "C" in which:
    avg = sum(R) / len(R); near = sum(10 <= r < 14 for r in R); log["C"] = (round(avg, 1), near, sum(r < 0 for r in R), sum(r >= 20 for r in R))
    f, card, BG = setup("navy", "The Long View", "Stocks average about +12%.\nHow many years got that?", "Damodaran (NYU Stern), S&P 500 with dividends, 1928–2025")
    ax = f.add_axes([0.085, 0.445, 0.725, 0.19]); style_ax(ax, BG); ax.grid(False); ax.set_yticks([])
    ax.set_xlim(-50, 60); ax.set_ylim(0, 10.6); ax.axvspan(10, 14, color=GOLD, alpha=.16, zorder=0); ax.text(12, 9.8, "+10% to +14%", ha="center", color=GOLD, fontsize=22, fontweight="bold"); ax.set_xlabel("One year's return · each block is one year", color=MUTED, fontsize=22, labelpad=8)
    ax.set_xticks([-40, -20, 0, 20, 40, 60]); ax.set_xticklabels(["−40%", "−20%", "0%", "+20%", "+40%", "+60%"])
    from matplotlib.patches import Rectangle as Rc
    cells = []; cnt = {}
    for i, r in enumerate(R):
        b = int(math.floor(r / 2)) * 2; k = cnt.get(b, 0); cnt[b] = k + 1
        c = RED if r < 0 else (GOLD if 10 <= r < 14 else "#4A5A86")
        p = Rc((b + 0.15, k + 0.08), 1.7, 0.84, color=c, visible=False); ax.add_patch(p); cells.append(p)
    yr = f.text(0.07, 0.68, "", fontsize=84, family="Anton", color=INK); rv = f.text(0.42, 0.68, "", fontsize=84, family="Anton", color=INK)
    cn = f.text(0.07, 0.672, "", fontsize=28, fontweight="bold", color=GOLD, va="top")
    e1 = f.text(0.07, 0.372, "", fontsize=40, fontweight="bold", color=INK, va="top", linespacing=1.2)
    e2 = f.text(0.07, 0.303, "", fontsize=22, color=MUTED, va="top")
    def upC(t):
        n = min(len(R), int(t / 9 * len(R)) + 1)
        for i, p in enumerate(cells): p.set_visible(i < n)
        r = R[n - 1]; yr.set_text(str(1928 + n - 1)); rv.set_text(f"{r:+.1f}%".replace("-", "−")); rv.set_color(RED if r < 0 else (GOLD if 10 <= r < 14 else INK))
        cn.set_text(f"Years between +10% and +14%: {sum(10 <= x < 14 for x in R[:n])}")
        e1.set_text(f"Only {near} of {len(R)} years landed\nbetween +10% and +14%." if t >= 9.0 else "")
        e2.set_text("Compounded, the swings worked out to about 10% a year." if t >= 9.6 else "")
    save(f, card, BG, upC, "REEL_C_everyyear", seed=2)
# ---------- E: 1929 ----------
if "E" in which:
    v = [1.0]
    for r in R: v.append(v[-1] * (1 + r / 100))
    base = v[1]; yrs = list(range(1928, 1951)); rel = [(v[y - 1927] / base - 1) * 100 for y in yrs]
    first_back = next(y for y, x in zip(yrs, rel) if y > 1928 and x >= 0)
    for_good = next(y for y in yrs if all(x >= 0 for yy, x in zip(yrs, rel) if yy >= y))
    log["E"] = (round(min(rel), 1), first_back, for_good, round((v[1937 - 1927] / v[1936 - 1927] - 1) * 100, 1))
    f, card, BG = setup("navy", "The Long View", "After the 1929 crash, how long\nuntil stocks were back for good?", "Damodaran (NYU Stern), S&P 500 with dividends, year-end")
    ax = f.add_axes([0.19, 0.44, 0.65, 0.20]); style_ax(ax, BG); ax.set_xlim(1927.3, 1950.7); ax.set_ylim(-75, 165)
    ax.set_yticks([-50, 0, 50, 100, 150]); ax.set_yticklabels(["−50%", "0%", "+50%", "+100%", "+150%"]); ax.set_xticks([1930, 1936, 1944, 1950])
    ax.axhline(0, color=GOLD, lw=3); ax.text(1927.6, 6, "End-1928 level", ha="left", color=GOLD, fontsize=22, fontweight="bold"); l36 = ax.text(1936, 12, "1936: +1%", ha="center", color=GREEN, fontsize=22, fontweight="bold", visible=False)
    f.text(0.07, 0.410, "Year-end data. The Sept 1929 peak was higher.", fontsize=22, color=MUTED, va="top")
    bars = ax.bar(yrs, rel, color=[GREEN if x >= 0 else RED for x in rel], width=0.75)
    for b in bars: b.set_visible(False)
    yr = f.text(0.07, 0.68, "", fontsize=84, family="Anton", color=INK); rv = f.text(0.42, 0.68, "", fontsize=84, family="Anton", color=INK)
    f.text(0.42, 0.672, "vs the end-1928 level", fontsize=26, fontweight="bold", color=MUTED, va="top")
    e1 = f.text(0.07, 0.365, "", fontsize=34, fontweight="bold", color=INK, va="top", linespacing=1.25)
    def upE(t):
        n = min(len(yrs), int(t / 9 * len(yrs)) + 1)
        for i, b in enumerate(bars): b.set_visible(i < n)
        l36.set_visible(n > yrs.index(1936))
        x = rel[n - 1]; yr.set_text(str(yrs[n - 1])); rv.set_text(f"{x:+.0f}%".replace("-", "−")); rv.set_color(GREEN if x >= 0 else RED)
        e1.set_text(f"Back to even: {first_back}. Then 1937 fell 35%.\nAbove the end-1928 level for good: {for_good}." if t >= 9.0 else "")
    save(f, card, BG, upE, "REEL_E_1929", seed=3)
# ---------- G: cash vs inflation grid ----------
if "G" in which:
    real = [(1 + a / 100) / (1 + i / 100) - 1 for a, i in zip(TB, INF)]; lost = [r < 0 for r in real]
    log["G"] = (sum(lost), len(lost))
    f, card, BG = setup("navy", "The Long View", "Cash feels safe.\nDid it keep up with prices?", "Damodaran (NYU Stern) 3-month T-bills; BLS CPI")
    ax = f.add_axes([0.07, 0.425, 0.79, 0.225]); ax.set_xlim(0, 14); ax.set_ylim(0, 7); ax.axis("off")
    from matplotlib.patches import FancyBboxPatch
    sq = []
    for i in range(len(real)):
        cx, cy = i % 14, 6 - i // 14
        p = FancyBboxPatch((cx + 0.08, cy + 0.08), 0.84, 0.84, boxstyle="round,pad=0,rounding_size=0.12", color=RED if lost[i] else "#3D4A70", visible=False); ax.add_patch(p)
        tx = ax.text(cx + 0.5, cy + 0.5, f"'{(1928 + i) % 100:02d}", ha="center", va="center", fontsize=18, fontweight="bold", color=INK if lost[i] else MUTED, visible=False)
        sq.append((p, tx))
    yr = f.text(0.07, 0.69, "", fontsize=84, family="Anton", color=INK)
    cn = f.text(0.07, 0.682, "", fontsize=28, fontweight="bold", color=RED, va="top")
    lg = f.text(0.07, 0.418, "", fontsize=22, color=MUTED, va="top")
    e1 = f.text(0.07, 0.372, "", fontsize=40, fontweight="bold", color=INK, va="top", linespacing=1.2)
    def upG(t):
        n = min(len(real), int(t / 9 * len(real)) + 1)
        for i, (p, tx) in enumerate(sq): p.set_visible(i < n); tx.set_visible(i < n)
        yr.set_text(str(1928 + n - 1)); cn.set_text(f"Years cash lost to inflation: {sum(lost[:n])}")
        lg.set_text("Red: T-bills returned less than inflation that year.")
        e1.set_text(f"{sum(lost)} of {len(lost)} years.\n\"Safe\" isn't the same as keeping up." if t >= 9.0 else "")
    save(f, card, BG, upG, "REEL_G_cash", seed=4)
print(log)
