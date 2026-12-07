"""Simple 4-beat comparison Reel (owner, Dec 6: 'our charts got overly complicated'):
1 hook, 2 one line per person in their color, 3 two bars with big numbers, 4 one plain takeaway held long.
No line chart, no year captions, no on-screen footnote (caveats live in the caption)."""
from reelkit import *
import reelkit, os
from matplotlib.patches import Ellipse
from duo import km, A_C, B_C
import icons
ACC = GREEN  # coin accent
BULB = "#FFE27A"  # bright bulb accent, lighter than Hank's gold
def rd(txt): return max(3.5, 0.6 * len(txt.replace("\n", " ").split()))
def make(name, src, hook, hook_col, lineA, lineB, names, vals, put_line, takeaway, seed=1, iconA="record_high", iconB="hourglass", labels=None, reveal=False, short=False, payoff_first=False, theme="navy", series="Market History", note=None):
    f, card, BG = setup(theme, series, "", src)
    if note: f.text(0.07, 0.8365, note, fontsize=16, color=MUTED, va="top", linespacing=1.25)
    ov = f.add_axes([0, 0, 1, 1]); ov.set_xlim(0, 1); ov.set_ylim(0, 1); ov.axis("off"); ov.patch.set_alpha(0); ov.set_zorder(3)
    hk = f.text(0.07, 0.815 if payoff_first else 0.70, hook, fontsize=60 if payoff_first else 88, fontweight="bold", color=hook_col, va="top", linespacing=1.12)
    rows = []
    for k, (cx, cy, c, letter, txt) in enumerate(((0.115, 0.775, A_C, names[0][0], lineA), (0.115, 0.69, B_C, names[1][0], lineB))):
        e = Ellipse((cx, cy), 0.075, 0.075 * 1080 / 1920, fc=BG, ec=c, lw=5); ov.add_patch(e)
        l = ov.text(cx, cy - 0.0005, letter, ha="center", va="center", fontsize=46, family="Lora", color=c)
        tx = f.text(0.175, cy, txt, fontsize=40, fontweight="bold", color=c, va="center", linespacing=1.15)
        rows.append([e, l, tx])
    def mk(kind, cx, cy, sz, c):
        return getattr(icons, kind)(f, cx, cy, sz, c, BG)
    icA = mk(iconA, 0.80, 0.775, 0.085, A_C); icB = mk(iconB, 0.80, 0.69, 0.085, B_C)
    icC = icons.coin(f, 0.10, 0.625, 0.058, ACC, BG)
    icK = icons.bulb(f, 0.105, 0.338, 0.075, BULB, BG)
    pl_txt = f.text(0.145, 0.625, put_line, fontsize=30, color=INK, va="center")
    bx = f.add_axes([0.10, 0.40, 0.76, 0.19]); bx.axis("off"); bx.set_xlim(-0.7, 1.7); top = max(vals) * 1.35; bx.set_ylim(0, top)
    bars = bx.bar([0, 1], [0, 0], width=0.62, color=[A_C, B_C])
    vt = [bx.text(i, 0, "", ha="center", va="bottom", fontsize=64, family="Anton", color=c) for i, c in ((0, A_C), (1, B_C))]
    nm = [bx.text(i, -top * 0.04, n, ha="center", va="top", fontsize=32, fontweight="bold", color=c) for i, (n, c) in enumerate(zip(names, (A_C, B_C)))]
    base = bx.axhline(0, color=MUTED, lw=2)
    tks = [f.text(0.165, 0.355 - k * 0.03, "", fontsize=38, fontweight="bold", color=c, va="top") for k, (_, c) in enumerate(takeaway)]
    WD = 0.35; nw = len(hook.split()); H = (nw * WD + rd(hook)) if reveal else rd(hook); TA = H + rd(lineA); TB = TA + rd(lineB); TBAR = TB; TK = TBAR + 4.5; T = TK + max(8.0, rd(" ".join(t for t, _ in takeaway)) + 4)
    if payoff_first:  # Windsor Dec 7: frame 1 shows the two bars and numbers plus a short hook; names follow
        H = 3.2; TA = H; TB = H + 0.6; TBAR = 0.0; TK = TB + 3.0; T = TK + 6.7
    elif short:  # ~14s cut (Growth, Dec 7: viewers leave at 6 to 7s): payoff bars by ~6s, lines stay on screen
        H = (nw * WD + 1.6) if reveal else 2.8; TA = H; TB = H + 0.6; TBAR = TB + 2.2; TK = TBAR + 2.2; T = TK + 5.5
    os.environ["MUSIC_SWELL"] = str(TK if payoff_first else TBAR)
    print("timeline", dict(hook=H, lineA=TA, lineB=TB, bars=TBAR, takeaway=TK, T=T))
    def up(t):
        hk.set_visible(t < H)
        if reveal and t < H:
            k = min(nw, int(t / WD) + 1); out = []; c = 0
            for line in hook.split("\n"):
                ws = line.split(); take = ws[:max(0, k - c)]; c += len(ws); out.append(" ".join(take))
            hk.set_text("\n".join(out))
        for o in rows[0]: o.set_visible(t >= H)
        for o in rows[1]: o.set_visible(t >= TA)
        on = t >= TBAR; pl_txt.set_visible(on); bx.set_visible(on)
        if on:
            p = 1.0 if payoff_first else ease(min((t - TBAR) / (1.0 if short else 1.6), 1))
            for i, v in enumerate(vals):
                bars[i].set_height(v * p); vt[i].set_position((i, v * p + top * .03)); vt[i].set_text(km(v * p) if not labels or p < 1 else labels[i])
        icons.pop(icA, H, t); icons.pop(icB, TA, t); icons.pop(icC, TBAR - (1 if payoff_first else 0), t); icons.pop(icK, TK, t)
        for k, o in enumerate(tks): o.set_text(takeaway[k][0] if t >= TK else "")
    reelkit.save(f, card, BG, up, name, T=T, card_at=999, seed=seed)
    return T
if __name__ == "__main__":
    exec(open('ath_data.py').read())
    make("REEL_S4C_ATH", "Shiller S&P 500 monthly data; FRED 3-month T-bill rate",
         "He only\nbought at\nrecord highs.\nHe still won.", A_C,
         "Hank only buys at\nrecord highs.", "Dina waits for\na 20% drop.", ("Hank", "Dina"),
         (OUT['ATH'][0][-1], OUT['Dip20'][0][-1]), "\\$500 a month each for 40 years:",
         [("Waiting for the perfect moment", INK), ("cost more than buying high.", INK)], seed=61)
