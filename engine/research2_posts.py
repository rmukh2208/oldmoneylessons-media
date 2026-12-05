import math
exec(open('research_posts.py').read().split('# ================= LV04')[0])
from omlib import plt
callout = lambda t, top=1080: f"<div style='position:absolute;left:72px;right:72px;top:{top}px;font-size:30px;line-height:1.35;border-left:6px solid {GOLD};padding-left:24px'>{t}</div>"

# ===== SW05 the average year never happens =====
theme('plum')
avg = sum(STK) / N
edges = list(range(-50, 61, 10)); cnt = [sum(lo <= r < lo + 10 for r in STK) for lo in edges[:-1]]
near = sum(abs(r - avg) <= 2 for r in STK); print("SW05", cnt, near)
f = fig(1000, 620); ax = f.add_axes([0.08, 0.12, 0.9, 0.84]); style(ax)
mids = [e + 5 for e in edges[:-1]]
ax.bar(mids, cnt, width=8.6, color=[RED if m < 0 else "#7C6BB0" for m in mids], zorder=3)
ax.bar([avg], [near], width=4, color=GOLD, zorder=5)
for m, c in zip(mids, cnt):
    if c: ax.text(m, c + 0.4, str(c), ha="center", va="bottom", fontsize=24, fontweight="bold", color=INK)
ax.annotate(f"The “average”: {avg:.1f}%\nOnly {near} of {N} years\nlanded within 2 points", (avg - 1, near), (-49, 20),
            fontsize=26, fontweight="bold", color=GOLD, va="center", ha="left", arrowprops=dict(arrowstyle="-", color=GOLD, lw=2.5))
ax.set_xticks(edges[::2]); ax.set_xticklabels([f"{e:+d}%" if e else "0%" for e in edges[::2]]); ax.set_xlim(-52, 62); ax.set_ylim(0, 26); ax.set_yticks([])
c = save(f, "SW05")
render("SW05_average_year", page(SW, "05", "Stocks average 12% a year. They almost never return 12%.",
    f"Number of years the S&P 500 returned each amount, 1928–2025. Gold: the years within 2 points of the average.", 0,
    c, 400, 1000, "Original analysis of Damodaran (NYU Stern) S&P 500 returns, dividends included",
    callout(f"<b>{sum(r > 20 for r in STK)} years</b> were up more than 20%. <b style='color:{RED}'>{sum(r < 0 for r in STK)} years</b> were down. The average is real; the average year isn't. Plan for the swings.")))

# ===== LV06 sequence of returns =====
theme('navy')
a = 1973 - 1928; seq = [0.6 * RS[j] + 0.4 * RB[j] for j in range(a, a + 30)]
def run(s, w=0.05):
    v = [1.0]
    for r in s: v.append(max(v[-1] - w, 0) * (1 + r))
    return v
fw, rv = run(seq), run(seq[::-1]); broke = next(i for i, x in enumerate(fw) if x == 0)
gm = (math.prod(1 + r for r in seq) ** (1 / 30) - 1) * 100
print("LV06 broke after", broke, "rev end", rv[-1], "gm", gm)
f = fig(1000, 620); ax = f.add_axes([0.1, 0.12, 0.66, 0.84]); style(ax)
x = list(range(31))
gline(ax, x, [v * 100 for v in rv], GREEN, 7); gline(ax, x[:broke + 1], [v * 100 for v in fw[:broke + 1]], RED, 7)
ax.scatter([broke], [0], s=260, color=RED, zorder=6, edgecolor=DARK, lw=3)
ax.text(31, rv[-1] * 100, f"Reversed order\n${rv[-1]*100:.0f}k left", fontsize=26, fontweight="bold", color=GREEN, va="center", clip_on=False)
ax.text(broke + 1, 14, f"Real order\nbroke in year {broke}", fontsize=26, fontweight="bold", color=RED, va="bottom")
ax.set_xlim(0, 30); ax.set_ylim(0, max(rv) * 108); ax.set_xticks([0, 10, 20, 30]); ax.set_xticklabels(["Retire", "Year 10", "Year 20", "Year 30"])
ax.set_yticks([0, 100, 200, 300]); ax.set_yticklabels(["$0", "$100k", "$200k", "$300k"])
c = save(f, "LV06")
render("LV06_sequence", page(LV, "05", "Same returns, opposite order. One retiree went broke.",
    "$100k, 60% stocks and 40% bonds, retiring in 1973 and withdrawing $5k a year, all after inflation. The second line uses the same 30 returns, last year first.", 0,
    c, 430, 1000, "Original analysis of Damodaran (NYU Stern) returns; BLS CPI",
    callout(f"Both paths averaged the same return. Bad years <b>early</b>, while you're withdrawing, do far more damage than bad years late. That's sequence risk.", 1090)))

# ===== SW06 miss the 10 best years =====
theme('plum')
tot = math.prod(1 + r / 100 for r in STK); best = sorted(range(N), key=lambda i: -STK[i])[:10]
wo = tot / math.prod(1 + STK[i] / 100 for i in best); print("SW06", tot, wo, sorted(Y[i] for i in best))
f = fig(1000, 520); ax = f.add_axes([0.06, 0.08, 0.9, 0.88]); style(ax, ygrid=False)
ax.bar([0, 1], [tot, wo], color=[INK, RED], width=0.55, zorder=3)
ax.text(0, tot * 1.02, f"${tot:,.0f}", ha="center", va="bottom", fontsize=56, fontweight="bold", color=INK)
ax.text(1, wo + tot * .02, f"${wo:,.0f}", ha="center", va="bottom", fontsize=56, fontweight="bold", color=RED)
ax.set_xticks([0, 1]); ax.set_xticklabels([f"Every year, 1928–2025", "Minus the 10 best years"], fontsize=28, fontweight="bold", color=INK)
ax.set_yticks([]); ax.set_ylim(0, tot * 1.22); ax.set_xlim(-0.6, 1.6)
c = save(f, "SW06")
chips = "".join(f"<span style='border:2px solid {GOLD};border-radius:999px;padding:6px 16px;margin:0 10px 12px 0;display:inline-block;font-weight:700'>{Y[i]} <span style='color:{GREEN}'>+{STK[i]:.0f}%</span></span>" for i in sorted(best))
render("SW06_best_years", page(SW, "02", "Miss the 10 best years out of 98, and $11,576 becomes $370.",
    "Growth of $1 in the S&P 500 since 1928, dividends reinvested, with and without its 10 best calendar years.", 0,
    c, 400, 1000, "Original analysis of Damodaran (NYU Stern) S&P 500 returns",
    f"<div style='position:absolute;left:72px;right:72px;top:960px;font-size:26px'><div style='font-size:24px;color:{MUTED};font-weight:700;letter-spacing:.12em;margin-bottom:14px'>THE 10 BEST YEARS</div>{chips}</div>"))
print("done")
