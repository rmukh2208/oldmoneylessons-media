"""Economic Signals No. 01 Reel (ON HOLD): consumer sentiment bottomed AFTER every recession began.
Data: University of Michigan consumer sentiment (FRED UMCSENT, monthly from 1978), NBER recession months (FRED USREC).
Low = lowest monthly reading from 12 months before each recession's first month to 6 months after its last month.
History only. Past signals, not a forecast."""
import csv, subprocess, os, textwrap, sys, types
if "omlib" not in sys.modules:  # engine/build.py is not in the repo; reelkit only needs plain_series
    _m = types.ModuleType("omlib"); _m.plain_series = lambda s: s; sys.modules["omlib"] = _m
from reelkit import *
import reelkit

def load(s):
    out = {}
    for r in csv.DictReader(open(f"data/{s}.csv")):
        v = r[s]
        if v not in ("", "."):
            y, m, _ = map(int, r["observation_date"].split("-")); out[(y, m)] = float(v)
    return out
U, R = load("UMCSENT"), load("USREC")
K = sorted(k for k in U if k >= (1978, 1))
assert all((K[i + 1][0] * 12 + K[i + 1][1]) - (K[i][0] * 12 + K[i][1]) == 1 for i in range(len(K) - 1)), "monthly gap"
mi = lambda k: k[0] * 12 + k[1] - 1
fromi = lambda i: (i // 12, i % 12 + 1)
dx = lambda k: k[0] + (k[1] - 1) / 12
RK = sorted(R)
starts = [k for i, k in enumerate(RK) if i and R[k] == 1 and R[RK[i - 1]] == 0 and k >= (1978, 1)]
ends = [RK[i - 1] for i, k in enumerate(RK) if i and R[k] == 0 and R[RK[i - 1]] == 1 and k >= (1978, 1)]
assert len(starts) == len(ends) == 6
LOWS = []
for s, e in zip(starts, ends):
    w = [k for k in K if mi(s) - 12 <= mi(k) <= mi(e) + 6]
    lo = min(w, key=lambda k: U[k]); LOWS.append((s, e, lo, U[lo], mi(lo) - mi(s)))
lags = [l[4] for l in LOWS]
assert all(g > 0 for g in lags)
phone = [k for k in K if k < (2024, 4)]
p_lo = min(phone, key=lambda k: U[k])
assert all(R.get(k, 0) == 0 for k in R if mi(p_lo) - 12 <= mi(k) <= mi(p_lo) + 12), "2022 low near a recession?"
last = K[-1]
MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
print("lows:", [(f"{s[0]}-{s[1]:02d}", f"{lo[0]}-{lo[1]:02d}", v, g) for s, e, lo, v, g in LOWS])
print("lag range", min(lags), max(lags), "phone-era low", p_lo, U[p_lo], "last", last, U[last])

f, card, BG = setup("graphite", "Economic Signals", "Since 1978, mood bottomed\nafter every recession began", "University of Michigan via FRED (UMCSENT); NBER via FRED (USREC)")
f.text(0.07, 0.757, "Mood = University of Michigan consumer sentiment index", fontsize=26, color=INK, va="top")
nU = f.text(0.07, 0.668, "", fontsize=84, family="Anton", color=BLUE)
lU = f.text(0.07, 0.660, "", fontsize=24, fontweight="bold", color=BLUE, va="top", linespacing=1.15)
nR = f.text(0.48, 0.668, "", fontsize=84, family="Anton", color=RED)
f.text(0.48, 0.660, "RECESSIONS WHERE MOOD HIT\nITS LOW AFTER THEY BEGAN", fontsize=24, fontweight="bold", color=RED, va="top", linespacing=1.15)
ax = f.add_axes([0.13, 0.462, 0.71, 0.15]); style_ax(ax, BG)
ax.set_xlim(1977, 2039); ax.set_ylim(22, 115); ax.set_yticks([50, 75, 100]); ax.set_xticks([1980, 2000, 2020])
bands = [ax.axvspan(dx(s), dx(e) + 1 / 12, color="#8A8D99", alpha=.28, lw=0, zorder=0) for s, e in zip(starts, ends)]
xs_all = [dx(k) for k in K]; ys_all = [U[k] for k in K]
gl, = ax.plot([], [], color=BLUE, lw=20, alpha=.15, solid_capstyle="round"); ln, = ax.plot([], [], color=BLUE, lw=5, solid_capstyle="round")
tips = TipLabels(ax, [("Consumer\nmood", BLUE)], fontsize=24)
dots = [ax.scatter([dx(lo)], [v], s=230, color=RED, zorder=7, edgecolors=BG, lw=2) for s, e, lo, v, g in LOWS]
dl = []
# per-label offsets (years, index points): every label sits beside its own dot, clear of the line
OFF = [(-0.9, -2, "right", "center"), (0.9, -3, "left", "top"), (0, -6, "center", "top"), (0, -6, "center", "top"), (0, -6, "center", "top"), (-0.9, -1, "right", "center")]
for i, (s, e, lo, v, g) in enumerate(LOWS):
    ox, oy, ha, va = OFF[i]
    dl.append(ax.text(dx(lo) + ox, v + oy, f"+{g}", ha=ha, va=va, fontsize=22, fontweight="bold", color=RED, zorder=8))
ring = ax.scatter([dx(p_lo)], [U[p_lo]], s=380, facecolors="none", edgecolors=INK, lw=3, zorder=8)
rl = ax.text(dx(p_lo) - 1.2, U[p_lo] - 8, f"{p_lo[0]}:\nno recession", ha="center", va="top", fontsize=19, fontweight="bold", color=INK, zorder=8, linespacing=1.05)
sw = ax.axvline(dx((2024, 4)), ymin=0.38, color=MUTED, lw=2, ls=(0, (4, 4)), zorder=1)
swl = ax.text(dx((2024, 4)) + 0.5, 112, "online\nsurvey", ha="left", va="top", fontsize=17, color=MUTED, zorder=8, linespacing=1.0)
note = f.text(0.07, 0.430, "Gray bands: recessions. Red dots: the low in each,\nwith months after the recession began.", fontsize=24, color=MUTED, va="top", linespacing=1.25)
e1 = f.text(0.07, 0.430, "", fontsize=30, fontweight="bold", color=RED, va="top")
e2 = f.text(0.07, 0.407, "", fontsize=30, fontweight="bold", color=INK, va="top")
e3 = f.text(0.07, 0.383, "", fontsize=28, fontweight="bold", color=GOLD, va="top")
e4 = f.text(0.07, 0.360, "", fontsize=28, fontweight="bold", color=GOLD, va="top")
foot = ("Past signals, not a forecast. Low = lowest monthly reading from 12 months before each recession began "
        "to 6 months after it ended. Recession months: NBER via FRED, dated after the fact. "
        "The survey moved online in 2024, so later readings may not compare directly.")
f.text(0.07, 0.288, textwrap.fill(foot, 100), fontsize=17, color=MUTED, va="bottom", linespacing=1.3)
RACE, T1, T2 = 10.0, 10.8, 16.4

def up(t):
    n = max(2, int(min(t / RACE, 1) * len(K)))  # linear so each red dot lands visibly
    xs, ys = xs_all[:n], ys_all[:n]
    gl.set_data(xs, ys); ln.set_data(xs, ys)
    k = K[n - 1]; tips.update(xs[-1], [ys[-1]])
    nU.set_text(f"{U[k]:.1f}"); lU.set_text(f"CONSUMER MOOD\n{MON[k[1] - 1].upper()} {k[0]}")
    for (s, e), bd in zip(zip(starts, ends), bands): bd.set_visible(mi(k) >= mi(s))
    shown = 0
    for (s, e, lo, v, g), d, l in zip(LOWS, dots, dl):
        on = mi(k) >= mi(lo); d.set_visible(on); l.set_visible(on); shown += on
    nR.set_text(f"{shown} of 6")
    ron = mi(k) >= mi(p_lo); ring.set_visible(ron); rl.set_visible(ron)
    son = mi(k) >= mi((2024, 4)); sw.set_visible(son); swl.set_visible(son)
    a = t >= T1; note.set_visible(not a)
    e1.set_text("Every low came 1 to 10 months after" if a else ""); e2.set_text("the recession had already started." if a else "")
    b = t >= T2
    e3.set_text("For your money: as a timing signal, mood" if b else ""); e4.set_text(f"lows came late 6 times and false once ({p_lo[0]})." if b else "")

assert (min(lags), max(lags)) == (1, 10)
reelkit.save(f, card, BG, up, "REEL_ES01", T=30, card_at=999, seed=7)
if not os.environ.get("PREVIEW"):
    # Owner rule (Dec 6): no generated synth. Ship with a silent track; owner adds a licensed sound in the app.
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "final/REEL_ES01.mp4", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-shortest", "final/REEL_ES01_silent.mp4"], check=True)
