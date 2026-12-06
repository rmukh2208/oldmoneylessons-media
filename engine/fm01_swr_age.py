"""Freedom Math No. 01: safe withdrawal rate by retirement age. All numbers computed here."""
exec(open('research_posts.py').read().split('# ================= LV04')[0])
from swr_age import table
import v4story as vs
from v4story import coin, line, hero
theme('teal'); vs.theme('teal')
FM = "Early Retirement (FIRE)"; MIX = 0.75
T = table(MIX); by = {r['age']: r for r in T}
a65, a35 = by[65], by[35]
sp65, sp35 = round(a65['worst'] * 1e6, -2), round(a35['worst'] * 1e6, -2)
cut = (1 - sp35 / sp65) * 100
SRC = "Original analysis of Damodaran (NYU Stern) returns; BLS CPI"
ASSUME = ("75% S&amp;P 500 and 25% 10-year Treasuries, rebalanced yearly. Spending rises with inflation each year. "
          "Plan to age 95. No taxes or fees. Start years 1928 onward.")
foot = lambda top=1135: f"<div style='position:absolute;left:72px;right:72px;top:{top}px;font-size:22px;line-height:1.35;color:{MUTED}'>{ASSUME}</div>"
callout = lambda t, top: f"<div style='position:absolute;left:72px;right:72px;top:{top}px;font-size:30px;line-height:1.35;border-left:6px solid {GOLD};padding-left:24px'>{t}</div>"
money = lambda v: f"${v:,.0f}"
print(dict(sp65=sp65, sp35=sp35, cut=round(cut, 1), rows=[(r['age'], round(r['worst']*100, 2), r['worst_year'], r['ok4'], r['n']) for r in T]))
C1, C2 = "#A3BDB8", GOLD
# ---- slide 1
render("FM01_1", page(FM, "01 · 1/4", f"Retiring 30 years earlier cut the worst-case budget <em>only about {cut:.0f}%.</em>", "", 0, None, 0, 0, SRC,
f"""<div style='position:absolute;left:72px;right:72px;top:370px;display:flex;flex-direction:column;gap:30px'>
{line(coin('A', 'Ana', C1), f"Ana retires at <b style='color:{C1}'>65</b>. Her money has to last 30 years.")}
{line(coin('B', 'Ben', C2), f"Ben retires at <b style='color:{C2}'>35</b>. His has to last 60.", right=True)}
<div style='font-family:Lora;font-weight:700;font-size:42px;line-height:1.2'>The most each could have spent per $1 million saved, even in the worst start year since 1928:</div>
<div style='display:flex;gap:80px'>{hero('ANA · FIRST YEAR', money(sp65), C1, 120)}{hero('BEN · FIRST YEAR', money(sp35), C2, 120)}</div></div>
{foot(1105)}<div style='position:absolute;right:72px;top:1190px;font-size:30px;font-weight:800;color:{GOLD}'>Swipe →</div>"""))
# ---- slide 2: worst-case SWR by age
f = fig(1000, 560); ax = f.add_axes([0.04, 0.16, 0.94, 0.80]); style(ax, ygrid=False)
xs = list(range(len(T)))
ax.bar(xs, [r['worst'] * 100 for r in T], color=[C2 if r['age'] == 35 else (C1 if r['age'] == 65 else "#3E7470") for r in T], width=0.66, zorder=3)
for i, r in enumerate(T): ax.text(i, r['worst'] * 100 - 0.1, f"{r['worst']*100:.1f}%", ha="center", va="top", fontsize=30, fontweight="bold", color=DARK)
ax.axhline(4, color=RED, lw=2.5, ls=(0, (6, 4))); ax.text(-0.45, 4.07, "The \"4% rule\"", color=RED, fontsize=24, fontweight="bold", va="bottom")
ax.set_ylim(0, 4.75); ax.set_yticks([]); ax.set_xticks(xs); ax.set_xticklabels([f"Retire\nat {r['age']}" for r in T], fontsize=24, fontweight="bold", color=INK)
for tl, r in zip(ax.get_xticklabels(), T): tl.set_color(C2 if r['age'] == 35 else (C1 if r['age'] == 65 else INK))
c = save(f, "FM01c2")
render("FM01_2", page(FM, "01 · 2/4", "The worst-case safe rate <em>barely moves</em> with retirement age.",
 "Safe withdrawal rate: the most you could take out in year one, then raise with inflation, without running out by 95. Worst start year since 1928.", 0,
 c, 430, 1000, SRC,
 callout(f"From retiring at 65 to retiring at 35, the worst-case rate fell only from {a65['worst']*100:.1f}% to {a35['worst']*100:.1f}%. "
         f"For every age, the worst start year was {a65['worst_year']}, the start of a long stretch of high inflation and weak stocks.", 1040)))
# ---- slide 3: how often 4% lasted
f = fig(1000, 600); ax = f.add_axes([0.20, 0.06, 0.56, 0.90]); style(ax, ygrid=False)
ys = list(range(len(T)))[::-1]
pct = [(r['n'] - r['ok4']) / r['n'] * 100 for r in T]
ax.barh(ys, pct, color=[RED if r['age'] < 55 else "#3E7470" for r in T], height=0.66, zorder=3)
for y, r, p in zip(ys, T, pct): ax.text(p + 0.8, y, f"{p:.0f}%  ({r['n'] - r['ok4']} of {r['n']})", va="center", fontsize=24, fontweight="bold", color=INK)
ax.set_xlim(0, 32); ax.set_xticks([]); ax.set_yticks(ys); ax.set_yticklabels([f"Retire at {r['age']}" for r in T], fontsize=24, fontweight="bold", color=INK)
for tl, r in zip(ax.get_yticklabels(), T): tl.set_color(C2 if r['age'] == 35 else (C1 if r['age'] == 65 else INK))
ax.spines["bottom"].set_visible(False)
c = save(f, "FM01c3")
render("FM01_3", page(FM, "01 · 3/4", "Retire at 50 or younger, and 4% ran out in <em>about 1 in 5</em> start years.",
 "Share of start years since 1928 in which a 4% withdrawal ran out before age 95.", 0, c, 400, 1000, SRC,
 callout(f"Retiring at 65, 4% ran out in {a65['n']-a65['ok4']} of {a65['n']} start years. Retiring at 35, it ran out in {a35['n']-a35['ok4']} of {a35['n']}. "
         f"(A 60-year retirement fits in the data only for start years 1928–{1928+a35['n']-1}.)", 1010)))
# ---- slide 4: lesson
render("FM01_4", page(FM, "01 · 4/4", "The lesson", "", 0, None, 0, 0, SRC + ". Educational only, not financial advice. Past returns don't guarantee future results",
f"""<div style='position:absolute;left:72px;right:72px;top:320px;font-family:Lora;font-weight:700;font-size:62px;line-height:1.16'>In the worst start year since 1928, <span style='color:{GOLD};white-space:nowrap'>{a35['worst']*100:.1f}% lasted 60 years.</span> <span style='white-space:nowrap'>{a65['worst']*100:.1f}% lasted 30.</span></div>
<div style='position:absolute;left:72px;right:72px;top:640px;font-size:34px;line-height:1.4;color:{DEK}'>Retiring decades early changed the worst-case safe rate by about half a point. What changed more: how often the 4% rule ran out ({(a65['n']-a65['ok4'])/a65['n']*100:.0f}% of start years at 65, {(a35['n']-a35['ok4'])/a35['n']*100:.0f}% at 35).</div>
<div style='position:absolute;left:72px;right:72px;top:930px;display:flex;gap:28px'>
<div style='flex:1;border:3px solid {GOLD};border-radius:20px;padding:26px;font-size:32px;font-weight:800'>📌 Save this<div style='font-size:24px;font-weight:500;color:{DEK};margin-top:8px'>for reference</div></div>
<div style='flex:1;border:3px solid {INK};border-radius:20px;padding:26px;font-size:32px;font-weight:800'>➕ Follow<div style='font-size:24px;font-weight:500;color:{DEK};margin-top:8px'>early-retirement math, tested against real history</div></div></div>
{foot(1120)}"""))
