"""Interest Rates No. 02 Reel: stocks vs 1-month T-bills in every Fed hiking cycle since 1983 (first hike to first cut).
Data: Ken French Data Library (CRSP U.S. market + 1-month T-bill), Fed target rate (FRED DFEDTAR, DFEDTARU). All numbers computed here."""
import sys, os
import reelkit
reelkit.THEMES["steel"] = "#09131C"
from reelkit import *
from ir02_data import cycle_returns
# ---- data: completed cycles since Feb 1994 (when the Fed began announcing its rate decisions); the Sept 2026 cycle is still running
rows = [(r["year"], r["stocks"], r["tbills"], r["first"], r["cut"]) for r in cycle_returns(lag=0) if r["first"] >= "1994-02-04"]
n = len(rows); wins = sum(r[1] > r[2] for r in rows)
loser = [r for r in rows if r[1] <= r[2]]
print("cycles", n, "stocks ahead", wins, "T-bills ahead", [(r[0], round(r[1], 1), round(r[2], 1)) for r in loser])
for r in rows: print(r[0], round(r[1], 1), round(r[2], 1), r[3], r[4])
STK, TB = GOLD, BLUE
f, card, BG = setup("steel", "Interest Rates", "", "Ken French Data Library (CRSP U.S. stocks, 1-month T-bills); Fed target rate via FRED")
f.text(0.86, 0.868, "No. 02", fontsize=24, color=GOLD, ha="right", style="italic", family="Lora")
big = f.text(0.07, 0.83, f"{wins} of {n}", fontsize=124, family="Anton", color=STK, va="top")
h1 = f.text(0.07, 0.722, f"Completed Fed rate-hike cycles since {rows[0][0]}", fontsize=40, fontweight="bold", color=INK, va="top")
f.canvas.draw(); R = f.canvas.get_renderer(); W = f.bbox.width
def seq(y, parts, fs=40):
    x = 0.07; out = []
    for txt, col in parts:
        t = f.text(x, y, txt, fontsize=fs, fontweight="bold", color=col, va="top"); out.append(t)
        x += t.get_window_extent(R).width / W
    return out
h2 = seq(0.689, [("where ", INK), ("stocks", STK), (" beat ", INK), ("T-bills", TB), (".", INK)])
ctx_txt = "Each cycle: first rate hike to first rate cut."
cx = f.text(0.07, 0.645, "", fontsize=30, color=MUTED, va="top", linespacing=1.25)
ax = f.add_axes([0.16, 0.402, 0.62, 0.21]); ax.set_facecolor(BG)
for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
ax.spines["left"].set_color(MUTED); ax.spines["left"].set_linewidth(3)
ax.set_xticks([]); ax.tick_params(colors=INK, labelsize=26, length=0, pad=10)
ys = list(range(n))[::-1]; bh = 0.30; off = 0.20
ax.set_yticks(ys); ax.set_yticklabels([r[0] for r in rows])
for tl, r in zip(ax.get_yticklabels(), rows): tl.set_color(INK); tl.set_fontweight("bold")
top = max(max(r[1], r[2]) for r in rows); ax.set_xlim(0, top * 1.42); ax.set_ylim(-0.6, n - 0.4)
bs = ax.barh([y + off for y in ys], [0] * n, height=bh, color=STK)
bt = ax.barh([y - off for y in ys], [0] * n, height=bh, color=TB)
vs = [ax.text(0, y + off, "", va="center", fontsize=22, fontweight="bold", color=STK) for y in ys]
vt = [ax.text(0, y - off, "", va="center", fontsize=22, fontweight="bold", color=TB) for y in ys]
note = f.text(0.07, 0.389, "Total returns with dividends, before inflation, month-end data.\n1994 is when the Fed began announcing its rate decisions.", fontsize=20, color=MUTED, va="top", linespacing=1.3)
NOTE = note.get_text(); SEND = "Send this to someone selling because rates went up."
tk1 = f.text(0.07, 0.346, "", fontsize=36, fontweight="bold", color=TB, va="top")
tk2 = f.text(0.07, 0.313, "", fontsize=36, fontweight="bold", color=TB, va="top")
TK1 = "Moving to T-bills at the first hike"
TK2 = f"earned less in {wins} of {n} cycles."
def fmt(v): return f"+{v:.0f}%" if v >= 0 else f"{v:.0f}%"
def reveal(txt, t, t0, wd=0.28):
    if t < t0: return ""
    k = int((t - t0) / wd) + 1; out = []; c = 0
    for line in txt.split("\n"):
        w = line.split(); out.append(" ".join(w[:max(0, k - c)])); c += len(w)
    return "\n".join(out)
TBAR, TC, TKT, T = 2.8, 1.6, 6.5, 15.0
os.environ["MUSIC_SWELL"] = str(TKT)
def up(t):
    p = ease((t + 0.2) / TBAR)
    snd = t >= T - 2.2; note.set_text(SEND if snd else NOTE); note.set_color(GOLD if snd else MUTED); note.set_fontsize(25 if snd else 20); note.set_fontweight("bold" if snd else "normal")
    for i, r in enumerate(rows):
        bs[i].set_width(r[1] * p); bt[i].set_width(r[2] * p)
        lab = (lambda v, nm: fmt(v) + (f" {nm}" if i == 0 else ""))
        vs[i].set_text(lab(r[1], "stocks") if p >= 1 else ""); vs[i].set_x(r[1] + top * 0.02)
        vt[i].set_text(lab(r[2], "T-bills") if p >= 1 else ""); vt[i].set_x(r[2] + top * 0.02)
    cx.set_text(reveal(ctx_txt, t, TC))
    tk1.set_text(TK1 if t >= TKT else ""); tk2.set_text(TK2 if t >= TKT else "")
name = sys.argv[1] if len(sys.argv) > 1 else "IR02_fed_hikes"
reelkit.save(f, card, BG, up, name, T=T, card_at=999, seed=211)
