"""15s single-chart Reel (Windsor Dec 7-8: short charts beat comparisons; number on frame 1, then word reveal).
mode "number_first": big payoff number, hook and full chart on frame 1; context line reveals word by word; takeaway at 8s.
mode "line_moving": chart animates from frame 1, big number pops at 3s."""
from reelkit import *
import reelkit, os, numpy as np
def _reveal(txt, t, t0, wd=0.28):
    if t < t0: return ""
    k = int((t - t0) / wd) + 1; out = []; c = 0
    for line in txt.split("\n"):
        ws = line.split(); out.append(" ".join(ws[:max(0, k - c)])); c += len(ws)
    return "\n".join(out)
def line_chart(xs, series, ylab=None, yfmt=None, end_fmt=None, logy=False):
    """series: [(values, color, label)]"""
    def draw(ax, BG):
        style_ax(ax, BG); ax.set_xlim(xs[0], xs[-1] + (xs[-1] - xs[0]) * 0.02)
        lo = min(min(v) for v, _, _ in series); hi = max(max(v) for v, _, _ in series)
        if logy: ax.set_yscale("log"); ax.set_ylim(lo * 0.8, hi * 1.6)
        else: ax.set_ylim(min(0, lo) if lo >= 0 else lo * 1.15, hi * 1.18)
        if yfmt: ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: yfmt(v)))
        ls = [ax.plot([], [], color=c, lw=6, solid_capstyle="round")[0] for _, c, _ in series]
        dots = [ax.plot([], [], "o", color=c, ms=16)[0] for _, c, _ in series]
        labs = [ax.text(0, 0, "", color=c, fontsize=30, fontweight="bold", va="center", ha="right") for _, c, _ in series]
        def upd(p):
            n = max(2, int(round(p * (len(xs) - 1))) + 1)
            for si, ((v, c, lab), l, d, tx) in enumerate(zip(series, ls, dots, labs)):
                l.set_data(xs[:n], v[:n]); d.set_data([xs[n - 1]], [v[n - 1]])
                tx.set_text(lab if p >= 1 else ""); tx.set_position((xs[-1] - (xs[-1] - xs[0]) * 0.03, v[-1] * ((1.6 if si == 0 else 0.45) if logy else 1) + (0 if logy else (hi - lo) * 0.07)))
        return upd
    return draw
def bar_chart(cats, vals, cols, vfmt, ylim=None):
    def draw(ax, BG):
        style_ax(ax, BG); ax.grid(False); ax.spines["bottom"].set_visible(True); ax.set_yticks([])
        top = ylim or max(vals) * 1.3; ax.set_ylim(0, top); ax.set_xlim(-0.6, len(cats) - 0.4)
        ax.set_xticks(range(len(cats))); ax.set_xticklabels(cats, fontsize=26 if len(cats) > 5 else 30)
        bars = ax.bar(range(len(cats)), [0] * len(cats), width=0.66, color=cols)
        vt = [ax.text(i, 0, "", ha="center", va="bottom", fontsize=40 if len(cats) > 5 else 52, family="Anton", color=c) for i, c in enumerate(cols)]
        def upd(p):
            for i, v in enumerate(vals):
                h = v * p; bars[i].set_height(h); vt[i].set_position((i, h + top * 0.02)); vt[i].set_text(vfmt(v) if p >= 1 else "")
        return upd
    return draw
def make(name, src, big, big_col, hook, context, takeaway, chart, mode="number_first", seed=1, T=15.0, big_size=120, send=None):
    f, card, BG = setup("navy", "Market History", "", src)
    bt = f.text(0.07, 0.83, big, fontsize=big_size, family="Anton", color=big_col, va="top")
    hk = f.text(0.07, 0.715, hook, fontsize=40, fontweight="bold", color=INK, va="top", linespacing=1.15)
    cx = f.text(0.07, 0.635, "", fontsize=30, color=MUTED, va="top", linespacing=1.25)
    ax = f.add_axes([0.13, 0.37, 0.70, 0.215]); upd_chart = chart(ax, BG)
    tks = [f.text(0.07, 0.335 - k * 0.028, "", fontsize=34, fontweight="bold", color=c, va="top") for k, (_, c) in enumerate(takeaway)]
    TN = 0.0 if mode == "number_first" else 3.0; TC = 1.4 if mode == "number_first" else 3.4; TK = 8.0
    os.environ["MUSIC_SWELL"] = str(TK)
    def up(t):
        bt.set_visible(t >= TN); hk.set_visible(t >= TN)
        p = 1.0 if mode == "number_first" else min(t / 3.0, 1.0)
        upd_chart(p)
        cx.set_text(send if (send and t >= T - 2.2) else _reveal(context, t, TC)); cx.set_color(GOLD if (send and t >= T - 2.2) else MUTED); cx.set_fontweight("bold" if (send and t >= T - 2.2) else "normal")
        for k, o in enumerate(tks): o.set_text(takeaway[k][0] if t >= TK else "")
    reelkit.save(f, card, BG, up, name, T=T, card_at=999, seed=seed)
