"""chalk_signal: chalk_pairs variant (Dec 13 idea lab) that allows NEGATIVE bars (hanging below the line, figure stands on the line),
with movable baseline (base=), px per unit (S=), legend y (legend_y=) and bulb y (bulb_y=). Original doc:
Dark chalkboard stick-figure Reel, paired bars with a fixed mood per series (Dec 9 idea lab).
Same look as chalk.py (owner style Dec 9), but: every text and bar sits inside the Reels safe zone and is checked
with reelkit-style bounds on several frames; long text auto-shrinks to fit; each series has its own pose
("cheer" with sparkles or "sad" under a rain cloud) so a 'good' and a 'bad' measure can sit side by side.
make(out, head1, head2, head2_col, sub, groups, series, legend, bulb_lines, last_line, vfmt, ..., t0=0.6, send=None)
last_col colors the last line (Dec 12). t0 < 0 starts the first bars growing on frame 1; send replaces the last subtitle line for the last 2.4s (Dec 11 idea lab).
bw_frac, pair_sep, lab_w (Dec 17): bar width share, gap between paired bars, value-label width (x bar width); vsize= one fixed value-label size for every bar. bulb_fp= font for bulb lines (Dec 20: Patrick Hand so '1' doesn't read as a slash).
series: [(values, color, pose)]; groups: [(label_top, label_bottom)]. group_cols= (Dec 22) colors each top group label (person colors). lb_gap= (Dec 25) gap below the baseline for the second group label line (default 74; 84 clears descenders like "Typical")."""
import os, subprocess, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Arc
from chalk import HAND, HAND2, BG, INK, MUTED, GOOD, BAD, SUN, RAIN, wob
FPS = 30
SX0, SX1, SY0, SY1 = 72, 920, 480, 1680   # safe zone in px (bottom-origin): x 0.065-0.86, y 0.245-0.88
CX = (SX0 + SX1) / 2

def make(out, head1, head2, head2_col, sub, groups, series, legend, bulb_lines, last_line, vfmt,
         T=16.0, seed=1, vmax=100.0, frames_at=None, t0=0.6, send=None, head1_col=None, send_col=None, last_col=None,
         base=800, S=None, legend_y=None, bulb_y=636, last_y=522, vfp=None, sub_gap=38, source=None, bw_frac=0.66, pair_sep=1.14, lab_w=1.1, vsize=None, bulb_fp=None, source_dy=80, group_cols=None, lb_gap=74):
    fig = plt.figure(figsize=(10.8, 19.2), dpi=100, facecolor=BG)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1080); ax.set_ylim(0, 1920); ax.axis("off")
    R = fig.canvas.get_renderer()
    allt = []
    def fit(t, maxw):
        for _ in range(30):
            w = t.get_window_extent(R).width
            if w <= maxw: break
            t.set_fontsize(t.get_fontsize() * 0.95)
        return t
    def txt(x, y, s, size, c=INK, fp=HAND, ha="center", maxw=SX1 - SX0 - 10, z=8, keep=None):
        t = ax.text(x, y, s, fontproperties=fp, fontsize=size, color=c, ha=ha, va="center", zorder=z)
        if ha == "left": maxw = min(maxw, SX1 - x - 6)
        fit(t, maxw); allt.append(t)
        if keep is not None: keep.append(t)
        return t
    def L(x, y, c=INK, lw=5, amp=2.0, z=5, keep=None):
        a, = ax.plot(*wob(x, y, amp), color=c, lw=lw, solid_capstyle="round", solid_joinstyle="round", zorder=z)
        if keep is not None: keep.append(a)
        return a
    # static header
    h1 = txt(CX, 1632, head1, 50, head1_col or INK); h2 = txt(CX, 1562, head2, 50, head2_col)
    w2 = h2.get_window_extent(R).width / 2; L([CX - w2, CX + w2], [1524, 1520], head2_col, lw=4, amp=1.5)
    subs = [sub] if isinstance(sub, str) else list(sub)
    subt = [txt(CX, 1476 - sub_gap * i, s_, 27, MUTED, fp=HAND2) for i, s_ in enumerate(subs)]
    sendt = txt(CX, 1476 - sub_gap * (len(subs) - 1), send, 28, send_col or INK, fp=HAND2) if send else None   # replaces only the last subtitle line, so the chart keeps its definition
    if sendt: sendt.set_visible(False)
    ly = legend_y or (1476 - sub_gap * (len(subs) - 1) - 62)
    for k, (nm, c) in enumerate(legend):
        y = ly - 50 * k
        ax.add_patch(Rectangle((SX0 + 30, y - 13), 26, 26, color=c, zorder=6)); txt(SX0 + 70, y, nm, 31, c, fp=HAND2, ha="left")
    BASE = base; ng = len(groups); ns = len(series); S = S or 300.0 / vmax
    DEPTH = max(0.0, -min(v for sv, _, _ in series for v in sv)) * S
    L([SX0 + 10, SX1 - 10], [BASE, BASE], MUTED, lw=4, amp=1.2)
    gw = (SX1 - SX0 - 20) / ng; BW = (gw * bw_frac) / ns; fs = 0.75
    dyn = []
    def figure(cx, fy, pose, c, s=1.0, bob=0.0):
        arts = []; fy = fy + bob; hr = 17 * s; hip = fy + 42 * s; neck = hip + 40 * s; hc = neck + hr + 2
        def l(xs, ys, w=5):
            a, = ax.plot(*wob(xs, ys, 1.0), color=c, lw=w * s, solid_capstyle="round", zorder=9); arts.append(a)
        hx = cx + (6 * s if pose == "sad" else 0); hc -= 6 * s if pose == "sad" else 0
        h = Circle((hx, hc), hr, fill=False, ec=c, lw=5 * s, zorder=9); ax.add_patch(h); arts.append(h)
        l([cx, cx - 16*s], [hip, fy]); l([cx, cx + 16*s], [hip, fy]); l([cx, hx], [hip, neck]); sh = neck - 6 * s
        if pose == "cheer":
            l([cx, cx - 26*s], [sh, sh + 34*s]); l([cx, cx + 26*s], [sh, sh + 34*s]); m = Arc((hx, hc - 3*s), 16*s, 12*s, theta1=200, theta2=340, color=c, lw=3.5, zorder=9)
        elif pose == "flat":   # Dec 27: neutral figure, straight mouth, no sparkles or rain
            l([cx, cx - 14*s], [sh, sh - 30*s]); l([cx, cx + 18*s], [sh, sh - 28*s]); m = Arc((hx, hc - 7*s), 14*s, 0.5*s, theta1=180, theta2=360, color=c, lw=3.5, zorder=9)
        else:
            l([cx, cx - 14*s], [sh, sh - 30*s]); l([cx, cx + 18*s], [sh, sh - 28*s]); m = Arc((hx, hc - 9*s), 14*s, 10*s, theta1=20, theta2=160, color=c, lw=3.5, zorder=9)
        ax.add_patch(m); arts.append(m)
        for ex in (-6, 6):
            e = Circle((hx + ex*s, hc + 3*s), 2.2*s, color=c, zorder=9); ax.add_patch(e); arts.append(e)
        return arts, hc + hr
    def cloud(cx, cy, t, s=1.0):
        arts = []
        for dx, dy, r in ((-16, 0, 14), (0, 8, 17), (17, 1, 13)):
            c = Circle((cx + dx*s, cy + dy*s), r*s, color="#B9C6D6", zorder=9); ax.add_patch(c); arts.append(c)
        for k, dx in enumerate((-12, 2, 16)):
            ph = (t * 1.6 + k * 0.33) % 1
            a, = ax.plot([cx + dx*s, cx + dx*s - 3], [cy - 18*s - ph * 30, cy - 28*s - ph * 30], color=RAIN, lw=3.5, zorder=9); arts.append(a)
        return arts
    def sparkle(cx, cy, t, k, s=1.0):
        arts = []
        for j, (dx, dy) in enumerate(((-40, -10), (40, 0), (34, -40))):
            sz = (9 + 4 * np.sin(t * 5 + j + k)) * s; x0, y0 = cx + dx*s, cy + dy*s
            for ang in (0, np.pi / 2):
                a, = ax.plot([x0 - sz*np.cos(ang), x0 + sz*np.cos(ang)], [y0 - sz*np.sin(ang), y0 + sz*np.sin(ang)], color=SUN, lw=3.5, zorder=9); arts.append(a)
        return arts
    def bulb(cx, cy, s=1.0):
        arts = [Circle((cx, cy + 8*s), 22*s, color=SUN, zorder=9), Rectangle((cx - 11*s, cy - 26*s), 22*s, 14*s, color="#C9B26A", zorder=9)]
        for a in arts: ax.add_patch(a)
        for ang in np.linspace(np.pi*0.15, np.pi*0.85, 5):
            a, = ax.plot([cx + 30*s*np.cos(ang), cx + 42*s*np.cos(ang)], [cy + 8*s + 30*s*np.sin(ang), cy + 8*s + 42*s*np.sin(ang)], color=SUN, lw=3, zorder=9); arts.append(a)
        return arts
    for k, (la, lb) in enumerate(groups):   # static group labels
        gx = SX0 + 10 + gw * k + gw / 2
        txt(gx, BASE - DEPTH - 38, la, 32, (group_cols[k] if group_cols else INK), fp=HAND2, maxw=gw - 10)
        if lb: txt(gx, BASE - DEPTH - lb_gap, lb, 25, MUTED, fp=HAND2, maxw=gw - 10)
    if source: txt(CX, BASE - DEPTH - source_dy, source, 23, MUTED, fp=HAND2)
    T0 = t0; STEP = min(1.0, 5.4 / ng); GROW = 0.55; TK1 = T0 + STEP * ng + 0.8; TK2 = TK1 + 1.8
    def ease(p): p = min(max(p, 0), 1); return 1 - (1 - p) ** 3
    def draw(t):
        for a in dyn: a.remove()
        dyn.clear()
        for k in range(ng):
            gx = SX0 + 10 + gw * k + gw / 2; ts = T0 + STEP * k
            if t < ts: continue
            p = ease((t - ts) / GROW)
            for j, (sv, col, pose) in enumerate(series):
                v = sv[k]; col_ = col[k] if isinstance(col, (list, tuple)) else col; pose_ = pose[k] if isinstance(pose, (list, tuple)) else pose; cx = gx + (j - (ns - 1) / 2) * BW * pair_sep; h = v * S * p
                if abs(h) > 1:
                    r = Rectangle((cx - BW / 2, BASE), BW, h, color=col_, alpha=0.22, zorder=4); ax.add_patch(r); dyn.append(r)
                    L([cx - BW/2, cx - BW/2, cx + BW/2, cx + BW/2], [BASE, BASE + h, BASE + h, BASE], col_, lw=5, amp=1.6, keep=dyn)
                    lo, hi = min(BASE, BASE + h), max(BASE, BASE + h)
                    for hy in np.arange(lo + 16, hi, 26): L([cx - BW/2 + 4, cx + BW/2 - 4], [hy, min(hy + 18, hi - 2)], col_, lw=2, amp=0.6, z=4, keep=dyn)
                if p > 0.95:
                    good = pose_ == "cheer"
                    arts, head = figure(cx, BASE + max(h, 0), pose_, INK, fs, 8 * abs(np.sin((t - ts) * 4.5)) if good else 0)
                    dyn.extend(arts)
                    if pose_ != "flat": dyn.extend(sparkle(cx, head + 8, t, k, fs) if good else cloud(cx + 30, head + 26, t, fs))
                    txt(cx, head + (62 if good or pose_ == "flat" else 84), vfmt(v), vsize or (40 if vfp else 36), col_, fp=vfp or HAND, maxw=(BW * pair_sep * 0.98) if vsize else BW * lab_w, keep=dyn)
        if t >= TK1:
            dyn.extend(bulb(SX0 + 40, bulb_y, 0.9))
            bt = [txt(SX0 + 95, bulb_y + 18 - 60 * i, s_, 38, c, fp=bulb_fp or HAND, ha="left", keep=dyn) for i, (s_, c) in enumerate(bulb_lines)]
            m = min(b.get_fontsize() for b in bt)
            for b in bt: b.set_fontsize(m)   # same size on every bulb line
        if t >= TK2: txt(CX, last_y, last_line, 42, last_col or INK, keep=dyn)
        if sendt:
            on = t >= T - 2.4
            sendt.set_visible(on)
            subt[-1].set_visible(not on)
    def check(name):
        fig.canvas.draw(); bad = []
        for a in ax.texts:
            if a.get_visible() and a.get_text().strip():
                bb = a.get_window_extent(R)
                if bb.x0 < SX0 - 8 or bb.x1 > SX1 + 8 or bb.y0 < SY0 - 10 or bb.y1 > SY1 + 14: bad.append((a.get_text()[:30], [round(v) for v in bb.extents]))
        if bad: raise SystemExit(f"SAFE-ZONE FAIL {name}: {bad}")
    for tt in (0.05, TK1 - 0.3, TK2 + 0.2, T - 0.1):
        draw(tt); check(f"{tt:.1f}s")
    N = int(T * FPS); silent = out + "_silent.mp4"
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", "1080x1920", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "veryfast", silent], stdin=subprocess.PIPE)
    for i in range(N):
        draw(i / FPS); fig.canvas.draw(); pr.stdin.write(fig.canvas.buffer_rgba().tobytes())
    pr.stdin.close(); pr.wait()
    wav = out + ".wav"; subprocess.run(["python3", os.path.join(os.path.dirname(os.path.abspath(__file__)), "music.py"), str(T), str(seed), wav, str(TK1)], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", out + ".mp4"], check=True)
    os.remove(silent); os.remove(wav)
    for tt in (frames_at or (0.05, T0 + STEP * 1.2, TK1 - 0.3, T - 0.1)):
        draw(tt); fig.savefig(f"{out}_{tt:.1f}.png", facecolor=BG, dpi=50)
    print("timeline", dict(T0=T0, TK1=TK1, TK2=TK2, T=T))
    return dict(TK1=TK1, TK2=TK2)
