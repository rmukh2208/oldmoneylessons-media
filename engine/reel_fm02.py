"""Reel: FIRE No. 02. Maya saves 10% of pay, Jay 50%. Years until savings = 25x yearly spending, on real S&P 500 returns. All numbers computed here."""
from reelkit import *
import statistics as st, reelkit
exec(open('fire_research.py').read().split('if __name__')[0])
SM, SJ = 0.10, 0.50
starts = list(range(N - 50))
yM = [years_to_fi(SM, a) for a in starts]; yJ = [years_to_fi(SJ, a) for a in starts]
assert all(yM) and all(yJ)
medM, medJ = st.median(yM), st.median(yJ)
A = starts[-1]; Y0 = 1928 + A
def path(s, a):
    w, out = 0.0, [0.0]
    for k in range(a, N):
        w = (w + s) * (1 + RS[k]); out.append(w / (1 - s))
        if out[-1] >= 25: break
    return out
PM, PJ = path(SM, A), path(SJ, A)
print(dict(n=len(starts), first=1928, last=Y0, M=(min(yM), medM, max(yM), len(PM) - 1), J=(min(yJ), medJ, max(yJ), len(PJ) - 1),
           maya_best_slower_than_jay_worst=min(yM) > max(yJ)))
assert len(PM) - 1 == yM[-1] and len(PJ) - 1 == yJ[-1]
MC, JC = "#FF9F7A", GOLD
f, card, BG = setup("teal", "Early Retirement (FIRE) · No. 02", "Maya saves 10% of pay.\nJay saves 50%.", "Damodaran (NYU Stern) S&P 500 returns; BLS CPI")
f.text(0.07, 0.742, "Same pay. Each invests the savings in the S&P 500 until it\ncovers 25 years of their spending: financially independent.", fontsize=27, color=INK, va="top", linespacing=1.25)
f.text(0.07, 0.701, f"Both start in {Y0}. After inflation. No taxes or fees.", fontsize=23, color=MUTED, va="top")
nM = f.text(0.07, 0.618, "", fontsize=96, family="Anton", color=MC); nJ = f.text(0.50, 0.618, "", fontsize=96, family="Anton", color=JC)
f.text(0.07, 0.61, "MAYA, SAVES 10%", fontsize=26, fontweight="bold", color=MC, va="top"); f.text(0.50, 0.61, "JAY, SAVES 50%", fontsize=26, fontweight="bold", color=JC, va="top")
ax = f.add_axes([0.17, 0.415, 0.6, 0.145]); style_ax(ax, BG); L = len(PM) - 1
ax.set_xlim(0, L + 9); ax.set_ylim(0, 30); ax.set_yticks([0, 10, 20]); ax.set_yticklabels(["0", "10", "20"])
ax.set_xticks([0, 10, 20, 30, 40]); ax.set_xticklabels(["Year 0", "10", "20", "30", "40"])
ax.text(-0.02, 1.02, "Savings, in years of spending", transform=ax.transAxes, fontsize=21, color=MUTED, ha="left", va="bottom")
ax.axhline(25, color=INK, lw=2.5, ls=(0, (6, 4)), alpha=.8); ax.text(16, 24.2, "25x spending = free", color=INK, fontsize=22, fontweight="bold", va="top")
gM, = ax.plot([], [], color=MC, lw=24, alpha=.15, solid_capstyle="round"); lM, = ax.plot([], [], color=MC, lw=7, solid_capstyle="round")
gJ, = ax.plot([], [], color=JC, lw=24, alpha=.15, solid_capstyle="round"); lJ, = ax.plot([], [], color=JC, lw=7, solid_capstyle="round")
dM, = ax.plot([], [], "o", color=MC, ms=20); dJ, = ax.plot([], [], "o", color=JC, ms=20)
tips = TipLabels(ax, [("Maya", MC), ("Jay", JC)], fontsize=26)
e1 = f.text(0.07, 0.358, "", fontsize=29, fontweight="bold", color=INK, va="top", linespacing=1.25)
e2 = f.text(0.07, 0.318, "", fontsize=25, color=INK, va="top", linespacing=1.25)
def up(t):
    k = ease(min(t / 9, 1)) * L; n = int(k)
    mm, jj = PM[:min(n, len(PM) - 1) + 1], PJ[:min(n, len(PJ) - 1) + 1]
    for g, l, p in ((gM, lM, mm), (gJ, lJ, jj)): g.set_data(range(len(p)), p); l.set_data(range(len(p)), p)
    tips.update([len(mm) - 1, len(jj) - 1], [mm[-1], jj[-1]])
    doneJ, doneM = len(jj) == len(PJ), len(mm) == len(PM)
    dJ.set_data([len(PJ) - 1] if doneJ else [], [PJ[-1]] if doneJ else []); dM.set_data([len(PM) - 1] if doneM else [], [PM[-1]] if doneM else [])
    nJ.set_text(f"{len(PJ)-1} years" if doneJ else f"Year {len(jj)-1}"); nM.set_text(f"{len(PM)-1} years" if doneM else f"Year {len(mm)-1}")
    end = t >= 9.6
    e1.set_text(f"Every start year from 1928 to {Y0} ({len(starts)} of them):" if end else "")
    e2.set_text((f"Jay took {min(yJ)} to {max(yJ)} years (typical {medJ:.0f}). Maya took {min(yM)} to {max(yM)} (typical {medM:.0f}).\n"
                 f"Maya's luckiest start was slower than Jay's unluckiest.") if t >= 10.4 else "")
reelkit.save(f, card, BG, up, "REEL_FM02", T=16, card_at=14.0, seed=6)
