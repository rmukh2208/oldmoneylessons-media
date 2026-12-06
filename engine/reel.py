import math, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.animation import FuncAnimation, FFMpegWriter
from build3 import R
for p in ["/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf", "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"] + ["/usr/share/fonts/opentype/inter/Inter-%s.otf" % w for w in ("Regular", "Bold", "SemiBold")]:
    fm.fontManager.addfont(p)
plt.rcParams.update({"font.family": "Inter"})
BG, INK, MUTED, GRID, RED, GOLD, GREEN = "#120C22", "#F2EEF8", "#ABA3C6", "#2F2650", "#FF6B7A", "#F2C14E", "#5FD3A6"
Y = list(range(1927, 2026)); N = len(R)
best = set(sorted(range(N), key=lambda i: -R[i])[:10])
def path(skip=False):
    v = [1.0]
    for i, r in enumerate(R): v.append(v[-1] * (1 if (skip and i in best) else 1 + r / 100))
    return v
A, B = path(), path(True)
FPS, T = 30, 15; F = FPS * T
f = plt.figure(figsize=(1080 / 72, 1920 / 72), dpi=72, facecolor=BG)
from matplotlib.patches import Rectangle, Polygon
f.patches.append(Rectangle((0.022, 0.013), 0.956, 0.974, transform=f.transFigure, fill=False, ec=GOLD, lw=3, alpha=.6))
f.patches.append(Rectangle((0.03, 0.018), 0.94, 0.964, transform=f.transFigure, fill=False, ec=GOLD, lw=1.2, alpha=.3))
f.text(0.07, 0.94, "SOUNDS WRONG. IT'S TRUE.", fontsize=26, fontweight="bold", color=GOLD)
f.text(0.07, 0.895, "$1 in stocks in 1928.\nWhat if you missed\nthe 10 best years?", fontsize=64, fontweight="bold", color=INK, va="top", linespacing=1.15)
ax = f.add_axes([0.13, 0.23, 0.8, 0.40]); ax.set_facecolor(BG)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(MUTED); ax.spines["bottom"].set_linewidth(3)
ax.set_yscale("log"); ax.set_xlim(1927, 2026); ax.set_ylim(0.15, 3e4)
ax.set_yticks([1, 10, 100, 1000, 10000]); ax.set_yticklabels(["$1", "$10", "$100", "$1k", "$10k"]); ax.minorticks_off()
ax.set_xticks([1930, 1960, 1990, 2025]); ax.tick_params(colors=MUTED, labelsize=30, length=0, pad=12)
ax.grid(axis="y", color=GRID, lw=2)
gA, = ax.plot([], [], color=INK, lw=24, alpha=.14, solid_capstyle="round"); lA, = ax.plot([], [], color=INK, lw=8, solid_capstyle="round")
gB, = ax.plot([], [], color=RED, lw=24, alpha=.16, solid_capstyle="round"); lB, = ax.plot([], [], color=RED, lw=8, solid_capstyle="round")
numA = f.text(0.07, 0.665, "", fontsize=92, family="Anton", color=INK)
numB = f.text(0.55, 0.665, "", fontsize=92, family="Anton", color=RED)
labA = f.text(0.07, 0.65, "", fontsize=28, fontweight="bold", color=MUTED, va="top")
labB = f.text(0.55, 0.65, "", fontsize=28, fontweight="bold", color=MUTED, va="top")
yr = f.text(0.93, 0.665, "", fontsize=40, fontweight="bold", color=MUTED, ha="right")
end1 = f.text(0.07, 0.165, "", fontsize=50, fontweight="bold", color=INK, va="top", linespacing=1.2)
end2 = f.text(0.07, 0.065, "", fontsize=30, color=MUTED, va="top")
f.text(0.07, 0.025, "Source: Damodaran, NYU Stern. S&P 500 with dividends. Educational only, not financial advice.", fontsize=20, color=MUTED)
card = f.add_axes([0, 0, 1, 1]); card.set_xlim(0, 1); card.set_ylim(0, 1); card.axis("off"); card.set_zorder(10); card.set_visible(False)
card.add_patch(Rectangle((0, 0), 1, 1, color=BG))
card.add_patch(Rectangle((0.022, 0.013), 0.956, 0.974, fill=False, ec=GOLD, lw=3, alpha=.6))
hx, hy, hw, hh = 0.5, 0.60, 0.09, 0.085
card.add_patch(Polygon([(hx - hw, hy + hh), (hx + hw, hy + hh), (hx, hy), (hx + hw, hy - hh), (hx - hw, hy - hh), (hx, hy)], closed=True, fill=False, ec=GOLD, lw=6))
card.add_patch(Polygon([(hx - hw * .6, hy + hh * .6), (hx + hw * .6, hy + hh * .6), (hx, hy + .005)], color=GOLD))
card.add_patch(Polygon([(hx - hw * .8, hy - hh * .95), (hx + hw * .8, hy - hh * .95), (hx, hy - hh * .45)], color=GOLD))
for yy in (hy + hh + .008, hy - hh - .008): card.add_patch(Rectangle((hx - hw - .01, yy - .005), 2 * hw + .02, .01, color=GOLD))
card.text(.5, .43, "Old Money Lessons", ha="center", fontsize=70, fontweight="bold", color=INK, family="Lora")
card.text(.5, .37, "A chart from market history, every day.", ha="center", fontsize=34, color=MUTED)
card.text(.5, .27, "Follow @oldmoneylessons", ha="center", fontsize=42, fontweight="bold", color=GOLD)
ease = lambda t: 1 - (1 - t) ** 3
def upd(k):
    t = k / FPS
    a = min(1, ease(min(t / 5, 1))); n = max(2, int(a * (N + 1)))
    gA.set_data(Y[:n], A[:n]); lA.set_data(Y[:n], A[:n])
    numA.set_text(f"${A[n-1]:,.0f}"); labA.set_text("Stayed invested"); yr.set_text(str(Y[n-1]) if t < 5 else "")
    if t >= 5.5:
        b = min(1, ease(min((t - 5.5) / 4, 1))); m = max(2, int(b * (N + 1)))
        gB.set_data(Y[:m], B[:m]); lB.set_data(Y[:m], B[:m]); numB.set_text(f"${B[m-1]:,.0f}"); labB.set_text("Missed 10 best years")
        if t < 9.5: yr.set_text(str(Y[m-1]))
    if t >= 9.8:
        end1.set_text("Missing 10 years out of 98\nwiped out 97% of the gains.")
        end2.set_text("Follow for a chart from market history every day.")
    card.set_visible(t >= 13.0)
    return []
FuncAnimation(f, upd, frames=F).save("final/REEL_bestyears.mp4", writer=FFMpegWriter(fps=FPS, bitrate=6000, extra_args=["-pix_fmt", "yuv420p", "-preset", "veryfast"]), dpi=72, savefig_kwargs={"facecolor": BG})
print("ok", round(A[-1]), round(B[-1]))

import subprocess, os
subprocess.run(["python3","music.py",str(T)],check=True)
subprocess.run(["ffmpeg","-loglevel","error","-y","-i","final/REEL_bestyears.mp4","-i","final/music.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","160k","-shortest","final/_tmp_a.mp4"],check=True)
os.replace("final/_tmp_a.mp4","final/REEL_bestyears.mp4")  # original generated music as the AAC audio track
