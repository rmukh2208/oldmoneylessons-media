"""Simplified two-person Reel (Rahul Dec 6: 'too difficult to understand'): one-line setup, two lines racing,
two big numbers, then two bars against one 'both put in' line, one plain takeaway sentence, long hold, no end card."""
from reelkit import *
import reelkit
from matplotlib.patches import Ellipse
from matplotlib.ticker import FuncFormatter
from duo import km, A_C, B_C
import textwrap
def make(name, title, sub, foot, src, X, A, B, PUT, names, xlabels, takeaway, seed=1, T=34, t0=2.5, race=9.0, put_label="put in", hook_word="PUTS IN"):
    foot = textwrap.fill(' '.join(foot.split('\n')), 92)
    PA, PB = PUT if isinstance(PUT, tuple) else (PUT, PUT); PUT = max(PA, PB); same = PA == PB
    na, nb = names
    f, card, BG = setup("navy", "Market History", title, src)
    f.text(0.07, 0.742, sub, fontsize=33, color=INK, va="top")
    ov = f.add_axes([0, 0, 1, 1]); ov.set_xlim(0, 1); ov.set_ylim(0, 1); ov.axis("off"); ov.patch.set_alpha(0); ov.set_zorder(3)
    for cx, c, letter in ((0.115, A_C, na[0]), (0.545, B_C, nb[0])):
        ov.add_patch(Ellipse((cx, 0.668), 0.075, 0.075 * 1080 / 1920, fc=BG, ec=c, lw=5))
        ov.text(cx, 0.6675, letter, ha="center", va="center", fontsize=46, family="Lora", color=c)
    nA = f.text(0.175, 0.650, "", fontsize=84, family="Anton", color=A_C); nB = f.text(0.605, 0.650, "", fontsize=84, family="Anton", color=B_C)
    lA = f.text(0.175, 0.642, na.upper(), fontsize=24, fontweight="bold", color=A_C, va="top"); lB = f.text(0.605, 0.642, nb.upper(), fontsize=24, fontweight="bold", color=B_C, va="top")
    ax = f.add_axes([0.17, 0.43, 0.62, 0.165]); style_ax(ax, BG); span = X[-1] - X[0]; ax.set_xlim(X[0], X[-1] + span * 0.22)
    zoom = ZoomFollow(ax, min_top=PUT * 1.05)
    ticks, labels = xlabels; ax.set_xticks(ticks); ax.set_xticklabels(labels)
    gA, = ax.plot([], [], color=A_C, lw=24, alpha=.15, solid_capstyle="round"); pA, = ax.plot([], [], color=A_C, lw=7, solid_capstyle="round")
    gB, = ax.plot([], [], color=B_C, lw=24, alpha=.15, solid_capstyle="round"); pB, = ax.plot([], [], color=B_C, lw=7, solid_capstyle="round")
    tips = TipLabels(ax, [(na, A_C), (nb, B_C)], fontsize=28)
    bx = f.add_axes([0.17, 0.43, 0.62, 0.165]); bx.set_visible(False); style_ax(bx, BG); bx.set_xlim(-0.6, 1.6)
    top = max(A[-1], B[-1], PUT) * 1.22; bx.set_ylim(0, top); bx.set_xticks([0, 1]); bx.set_xticklabels([na, nb], fontsize=30, fontweight="bold")
    for tl, c in zip(bx.get_xticklabels(), (A_C, B_C)): tl.set_color(c)
    bx.yaxis.set_major_formatter(FuncFormatter(lambda v, _: "$0" if v == 0 else km(v)))
    bars = bx.bar([0, 1], [0, 0], width=0.55, color=[A_C, B_C], zorder=3)
    vt = [bx.text(i, 0, "", ha="center", va="bottom", fontsize=28, fontweight="bold", color=c, zorder=5) for i, c in ((0, A_C), (1, B_C))]
    pls = [bx.axhline(PUT, color=INK, lw=3, ls=(0, (5, 4)), zorder=4)] if same else [bx.plot([i - .36, i + .36], [v, v], color=INK, lw=3, ls=(0, (5, 4)), zorder=4)[0] for i, v in ((0, PA), (1, PB))]
    for l_ in pls: l_.set_visible(False)
    pt = bx.text(1.62, PB, "", ha="right", va="center", fontsize=20, fontweight="bold", color=INK, zorder=5, bbox=dict(fc=BG, ec="none", pad=2))
    tk = f.text(0.07, 0.392, "", fontsize=36, fontweight="bold", color=INK, va="top", linespacing=1.2)
    f.text(0.07, 0.288, foot, fontsize=17, color=MUTED, va="bottom", linespacing=1.3)
    def up(t):
        n = max(2, int(ease(min(max(t - t0, 0) / race, 1)) * len(X)))
        tb = t0 + race + 1.5
        bon = t >= tb; ax.set_visible(not bon); bx.set_visible(bon)
        for g_, p_, P in ((gA, pA, A), (gB, pB, B)): g_.set_data(X[:n], P[:n]); p_.set_data(X[:n], P[:n])
        zoom.update(max(max(A[:n]), max(B[:n]), 1)); tips.update(X[n - 1], [A[n - 1], B[n - 1]])
        pre = t < t0
        nA.set_text(km(PA) if pre else km(A[n - 1])); nB.set_text(km(PB) if pre else km(B[n - 1]))
        lA.set_text(na.upper() + (" " + hook_word if pre else "")); lB.set_text(nb.upper() + (" " + hook_word if pre else ""))
        for o in (gA, pA, gB, pB): o.set_visible(not pre)
        if pre: tips.update(X[0], [A[0], B[0]], show=[False, False])
        if bon:
            p_ = ease(min((t - tb) / 1.8, 1))
            for i, v in enumerate((A[-1], B[-1])):
                bars[i].set_height(v * p_); yy = v * p_ + top * .03; yy = PUT * p_ + top * .03 if abs(yy - PUT * p_) < top * .07 or (same and v < PUT and PUT - v < top * .07) else yy; vt[i].set_position((i, yy)); vt[i].set_text(km(v) if p_ > .9 else "")
            [l_.set_visible(p_ > .9) for l_ in pls]; pt.set_text(put_label if p_ > .9 else "")
        tk.set_text(takeaway if t >= tb + 2.5 else "")
    reelkit.save(f, card, BG, up, name, T=T, card_at=999, seed=seed)
