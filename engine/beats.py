"""No-graph two-person Reel: text beats that stack and stay, then two big count-up numbers, one takeaway, long hold."""
from reelkit import *
import reelkit
from matplotlib.patches import Ellipse
from duo import km, A_C, B_C
def make(name, title, beatA, beatB, both, vals, names, takeaway, foot, src, seed=1, T=26):
    na, nb = names
    f, card, BG = setup("navy", "Market History", title, src)
    ov = f.add_axes([0, 0, 1, 1]); ov.set_xlim(0, 1); ov.set_ylim(0, 1); ov.axis("off"); ov.patch.set_alpha(0); ov.set_zorder(3)
    items = []
    def med(cx, cy, c, letter):
        e = Ellipse((cx, cy), 0.075, 0.075 * 1080 / 1920, fc=BG, ec=c, lw=5); ov.add_patch(e)
        t = ov.text(cx, cy - 0.0005, letter, ha="center", va="center", fontsize=46, family="Lora", color=c); return [e, t]
    a = med(0.115, 0.712, A_C, na[0]) + [f.text(0.175, 0.712, beatA, fontsize=34, fontweight="bold", color=A_C, va="center", linespacing=1.2)]
    b = med(0.115, 0.632, B_C, nb[0]) + [f.text(0.175, 0.632, beatB, fontsize=34, fontweight="bold", color=B_C, va="center", linespacing=1.2)]
    c = [f.text(0.07, 0.565, both, fontsize=34, color=INK, va="center", linespacing=1.2)]
    nA = f.text(0.07, 0.478, "", fontsize=110, family="Anton", color=A_C); nB = f.text(0.50, 0.478, "", fontsize=110, family="Anton", color=B_C)
    lA = f.text(0.07, 0.468, na.upper() + " ENDS WITH", fontsize=24, fontweight="bold", color=A_C, va="top")
    lB = f.text(0.50, 0.468, nb.upper() + " ENDS WITH", fontsize=24, fontweight="bold", color=B_C, va="top")
    tk = f.text(0.07, 0.405, takeaway, fontsize=38, fontweight="bold", color=INK, va="top", linespacing=1.2)
    f.text(0.07, 0.288, foot, fontsize=17, color=MUTED, va="bottom", linespacing=1.3)
    sched = [(a, 0.6), (b, 3.0), (c, 5.4), ([lA, lB], 8.0), ([tk], 12.0)]
    def up(t):
        for grp, t0 in sched:
            for o in grp: o.set_visible(t >= t0)
        p = ease(min(max((t - 8.0) / 2.5, 0), 1))
        nA.set_text(km(vals[0] * p) if t >= 8.0 else ""); nB.set_text(km(vals[1] * p) if t >= 8.0 else "")
    reelkit.save(f, card, BG, up, name, T=T, card_at=999, seed=seed)
