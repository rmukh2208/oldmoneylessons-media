import statistics as st
exec(open('research_posts.py').read().split('# ================= LV04')[0])
from fire_research import years_to_fi
import v4story as vs
from v4story import coin, line, hero
theme('teal'); vs.theme('teal')
med = {s: st.median([y for y in (years_to_fi(s, a) for a in range(N - 50)) if y]) for s in (0.10, 0.50)}
hl = lambda t, c: f"<b style='color:{c}'>{t}</b>"
C1, C2 = "#A3BDB8", GOLD
body = f"""<div style='position:absolute;left:72px;right:72px;top:300px;display:flex;flex-direction:column;gap:50px'>
{line(coin('M', 'Maya', C1), f"Maya saves {hl('10%', C1)} of her pay.")}
{line(coin('J', 'Jay', C2), f"Jay earns the same, lives on half, and saves {hl('50%', C2)}.", right=True)}
<div style='font-family:Lora;font-weight:700;font-size:44px'>Years until their savings could cover their spending:</div>
<div style='display:flex;gap:90px'>{hero('MAYA', f'{med[0.10]:.0f} yrs', C1, 135)}{hero('JAY', f'{med[0.50]:.0f} yrs', C2, 135)}</div></div>
<div style='position:absolute;left:72px;right:72px;top:1150px;font-size:22px;color:{MUTED}'>Median across start years 1928–1975. Stocks, after inflation. "Independent" = savings reach 25× yearly spending. No taxes or fees.</div>"""
render("FIRE_SAMPLE_1", page("Freedom Math", "01 · 1/4", "Your savings rate is <em>your retirement date.</em>", "", 0, None, 0, 0, "Original analysis of Damodaran (NYU Stern) returns; BLS CPI", body))
print(med)
