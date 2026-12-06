import statistics
exec(open('research_posts.py').read().split('# ================= LV04')[0])
import v4story as vs
from v4story import coin, line, hero
theme('navy'); vs.theme('navy')
res = {}
for a in range(N - 29):
    w = 0
    for i in range(a, a + 30): w = (w + 1000) * (1 + RS[i])
    res[Y[a]] = w
A, B = res[1952], res[1970]
hl = lambda t, c: f"<b style='color:{c}'>{t}</b>"
body = f"""<div style='position:absolute;left:72px;right:72px;top:300px;display:flex;flex-direction:column;gap:50px'>
{line(coin('A', 'Ann', '#8FB8FF'), f"Ann starts in {hl('1952', '#8FB8FF')}. She invests {hl('$1,000 a year', '#8FB8FF')} in stocks for 30 years.")}
{line(coin('B', 'Ben', GOLD), f"Ben does the exact same thing, but starts in {hl('1970', GOLD)}.", right=True)}
<div style='font-family:Lora;font-weight:700;font-size:44px'>After 30 years, in today's dollars:</div>
<div style='display:flex;gap:90px'>{hero('ANN', f'${A/1e3:.0f}K', '#8FB8FF')}{hero('BEN', f'${B/1e3:.0f}K', GOLD)}</div></div>
<div style='position:absolute;right:72px;top:1180px;font-size:34px;font-weight:800;color:{GOLD}'>Swipe →</div>"""
render("V4_SAMPLE_1", page(LV, "05 · 1/3", "Same habit. <em>Different decade.</em>", "", 0, None, 0, 0, "S&P 500 with dividends, after inflation. Damodaran (NYU Stern); BLS CPI", body))
print(round(A), round(B))
