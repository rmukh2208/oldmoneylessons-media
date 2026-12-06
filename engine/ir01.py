"""Interest Rates No. 01: is a 7.2% mortgage rate high? (FRED MORTGAGE30US, MSPUS, MEHOINUSA646N)"""
exec(open('research_posts.py').read().split('# ================= LV04')[0])
import csv, statistics as st
from collections import defaultdict
from datetime import date
from omlib import end_labels
import v4story as vs
from v4story import hero
theme('steel'); vs.theme('steel')
IR = "Interest Rates"; SRC = "Freddie Mac 30-year fixed rate via FRED"
def fred(s): return [(r["observation_date"], float(r[s])) for r in csv.DictReader(open(f"data/{s}.csv")) if r[s] not in (".", "")]
m = fred("MORTGAGE30US"); vals = [v for _, v in m]
now_d, now = m[-1]; med = st.median(vals); higher = sum(v > now for v in vals) / len(vals) * 100
hi = max(m, key=lambda x: x[1]); lo = min(m, key=lambda x: x[1])
v00 = [v for d, v in m if d >= "2000"]; higher00 = sum(v > now for v in v00) / len(v00) * 100
avg1021 = st.mean([v for d, v in m if "2010" <= d < "2022"])
def pay(price, rate): P = price * 0.8; r = rate / 100 / 12; return P * r / (1 - (1 + r) ** -360)
ry, py = defaultdict(list), defaultdict(list)
for d, v in m: ry[int(d[:4])].append(v)
for d, v in fred("MSPUS"): py[int(d[:4])].append(v)
inc = {int(d[:4]): v for d, v in fred("MEHOINUSA646N")}
share = {y: pay(st.mean(py[y]), st.mean(ry[y])) * 12 / inc[y] * 100 for y in sorted(inc) if y in py and y in ry}
SY = sorted(share); savg = st.mean(share.values())
mon = lambda d: date.fromisoformat(d).strftime("%b %Y")
print(dict(now=now, now_d=now_d, med=med, higher=round(higher, 1), hi=hi, lo=lo, avg1021=round(avg1021, 2), s84=round(share[1984], 1), s21=round(share[2021], 1), s23=round(share[2023], 1), s25=round(share[2025], 1), savg=round(savg, 1)))
low_y = min(share, key=share.get); assert abs(med - now) < 0.01 and low_y == 2020
print(dict(higher00=round(higher00, 1), low=(low_y, round(share[low_y], 1))))
BLUE = "#8FB4E3"
foot = lambda t, top: f"<div style='position:absolute;left:72px;right:72px;top:{top}px;font-size:22px;line-height:1.35;color:{MUTED}'>{t}</div>"
callout = lambda t, top: f"<div style='position:absolute;left:72px;right:72px;top:{top}px;font-size:30px;line-height:1.35;border-left:6px solid {GOLD};padding-left:24px'>{t}</div>"
# ---- slide 1
render("IR01_1", page(IR, "01 · 1/4", f"30-year mortgage rates were <span style='color:{GOLD}'>{now:.2f}%</span> on {date.fromisoformat(now_d).strftime('%b %-d')}. <em>Is that high?</em>", "", 0, None, 0, 0, SRC,
f"""<div style='position:absolute;left:72px;right:72px;top:400px'>
<div style='display:flex;gap:70px'><div style='width:430px'>{hero('TODAY (30-YEAR FIXED)', f'{now:.2f}%', GOLD, 160)}</div>{hero('MIDDLE RATE SINCE 1971', f'{med:.2f}%', INK, 160)}</div>
<div style='margin-top:50px;font-family:Lora;font-weight:700;font-size:46px;line-height:1.2'>Since 1971, rates were higher than today in <span style='color:{GOLD}'>{higher:.0f}% of weeks.</span> Since 2000, in only <span style='color:{RED}'>{higher00:.0f}%.</span></div>
<div style='margin-top:30px;font-size:30px;line-height:1.4;color:{DEK}'>Highest: <b style='color:{RED}'>{hi[1]:.2f}%</b> ({mon(hi[0])}). Lowest: <b style='color:{GREEN}'>{lo[1]:.2f}%</b> ({mon(lo[0])}).</div></div>
{foot(f"Weekly average 30-year fixed rate, Apr 1971 to {mon(now_d)}. Middle rate = median: half of weeks were higher.", 1100)}
<div style='position:absolute;right:72px;top:1190px;font-size:30px;font-weight:800;color:{GOLD}'>Swipe →</div>"""))
# ---- slide 2 chart
from datetime import datetime
X = [datetime.fromisoformat(d) for d, _ in m]
f = fig(1000, 560); ax = f.add_axes([0.08, 0.09, 0.78, 0.86]); style(ax)
from datetime import timedelta
ax.plot(X, vals, color=INK, lw=2.5, zorder=3); ax.axhline(med, color=MUTED, lw=2, ls=(0, (5, 4)))
ax.fill_between(X, vals, med, where=[v > med for v in vals], color=RED, alpha=.18, lw=0); ax.fill_between(X, vals, med, where=[v < med for v in vals], color=GREEN, alpha=.18, lw=0)
ax.scatter([X[-1]], [now], s=180, color=GOLD, zorder=5, edgecolor=DARK, lw=3)
ax.set_ylim(0, 20); ax.set_yticks([0, 5, 10, 15, 20]); ax.set_yticklabels(["0%", "5%", "10%", "15%", "20%"])
ax.set_xlim(X[0], X[-1] + timedelta(days=200))
end_labels(ax, [(f"Today\n{now:.2f}%", GOLD, X[-1], now)], x_pad=0.8, fontsize=24)
ax.text(datetime(2003, 1, 1), med + 0.4, f"Middle rate since 1971: {med:.2f}%", color=MUTED, fontsize=21, va="bottom")
ax.annotate(f"{hi[1]:.1f}%\n{mon(hi[0])}", (datetime.fromisoformat(hi[0]), hi[1]), (datetime(1990, 1, 1), 17.2), color=RED, fontsize=21, fontweight="bold", arrowprops=dict(arrowstyle="-", color=RED, lw=1.5))
ax.annotate(f"{lo[1]:.2f}%\n{mon(lo[0])}", (datetime.fromisoformat(lo[0]), lo[1]), (datetime(2007, 1, 1), 0.6), color=GREEN, fontsize=21, fontweight="bold", arrowprops=dict(arrowstyle="-", color=GREEN, lw=1.5))
c = save(f, "IR01c2")
render("IR01_2", page(IR, "01 · 2/4", f"The 2010s were <em>unusually low.</em>",
 "30-year fixed mortgage rate, weekly, 1971 to today. Red: above the middle rate. Green: below.", 0, c, 400, 1000, SRC,
 callout(f"From 2010 to 2021, rates averaged <b style='color:{GREEN}'>{avg1021:.1f}%</b>. Those years are what make <b style='color:{GOLD}'>{now:.1f}%</b> feel high.", 1010)))
# ---- slide 3 payment share
f = fig(1000, 560); ax = f.add_axes([0.08, 0.09, 0.78, 0.86]); style(ax)
ys = [share[y] for y in SY]
ax.plot(SY, ys, color=BLUE, lw=5, zorder=3); ax.axhline(savg, color=MUTED, lw=2, ls=(0, (5, 4)))
ax.set_ylim(15, 45); ax.set_yticks([20, 30, 40]); ax.set_yticklabels(["20%", "30%", "40%"]); ax.set_xlim(SY[0] - 0.8, SY[-1]); ax.set_xticks([1985, 1995, 2005, 2015, 2025])
ax.text(2008, savg + 0.6, f"{SY[0]}–{SY[-1]} average: {savg:.0f}%", color=MUTED, fontsize=21, va="bottom")
for y, dy, ha in ((1984, 1.2, "left"), (low_y, -2.6, "center"), (2023, 1.4, "center")):
    ax.scatter([y], [share[y]], s=160, color=INK, zorder=5, edgecolor=DARK, lw=3)
    ax.text(y + (0.6 if ha == "left" else 0), share[y] + dy, f"{y}: {share[y]:.0f}%", color=INK, fontsize=22, fontweight="bold", ha=ha, va="bottom" if dy > 0 else "top")
end_labels(ax, [(f"2025\n{share[2025]:.0f}%", BLUE, SY[-1], share[2025])], x_pad=0.6, fontsize=24)
c = save(f, "IR01c3")
render("IR01_3", page(IR, "01 · 3/4", f"In 2025, the payment as a share of income was <em>a bit above average.</em>",
 "Monthly principal and interest on the median new home, as a share of the median household's income.", 0, c, 400, 1000, "Census median new-home price and household income; Freddie Mac rates; via FRED",
 callout(f"In 1984, the first year of data, it took <b>{share[1984]:.0f}%</b> of income; in {low_y}, <b style='color:{GREEN}'>{share[low_y]:.0f}%</b>; in 2025, <b style='color:{BLUE}'>{share[2025]:.0f}%</b>.", 1010)
 + foot("20% down, 30-year fixed at that year's average rate. Excludes taxes, insurance and existing homes. New homes have also grown larger.", 1135)))
# ---- slide 4 takeaway
render("IR01_4", page(IR, "01 · 4/4", "The takeaway", "", 0, None, 0, 0, SRC + ". Educational only, not financial advice. Past rates don't predict future rates.",
f"""<div style='position:absolute;left:72px;right:72px;top:320px;font-family:Lora;font-weight:700;font-size:52px;line-height:1.16'><span style='color:{GOLD}'>{now:.1f}%</span> is the middle rate of the last 55 years, but high for anyone who started buying after 2000. <span style='color:{GREEN}'>The 2010s</span> were unusually low.</div>
<div style='position:absolute;left:72px;right:72px;top:640px;font-size:32px;line-height:1.4;color:{DEK}'>What's harder today is the price: the median new home costs more years of income than it did from 1984 through the 1990s, so the same rate means a bigger payment.</div>
<div style='position:absolute;left:72px;right:72px;top:880px;display:flex;gap:28px'>
<div style='flex:1;border:3px solid {GOLD};border-radius:20px;padding:26px;font-size:32px;font-weight:800'>📌 Save this<div style='font-size:24px;font-weight:500;color:{DEK};margin-top:8px'>for reference</div></div>
<div style='flex:1;border:3px solid {INK};border-radius:20px;padding:26px;font-size:32px;font-weight:800'>➕ Follow<div style='font-size:24px;font-weight:500;color:{DEK};margin-top:8px'>rates and markets, explained with history</div></div></div>"""))
