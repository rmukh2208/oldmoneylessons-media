"""Reel: Sam starts investing at 25, Lee at 35. $500/month (2025 dollars) in the S&P 500 to age 65. All numbers computed here."""
from reelkit import *
import statistics as st
exec(open('research_posts.py').read().split('# ================= LV04')[0])
C = 6000.0  # $500 a month, raised with inflation, added at the start of each year
def path(start, years):
    w, out = 0.0, []
    for k in range(start, start + years): w = (w + C) * (1 + RS[k]); out.append(w)
    return out
res = []
for s in range(0, N - 39):
    res.append((Y[s], path(s, 40)[-1], path(s + 10, 30)[-1]))
n_win = len(res); sam_ahead = sum(a > b for _, a, b in res)
med_s, med_l = st.median([a for _, a, _ in res]), st.median([b for _, _, b in res])
lo_r, hi_r = min(a / b for _, a, b in res), max(a / b for _, a, b in res)
S0 = N - 40; SAM = path(S0, 40); LEE = [0.0] * 10 + path(S0 + 10, 30)
X = [Y[S0] - 1 + i for i in range(41)]; SAMp = [0.0] + SAM; LEEp = [0.0] + LEE  # X[i] = end of year; X[0] = before the first deposit
put_s, put_l = 40 * C, 30 * C
print(dict(n_win=n_win, sam_ahead=sam_ahead, med_s=round(med_s), med_l=round(med_l), lo=round(lo_r, 2), hi=round(hi_r, 2),
           first=res[0][0], last=res[-1][0], sam_end=round(SAM[-1]), lee_end=round(LEE[-1]), start=Y[S0]))
SC, LC = GOLD, BLUE
km = lambda v: f"${v/1e6:.2f}M" if v >= 1e6 else f"${v/1e3:,.0f}K"
kd = lambda v: km(v).replace("$", r"\$")
f, card, BG = setup("navy", "Market History", "Sam starts investing at 25.\nLee waits until 35.", "Damodaran (NYU Stern) S&P 500 returns; BLS CPI")
ax = f.add_axes([0.17, 0.445, 0.62, 0.16]); style_ax(ax, BG); ax.set_xlim(X[0], X[-1] + 9); zoom = ZoomFollow(ax, min_top=60000)
ax.set_xticks([X[0], X[10], X[20], X[30], X[40]]); ax.set_xticklabels(["Age 25", "35", "45", "55", "65"])
gS, = ax.plot([], [], color=SC, lw=24, alpha=.15, solid_capstyle="round"); lS, = ax.plot([], [], color=SC, lw=7, solid_capstyle="round")
gL, = ax.plot([], [], color=LC, lw=24, alpha=.15, solid_capstyle="round"); lL, = ax.plot([], [], color=LC, lw=7, solid_capstyle="round")
tips = TipLabels(ax, [("Sam", SC), ("Lee", LC)], fontsize=28)
nS = f.text(0.07, 0.655, "", fontsize=96, family="Anton", color=SC); nL = f.text(0.50, 0.655, "", fontsize=96, family="Anton", color=LC)
f.text(0.07, 0.647, "SAM, FROM 25", fontsize=26, fontweight="bold", color=SC, va="top"); f.text(0.50, 0.647, "LEE, FROM 35", fontsize=26, fontweight="bold", color=LC, va="top")
f.text(0.07, 0.742, "Both invest \\$500 a month in the S&P 500 until 65.", fontsize=30, color=INK, va="top")
f.text(0.07, 0.719, f"Actual returns {Y[S0]}-{Y[-1]}, after inflation (2025 dollars). No taxes or fees.", fontsize=24, color=MUTED, va="top")
note = f.text(0.07, 0.392, f"Actual returns {Y[S0]}-{Y[-1]}, after inflation (2025 dollars).\n\\$500 a month raised with inflation; no taxes or fees.\nPast returns don't guarantee future results.", fontsize=22, color=MUTED, va="top", linespacing=1.3)
e1 = f.text(0.07, 0.385, "", fontsize=31, fontweight="bold", color=SC, va="top", linespacing=1.2)
e2 = f.text(0.07, 0.322, "", fontsize=27, fontweight="bold", color=INK, va="top")
def up(t):
    n = max(2, int(ease(min(t / 8.5, 1)) * len(X)))
    for g, l, p in ((gS, lS, SAMp), (gL, lL, LEEp)): g.set_data(X[:n], p[:n]); l.set_data(X[:n], p[:n])
    lee_on = n - 1 >= 10
    for g in (gL, lL): g.set_visible(lee_on)
    zoom.update(max(max(SAMp[:n]), max(LEEp[:n]), 1))
    tips.update(X[n - 1], [SAMp[n - 1], LEEp[n - 1]], show=[True, lee_on])
    nS.set_text(km(SAMp[n - 1]) if n > 1 else "$0"); nL.set_text(km(LEEp[n - 1]) if lee_on and LEEp[n - 1] > 0 else "Waiting")
    end = t >= 9.3
    note.set_visible(not end)
    e1.set_text(f"Sam put in {kd(put_s - put_l)} more,\nand ended with {kd(SAM[-1] - LEE[-1])} more." if end else "")
    e2.set_text(f"Every 40-year stretch since 1928: Sam ahead in {sam_ahead} of {n_win}.\nTypical finish: {kd(med_s)} vs {kd(med_l)}." if t >= 10.3 else "")
import reelkit; reelkit.save(f, card, BG, up, "REEL_SL01", T=16, card_at=14.0, seed=3)
