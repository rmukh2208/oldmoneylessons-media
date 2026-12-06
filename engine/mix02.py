"""The Mix No. 02: US vs international stocks, 1970-2025."""
exec(open('research_posts.py').read().split('# ================= LV04')[0])
from intl_data import SP, EAFE, Y0
import v4story as vs
from v4story import hero
theme('slate'); vs.theme('slate')
MX = "Asset Allocation"; BLUE = "#8FB4E3"
SRC = "MSCI EAFE and S&amp;P 500 total returns in USD, via Novel Investor. Past returns don't guarantee future results"
ASSUME = "International = MSCI EAFE: developed markets outside the U.S. and Canada; excludes emerging markets. U.S. = S&amp;P 500. Total returns with dividends, in U.S. dollars (currency moves included), before inflation and fees. Yearly returns are compounded. 1970–2025."
foot = lambda top: f"<div style='position:absolute;left:72px;right:72px;top:{top}px;font-size:22px;line-height:1.35;color:{MUTED}'>{ASSUME}</div>"
callout = lambda t, top: f"<div style='position:absolute;left:72px;right:72px;top:{top}px;font-size:30px;line-height:1.35;border-left:6px solid {GOLD};padding-left:24px'>{t}</div>"
N = len(SP); yrs = list(range(Y0, Y0 + N))
def cagr(r):
    v = 1.0
    for x in r: v *= 1 + x / 100
    return (v ** (1 / len(r)) - 1) * 100
def path(r):
    v = [1.0]
    for x in r: v.append(v[-1] * (1 + x / 100))
    return v
beat = sum(e > s for s, e in zip(SP, EAFE))
cU, cI = cagr(SP), cagr(EAFE)
k07 = 2010 - Y0 + 1
pre_U, pre_I = cagr(SP[:k07]), cagr(EAFE[:k07]); post_U, post_I = cagr(SP[k07:]), cagr(EAFE[k07:])
pU, pI = path(SP), path(EAFE)
decs = [(1970, 1979), (1980, 1989), (1990, 1999), (2000, 2009), (2010, 2019), (2020, 2025)]
dU = [cagr(SP[a - Y0:b - Y0 + 1]) for a, b in decs]; dI = [cagr(EAFE[a - Y0:b - Y0 + 1]) for a, b in decs]
intl_led = [f"{a}s" if b - a == 9 else f"{a}–{str(b)[2:]}" for (a, b), u, i in zip(decs, dU, dI) if i > u]
ahead07 = pI[k07] > pU[k07]
k10 = 2010 - Y0 + 1
lead_I = sum(pI[k] > pU[k] for k in range(1, k10 + 1))
us_for_good = next(Y0 - 1 + k for k in range(1, N + 1) if all(pU[j] > pI[j] for j in range(k, N + 1)))
assert us_for_good == 2011
lead=['I' if pI[k] > pU[k] else 'U' for k in range(1, N + 1)]
changes=sum(a != b for a, b in zip(lead, lead[1:]))
assert changes == 4
print(dict(lead_I=lead_I, k10=k10, us_for_good=us_for_good))
print(dict(beat=beat, N=N, cU=round(cU, 2), cI=round(cI, 2), pre=(round(pre_U, 2), round(pre_I, 2)), post=(round(post_U, 2), round(post_I, 2)),
           end=(round(pU[-1]), round(pI[-1])), at07=(round(pU[k07], 1), round(pI[k07], 1)), ahead07=ahead07, dec=[(round(u, 1), round(i, 1)) for u, i in zip(dU, dI)], intl_led=intl_led))
assert abs(pre_I - pre_U) < 0.2 and post_U > post_I
pct = lambda x: f"{x:.1f}%"
# ---- slide 1
render("MX02_1", page(MX, "02 · 1/4", f"For 41 years, <span style='color:{GOLD}'>U.S.</span> and <span style='color:{BLUE}'>international</span> stocks <em>were roughly tied.</em>", "", 0, None, 0, 0, SRC,
f"""<div style='position:absolute;left:72px;right:72px;top:400px'>
<div style='font-size:30px;font-weight:700;color:{DEK}'>Compounded yearly return, {Y0}–2010:</div>
<div style='display:flex;gap:80px;margin-top:20px'><div style='width:420px'>{hero('U.S.', pct(pre_U), GOLD, 150)}</div>{hero('INTERNATIONAL', pct(pre_I), BLUE, 150)}</div>
<div style='font-size:30px;font-weight:700;color:{DEK};margin-top:50px'>2011–2025:</div>
<div style='display:flex;gap:80px;margin-top:20px'><div style='width:420px'>{hero('U.S.', pct(post_U), GOLD, 150)}</div>{hero('INTERNATIONAL', pct(post_I), BLUE, 150)}</div></div>
{foot(1070)}<div style='position:absolute;right:72px;top:1190px;font-size:30px;font-weight:800;color:{GOLD}'>Swipe →</div>"""))
# ---- slide 2: decades
f = fig(1000, 600); ax = f.add_axes([0.02, 0.14, 0.96, 0.80]); style(ax, ygrid=False)
w = 0.38; xs = range(len(decs))
ax.bar([x - w / 2 for x in xs], dU, w, color=GOLD, zorder=3); ax.bar([x + w / 2 for x in xs], dI, w, color=BLUE, zorder=3)
for x, u, i in zip(xs, dU, dI):
    for xx, v, c in ((x - w / 2, u, GOLD), (x + w / 2, i, BLUE)):
        ax.text(xx, v + (0.5 if v >= 0 else -0.5), f"{v:.0f}%".replace("-", "−"), ha="center", va="bottom" if v >= 0 else "top", fontsize=22, fontweight="bold", color=c)
ax.axhline(0, color=INK, lw=2); ax.set_yticks([]); ax.set_ylim(-4, 27)
ax.set_xticks(list(xs)); ax.set_xticklabels([f"{a}s" if b - a == 9 else f"{a}–{str(b)[2:]}" for a, b in decs], fontsize=24, fontweight="bold", color=INK)
ax.text(2.6, 24.5, "U.S.", color=GOLD, fontsize=26, fontweight="bold"); ax.text(3.3, 24.5, "International", color=BLUE, fontsize=26, fontweight="bold")
c = save(f, "MX02c2")
render("MX02_2", page(MX, "02 · 2/4", "Neither side <em>led every decade.</em>",
 "Compounded yearly return in each decade, with dividends, in U.S. dollars. 2020–25 is six years.", 0, c, 360, 1000, SRC,
 callout(f"<b style='color:{BLUE}'>International</b> led in the {', '.join(intl_led[:-1])} and {intl_led[-1]}. <b style='color:{GOLD}'>The U.S.</b> led in the 1990s, 2010s and 2020–25.", 1010)))
# ---- slide 3: growth of $1, log
f = fig(1000, 600); ax = f.add_axes([0.11, 0.09, 0.76, 0.86]); style(ax)
X = list(range(Y0 - 1, Y0 + N))
ax.plot(X, pI, color=BLUE, lw=4, zorder=3); ax.plot(X, pU, color=GOLD, lw=4, zorder=4)
ax.set_ylim(0, 400); ax.set_yticks([0, 100, 200, 300, 400]); ax.set_yticklabels(["$0", "$100", "$200", "$300", "$400"]); ax.set_xlim(Y0 - 1, 2025.5); ax.set_xticks([1970, 1990, 2010, 2025])
# zoom-in panel (owner request): magnify 1970-2010 in the empty upper-left
k10i = 2010 - Y0 + 1; z_top = max(max(pU[:k10i + 1]), max(pI[:k10i + 1])) * 1.12
ins = ax.inset_axes([0.06, 0.40, 0.50, 0.52]); ins.set_facecolor(DARK)
for sp in ins.spines.values(): sp.set_color(GOLD); sp.set_linewidth(2)
ins.plot(X[:k10i + 1], pI[:k10i + 1], color=BLUE, lw=3.5); ins.plot(X[:k10i + 1], pU[:k10i + 1], color=GOLD, lw=3.5)
ins.fill_between(X[:k10i + 1], pU[:k10i + 1], pI[:k10i + 1], where=[i > u for i, u in zip(pI[:k10i + 1], pU[:k10i + 1])], color=BLUE, alpha=.38, lw=0)
ins.set_xlim(Y0 - 1, 2010); ins.set_ylim(0, z_top); ins.set_xticks([1975, 1990, 2005]); ins.set_yticks([20, 40, 60])
ins.set_yticklabels(["$20", "$40", "$60"]); ins.yaxis.tick_right(); ins.tick_params(colors=MUTED, labelsize=18, length=0, pad=6); ins.grid(axis="y", color=GRID, lw=1)
ins.text(0.04, 0.93, "ZOOM: 1970–2010", transform=ins.transAxes, color=GOLD, fontsize=18, fontweight="bold", va="top")
ins.text(1980, 36, "Shaded: Intl.\nahead", color=BLUE, fontsize=18, fontweight="bold", ha="center", va="bottom", linespacing=1.05)
from matplotlib.patches import Rectangle as _R
ax.add_patch(_R((Y0 - 1, 0), 2010 - (Y0 - 1), z_top, fill=False, ec=GOLD, lw=2, ls=(0, (4, 3)), zorder=6))
ax.annotate("", xy=(0.05 + 0.25, 0.40), xycoords="axes fraction", xytext=((2010 - (Y0 - 1)) / 2 / (2025.5 - (Y0 - 1)), z_top / 400), textcoords="axes fraction", arrowprops=dict(arrowstyle="-", color=GOLD, lw=1.5, ls=(0, (4, 3))))
ax.text(2026.5, pU[-1], f"U.S.\n${pU[-1]:.0f}", color=GOLD, fontsize=26, fontweight="bold", ha="left", va="center", clip_on=False)
ax.text(2026.5, pI[-1], f"Intl.\n${pI[-1]:.0f}", color=BLUE, fontsize=26, fontweight="bold", ha="left", va="center", clip_on=False)
c = save(f, "MX02c3")
render("MX02_3", page(MX, "02 · 3/4", f"<span style='color:{BLUE}'>International</span> was ahead <em>in {lead_I} of the first {k10} years.</em>",
 f"Growth of $1 invested at the start of {Y0} (year-end values), with dividends, in U.S. dollars.", 0, c, 360, 1000, SRC,
 callout(f"Year-end values, {Y0}–2010: <b style='color:{BLUE}'>international</b> was ahead in {lead_I} of {k10} years. <b style='color:{GOLD}'>The U.S.</b> has been ahead every year since {us_for_good} and finished 2025 at <b style='color:{GOLD}'>${pU[-1]:.0f}</b> vs <b style='color:{BLUE}'>${pI[-1]:.0f}</b>.", 1010)))
# ---- slide 4: lesson
render("MX02_4", page(MX, "02 · 4/4", "The takeaway", "", 0, None, 0, 0, SRC + ". Educational only, not financial advice",
f"""<div style='position:absolute;left:72px;right:72px;top:320px;font-family:Lora;font-weight:700;font-size:60px;line-height:1.16'>The U.S. lead is <span style='color:{GOLD}'>mostly a <span style='white-space:nowrap'>post-2010</span> story.</span> Through 2010, <span style='color:{BLUE}'>the two were roughly even.</span></div>
<div style='position:absolute;left:72px;right:72px;top:700px;font-size:32px;line-height:1.4;color:{DEK}'>Over the full {N} years: <b style='color:{GOLD}'>{pct(cU)} a year for the U.S.</b>, <b style='color:{BLUE}'>{pct(cI)} for international</b>. International beat the U.S. in {beat} of the {N} single years, and which one was ahead overall changed {changes} times.</div>
<div style='position:absolute;left:72px;right:72px;top:880px;display:flex;gap:28px'>
<div style='flex:1;border:3px solid {GOLD};border-radius:20px;padding:26px;font-size:32px;font-weight:800'>📌 Save this<div style='font-size:24px;font-weight:500;color:{DEK};margin-top:8px'>for reference</div></div>
<div style='flex:1;border:3px solid {INK};border-radius:20px;padding:26px;font-size:32px;font-weight:800'>➕ Follow<div style='font-size:24px;font-weight:500;color:{DEK};margin-top:8px'>a century of stocks, bonds and cash, tested</div></div></div>
{foot(1050)}"""))
