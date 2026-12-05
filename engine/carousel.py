import math, shutil
import omlib
from omlib import fig, style, save, page, render, plt
def theme(n): globals().update(omlib.set_theme(n))
from build3 import R
theme('plum')
SW = "Sounds Wrong. It's True."
Y = list(range(1928, 2026)); N = len(Y)
tot = math.prod(1 + r / 100 for r in R); best = sorted(range(N), key=lambda i: -R[i])[:10]
wo = tot / math.prod(1 + R[i] / 100 for i in best); lost = (1 - wo / tot) * 100
print(round(tot), round(wo), round(lost, 1))
big = lambda t, c, s=200: f"<div style='font-family:Anton;font-size:{s}px;line-height:1;color:{c}'>{t}</div>"
# slide 1 hook
render("CAR_bestyears_1", page(SW, "02 · 1/4", "Skip 10 years out of 98.", "", 0, None, 0, 0, "Damodaran, NYU Stern · S&P 500 with dividends",
 f"""<div style='position:absolute;left:72px;right:72px;top:330px'>
<div style='font-size:34px;font-weight:700;color:{DEK}'>$1 invested in 1928 became</div>{big(f"${tot:,.0f}", INK, 190)}
<div style='font-size:34px;font-weight:700;color:{DEK};margin-top:40px'>Miss its 10 best years and it's</div>{big(f"${wo:,.0f}", RED, 260)}
<div style='margin-top:50px;font-family:Lora;font-weight:700;font-size:60px'>That's {lost:.0f}% of your money, gone.</div>
<div style='position:absolute;right:0;top:820px;font-size:34px;font-weight:800;color:{GOLD}'>Swipe →</div></div>"""))
# slide 2 = existing chart post, retitled number
shutil.copy("final/SW06_best_years.png", "final/CAR_bestyears_2.png")
# slide 3 twist: best years vs the year before
bi = sorted(best)
prev = [R[i-1] if i > 0 else 0 for i in bi]
f = fig(1000, 640); ax = f.add_axes([0.08, 0.16, 0.9, 0.8]); style(ax)
x = range(len(bi)); w = 0.38
ax.bar([i - w/2 for i in x], prev, w, color=RED, zorder=3, label="Year before")
ax.bar([i + w/2 for i in x], [R[i] for i in bi], w, color=GREEN, zorder=3, label="Best year")
ax.axhline(0, color=INK, lw=2.5)
ax.set_xticks(list(x)); ax.set_xticklabels([f"'{Y[i]%100:02d}" for i in bi], fontsize=26, fontweight="bold", color=INK)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:+.0f}%" if v else "0%")); ax.set_ylim(-35, 80)
ax.legend(loc="upper left", frameon=False, fontsize=26, ncol=2, labelcolor=INK)
c = save(f, "CAR3")
neg = sum(R[i-1] < 0 for i in bi if i > 0)
render("CAR_bestyears_3", page(SW, "02 · 3/4", "The catch: the best years often came right after losing ones.",
 f"Each of the 10 best years (green) next to the year before it (red). {neg} of the 9 we can compare followed a losing year. (No data for 1927.)", 0,
 c, 400, 1000, "Damodaran, NYU Stern",
 f"<div style='position:absolute;left:72px;right:72px;top:1080px;font-size:30px;line-height:1.35;border-left:6px solid {GOLD};padding-left:24px'>Selling after a bad year often meant <b>missing the rebound</b>. 1933 came right after the crash: +50%.</div>"))
# slide 4 lesson
render("CAR_bestyears_4", page(SW, "02 · 4/4", "The lesson", "", 0, None, 0, 0, "Damodaran, NYU Stern. Educational only, not financial advice",
 f"""<div style='position:absolute;left:72px;right:72px;top:330px;font-family:Lora;font-weight:700;font-size:70px;line-height:1.15'>
You can't catch the best years without <span style='color:{GOLD}'>sitting through the worst.</span></div>
<div style='position:absolute;left:72px;right:72px;top:820px;display:flex;gap:28px'>
<div style='flex:1;border:3px solid {GOLD};border-radius:20px;padding:30px;font-size:34px;font-weight:800'>📌 Save this<div style='font-size:26px;font-weight:500;color:{DEK};margin-top:10px'>for the next time markets drop</div></div>
<div style='flex:1;border:3px solid {INK};border-radius:20px;padding:30px;font-size:34px;font-weight:800'>➕ Follow<div style='font-size:26px;font-weight:500;color:{DEK};margin-top:10px'>one surprising chart from market history, every day</div></div></div>"""))
print("done", neg)
