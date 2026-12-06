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
THEMES = {"navy": "#0B1020", "green": "#0B1A14", "oxblood": "#1A0B0E", "plum": "#120C22", "teal": "#071718"}
INK, MUTED, GOLD, RED, GREEN, BLUE = "#F4EDE1", "#B5AFC2", "#F2C14E", "#FF6B5B", "#5FD3A6", "#8FB8FF"
GRIDC = "#2A2F48"
FPS = 30
def setup(theme, series, title, source):
    BG = THEMES[theme]
    f = plt.figure(figsize=(1080 / 72, 1920 / 72), dpi=72, facecolor=BG)
    f.patches.append(Rectangle((0.022, 0.013), 0.956, 0.974, transform=f.transFigure, fill=False, ec=GOLD, lw=3, alpha=.6))
    f.patches.append(Rectangle((0.03, 0.018), 0.94, 0.964, transform=f.transFigure, fill=False, ec=GOLD, lw=1.2, alpha=.3))
    f.text(0.07, 0.94, series.upper(), fontsize=26, fontweight="bold", color=GOLD)
    f.text(0.07, 0.905, title, fontsize=60, fontweight="bold", color=INK, va="top", linespacing=1.15)
    bar = f.add_axes([0, 0, 1, 1], zorder=5); bar.set_xlim(0, 1); bar.set_ylim(0, 1); bar.axis("off"); bar.patch.set_alpha(0)
    bar.plot([0.07, 0.93], [0.083, 0.083], color=GOLD, lw=2, alpha=.8)
    hx, hy, hw, hh = 0.087, 0.062, 0.014, 0.013
    bar.add_patch(Polygon([(hx - hw, hy + hh), (hx + hw, hy + hh), (hx, hy), (hx + hw, hy - hh), (hx - hw, hy - hh), (hx, hy)], closed=True, fill=False, ec=GOLD, lw=2.5))
    bar.add_patch(Polygon([(hx - hw * .6, hy + hh * .6), (hx + hw * .6, hy + hh * .6), (hx, hy + .002)], color=GOLD))
    bar.add_patch(Polygon([(hx - hw * .8, hy - hh * .95), (hx + hw * .8, hy - hh * .95), (hx, hy - hh * .45)], color=GOLD))
    bar.text(0.112, hy, "Old Money Lessons", fontsize=34, fontweight="bold", color=INK, family="Lora", va="center")
    bar.text(0.93, hy, "@oldmoneylessons", fontsize=28, fontweight="bold", color=GOLD, va="center", ha="right")
    f.text(0.07, 0.036, f"Source: {source}", fontsize=18, color=MUTED); f.text(0.07, 0.022, "Educational only, not financial advice.", fontsize=18, color=MUTED)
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
    return f, card, BG
def style_ax(ax, BG):
    ax.set_facecolor(BG)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(MUTED); ax.spines["bottom"].set_linewidth(3)
    ax.tick_params(colors=MUTED, labelsize=30, length=0, pad=12); ax.grid(axis="y", color=GRIDC, lw=2); ax.set_axisbelow(True)
def save(f, card, BG, update, name, T=15, card_at=13.0, seed=0):
    def upd(k):
        t = k / FPS; update(t); card.set_visible(t >= card_at); return []
    raw = f"final/{name}_raw.mp4"
    FuncAnimation(f, upd, frames=int(FPS * T)).save(raw, writer=FFMpegWriter(fps=FPS, bitrate=6000, extra_args=["-pix_fmt", "yuv420p", "-preset", "veryfast"]), dpi=72, savefig_kwargs={"facecolor": BG})
    wav = f"final/{name}.wav"
    subprocess.run(["python3", "music.py", str(T), str(seed), wav], check=True, capture_output=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", f"final/{name}.mp4"], check=True)
    os.remove(raw); os.remove(wav)
ease = lambda t: 1 - (1 - min(max(t, 0), 1)) ** 3
