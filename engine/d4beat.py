"""D1 to D5 rebuilt in the 4-beat template with color coding and icons (Rahul picked it Dec 6)."""
import sys, simple4
from duo import A_C, B_C
exec(open('common_d.py').read())
def dip(s, e):
    cash = stk = 0.0; o = [0.0]; buys = []
    for y in range(s, e + 1):
        k = yi[y]; stk *= 1 + RS[k]; cash += 6000; cash *= 1 + RT[k]
        if RS[k] < 0: stk += cash; cash = 0.0; buys.append(y)
        o.append(stk + cash)
    return o, buys
def path(r, s, e):
    v = 10000.0
    for y in range(s, e + 1): v *= 1 + r[yi[y]]
    return v
REVEAL = "--reveal" in sys.argv; SHORT = "--short" in sys.argv; PF = "--pf" in sys.argv; SUF = ("_REVEAL" if REVEAL else "") + ("_SHORT" if SHORT else "") + ("_PF" if PF else "")
PFH = {"D1": "She bought every dip.\nShe still lost.", "D2": "The safe plan was\nthe one that ran out.", "D3": "Gold took 31 years\njust to get back\nto even.", "D4": "He started right\nbefore the crash.\nHe still won.", "D5": "He retired all\nin stocks. It\nalmost ran out."}
def H(k, h): return PFH[k] if PF else h
which = [a for a in sys.argv[1:] if not a.startswith("--")] or ["D1", "D2", "D3", "D4", "D5"]
if "D1" in which:
    a, b = dip(1986, 2025)[0][-1], reg(1986, 2025)[-1]; print("D1", round(a), round(b))
    simple4.make("REEL_D1_4B" + SUF, SRC_TB, H("D1", "She bought\nevery dip.\nShe still\nlost."), A_C,
        "Dana waits for a\ndown year to buy.", "Reg buys every\nmonth, no matter what.", ("Dana", "Reg"), (a, b),
        "\\$500 a month each for 40 years:",
        [("Waiting for the dip", A_C), ("cost Dana " + km(b - a).replace("$", "\\$") + ".", A_C)], seed=71, reveal=REVEAL, short=SHORT, payoff_first=PF, iconA="hourglass", iconB="calendar")
if "D2" in which:
    A, B = retire(1973, TB, 30), retire(1973, S6, 30); ro = 1973 + runout(A) - 1; print("D2", ro, round(B[-1]))
    simple4.make("REEL_D2_4B" + SUF, SRC_ALL, H("D2", "The safe\nplan was\nthe one that\nran out."), A_C,
        "Rita retires in 1973,\nall in 3-month T-bills.", "Max keeps 60% in\nstocks, 40% in bonds.", ("Rita", "Max"), (0.0, B[-1]),
        "Both start with \\$1M and spend \\$40K a year:",
        [(f"Rita ran out of money in {ro}.", A_C), (f"Max still had {km(B[-1])}.".replace("$", "\\$"), B_C)], seed=72, reveal=REVEAL, short=SHORT, payoff_first=PF, iconA="shield", iconB="pie")
if "D3" in which:
    a, b = path(RG, 1980, 2025), path(RS, 1980, 2025); print("D3", round(a), round(b), round(b / a))
    simple4.make("REEL_D3_4B" + SUF, "Damodaran (NYU Stern) S&P 500 and gold returns; BLS CPI", H("D3", "Gold took\n31 years\njust to get\nback to even."), A_C,
        "Goldie puts \\$10K\nin gold in 1980.", "Stan puts \\$10K in\nthe S&P 500.", ("Goldie", "Stan"), (a, b),
        "What \\$10K became by 2025, after inflation:",
        [(f"Stan ended with {round(b / a)}x", B_C), ("more than Goldie.", B_C)], seed=73, reveal=REVEAL, short=SHORT, payoff_first=PF, iconA="goldbar", iconB="record_high")
if "D4" in which:
    a, b = reg(1929, 1968)[-1], reg(1932, 1968)[-1]; print("D4", round(a), round(b))
    simple4.make("REEL_D4_4B" + SUF, SRC_TB, H("D4", "He started\nright before\nthe crash.\nHe still won."), A_C,
        "Sam starts investing\nin 1929.", "Tim waits for the\n1932 bottom.", ("Sam", "Tim"), (a, b),
        "\\$500 a month each until 1968:",
        [("Sam's terrible start still", A_C), ("beat Tim's perfect one.", A_C)], seed=74, reveal=REVEAL, short=SHORT, payoff_first=PF, iconA="crash", iconB="hourglass")
if "D5" in which:
    A, B = retire(2000, ST, 26), retire(2000, S6, 26); print("D5", round(A[-1]), round(B[-1]))
    simple4.make("REEL_D5_4B" + SUF, SRC_ALL, H("D5", "He retired\nall in stocks.\nIt almost\nran out."), A_C,
        "Stan retires in 2000,\n100% in stocks.", "Max keeps 60% in\nstocks, 40% in bonds.", ("Stan", "Max"), (A[-1], B[-1]),
        "Both start with \\$1M and spend \\$40K a year:",
        [(f"After 26 years Stan has {km(A[-1])}.".replace("$", "\\$"), A_C), (f"Max still has {km(B[-1])}.".replace("$", "\\$"), B_C)], seed=75, reveal=REVEAL, short=SHORT, payoff_first=PF, iconA="record_high", iconB="pie")
