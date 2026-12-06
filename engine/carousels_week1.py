"""Turn the Dec 6-12 posts into carousels. Slide 2 of each reuses the existing chart post."""
import math, re, shutil
exec(open('research_posts.py').read().split('# ================= LV04')[0])
from omlib import plt
IF = "Investor Files"
def big(t, c, s=200): return f"<div style='font-family:Anton;font-size:{s}px;line-height:1.02;color:{c}'>{t}</div>"
def yl(t, c): return f"<div style='font-size:40px;font-weight:800;letter-spacing:.08em;color:{c};margin-top:34px'>{t}</div>"
def lbl(t): return f"<div style='font-size:34px;font-weight:700;color:{DEK};margin-top:28px'>{t}</div>"
def hook(name, series, num, head, body, src):
    render(name, page(series, num, head, "", 0, None, 0, 0, src,
      f"<div style='position:absolute;left:72px;right:72px;top:300px'>{body}</div><div style='position:absolute;right:72px;top:1180px;font-size:34px;font-weight:800;color:{GOLD}'>Swipe →</div>"))
def lesson(name, series, num, text, src):
    render(name, page(series, num, "The lesson", "", 0, None, 0, 0, src,
      f"""<div style='position:absolute;left:72px;right:72px;top:330px;font-family:Lora;font-weight:700;font-size:68px;line-height:1.15'>{text}</div>
<div style='position:absolute;left:72px;right:72px;top:860px;display:flex;gap:28px'>
<div style='flex:1;border:3px solid {GOLD};border-radius:20px;padding:30px;font-size:34px;font-weight:800'>📌 Save this<div style='font-size:26px;font-weight:500;color:{DEK};margin-top:10px'>for the next time it comes up</div></div>
<div style='flex:1;border:3px solid {INK};border-radius:20px;padding:30px;font-size:34px;font-weight:800'>➕ Follow<div style='font-size:26px;font-weight:500;color:{DEK};margin-top:10px'>one surprising chart from market history, every day</div></div></div>"""))
callout = lambda t, top=1080: f"<div style='position:absolute;left:72px;right:72px;top:{top}px;font-size:30px;line-height:1.35;border-left:6px solid {GOLD};padding-left:24px'>{t}</div>"
fsrc = open("final.py").read()
grabf = lambda n: [float(x) for x in re.search(rf"^{n} = \[(.*?)\]", fsrc, re.M | re.S).group(1).split(",")]

# ===== A. Buffett (green) =====
theme('green')
BRK, SPB = grabf("BRK"), grabf("SPB")
vb = math.prod(1 + a / 100 for a in BRK) * 1000; vs = math.prod(1 + b / 100 for b in SPB) * 1000
lag = sum(a < b for a, b in zip(BRK, SPB)); yb = list(range(1965, 2026))
print("A", round(vb), round(vs), lag, round(vb / vs))
render("W1A_1", page(IF, "01 · 1/4", "", "", 0, None, 0, 0, "Berkshire Hathaway shareholder letters; S&P 500 with dividends",
 f"""<div style='position:absolute;left:72px;right:72px;top:150px;border:3px solid {GOLD};border-radius:6px;padding:56px 56px 50px;background:rgba(0,0,0,.18)'>
<div style='font-size:24px;font-weight:800;letter-spacing:.3em;color:{GOLD}'>IN MEMORIAM</div>
<div style='font-family:Lora;font-weight:700;font-size:118px;line-height:.98;margin-top:22px'>Warren<br>Buffett</div>
<div style='display:flex;align-items:center;gap:22px;margin-top:26px;font-size:34px;font-weight:700;color:{DEK}'><span style='font-family:Anton;font-size:64px;color:{GOLD};font-weight:400'>1930–2026</span><span>Omaha, Nebraska</span></div>
<div style='margin-top:30px;font-family:Lora;font-style:italic;font-size:38px;line-height:1.3;color:{INK}'>“Be fearful when others are greedy, and greedy when others are fearful.”</div></div>
<div style='position:absolute;left:72px;right:72px;top:870px'>
<div style='font-size:32px;font-weight:700;color:{DEK}'>$1,000 with him in 1965 became</div>
<div style='display:flex;align-items:baseline;gap:26px'>{big(f"${vb/1e6:.0f} million", GOLD, 150)}<span style='font-size:32px;font-weight:700;color:{DEK}'>vs ${vs/1e3:,.0f}k<br>in the S&amp;P 500</span></div></div>
<div style='position:absolute;right:72px;top:1180px;font-size:34px;font-weight:800;color:{GOLD}'>Swipe →</div>"""))
shutil.copy("final/IF01_buffett.png", "final/W1A_2.png")
d = [a - b for a, b in zip(BRK, SPB)]
f = fig(1000, 620); ax = f.add_axes([0.14, 0.12, 0.84, 0.84]); style(ax)
ax.bar(yb, d, color=[GREEN if x >= 0 else RED for x in d], width=0.75, zorder=3); ax.axhline(0, color=INK, lw=2.5)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:+.0f} pts".replace("-", "−") if v else "0"))
ax.set_xticks([1965, 1985, 2005, 2025]); ax.set_xlim(1963, 2027)
i99 = yb.index(1999); ax.annotate(f"1999: {BRK[i99]:+.0f}% vs\nthe index's {SPB[i99]:+.0f}%".replace("-", "−"), (1999, d[i99]), (2006, d[i99] + 2), fontsize=24, fontweight="bold", color=INK, arrowprops=dict(arrowstyle="-", color=INK, lw=1.5))
c = save(f, "W1A3")
render("W1A_3", page(IF, "01 · 3/4", f"He trailed the index in {lag} of 61 years.",
    "Berkshire's return each year minus the S&P 500's, in percentage points. Red: years he lost to the index.", 0,
    c, 400, 1000, "Berkshire Hathaway shareholder letters",
    callout(f"In losing years he trailed by {-sum(x for x in d if x<0)/sum(x<0 for x in d):.0f} points on average; in winning years he beat the index by {sum(x for x in d if x>0)/sum(x>0 for x in d):.0f}. Nearly all the edge came early: about {sum(d[:30])/30:+.0f} points a year in 1965–94, {sum(d[30:])/31:+.0f} since.")))
lesson("W1A_4", IF, "01 · 4/4", f"Losing to the market a third of the time didn't matter. <span style='color:{GOLD}'>Staying in for six decades did.</span>", "Berkshire Hathaway shareholder letters. Educational only, not financial advice")

# ===== B. 50/50 quiz (plum) =====
theme('plum')
shutil.copy("final/SW01_a.png", "final/W1B_1.png"); shutil.copy("final/SW01_b.png", "final/W1B_2.png")
idx = [1.0]
for r in STK: idx.append(idx[-1] * (1 + r / 100))
pk, dd = idx[0], []
for x in idx[1:]: pk = max(pk, x); dd.append((x / pk - 1) * 100)
ev = [("1929–32", dd[1932 - 1928]), ("2000–02", dd[2002 - 1928]), ("2007–08", dd[2008 - 1928]), ("2022", dd[2022 - 1928])]
need = [(1 / (1 + x / 100) - 1) * 100 for _, x in ev]; print("B", [(n, round(x, 1), round(g)) for (n, x), g in zip(ev, need)])
f = fig(1000, 620); ax = f.add_axes([0.06, 0.12, 0.92, 0.84]); style(ax, ygrid=False)
xs = range(4); w = .38
ax.bar([i - w/2 for i in xs], [x for _, x in ev], w, color=RED, zorder=3); ax.bar([i + w/2 for i in xs], need, w, color=GREEN, zorder=3)
for i, ((_, x), g) in enumerate(zip(ev, need)):
    ax.text(i - w/2, x - 6, f"{x:.0f}%".replace("-", "−"), ha="center", va="top", fontsize=28, fontweight="bold", color=RED)
    ax.text(i + w/2, g + 6, f"+{g:.0f}%", ha="center", va="bottom", fontsize=28, fontweight="bold", color=GREEN)
ax.axhline(0, color=INK, lw=2.5); ax.set_xticks(list(xs)); ax.set_xticklabels([n for n, _ in ev], fontsize=28, fontweight="bold", color=INK)
ax.set_yticks([]); ax.set_ylim(-110, 230); ax.spines["bottom"].set_visible(False)
c = save(f, "W1B3")
render("W1B_3", page(SW, "01 · 3/3", "Real crashes, real climbs back.",
    "S&P 500 with dividends, year-end: the drop from the last high (red) and the gain needed just to get back to even (green).", 0,
    c, 400, 1000, "Original analysis of Damodaran (NYU Stern) returns",
    callout(f"A {-ev[0][1]:.0f}% drop needed a <b>{need[0]:.0f}% gain</b> to recover. Year-end figures; the worst drops within those years were deeper.")))

# ===== C. Every year (navy) =====
theme('navy')
avg = sum(STK) / N
bk = [("Down", sum(r < 0 for r in STK), RED), ("0 to +10%", sum(0 <= r < 10 for r in STK), "#5B6B92"), ("+10 to +14%", sum(10 <= r < 14 for r in STK), GOLD),
      ("+14 to +20%", sum(14 <= r < 20 for r in STK), "#5B6B92"), ("+20% or more", sum(r >= 20 for r in STK), GREEN)]
print("C", round(avg, 1), [(a, b) for a, b, _ in bk])
hook("W1C_1", LV, "01 · 1/4", "Stocks' average year: about +12%.", lbl("Years since 1928 that actually returned about that (+10% to +14%):")
     + big(f"{bk[2][1]} of {N}", GOLD, 230) + f"<div style='margin-top:40px;font-family:Lora;font-weight:700;font-size:56px'>The average year almost never happens.</div><div style='margin-top:24px;font-size:28px;color:{DEK}'>(Compounded over time, it works out to about 10% a year.)</div>", "Damodaran, NYU Stern. S&P 500 with dividends")
shutil.copy("final/B_every_year.png", "final/W1C_2.png")
f = fig(1000, 620); ax = f.add_axes([0.28, 0.06, 0.64, 0.9]); style(ax, ygrid=False)
ax.barh(range(5)[::-1], [b for _, b, _ in bk], color=[c for *_, c in bk], height=0.62, zorder=3)
ax.set_yticks(range(5)[::-1]); ax.set_yticklabels([a for a, _, _ in bk], fontsize=28, fontweight="bold", color=INK)
for y, (_, b, _) in zip(range(5)[::-1], bk): ax.text(b + 0.8, y, f"{b} years", va="center", fontsize=28, fontweight="bold")
ax.set_xticks([]); ax.spines["bottom"].set_visible(False); ax.set_xlim(0, 46)
c = save(f, "W1C3")
render("W1C_3", page(LV, "01 · 3/4", f"{bk[4][1]} years up 20% or more. {bk[0][1]} years down.",
    "Every S&P 500 calendar year since 1928, by how much it returned.", 0, c, 400, 1000, "Damodaran, NYU Stern",
    callout(f"More than a third of years were up 20% or more. More than a quarter were down. The {avg:.0f}% average is made of extremes.")))
lesson("W1C_4", LV, "01 · 4/4", f"The average is real. <span style='color:{GOLD}'>The smooth ride isn't.</span> Plan for the swings, not the average.", "Damodaran, NYU Stern. Educational only, not financial advice")

# ===== D. Housing (oxblood) =====
theme('oxblood')
P = {int(y): (int(p), int(i)) for y, p, i in re.findall(r"(\d{4}):\((\d+),(\d+)\)", src)}
rat = {y: P[y][0] / P[y][1] for y in sorted(P)}; pkY = max(rat, key=rat.get)
print("D", round(rat[1975], 2), pkY, round(rat[pkY], 2), round(rat[2006], 2), round(rat[2024], 2))
hook("W1D_1", HR, "01 · 1/4", "What a home costs, <em>in years of pay</em>", lbl("A median home, in years of a typical under-40 household's income:")
     + yl("1975", INK) + big(f"{rat[1975]:.1f} years", INK, 190) + yl("2024", RED) + big(f"{rat[2024]:.1f} years", RED, 230), "Pew Research Center analysis of Census data, inflation-adjusted")
shutil.copy("final/HR01_housing.png", "final/W1D_2.png")
f = fig(1000, 620); ax = f.add_axes([0.08, 0.12, 0.84, 0.84]); style(ax)
xs, ys = list(rat), list(rat.values()); ax.fill_between(xs, ys, 2, color=RED, alpha=.12); gline(ax, xs, ys, RED, 7)
for y, dy, ha in [(1975, 0.25, "left"), (2006, 0.22, "center"), (2012, -0.25, "center"), (2022, 0.22, "right")]:
    ax.scatter([y], [rat[y]], s=200, color=INK, zorder=6, edgecolor=DARK, lw=3)
    ax.text(y, rat[y] + dy, f"{y}: {rat[y]:.1f}", ha=ha, va="center", fontsize=26, fontweight="bold")
ax.set_ylim(2, 4.2); ax.set_xlim(1974, 2025.5); ax.set_yticks([2, 2.5, 3, 3.5, 4]); ax.set_yticklabels(["2×", "2.5×", "3×", "3.5×", "4×"])
ax.set_xticks([1975, 1990, 2005, 2024])
c = save(f, "W1D3")
render("W1D_3", page(HR, "01 · 3/4", f"Homes now cost about as much, relative to pay, as at the 2006 peak.",
    "Median home price divided by the median income of households headed by someone under 40.", 0, c, 400, 1000, "Pew Research Center analysis of Census data",
    callout(f"The ratio hit {rat[2006]:.1f} in 2006 before the crash, fell to {rat[2012]:.1f} by 2012, and matched that peak in {pkY}. It leaves out mortgage rates and today's bigger homes.")))
lesson("W1D_4", HR, "01 · 4/4", f"Price compared with income is <span style='color:{GOLD}'>one honest way to compare eras.</span> Rates and home size tell the rest.", "Pew Research Center. Educational only, not financial advice")

# ===== E. 1929 (navy) =====
theme('navy')
v = [1.0]
for r in STK: v.append(v[-1] * (1 + r / 100))
yrs = list(range(1927, 2026)); pk, pky, tr, ty, eps = v[0], 1927, 1, None, []
for i, x in enumerate(v):
    if x >= pk:
        if tr < .999: eps.append((pky, ty, (tr - 1) * 100, yrs[i]))
        pk, pky, tr = x, yrs[i], 1
    elif x / pk < tr: tr, ty = x / pk, yrs[i]
eps = [e for e in eps if e[2] <= -30]; print("E", [(a, b, round(c, 1), d) for a, b, c, d in eps])
hook("W1E_1", LV, "02 · 1/4", "1929–1932: stocks lost 65%.", lbl("With dividends reinvested, back above the 1928 high in:")
     + big("8 years", GOLD, 200) + lbl("Then 1937 knocked them down 35%. Above it for good:") + big("16 years", RED, 200), "Damodaran, NYU Stern. S&P 500 with dividends, year-end")
shutil.copy("final/A_underwater.png", "final/W1E_2.png")
f = fig(1000, 600); ax = f.add_axes([0.3, 0.06, 0.62, 0.9]); style(ax, ygrid=False)
labs = [f"{a} peak\n({c:.0f}%)" for a, b, c, d in eps]; yrs_rec = [d - a for a, b, c, d in eps]
ax.barh(range(len(eps))[::-1], yrs_rec, color=GOLD, height=0.6, zorder=3)
ax.set_yticks(range(len(eps))[::-1]); ax.set_yticklabels(labs, fontsize=26, fontweight="bold", color=INK)
for y, n, (a, b, c, d) in zip(range(len(eps))[::-1], yrs_rec, eps): ax.text(n + 0.2, y, f"{n} years (back in {d})", va="center", fontsize=26, fontweight="bold")
ax.set_xticks([]); ax.spines["bottom"].set_visible(False); ax.set_xlim(0, 14)
c = save(f, "W1E3")
render("W1E_3", page(LV, "02 · 3/4", "Every 30%+ year-end drop since 1928, and how long to get back.",
    "S&P 500 with dividends reinvested, measured at year-end: years from the peak to a new high.", 0, c, 400, 1000, "Original analysis of Damodaran (NYU Stern) returns",
    callout("Year-end data smooths out the worst days, so drops within each year were deeper. And the 1936 recovery didn't last: stocks didn't stay above the 1928 high until 1944.")))
lesson("W1E_4", LV, "02 · 4/4", f"Recoveries are rarely a straight line. <span style='color:{GOLD}'>Plan for the second drop, not just the first.</span>", "Damodaran, NYU Stern. Educational only, not financial advice")

# ===== F. Asset classes (navy) =====
theme('navy')
nom = {"Stocks": path([r / 100 for r in STK])[-1], "Cash (T-bills)": path([r / 100 for r in TB])[-1]}
RR = real(grab("RE")); realv = [("Stocks", path(RS)[-1], INK), ("Gold", path(RG)[-1], GOLD), ("10-yr Treasuries", path(RB)[-1], GREEN), ("Home prices", path(RR)[-1], "#8FB8FF"), ("Cash (T-bills)", path(RT)[-1], RED)]
print("F", {k: round(x, 2) for k, x in nom.items()}, [(a, round(b, 2)) for a, b, _ in realv])
hook("W1F_1", LV, "03 · 1/4", "$1 in cash (T-bills) in 1928 grew to $26.", lbl("Sounds like growth. After inflation, that $1 is worth just")
     + big(f"${realv[4][1]:.2f}", RED, 230) + lbl("The same $1 in stocks, after inflation:") + big(f"${realv[0][1]:,.0f}", GOLD, 230), "Damodaran, NYU Stern; BLS CPI")
shutil.copy("final/LV03_asset_classes.png", "final/W1F_2.png")
f = fig(1000, 600); ax = f.add_axes([0.3, 0.06, 0.62, 0.9]); style(ax, ygrid=False)
ax.barh(range(5)[::-1], [b for _, b, _ in realv], color=[c for *_, c in realv], height=0.6, zorder=3); ax.set_xscale("log")
ax.set_yticks(range(5)[::-1]); ax.set_yticklabels([a for a, _, _ in realv], fontsize=28, fontweight="bold", color=INK)
for y, (_, b, _) in zip(range(5)[::-1], realv): ax.text(b * 1.25, y, f"${b:,.0f}" if b >= 10 else f"${b:.2f}", va="center", fontsize=30, fontweight="bold")
ax.set_xticks([]); ax.minorticks_off(); ax.spines["bottom"].set_visible(False); ax.set_xlim(0.8, 8000)
c = save(f, "W1F3")
render("W1F_3", page(LV, "03 · 3/4", f"After inflation: stocks {realv[0][1]:,.0f}×. Everything else, far less.",
    "What $1 invested in 1928 is worth in today's dollars, any income reinvested. Home prices exclude rent. Bar lengths on a log scale.", 0, c, 400, 1000, "Damodaran, NYU Stern; BLS CPI",
    callout("Prices rose about 19× since 1928. Cash barely kept up. Most of the growth above inflation came from owning stocks.")))
lesson("W1F_4", LV, "03 · 4/4", f"Cash barely kept pace with inflation, <span style='color:{GOLD}'>and for decades at a time it didn't.</span>", "Damodaran, NYU Stern; BLS CPI. Educational only, not financial advice")

# ===== G. Safe streaks (navy) =====
theme('navy')
neg = [r < 0 for r in RT]; print("G", sum(neg))
hook("W1G_1", LV, "04 · 1/4", "The “safest” investment spent the longest time underwater.", lbl("After inflation, cash (T-bills) stayed below its 1933 value for")
     + big("64 years", RED, 260) + lbl("Stocks' longest stretch: 14 years."), "Damodaran, NYU Stern; BLS CPI")
shutil.copy("final/LV04_safe_streaks.png", "final/W1G_2.png")
cells = "".join(f"<div title='{y}' style='width:64px;height:64px;border-radius:8px;background:{RED if n else '#3D4A70'};display:flex;align-items:center;justify-content:center;font-size:18px;font-weight:700;color:{INK if n else MUTED}'>{str(y)[2:]}</div>" for y, n in zip(Y, neg))
render("W1G_3", page(LV, "04 · 3/4", f"Cash lost to inflation in {sum(neg)} of {N} years.",
    "Each square is a year, 1928–2025. Red: T-bills returned less than inflation that year.", 0, None, 0, 0, "Damodaran, NYU Stern; BLS CPI",
    f"<div style='position:absolute;left:72px;top:400px;display:grid;grid-template-columns:repeat(13,64px);gap:7px'>{cells}</div>"
    + callout("The red years cluster in long runs: most of 1934–1951, all of 1973–1980, and every year from 2009 to 2022.", 1130)))
lesson("W1G_4", LV, "04 · 4/4", f"“Safe” means smaller dips. <span style='color:{GOLD}'>It doesn't mean keeping up with prices.</span>", "Damodaran, NYU Stern; BLS CPI. Educational only, not financial advice")
print("done")
