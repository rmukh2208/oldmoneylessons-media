import base64, statistics
exec(open('research_posts.py').read().split('# ================= LV04')[0])
from v3lib import *
import matplotlib.pyplot as plt
res = {}
for a in range(N - 29):
    w = 0
    for i in range(a, a + 30): w = (w + 1000) * (1 + RS[i])
    res[Y[a]] = w
A, B = res[1952], res[1970]
s1 = page("Same habit,", "different decade", f"""
<div style='position:absolute;top:270px;left:0;right:0;display:flex;flex-direction:column;gap:56px'>
<div class=row><div class=emo>👩</div><div class=txt>Ann starts in <span class=tl>1952</span>. She invests <span class=tl>$1,000 a year</span> in stocks for 30 years.</div></div>
<div class=row><div class=txt>Ben does the exact same thing, but starts in <span class=cr>1970</span>.</div><div class=emo>👨</div></div>
<div style='text-align:center;font-size:40px;font-weight:500;margin:6px 56px 0'>After 30 years, in today's dollars:</div>
<div style='display:flex;justify-content:space-around;margin:0 40px'>
 <div><div style='text-align:center;font-size:34px;font-weight:700;color:{MUTED}'>ANN</div><div class=heroT style='font-size:150px;color:{TEAL}'>${A/1e3:.0f}K</div></div>
 <div><div style='text-align:center;font-size:34px;font-weight:700;color:{MUTED}'>BEN</div><div class=hero style='font-size:150px'>${B/1e3:.0f}K</div></div></div>
</div>""", "S&P 500 with dividends, after inflation. Damodaran (NYU Stern); BLS CPI", "THE LONG VIEW", "NO. 05 · 1/3",
 "<div class=swipe>Swipe →</div>")
# chart slide
f = plt.figure(figsize=(960/72, 640/72), dpi=72, facecolor="none"); ax = f.add_axes([0.1, 0.12, 0.88, 0.84]); ax.set_facecolor("none")
ys, vs = list(res), [v/1e3 for v in res.values()]
cols = [TEAL if y == 1952 else CORAL if y == 1970 else "#3D4A70" for y in ys]
ax.bar(ys, vs, color=cols, width=0.78)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(MUTED); ax.tick_params(colors=MUTED, labelsize=24, length=0)
for t in ax.get_xticklabels() + ax.get_yticklabels(): t.set_fontfamily("Inter"); t.set_fontweight("bold")
ax.set_yticks([0, 50, 100, 150, 200]); ax.set_yticklabels(["$0", "$50K", "$100K", "$150K", "$200K"]); ax.grid(axis="y", color="#2A3B57", lw=2); ax.set_axisbelow(True)
ax.set_xticks([1930, 1950, 1970, 1990]); ax.set_xlim(1926, 1998); ax.set_ylim(0, 245)
ax.text(1952, A/1e3 + 8, "Ann", ha="center", fontsize=30, fontweight="bold", color=TEAL, family="Inter", bbox=dict(fc="#0E1528", ec="none", pad=3))
ax.text(1970, B/1e3 + 6, "Ben", ha="center", fontsize=30, fontweight="bold", color=CORAL, family="Inter")
f.savefig("/tmp/v3c.png", transparent=True); plt.close(f)
img = base64.b64encode(open("/tmp/v3c.png", "rb").read()).decode()
s2 = page("Every", "start year", f"""
<div style='position:absolute;top:230px;left:56px;right:56px;text-align:center;font-size:36px;font-weight:500;line-height:1.35'>$1,000 a year for 30 years. Each bar is a different starting year. Median ending value: <span class=gd>${statistics.median(res.values())/1e3:.0f}K</span>.</div>
<img src='data:image/png;base64,{img}' style='position:absolute;left:60px;top:400px;width:960px'>
<div style='position:absolute;left:56px;right:56px;top:1070px;text-align:center;font-size:36px;font-weight:600;line-height:1.35'>Ben's edge: a decade of <span class=cr>bad markets</span> meant years of <span class=tl>buying cheap</span>.</div>""",
 "S&P 500 with dividends, after inflation. Damodaran (NYU Stern); BLS CPI", "THE LONG VIEW", "NO. 05 · 2/3")
render([("SAMPLE_1", s1), ("SAMPLE_2", s2)])
print(round(A), round(B))
