"""IDEA_CHASE short cut: performance chaser vs steady monthly saver."""
import sys, simple4
from duo import A_C, B_C
exec(open('common_d.py').read())
def chase(s, e):
    v = 0.0; prev = RS[yi[s - 1]]; ins = 0
    for y in range(s, e + 1):
        k = yi[y]; v += 6000; on = prev > 0.10; ins += on; v *= 1 + (RS[k] if on else RT[k]); prev = RS[k]
    return v, ins
a, ins = chase(1986, 2025); b = reg(1986, 2025)[-1]
wins = sum(reg(s, s + 39)[-1] > chase(s, s + 39)[0] for s in range(1929, 1987))
print(dict(chase=round(a), reg=round(b), gap=round(b - a), years_in=ins, wins=wins))
gap = km(b - a).replace("$", "\\$")
simple4.make("REEL_CHASE_SHORT", SRC_TB, f"He only bought\nafter great years.\nIt cost him\n{gap}.", A_C,
    "Chase buys stocks only\nafter a 10%+ year.", "Reg buys every year,\nno matter what.", ("Chase", "Reg"), (a, b),
    "\\$500 a month each, 1986 to 2025:",
    [(f"Reg won in all {wins}", B_C), ("40-year periods since 1929.", B_C)], seed=81, iconA="record_high", iconB="calendar", short=True)
