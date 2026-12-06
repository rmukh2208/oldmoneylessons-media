"""The Mix No. 01: after inflation, bonds fell as far as stocks; the mix fell least."""
exec(open('research_posts.py').read().split('# ================= LV04')[0])
from mix_research import series, stats
import v4story as vs
from v4story import hero
theme('slate'); vs.theme('slate')
MX = "Asset Allocation"; BLUE = "#8FB4E3"
SRC = "Original analysis of Damodaran (NYU Stern) returns; BLS CPI"
ASSUME = "S&amp;P 500 with dividends and 10-year U.S. Treasuries, total returns after inflation. Year-end data, 1928–2025, rebalanced yearly. No fees or taxes."
SHORT = "S&amp;P 500 and 10-yr Treasuries, after inflation, year-end 1928–2025. No fees or taxes."
sfoot = lambda top: f"<div style='position:absolute;left:72px;right:72px;top:{top}px;font-size:22px;line-height:1.35;color:{MUTED}'>{SHORT}</div>"
foot = lambda top: f"<div style='position:absolute;left:72px;right:72px;top:{top}px;font-size:22px;line-height:1.35;color:{MUTED}'>{ASSUME}</div>"
callout = lambda t, top: f"<div style='position:absolute;left:72px;right:72px;top:{top}px;font-size:30px;line-height:1.35;border-left:6px solid {GOLD};padding-left:24px'>{t}</div>"
def curve(r):
    v = [1.0]
    for x in r: v.append(v[-1] * (1 + x))
    return v
def under(v):
    pk = v[0]; out = []
    for x in v: pk = max(pk, x); out.append((x / pk - 1) * 100)
    return out
def worst(v):
    pk = 0; best = (0, 0, 0)
    for k, x in enumerate(v):
        if x > v[pk]: pk = k
        d = x / v[pk] - 1
        if d < best[0]: best = (d, pk, k)
    d, p, t = best; rec = next((k for k in range(t, len(v)) if v[k] >= v[p]), None)
    return d * 100, 1927 + p, 1927 + t, (1927 + rec if rec is not None else None)
vS, vB = curve(series(1.0)), curve(series(0.0))
dS, dB = worst(vS), worst(vB)
mixes = [i / 10 for i in range(11)]
mdd = [worst(curve(series(w)))[0] for w in mixes]
cg = {w: stats(series(w))['cagr'] * 100 for w in (0.0, 0.5, 1.0)}
best_w = mixes[mdd.index(max(mdd))]
inner_ok = all(m > max(mdd[0], mdd[-1]) for m in mdd[1:-1])
assert round(-mdd[4])==32 and round(-mdd[5])==32 and max(mdd) in (mdd[4],mdd[5])
print(dict(dS=dS, dB=dB, mdd=[round(m, 1) for m in mdd], best=best_w, inner_ok=inner_ok, cagr={k: round(v, 2) for k, v in cg.items()}))
assert inner_ok
# ---- slide 1
render("MX01_1", page(MX, "01 · 1/4", f"After inflation, <span style='color:{BLUE}'>“safe” bonds</span> fell just as far as <span style='color:{GOLD}'>stocks.</span>", "", 0, None, 0, 0, SRC,
f"""<div style='position:absolute;left:72px;right:72px;top:420px'>
<div style='font-size:30px;font-weight:700;color:{DEK}'>Biggest drop from a peak, after inflation (year-end values):</div>
<div style='display:flex;gap:70px;margin-top:26px'><div style='width:400px'>{hero('ALL STOCKS', f"{dS[0]:.0f}%".replace('-', '−'), GOLD, 170)}</div>{hero('ALL BONDS', f"{dB[0]:.0f}%".replace('-', '−'), BLUE, 170)}</div>
<div style='display:flex;gap:70px;margin-top:18px;font-size:30px;font-weight:700'><div style='width:400px;color:{GOLD}'>{dS[1]}–{dS[2]}<br><span style='color:{DEK};font-weight:500'>{dS[2]-dS[1]} years falling,<br>back by {dS[3]}</span></div><div style='color:{BLUE}'>{dB[1]}–{dB[2]} · 10-yr Treasuries<br><span style='color:{DEK};font-weight:500'>{dB[2]-dB[1]} years falling,<br>back by {dB[3]}</span></div></div>
<div style='margin-top:60px;font-family:Lora;font-weight:700;font-size:46px;line-height:1.2'>Stocks crashed fast. <span style='color:{BLUE}'>Bonds sank slowly,</span> as inflation ate them.</div><div style='margin-top:18px;font-size:24px;color:{MUTED}'>Within years, stocks fell further; year-end data smooths crashes.</div></div>
{foot(1105)}<div style='position:absolute;right:72px;top:1190px;font-size:30px;font-weight:800;color:{GOLD}'>Swipe →</div>"""))
# ---- slide 2: underwater chart
f = fig(1000, 560); ax = f.add_axes([0.11, 0.09, 0.87, 0.88]); style(ax)
yrs = list(range(1927, 2026))
uS, uB = under(vS), under(vB)
ax.fill_between(yrs, uB, 0, color=BLUE, alpha=.25, lw=0, zorder=2); ax.plot(yrs, uB, color=BLUE, lw=3.5, zorder=3)
ax.plot(yrs, uS, color=GOLD, lw=3.5, zorder=4)
ax.set_ylim(-60, 3); ax.set_xlim(1927, 2026); ax.set_yticks([0, -20, -40, -60]); ax.set_yticklabels(["0%", "−20%", "−40%", "−60%"])
ax.set_xticks([1930, 1950, 1970, 1990, 2010])
ax.text(1934.5, -50, "Stocks", color=GOLD, fontsize=26, fontweight="bold"); ax.text(1958, -46, "Bonds", color=BLUE, fontsize=26, fontweight="bold")
c = save(f, "MX01c2")
render("MX01_2", page(MX, "01 · 2/4", f"<span style='color:{BLUE}'>Bonds</span> took <em>{dB[3]-dB[1]} years</em> to get back to their {dB[1]} peak.",
 "How far each was below its own previous high, after inflation.", 0, c, 360, 1000, SRC,
 callout(f"Stocks fell {-dS[0]:.0f}% from {dS[1]} to {dS[2]} and were back by {dS[3]}, though they slipped below again in 1937 and 1940–43. Bonds fell {-dB[0]:.0f}% from {dB[1]} to {dB[2]} as inflation outran their returns, and weren't back until {dB[3]}.", 950) + sfoot(1188)))
# ---- slide 3: max drawdown by mix
f = fig(1000, 600); ax = f.add_axes([0.02, 0.16, 0.96, 0.78]); style(ax, ygrid=False)
cols = [BLUE if w == 0 else (GOLD if w == 1 else (GREEN if w in (0.4, 0.5) else "#5A544C")) for w in mixes]
ax.bar(range(11), [-m for m in mdd], color=cols, width=0.7, zorder=3)
for i, m in enumerate(mdd): ax.text(i, -m + 1.2, f"−{-m:.0f}%", ha="center", va="bottom", fontsize=22, fontweight="bold", color=cols[i] if i in (0, 10) else INK)
ax.text(0, -mdd[0] + 6, "All\nbonds", ha="center", va="bottom", fontsize=24, fontweight="bold", color=BLUE); ax.text(10, -mdd[10] + 6, "All\nstocks", ha="center", va="bottom", fontsize=24, fontweight="bold", color=GOLD)
ax.set_ylim(0, 80); ax.set_yticks([]); ax.set_xticks(range(11)); ax.set_xticklabels([f"{int(w*100)}%" for w in mixes], fontsize=22, fontweight="bold", color=INK)
for tl, w in zip(ax.get_xticklabels(), mixes): tl.set_color(BLUE if w == 0 else (GOLD if w == 1 else (GREEN if w in (0.4, 0.5) else INK)))
ax.set_xlabel("Share in stocks (rest in 10-year Treasuries)", fontsize=24, color=MUTED, labelpad=12)
c = save(f, "MX01c3")
render("MX01_3", page(MX, "01 · 3/4", "Every mix fell <em>less than either one alone.</em>",
 "Biggest drop from a peak, after inflation, for each stock and bond mix.", 0, c, 360, 1000, SRC,
 callout(f"Every mix from 10% to 90% stocks had a smaller worst drop than <b style='color:{GOLD}'>all stocks</b> or <b style='color:{BLUE}'>all bonds</b>. The smallest, <b style='color:{GREEN}'>about −32%</b>, came at 40% to 50% stocks.", 1010) + sfoot(1188)))
# ---- slide 4: lesson
render("MX01_4", page(MX, "01 · 4/4", "The lesson", "", 0, None, 0, 0, SRC + ". Educational only, not financial advice. Past returns don't guarantee future results",
f"""<div style='position:absolute;left:72px;right:72px;top:320px;font-family:Lora;font-weight:700;font-size:60px;line-height:1.16'>Stocks can crash in a few years. <span style='color:{BLUE}'>Bonds can lose to inflation for decades.</span> <span style='color:{GOLD}'>Together, they fell less.</span></div>
<div style='position:absolute;left:72px;right:72px;top:740px;font-size:32px;line-height:1.4;color:{DEK}'>The trade-off: compounded growth after inflation was {cg[1.0]:.1f}% a year for all stocks, {cg[0.5]:.1f}% for 50/50 and {cg[0.0]:.1f}% for all bonds.</div>
<div style='position:absolute;left:72px;right:72px;top:930px;display:flex;gap:28px'>
<div style='flex:1;border:3px solid {GOLD};border-radius:20px;padding:26px;font-size:32px;font-weight:800'>📌 Save this<div style='font-size:24px;font-weight:500;color:{DEK};margin-top:8px'>for reference</div></div>
<div style='flex:1;border:3px solid {INK};border-radius:20px;padding:26px;font-size:32px;font-weight:800'>➕ Follow<div style='font-size:24px;font-weight:500;color:{DEK};margin-top:8px'>a century of stocks, bonds and cash, tested</div></div></div>
{foot(1120)}"""))
