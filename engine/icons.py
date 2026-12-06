"""Flat accent icons for Reels, drawn with matplotlib shapes (no clip art). Each draws into a 0..1 box."""
import numpy as np
from matplotlib.patches import Polygon, Circle, FancyBboxPatch, Rectangle
def _ax(f, cx, cy, size):
    h = size * 1080 / 1920
    a = f.add_axes([cx - size / 2, cy - h / 2, size, h]); a.set_xlim(0, 1); a.set_ylim(0, 1); a.axis("off"); a.patch.set_alpha(0); a.set_zorder(4)
    a._home = (cx, cy, size); return a
def pop(a, t0, t, dur=0.35):
    """Show from t0 with a small overshoot pop."""
    if t < t0: a.set_visible(False); return
    a.set_visible(True); p = min((t - t0) / dur, 1)
    s = 1 + 0.18 * np.sin(np.pi * p) if p < 1 else 1.0
    s = 0.4 + 0.6 * min(p * 1.6, 1) if p < 0.6 else s
    cx, cy, size = a._home; w = size * s; h = w * 1080 / 1920
    a.set_position([cx - w / 2, cy - h / 2, w, h])
def record_high(f, cx, cy, size, c, bg=None):
    a = _ax(f, cx, cy, size)
    xs, ys = [0.08, 0.32, 0.48, 0.80], [0.18, 0.50, 0.38, 0.78]
    a.plot(xs, ys, color=c, lw=9, solid_capstyle="round", solid_joinstyle="round")
    a.add_patch(Polygon([[0.94, 0.92], [0.62, 0.86], [0.86, 0.60]], closed=True, fc=c, ec=c, lw=3, joinstyle="round"))
    a.plot([0.08, 0.95], [0.05, 0.05], color=c, lw=4, alpha=0.5, solid_capstyle="round")
    return a
def hourglass(f, cx, cy, size, c, bg):
    a = _ax(f, cx, cy, size)
    for y in (0.06, 0.94): a.add_patch(FancyBboxPatch((0.16, y - 0.045), 0.68, 0.09, boxstyle="round,pad=0,rounding_size=0.04", fc=c, ec="none"))
    a.add_patch(Polygon([[0.24, 0.88], [0.76, 0.88], [0.53, 0.5], [0.76, 0.12], [0.24, 0.12], [0.47, 0.5]], closed=True, fc="none", ec=c, lw=6, joinstyle="round"))
    a.add_patch(Polygon([[0.34, 0.70], [0.66, 0.70], [0.50, 0.53]], closed=True, fc=c, ec="none"))
    a.add_patch(Polygon([[0.30, 0.17], [0.70, 0.17], [0.50, 0.38]], closed=True, fc=c, ec="none"))
    return a
def coin(f, cx, cy, size, c, bg):
    a = _ax(f, cx, cy, size)
    a.add_patch(Circle((0.5, 0.5), 0.44, fc=c, ec="none")); a.add_patch(Circle((0.5, 0.5), 0.33, fc="none", ec=bg, lw=3.5))
    a.text(0.5, 0.48, "\\$", ha="center", va="center", fontsize=size * 600, family="Anton", color=bg)
    return a
def bulb(f, cx, cy, size, c, bg):
    a = _ax(f, cx, cy, size)
    a.add_patch(Circle((0.5, 0.60), 0.27, fc=c, ec="none"))
    a.add_patch(Polygon([[0.33, 0.45], [0.67, 0.45], [0.61, 0.28], [0.39, 0.28]], closed=True, fc=c, ec="none"))
    for y in (0.22, 0.13): a.add_patch(FancyBboxPatch((0.39, y - 0.03), 0.22, 0.05, boxstyle="round,pad=0,rounding_size=0.02", fc=c, ec="none"))
    for ang in (90, 35, 145, 0, 180):
        r = np.radians(ang); a.plot([0.5 + 0.36 * np.cos(r), 0.5 + 0.47 * np.cos(r)], [0.60 + 0.36 * np.sin(r), 0.60 + 0.47 * np.sin(r)], color=c, lw=5, solid_capstyle="round")
    return a

def crash(f, cx, cy, size, c, bg=None):
    a = _ax(f, cx, cy, size)
    xs, ys = [0.08, 0.32, 0.48, 0.80], [0.82, 0.50, 0.62, 0.22]
    a.plot(xs, ys, color=c, lw=9, solid_capstyle="round", solid_joinstyle="round")
    a.add_patch(Polygon([[0.94, 0.08], [0.62, 0.14], [0.86, 0.40]], closed=True, fc=c, ec=c, lw=3, joinstyle="round"))
    return a
def calendar(f, cx, cy, size, c, bg):
    a = _ax(f, cx, cy, size)
    a.add_patch(FancyBboxPatch((0.1, 0.08), 0.8, 0.74, boxstyle="round,pad=0,rounding_size=0.08", fc="none", ec=c, lw=6))
    a.add_patch(Rectangle((0.1, 0.62), 0.8, 0.2, fc=c, ec="none"))
    for x in (0.3, 0.7): a.plot([x, x], [0.72, 0.94], color=c, lw=7, solid_capstyle="round")
    for i in range(3):
        for j in range(2): a.add_patch(Rectangle((0.22 + i * 0.21, 0.18 + j * 0.2), 0.13, 0.12, fc=c, ec="none"))
    return a
def shield(f, cx, cy, size, c, bg):
    a = _ax(f, cx, cy, size)
    a.add_patch(Polygon([[0.5, 0.95], [0.88, 0.80], [0.84, 0.42], [0.5, 0.05], [0.16, 0.42], [0.12, 0.80]], closed=True, fc="none", ec=c, lw=7, joinstyle="round"))
    a.plot([0.32, 0.46, 0.70], [0.52, 0.38, 0.66], color=c, lw=7, solid_capstyle="round", solid_joinstyle="round")
    return a
def pie(f, cx, cy, size, c, bg):
    from matplotlib.patches import Wedge
    a = _ax(f, cx, cy, size)
    a.add_patch(Wedge((0.5, 0.5), 0.44, 90, 90 + 216, fc=c, ec=bg, lw=4))
    a.add_patch(Wedge((0.53, 0.52), 0.44, 90 + 216, 450, fc="none", ec=c, lw=6))
    return a
def goldbar(f, cx, cy, size, c, bg):
    a = _ax(f, cx, cy, size)
    a.add_patch(Polygon([[0.06, 0.12], [0.94, 0.12], [0.78, 0.56], [0.22, 0.56]], closed=True, fc=c, ec=c, lw=3, joinstyle="round"))
    a.add_patch(Polygon([[0.30, 0.22], [0.70, 0.22], [0.62, 0.46], [0.38, 0.46]], closed=True, fc="none", ec=bg, lw=3, joinstyle="round"))
    for x, y in ((0.78, 0.82), (0.90, 0.70)):
        a.add_patch(Polygon([[x, y + 0.1], [x + 0.03, y + 0.03], [x + 0.1, y], [x + 0.03, y - 0.03], [x, y - 0.1], [x - 0.03, y - 0.03], [x - 0.1, y], [x - 0.03, y + 0.03]], closed=True, fc=c, ec="none"))
    return a
