"""ES01 re-cut (Dec 13): 15s chart15, bars move from frame 1, one contrast: months from recession start to the consumer mood low (all after). Run from the ES01 queue folder (data/)."""
import sys, os, types
sys.path.insert(0, '/home/claude/v2')
src = open('build_reel_es01.py').read().split('print("lows:"')[0]
exec(src)
import chart15
from chart15 import bar_chart
from reelkit import GOLD, INK
BLUE = "#8FB8FF"
cats = [str(s[0]) for s, e, lo, v, g in LOWS]; vals = [g for s, e, lo, v, g in LOWS]
print(cats, vals); assert len(vals) == 6 and min(vals) >= 1 and max(vals) <= 10
chart15.make("REEL_ES01_15", "University of Michigan consumer sentiment and NBER recessions, via FRED", "6 of 6", GOLD,
    "Consumer mood hit its low AFTER\nthe recession had started.", "Months from recession start to the mood low:",
    [("Mood lows came too late", INK), ("to warn of a recession.", GOLD)],
    bar_chart(cats, vals, [BLUE] * 6, lambda v: f"{v:.0f} mo"), mode="line_moving", seed=114,
    send="Send this to someone panicking over mood headlines.")
