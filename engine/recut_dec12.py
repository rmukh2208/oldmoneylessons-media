"""Evening re-cut Dec 12: RECOV with bars moving from frame 1 + on-screen send prompt; TF06 chalk + send prompt. Same data and claims."""
import sys
w = sys.argv[1]
if w == "RECOV":
    import chart15
    from chart15 import bar_chart
    from reelkit import GOLD, INK
    BLUE = "#8FB8FF"
    cats = ["1916", "1929", "1937", "1973", "2000"]; vals = [7.8, 7.2, 8.2, 12.0, 12.8]
    chart15.make("REEL_RECOV15_pf", "Shiller S&P 500 monthly data, dividends reinvested, CPI adjusted", "7 years", GOLD,
        "That's how long the 1929 crash\ntook to recover, after inflation.", "Years from peak to new high, by crash:",
        [("The scariest crash wasn't", INK), ("the slowest recovery.", GOLD)],
        bar_chart(cats, vals, [BLUE, GOLD, BLUE, BLUE, BLUE], lambda v: f"{v:.0f}y"), mode="line_moving", seed=105,
        send="Send this to someone who's scared of the next crash.")
if w == "TF06":
    import re
    src = open('chalk_dec10.py').read()
    src = src.replace('good_at=50, seed=210, scale=3.6)', 'good_at=50, seed=210, scale=3.6, send="Send this to someone who never checks their 401(k) mix.")').replace('"final/CHALK_TF06"', '"final/CHALK_TF06_send"')
    sys.argv = ["x", "TF06"]; exec(compile(src, "chalk_dec10", "exec"))
