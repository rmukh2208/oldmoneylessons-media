"""Brand v4 Reel kit: 1080x1920, gold certificate border, series label, title, end card, original music."""
import matplotlib, subprocess, os
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.animation import FuncAnimation, FFMpegWriter
from matplotlib.patches import Rectangle, Polygon
for p in ["/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf", "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"] + ["/usr/share/fonts/opentype/inter/Inter-%s.otf" % w for w in ("Regular", "Bold", "SemiBold")]:
    fm.fontManager.addfont(p)
plt.rcParams.update({"font.family": "Inter"})
THEMES = {"navy": "#0B1020", "green": "#0B1A14", "oxblood": "#1A0B0E", "plum": "#120C22", "teal": "#071718", "slate": "#11100E", "moss": "#0C150E", "graphite": "#0E0F13"}
INK, MUTED, GOLD, RED, GREEN, BLUE = "#F4EDE1", "#B5AFC2", "#F2C14E", "#FF6B5B", "#5FD3A6", "#8FB8FF"
GRIDC = "#2A2F48"
FPS = 30
# Instagram Reels safe zone (1080x1920): keep text and data inside x 0.065-0.86, y 0.245-0.88
SAFE_TOP, SAFE_BOTTOM, SAFE_RIGHT = 0.88, 0.245, 0.86
from omlib import plain_series
def setup(theme, series, title, source):
    series = plain_series(series)
    BG = THEMES[theme]
    f = plt.figure(figsize=(1080 / 72, 1920 / 72), dpi=72, facecolor=BG)
    f.patches.append(Rectangle((0.022, 0.013), 0.956, 0.974, transform=f.transFigure, fill=False, ec=GOLD, lw=3, alpha=.6))
    f.patches.append(Rectangle((0.03, 0.018), 0.94, 0.964, transform=f.transFigure, fill=False, ec=GOLD, lw=1.2, alpha=.3))
    f.text(0.07, 0.868, series.upper(), fontsize=24, fontweight="bold", color=GOLD)
    f.text(0.07, 0.852, f"Source: {source}", fontsize=17, color=MUTED)
    f.text(0.07, 0.842, "Educational only, not financial advice.", fontsize=17, color=MUTED)
    f.text(0.07, 0.828, title, fontsize=52, fontweight="bold", color=INK, va="top", linespacing=1.12)
    bar = f.add_axes([0, 0, 1, 1], zorder=5); bar.set_xlim(0, 1); bar.set_ylim(0, 1); bar.axis("off"); bar.patch.set_alpha(0)
    bar.plot([0.07, 0.86], [0.275, 0.275], color=GOLD, lw=2, alpha=.8)
    hx, hy, hw, hh = 0.087, 0.257, 0.014, 0.012
    bar.add_patch(Polygon([(hx - hw, hy + hh), (hx + hw, hy + hh), (hx, hy), (hx + hw, hy - hh), (hx - hw, hy - hh), (hx, hy)], closed=True, fill=False, ec=GOLD, lw=2.5))
    bar.add_patch(Polygon([(hx - hw * .6, hy + hh * .6), (hx + hw * .6, hy + hh * .6), (hx, hy + .002)], color=GOLD))
    bar.add_patch(Polygon([(hx - hw * .8, hy - hh * .95), (hx + hw * .8, hy - hh * .95), (hx, hy - hh * .45)], color=GOLD))
    bar.text(0.112, hy, "Old Money Lessons", fontsize=32, fontweight="bold", color=INK, family="Lora", va="center")
    bar.text(0.86, hy, "@oldmoneylessons", fontsize=24, fontweight="bold", color=GOLD, va="center", ha="right")
    card = f.add_axes([0, 0, 1, 1]); card.set_xlim(0, 1); card.set_ylim(0, 1); card.axis("off"); card.set_zorder(10); card.set_visible(False)
    card.add_patch(Rectangle((0, 0), 1, 1, color=BG))
    card.add_patch(Rectangle((0.022, 0.013), 0.956, 0.974, fill=False, ec=GOLD, lw=3, alpha=.6))
    hx, hy, hw, hh = 0.46, 0.65, 0.08, 0.075
    card.add_patch(Polygon([(hx - hw, hy + hh), (hx + hw, hy + hh), (hx, hy), (hx + hw, hy - hh), (hx - hw, hy - hh), (hx, hy)], closed=True, fill=False, ec=GOLD, lw=6))
    card.add_patch(Polygon([(hx - hw * .6, hy + hh * .6), (hx + hw * .6, hy + hh * .6), (hx, hy + .005)], color=GOLD))
    card.add_patch(Polygon([(hx - hw * .8, hy - hh * .95), (hx + hw * .8, hy - hh * .95), (hx, hy - hh * .45)], color=GOLD))
    for yy in (hy + hh + .008, hy - hh - .008): card.add_patch(Rectangle((hx - hw - .01, yy - .005), 2 * hw + .02, .01, color=GOLD))
    card.text(.46, .50, "Old Money Lessons", ha="center", fontsize=64, fontweight="bold", color=INK, family="Lora")
    card.text(.46, .45, "A chart from market history, every day.", ha="center", fontsize=32, color=MUTED)
    card.text(.46, .38, "Follow @oldmoneylessons", ha="center", fontsize=40, fontweight="bold", color=GOLD)
    return f, card, BG
def style_ax(ax, BG):
    ax.set_facecolor(BG)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(MUTED); ax.spines["bottom"].set_linewidth(3)
    ax.tick_params(colors=MUTED, labelsize=26, length=0, pad=10); ax.grid(axis="y", color=GRIDC, lw=2); ax.set_axisbelow(True)
def make_hook(f, BG, items, line, top=0.64):
    """Opening hook card (owner test, Dec 6): the punchline first, in its colors, for the first ~1.5s.
    items: [(big_text, label, color), ...] shown side by side; line: one short sentence under them (str or (str, color))."""
    h = f.add_axes([0, 0, 1, 1]); h.set_xlim(0, 1); h.set_ylim(0, 1); h.axis("off"); h.set_zorder(8)
    h.add_patch(Rectangle((0.03, 0.29), 0.94, 0.542, color=BG))
    xs = [0.07, 0.48][:len(items)] if len(items) <= 2 else [0.07 + i * 0.27 for i in range(len(items))]
    for x, (big, lab, c) in zip(xs, items):
        h.text(x, top, big, fontsize=120, family="Anton", color=c, va="bottom")
        h.text(x, top - 0.012, lab, fontsize=30, fontweight="bold", color=c, va="top")
    txt, col = (line, INK) if isinstance(line, str) else line
    h.text(0.07, top - 0.09, txt, fontsize=44, fontweight="bold", color=col, va="top", linespacing=1.2)
    h.set_visible(False)
    return h
def check_safe(f, name):
    """Fail if any visible text or chart sits under Instagram's UI (top 230px, bottom 450px, right 150px)."""
    f.canvas.draw(); r = f.canvas.get_renderer(); W, H = f.bbox.width, f.bbox.height; bad = []
    x0, x1, y0, y1 = 0.06 * W, SAFE_RIGHT * W + 2, SAFE_BOTTOM * H - 2, SAFE_TOP * H + 4
    for a in f.axes:
        if not a.get_visible() or a.get_zorder() >= 10: continue
        if a.axison:
            bb = a.get_tightbbox(r)
            if bb.x0 < x0 or bb.x1 > x1 or bb.y0 < y0 or bb.y1 > y1: bad.append(("axes", [round(v) for v in bb.extents]))
        for t in a.texts:
            if t.get_visible() and t.get_text().strip():
                bb = t.get_window_extent(r)
                if bb.x0 < x0 or bb.x1 > x1 or bb.y0 < y0 or bb.y1 > y1: bad.append((t.get_text()[:40], [round(v) for v in bb.extents]))
    for t in f.texts:
        if t.get_visible() and t.get_text().strip():
            bb = t.get_window_extent(r)
            if bb.x0 < x0 or bb.x1 > x1 or bb.y0 < y0 or bb.y1 > y1: bad.append((t.get_text()[:40], [round(v) for v in bb.extents]))
    if bad: raise SystemExit(f"SAFE-ZONE FAIL {name}: {bad}")
def save(f, card, BG, update, name, T=15, card_at=13.0, seed=0, hook=None, hook_s=1.5):
    if hook is not None:
        inner = update; T = T + hook_s; card_at = card_at + hook_s
        def update(t):
            hook.set_visible(t < hook_s); inner(max(0.0, t - hook_s))
        hook.set_visible(True); inner(0.0); check_safe(f, f"{name}@hook")
    for t in (0.5, 5.0, 9.0, 10.0, 12.9, min(T - 2.5, 16.0)):
        update(t + (hook_s if hook is not None else 0)); card.set_visible(False); check_safe(f, f"{name}@{t}s")
    if os.environ.get("PREVIEW"):
        for t in ((0.7,) if hook is not None else ()) + (10.0 + (hook_s if hook is not None else 0), min(T - 2.5, 15.0) + (hook_s if hook is not None else 0), T - 1 + (hook_s if hook is not None else 0)):
            update(t); card.set_visible(t >= card_at); f.savefig(f"final/{name}_t{int(t)}.png", facecolor=BG, dpi=72)
        return
    def upd(k):
        t = k / FPS; update(t); card.set_visible(t >= card_at); return []
    raw = f"final/{name}_raw.mp4"
    FuncAnimation(f, upd, frames=int(FPS * T)).save(raw, writer=FFMpegWriter(fps=FPS, bitrate=6000, extra_args=["-pix_fmt", "yuv420p", "-preset", "veryfast"]), dpi=72, savefig_kwargs={"facecolor": BG})
    wav = f"final/{name}.wav"
    subprocess.run(["python3", "music.py", str(T), str(seed), wav], check=True, capture_output=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", f"final/{name}.mp4"], check=True)
    os.remove(raw); os.remove(wav)
ease = lambda t: 1 - (1 - min(max(t, 0), 1)) ** 3

class TipLabels:
    """Owner rule (Dec 6): every line in a Reel carries its name, in its color, riding its moving tip.
    Labels sit just RIGHT of each tip (never on a line) and are pushed apart vertically if tips are close.
    Leave room: set the x-limit about 20-25% past the last data year (tick labels stop at the data).
    Usage: tips = TipLabels(ax, [("U.S.", GOLD), ("Intl.", BLUE)]); in update: tips.update(x or [x1, x2], [y1, y2], show=[...])"""
    def __init__(self, ax, items, fontsize=24):
        self.ax = ax
        self.t = [ax.text(0, 1, name, color=c, fontsize=fontsize, fontweight="bold", ha="left", va="center", zorder=9, clip_on=False, linespacing=1.0) for name, c in items]
    def update(self, x, ys, show=None):
        import math
        xs = x if isinstance(x, (list, tuple)) else [x] * len(ys)
        show = show or [True] * len(ys)
        for t, sh in zip(self.t, show): t.set_visible(sh)
        x0, x1 = self.ax.get_xlim(); pad = (x1 - x0) * 0.015
        lo, hi = self.ax.get_ylim(); log = self.ax.get_yscale() == "log"
        tr = (lambda v: math.log10(v)) if log else (lambda v: v); inv = (lambda v: 10 ** v) if log else (lambda v: v)
        nl = max(t.get_text().count("\n") + 1 for t in self.t)
        minsep = (tr(hi) - tr(lo)) * 0.075 * nl
        floor = tr(lo) + minsep * 0.6 if not log else tr(max(lo, 1e-9)) + minsep * 0.6
        order = sorted([i for i in range(len(ys)) if show[i]], key=lambda i: ys[i])
        prev = None
        for i in order:  # stack upward from the lowest line so labels never fall below the chart floor
            ty = max(tr(ys[i]), floor)
            if prev is not None and ty - prev < minsep: ty = prev + minsep
            prev = ty; self.t[i].set_position((xs[i] + pad, inv(ty)))

class ZoomFollow:
    """Owner idea (Dec 6): zoom in on the early years, then zoom out as values grow.
    The y-axis (linear, from 0) tracks the running max of what's drawn, so early decades fill the chart
    and the end shows the real gap. Only ever expands (no jitter). Tick labels reformat as $/$K/$M or %."""
    def __init__(self, ax, kind="money", headroom=1.18, min_top=None, nticks=4):
        from matplotlib.ticker import MaxNLocator, FuncFormatter
        self.ax, self.h, self.top, self.min_top, self.last = ax, headroom, (min_top or 0), (min_top or 0), -1
        ax.yaxis.set_major_locator(MaxNLocator(nticks, steps=[1, 2, 2.5, 5, 10]))
        def money(v, _):
            if v == 0: return "$0"
            a = abs(v)
            if a >= 1e6: return f"${v/1e6:g}M"
            if a >= 1e3: return f"${v/1e3:g}K"
            return f"${v:g}"
        ax.yaxis.set_major_formatter(FuncFormatter(money if kind == "money" else (lambda v, _: f"{v:g}%")))
    def update(self, visible_max):
        if visible_max < self.last: self.top = self.min_top  # animation restarted (e.g. after safety previews)
        self.last = visible_max
        self.top = max(self.top, visible_max * self.h)
        self.ax.set_ylim(0, self.top)
