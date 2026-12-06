"""Reel: what got pricier and cheaper since 2000, vs pay (BLS CPI categories; FRED AHETPI)."""
import json, csv
from reelkit import *
B = json.load(open("data/bls_cpi.json")); D = B["data"]
w = {r["observation_date"][:7]: float(r["AHETPI"]) for r in csv.DictReader(open("data/AHETPI.csv")) if r["AHETPI"] not in (".", "")}
A, Z = "2000-01", "2026-10"
pct = lambda s: (D["CUUR0000" + s][Z] / D["CUUR0000" + s][A] - 1) * 100
PAY = (w[Z] / w[A] - 1) * 100; CPI = pct("SA0")
items = [("Hospital services", "SEMD01"), ("Gasoline", "SETB01"), ("College tuition", "SEEB01"), ("Child care", "SEEB03"), ("Rent", "SEHA"), ("Groceries", "SAF11"),
         ("New cars", "SETA01"), ("Clothing", "SAA"), ("Cell phone plans", "SEED03"), ("Toys", "SERE01"), ("Computers", "SEEE01"), ("TVs", "SERA01")]
vals = [(n, pct(s)) for n, s in items]
print(dict(PAY=round(PAY, 1), CPI=round(CPI, 1), vals=[(n, round(v)) for n, v in vals]))
f, card, BG = setup("navy", "Market History", "Since 2000, what got\npricier, and what got cheaper?", "BLS consumer prices, Jan 2000 to Oct 2026; FRED avg hourly earnings")
ax = f.add_axes([0.33, 0.405, 0.50, 0.255]); ax.set_facecolor(BG)
for s in ("top", "right", "bottom", "left"): ax.spines[s].set_visible(False)
ax.axvline(0, color=MUTED, lw=2); ax.set_xlim(-110, 360); ax.set_ylim(len(vals) - 0.4, -0.6); ax.set_xticks([])
ax.set_yticks(range(len(vals))); ax.set_yticklabels([n for n, _ in vals], fontsize=20, fontweight="bold")
cols = [RED if v > PAY else GREEN for _, v in vals]
for tl, c in zip(ax.get_yticklabels(), cols): tl.set_color(c)
ax.tick_params(length=0, pad=10)
bars = ax.barh(range(len(vals)), [0] * len(vals), color=cols, height=0.66)
labs = [ax.text(0, i, "", va="center", fontsize=19, fontweight="bold", color=c, zorder=6, bbox=dict(fc=BG, ec="none", pad=1)) for i, c in enumerate(cols)]
pl = ax.axvline(PAY, color=GOLD, lw=3, ls=(0, (5, 4))); pt = ax.text(PAY + 8, 9.5, f"Pay\n+{PAY:.0f}%", color=GOLD, fontsize=22, fontweight="bold", ha="left", va="center")
pl.set_visible(False); pt.set_visible(False)
nP = f.text(0.07, 0.68, "", fontsize=84, family="Anton", color=GOLD); nC = f.text(0.48, 0.68, "", fontsize=84, family="Anton", color=INK)
f.text(0.07, 0.672, "Pay (avg hourly)", fontsize=26, fontweight="bold", color=GOLD, va="top"); f.text(0.48, 0.672, "All prices (CPI)", fontsize=26, fontweight="bold", color=INK, va="top")
f.text(0.07, 0.394, "Red: rose faster than pay. Green: slower, or fell. Pay = avg hourly\nearnings of production & nonsupervisory workers, before tax. BLS\nadjusts TV, computer and phone-plan prices for quality.", fontsize=18, color=MUTED, va="top", linespacing=1.2)
e1 = f.text(0.07, 0.342, "", fontsize=32, fontweight="bold", color=RED, va="top"); e2 = f.text(0.07, 0.312, "", fontsize=32, fontweight="bold", color=GREEN, va="top")
fmt = lambda v: f"{v:+.0f}%".replace("-", "−")
def up(t):
    a = ease(min(t / 6, 1))
    nP.set_text(fmt(PAY * a)); nC.set_text(fmt(CPI * a))
    pl.set_visible(t >= 1); pt.set_visible(t >= 1)
    for b, l, (_, v) in zip(bars, labs, vals):
        x = v * a; b.set_width(x); l.set_text(fmt(x) if t > 0.3 else ""); l.set_position(((x + 8) if x >= 0 else 8, l.get_position()[1])); l.set_ha("left")
    e1.set_text("Hospitals, tuition, child care and gas outran pay." if t >= 8 else ""); e2.set_text("Adjusted for quality, TVs and computers fell 90%+." if t >= 8 else "")
hk = make_hook(f, BG, [(fmt(vals[0][1]), "HOSPITAL SERVICES", RED), (fmt(vals[-1][1]), "TELEVISIONS", GREEN)], "Jan 2000 to Oct 2026. Pay: " + fmt(PAY) + ".\nWhere did your money go?")
save(f, card, BG, up, "REEL_P2000", seed=7, hook=hk)
