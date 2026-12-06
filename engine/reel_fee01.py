"""Reel: Kim pays 0.05% a year in fund fees, Rob pays 1%. Same $500/month (2025 dollars) in the S&P 500 for 40 years. All numbers computed here."""
from reelkit import *
import statistics as st, reelkit
exec(open('research_posts.py').read().split('# ================= LV04')[0])
C = 6000.0; FK, FR = 0.0005, 0.01
def path(start, years, fee):
    w, out = 0.0, []
    for k in range(start, start + years): w = (w + C) * (1 + RS[k]) * (1 - fee); out.append(w)
    return out
res = [(Y[s], path(s, 40, FK)[-1], path(s, 40, FR)[-1]) for s in range(N - 39)]
loss = [1 - r / k for _, k, r in res]
S0 = N - 40; KIM, ROB = path(S0, 40, FK), path(S0, 40, FR)
X = [Y[S0] - 1 + i for i in range(41)]; KIMp = [0.0] + KIM; ROBp = [0.0] + ROB
fees_rob = sum(((ROBp[i] + C) * (1 + RS[S0 + i])) * FR for i in range(40))  # fees paid each year, in 2025 dollars
print(dict(n=len(res), med_loss=round(st.median(loss) * 100, 1), lo=round(min(loss) * 100, 1), hi=round(max(loss) * 100, 1),
           kim=round(KIM[-1]), rob=round(ROB[-1]), gap=round(KIM[-1] - ROB[-1]), start=Y[S0]))
KC, RC = GOLD, "#FF8A80"
km = lambda v: f"${v/1e6:.2f}M" if v >= 1e6 else f"${v/1e3:,.0f}K"
kd = lambda v: km(v).replace("$", r"\$")
f, card, BG = setup("slate", "Asset Allocation", "Kim pays 0.05% a year in fees.\nRob pays 1%.", "Damodaran (NYU Stern) S&P 500 returns; BLS CPI")
f.text(0.07, 0.742, "Both invest \\$500 a month in the S&P 500 for 40 years.", fontsize=30, color=INK, va="top")
f.text(0.07, 0.721, f"Real returns {Y[S0]} to {Y[-1]}, in 2025 dollars. No taxes.\nFees are a yearly share of the balance. Past returns don't guarantee future results.", fontsize=22, color=MUTED, va="top", linespacing=1.3)
nK = f.text(0.07, 0.643, "", fontsize=96, family="Anton", color=KC); nR = f.text(0.50, 0.643, "", fontsize=96, family="Anton", color=RC)
f.text(0.07, 0.636, "KIM, 0.05% FEES", fontsize=26, fontweight="bold", color=KC, va="top"); f.text(0.50, 0.636, "ROB, 1% FEES", fontsize=26, fontweight="bold", color=RC, va="top")
ax = f.add_axes([0.17, 0.44, 0.62, 0.155]); style_ax(ax, BG); ax.set_xlim(X[0], X[-1] + 9); zoom = ZoomFollow(ax, min_top=60000)
ax.set_xticks([X[0], X[10], X[20], X[30], X[40]]); ax.set_xticklabels(["Year 0", "10", "20", "30", "40"])
gK, = ax.plot([], [], color=KC, lw=24, alpha=.15, solid_capstyle="round"); lK, = ax.plot([], [], color=KC, lw=7, solid_capstyle="round")
gR, = ax.plot([], [], color=RC, lw=24, alpha=.15, solid_capstyle="round"); lR, = ax.plot([], [], color=RC, lw=7, solid_capstyle="round")
tips = TipLabels(ax, [("Kim", KC), ("Rob", RC)], fontsize=28)
e1 = f.text(0.07, 0.385, "", fontsize=31, fontweight="bold", color=RC, va="top", linespacing=1.2)
e2 = f.text(0.07, 0.322, "", fontsize=27, fontweight="bold", color=INK, va="top", linespacing=1.25)
def up(t):
    n = max(2, int(ease(min(t / 8.5, 1)) * len(X)))
    for g, l, p in ((gK, lK, KIMp), (gR, lR, ROBp)): g.set_data(X[:n], p[:n]); l.set_data(X[:n], p[:n])
    zoom.update(max(max(KIMp[:n]), 1)); tips.update(X[n - 1], [KIMp[n - 1], ROBp[n - 1]])
    nK.set_text(km(KIMp[n - 1]) if n > 1 else "$0"); nR.set_text(km(ROBp[n - 1]) if n > 1 else "$0")
    e1.set_text(f"The higher fee cost Rob {kd(KIM[-1] - ROB[-1])}:\n{(1 - ROB[-1] / KIM[-1]) * 100:.0f}% of what Kim ended with." if t >= 9.3 else "")
    e2.set_text(f"Every 40-year stretch since 1928: the higher fee\ncost {min(loss)*100:.0f}% to {max(loss)*100:.0f}% of the low-fee ending balance." if t >= 10.3 else "")
reelkit.save(f, card, BG, up, "REEL_FEE01", T=16, card_at=14.0, seed=9)
