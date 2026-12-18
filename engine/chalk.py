"""Dark chalkboard stick-figure Reel template (generalized from reels/eras-cartoon/eras.py, owner style Dec 9).
make(out, head1, head2, head2_col, sub, groups, series, bulb_lines, last_line, vfmt, ...)
groups: [(label_top, label_bottom)]; series: [(values, color, name)] one or two per group.
Winner in each group gets a cheering figure with sparkles; for single series, value>good_at cheers, else sad under a cloud.
Frame 1: headline payoff always on screen and the first bar already growing (t0<0, Dec 10 default: chart moving on frame 1). 15s. Music bed from music.py muxed in."""
import sys, os, subprocess, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Arc
from matplotlib.font_manager import FontProperties as FP
HAND = FP(fname="/usr/share/fonts/truetype/google-fonts/Kalam-Bold.ttf")
HAND2 = FP(fname="/usr/share/fonts/truetype/google-fonts/PatrickHand-Regular.ttf")
BG = "#0E1B2C"; INK = "#F4EFE4"; MUTED = "#8FA0B5"; GOOD = "#5EE08A"; BAD = "#FF7A6B"; SUN = "#FFD84D"; RAIN = "#7CC7FF"
FPS = 30
def wob(x, y, amp=2.5):
    x = np.asarray(x, float); y = np.asarray(y, float); pts = []
    for k in range(len(x) - 1):
        m = max(2, int(np.hypot(x[k+1]-x[k], y[k+1]-y[k]) / 12)); t = np.linspace(0, 1, m, endpoint=False)
        pts.append(np.c_[x[k] + (x[k+1]-x[k]) * t, y[k] + (y[k+1]-y[k]) * t])
    pts.append([[x[-1], y[-1]]]); p = np.vstack(pts)
    p[1:-1] += np.random.default_rng(int(abs(x[0]*7 + y[0]*13)) % 9999).normal(0, amp, p[1:-1].shape)
    return p[:, 0], p[:, 1]
def make(out, head1, head2, head2_col, sub, groups, series, bulb_lines, last_line, vfmt, good_at=0.0, lower_better=False, T=15.0, seed=1, legend=None, scale=None, t0=-0.15, send=None):
    fig = plt.figure(figsize=(10.8, 19.2), dpi=100, facecolor=BG)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1080); ax.set_ylim(0, 1920); ax.axis("off"); ax.set_facecolor(BG)
    dyn = []
    def L(x, y, c=INK, lw=5, amp=2.0, z=5):
        a, = ax.plot(*wob(x, y, amp), color=c, lw=lw, solid_capstyle="round", solid_joinstyle="round", zorder=z); dyn.append(a); return a
    def txt(x, y, s, size, c=INK, fp=HAND, ha="center", va="center", z=8):
        t = ax.text(x, y, s.replace('$', r'\$'), fontproperties=fp, fontsize=size, color=c, ha=ha, va=va, zorder=z); dyn.append(t); return t
    hs = min(54, 54 * 27 / max(len(head1), len(head2), 1))
    txt(540, 1690, head1, hs, INK); txt(540, 1600, head2, hs, head2_col)
    w2 = len(head2) * 13 * hs / 54; L([540 - w2, 540 + w2], [1555, 1551], head2_col, lw=4, amp=1.5)
    subt = txt(540, 1505, sub, 26, MUTED, fp=HAND2)
    sendt = ax.text(540, 1505, (send or '').replace('$', r'\$'), fontproperties=HAND, fontsize=min(36, 36 * 40 / max(len(send or 'x'), 1)), color=SUN, ha='center', va='center', zorder=8, visible=False)
    if legend:
        for k, (nm, c) in enumerate(legend):
            xx = 250 + k * 340; r = Rectangle((xx - 70, 1440), 26, 26, color=c, zorder=6); ax.add_patch(r); txt(xx - 34, 1453, nm, 30, c, fp=HAND2, ha="left")
    dyn.clear()
    ng = len(groups); ns = len(series)
    allv = [v for vals, _, _ in series for v in vals]; S = scale or 380.0 / max(abs(v) for v in allv)
    DEPTH = -min(0.0, min(allv)) * S; BASE = 830 + DEPTH; LAB = BASE - DEPTH  # negative bars hang below BASE; group labels sit under the deepest bar
    L([60, 935], [BASE, BASE], MUTED, lw=4, amp=1.2); dyn.clear()
    gw = 870 / ng; BW = (gw * 0.62) / ns
    def figure(cx, fy, pose, c, s=1.0, bob=0.0):
        arts = []; fy = fy + bob; hr = 17 * s; hip = fy + 42 * s; neck = hip + 40 * s; hc = neck + hr + 2
        def l(xs, ys, w=5):
            a, = ax.plot(*wob(xs, ys, 1.0), color=c, lw=w * s, solid_capstyle="round", zorder=9); arts.append(a)
        hx = cx + (6 * s if pose == "sad" else 0); hc -= 6 * s if pose == "sad" else 0
        h = Circle((hx, hc), hr, fill=False, ec=c, lw=5 * s, zorder=9); ax.add_patch(h); arts.append(h)
        l([cx, cx - 16*s], [hip, fy]); l([cx, cx + 16*s], [hip, fy]); l([cx, hx], [hip, neck]); sh = neck - 6 * s
        if pose == "cheer":
            l([cx, cx - 26*s], [sh, sh + 34*s]); l([cx, cx + 26*s], [sh, sh + 34*s]); m = Arc((hx, hc - 3*s), 16*s, 12*s, theta1=200, theta2=340, color=c, lw=3.5, zorder=9)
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
        for j, (dx, dy) in enumerate(((-44, -10), (44, 0), (38, -40))):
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
    T0 = t0; STEP = min(0.85, 5.6 / ng); GROW = 0.5; TK1 = T0 + STEP * ng + 0.7; TK2 = TK1 + 1.6
    fs = 1.0 if ns == 1 else 0.75
    def ease(p): p = min(max(p, 0), 1); return 1 - (1 - p) ** 3
    def draw(t):
        for a in dyn: a.remove()
        dyn.clear()
        for k, (la, lb) in enumerate(groups):
            gx = 60 + gw * k + gw / 2
            txt(gx, LAB - 40, la, 30, MUTED, fp=HAND2)
            if lb: txt(gx, LAB - 74, lb, 26, MUTED, fp=HAND2)
            ts = T0 + STEP * k
            if t < ts: continue
            p = ease((t - ts) / GROW); vals = [s_[0][k] for s_ in series]; win = int(np.argmin(vals) if lower_better else np.argmax(vals))
            for j, (sv, col0, _) in enumerate(series):
                v = sv[k]; col = col0[k] if isinstance(col0, list) else col0; cx = gx + (j - (ns - 1) / 2) * BW * 1.12; h = v * S * p
                y0, y1 = (BASE, BASE + h) if v >= 0 else (BASE + h, BASE)
                if abs(h) > 1:
                    r = Rectangle((cx - BW / 2, y0), BW, y1 - y0, color=col, alpha=0.22, zorder=4); ax.add_patch(r); dyn.append(r)
                    L([cx - BW/2, cx - BW/2, cx + BW/2, cx + BW/2], [y0, y1, y1, y0], col, lw=5, amp=1.6)
                    for hy in np.arange(y0 + 16, y1, 26): L([cx - BW/2 + 4, cx + BW/2 - 4], [hy, min(hy + 18, y1 - 2)], col, lw=2, amp=0.6, z=4)
                if p > 0.95:
                    top = BASE + max(h, 0)
                    good = (j == win) if ns > 1 else ((v < good_at) if lower_better else (v > good_at))
                    if ns > 1 and not good:
                        txt(cx, top + 34, vfmt(v), min(34, gw / 2.6), col); continue
                    arts, head = figure(cx, top, "cheer" if good else "sad", INK, fs, 10 * fs * abs(np.sin((t - ts) * 4.5)) if good else 0)
                    dyn.extend(arts)
                    dyn.extend(sparkle(cx, head + 10, t, k, fs) if good else cloud(cx + 40 * fs, head + 30, t, fs))
                    txt(cx, head + (75 if good else 100) * fs, vfmt(v), min(44, gw / (3.2 if ng < 8 else 4.3)) if ns == 1 else min(34, gw / 2.6), col)
        if t >= TK1:
            dyn.extend(bulb(110, 645))
            bs = min(42, 42 * 30 / max(len(b[0]) for b in bulb_lines))
            for i, (s_, c) in enumerate(bulb_lines): txt(175, 670 - 65 * i, s_, bs, c, ha="left")
        if send: subt.set_visible(t < T - 2.2); sendt.set_visible(t >= T - 2.2)
        if t >= TK2: txt(500, 515, last_line, min(46, 46 * 32 / max(len(last_line), 1)), INK)
    N = int(T * FPS); silent = out + "_silent.mp4"
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "medium", silent], stdin=subprocess.PIPE)
    for i in range(N):
        draw(i / FPS); fig.canvas.draw(); pr.stdin.write(fig.canvas.buffer_rgba().tobytes())
    pr.stdin.close(); pr.wait()
    wav = out + ".wav"; subprocess.run(["python3", os.path.join(os.path.dirname(os.path.abspath(__file__)), os.environ.get("MUSIC_SCRIPT", "music.py")), str(T), str(seed), wav, str(TK1)], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", out + ".mp4"], check=True)
    for tt in (0.05, TK1 - 0.3, T - 0.1):
        draw(tt); fig.savefig(f"{out}_{tt:.1f}.png", facecolor=BG, dpi=50)
    print("timeline", dict(T0=T0, TK1=TK1, TK2=TK2, T=T))
