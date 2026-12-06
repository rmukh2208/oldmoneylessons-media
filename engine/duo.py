"""Two-person comparison Reel template (owner rules Dec 6): hook numbers from frame 1, both windows treated alike,
line race with dashed money-put-in lines, then side-by-side bars of money in vs ending value, long hold, no end card."""
from reelkit import *
import reelkit
from matplotlib.patches import Ellipse
from matplotlib.ticker import FuncFormatter
A_C, B_C = GOLD, BLUE
def km(v):
    a = abs(v); s = "-" if v < 0 else ""
    return f"{s}${a/1e6:.2f}M" if a >= 1e6 else (f"{s}${a/1e3:,.0f}K" if a >= 1e3 else f"{s}${a:,.0f}")
def make(name, theme, series, title, sub, assume, src, X, A, B, INA, INB, names, xlabels, hook, spans=(), marks=(),
         end0=("", B_C), end1=("", A_C), end2="", xfmt=None, seed=1, bar_in_label="put in", T=26, marks_label="", live_fn=None):
    na, nb = names
    f, card, BG = setup(theme, series, title, src)
    f.text(0.07, 0.742, sub, fontsize=29, color=INK, va="top")
    f.text(0.07, 0.721, assume, fontsize=21, color=MUTED, va="top", linespacing=1.3)
    ov = f.add_axes([0, 0, 1, 1]); ov.set_xlim(0, 1); ov.set_ylim(0, 1); ov.axis("off"); ov.patch.set_alpha(0); ov.set_zorder(3)
    for cx, c, letter in ((0.115, A_C, na[0]), (0.545, B_C, nb[0])):
        ov.add_patch(Ellipse((cx, 0.654), 0.075, 0.075 * 1080 / 1920, fc=BG, ec=c, lw=5))
        ov.text(cx, 0.6535, letter, ha="center", va="center", fontsize=46, family="Lora", color=c)
    nA = f.text(0.175, 0.636, "", fontsize=84, family="Anton", color=A_C); nB = f.text(0.605, 0.636, "", fontsize=84, family="Anton", color=B_C)
    lA = f.text(0.175, 0.628, "", fontsize=24, fontweight="bold", color=A_C, va="top"); lB = f.text(0.605, 0.628, "", fontsize=24, fontweight="bold", color=B_C, va="top")
    ax = f.add_axes([0.17, 0.43, 0.62, 0.155]); style_ax(ax, BG); span = X[-1] - X[0]; ax.set_xlim(X[0], X[-1] + span * 0.22)
    zoom = ZoomFollow(ax, min_top=max(max(INA), max(INB), 1) * 1.05)
    ticks, labels = xlabels; ax.set_xticks(ticks); ax.set_xticklabels(labels)
    for (x0, x1, c, txt) in spans:
        ax.axvspan(x0, x1, color=c, alpha=.11, lw=0)
        ax.text((x0 + x1) / 2, 0.97, txt, transform=ax.get_xaxis_transform(), ha="center", va="top", fontsize=19, fontweight="bold", color=c, linespacing=1.1)
    mk = []
    for (x, c, txt) in marks:
        l = ax.axvline(x, color=c, lw=2.5, ls=(0, (3, 3)), alpha=.9); tx = ax.text(x, 0.86, txt, transform=ax.get_xaxis_transform(), ha="center", va="top", fontsize=18, fontweight="bold", color=c, bbox=dict(fc=BG, ec="none", pad=1))
        l.set_visible(False); tx.set_visible(False); mk.append((x, l, tx))
    if marks: mleg = ax.text(0.01, 0.97, marks_label, transform=ax.transAxes, fontsize=19, fontweight='bold', color=marks[0][1], va='top')
    gA, = ax.plot([], [], color=A_C, lw=24, alpha=.15, solid_capstyle="round"); pA, = ax.plot([], [], color=A_C, lw=7, solid_capstyle="round")
    gB, = ax.plot([], [], color=B_C, lw=24, alpha=.15, solid_capstyle="round"); pB, = ax.plot([], [], color=B_C, lw=7, solid_capstyle="round")
    dA, = ax.plot([], [], color=A_C, lw=3, ls=(0, (4, 4))); dB, = ax.plot([], [], color=B_C, lw=3, ls=(0, (4, 4)))
    tips = TipLabels(ax, [(na, A_C), (nb, B_C)], fontsize=28)
    bx = f.add_axes([0.17, 0.43, 0.62, 0.155]); bx.set_visible(False); style_ax(bx, BG); bx.set_xlim(-0.6, 1.6)
    top = max(A[-1], B[-1], INA[-1], INB[-1]) * 1.25; bx.set_ylim(0, top); bx.set_xticks([0, 1]); bx.set_xticklabels([na, nb], fontsize=30, fontweight="bold")
    for tl, c in zip(bx.get_xticklabels(), (A_C, B_C)): tl.set_color(c)
    bx.yaxis.set_major_formatter(FuncFormatter(lambda v, _: "$0" if v == 0 else km(v)))
    PUT, END = (INA[-1], INB[-1]), (A[-1], B[-1])
    bp = bx.bar([0, 1], [0, 0], width=0.55, color=["#7A6630", "#4A5D80"], zorder=3)
    bg = bx.bar([0, 1], [0, 0], width=0.55, color=[A_C, B_C], zorder=3)
    bt = [bx.text(i + 0.31, 0, "", ha="left", va="center", fontsize=21, fontweight="bold", color=c, zorder=5) for i, c in ((0, A_C), (1, B_C))]
    bw = [bx.text(i, 0, "", ha="center", va="center", fontsize=23, fontweight="bold", color=BG, zorder=5, linespacing=1.15) for i in (0, 1)]
    gt = [bx.text(i, 0, "", ha="center", va="bottom", fontsize=24, fontweight="bold", color=c, zorder=5) for i, c in ((0, A_C), (1, B_C))]
    ghost = bx.bar([0, 1], [0, 0], width=0.55, fill=False, ec=[A_C, B_C], lw=2.5, ls=(0, (4, 3)), zorder=4)
    for g_ in ghost: g_.set_visible(False)
    lost = [bx.text(i, 0, "", ha="center", va="bottom", fontsize=21, fontweight="bold", color=RED, zorder=5) for i in (0, 1)]
    l1 = f.text(0.07, 0.383, "", fontsize=30, fontweight="bold", color=A_C, va="top"); l2 = f.text(0.07, 0.355, "", fontsize=30, fontweight="bold", color=B_C, va="top")
    e0 = f.text(0.07, 0.383, "", fontsize=33, fontweight="bold", color=end0[1], va="top")
    e1 = f.text(0.07, 0.355, "", fontsize=33, fontweight="bold", color=end1[1], va="top")
    e2t = f.text(0.07, 0.322, "", fontsize=25, fontweight="bold", color=INK, va="top", linespacing=1.25)
    fmt = xfmt or (lambda x: str(x))
    def up(t):
        n = max(2, int(ease(min(t / 8.5, 1)) * len(X)))
        bars = t >= 10.0; ax.set_visible(not bars); bx.set_visible(bars)
        for g_, p_, d_, P, IN in ((gA, pA, dA, A, INA), (gB, pB, dB, B, INB)):
            g_.set_data(X[:n], P[:n]); p_.set_data(X[:n], P[:n]); d_.set_data(X[:n], IN[:n])
        zoom.update(max(max(A[:n]), max(B[:n]), max(INA[:n]), max(INB[:n]), 1)); tips.update(X[n - 1], [A[n - 1], B[n - 1]])
        for (x, l, tx) in mk: l.set_visible(X[n - 1] >= x); tx.set_visible(X[n - 1] >= x)
        if t < 2.2:
            nA.set_text(km(INA[-1])); nB.set_text(km(INB[-1])); lA.set_text(hook[0]); lB.set_text(hook[1])
        else:
            nA.set_text(km(A[n - 1])); nB.set_text(km(B[n - 1])); lA.set_text(f"{na.upper()}, {fmt(X[n-1])}"); lB.set_text(f"{nb.upper()}, {fmt(X[n-1])}")
        live = 2.2 <= t < 12.0
        if live_fn and live: t1, t2 = live_fn(n); l1.set_text(t1); l2.set_text(t2)
        else: l1.set_text(f"{na} has put in {km(INA[n - 1])} (dashed line)" if live else ""); l2.set_text(f"{nb} has put in {km(INB[n - 1])} (dashed line)" if live else "")
        if bars:
            p_ = ease(min((t - 10.0) / 1.8, 1))
            for i in (0, 1):
                put, end = PUT[i] * p_, END[i] * p_
                if end >= put:
                    bp[i].set_height(put); bp[i].set_y(0); bg[i].set_y(put); bg[i].set_height(end - put)
                    bw[i].set_text(f"+{km(END[i] - PUT[i])}\ngrowth" if p_ > .9 and END[i] - PUT[i] > top * .12 else ""); bw[i].set_position((i, put + (end - put) / 2)); lost[i].set_text("")
                else:
                    bp[i].set_height(0); bg[i].set_y(0); bg[i].set_height(end)
                    ghost[i].set_height(put); ghost[i].set_visible(True)
                    lost[i].set_position((i, put + top * .10)); lost[i].set_text(f"Lost {km(PUT[i] - END[i])}\nto inflation" if p_ > .9 else "")
                    bw[i].set_position((i, end / 2)); bw[i].set_text(km(END[i]) if p_ > .9 else "")
                bt[i].set_position((i + 0.31, put if end < put else max(put / 2, top * .09))); bt[i].set_text(f"{km(PUT[i])}\n{bar_in_label}" if p_ > .9 else "")
                gt[i].set_position((i, end + top * .02)); gt[i].set_text(km(END[i]) if p_ > .9 and end >= put else "")
        e0.set_text(end0[0] if t >= 12.0 else ""); e1.set_text(end1[0] if t >= 12.6 else ""); e2t.set_text(end2 if t >= 13.4 else "")
    reelkit.save(f, card, BG, up, name, T=T, card_at=999, seed=seed)
