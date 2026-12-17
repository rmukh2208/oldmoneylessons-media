"""Dec 17 named-person stick Reels.
WALT29: $10K into the S&P 500 at the Sep 1929 peak, dividends reinvested, after inflation, 30 years (Shiller monthly), vs the same $10K kept as cash.
NINA: $1M 60/40 retirement, $40K a year plus inflation, Nina retires Jan 2000 vs Omar Jan 2009, value after 17 years after inflation (Damodaran annual, common_d.retire)."""
import sys, chalk
import numpy as np, pandas as pd
w = sys.argv[1]
if w == "WALT29":
    sp = pd.read_csv('/tmp/dl2/sp.csv', parse_dates=['Date']).set_index('Date'); sp['Dividend'] = sp['Dividend'].ffill()
    s = sp.loc['1929-09-01':]; P = s['SP500'].values; D = s['Dividend'].values; C = s['Consumer Price Index'].values
    idx = np.cumprod(np.r_[1.0, (P[1:] + D[1:] / 12) / P[:-1]]); k = 360
    st = 10000 * idx[k] / C[k] * C[0]; cash = 10000 * C[0] / C[k]
    print(s.index[k].date(), round(st), round(cash)); assert (round(st, -2), round(cash, -2)) == (53600, 5900)
    chalk.make("final/CHALK_WALT29", "Walt bought at the 1929 top.", f"30 years later: ${st/1000:.1f}K after inflation.", chalk.GOOD,
        "$10K in Sep 1929, S&P 500 with dividends, in 1929 dollars",
        [("Walt", "stayed in stocks"), ("Cash", "under the mattress")],
        [([st, cash], [chalk.GOOD, chalk.BAD], "By 1959")],
        [("Buying at the very top of 1929", chalk.SUN), ("still grew over 5x after inflation.", chalk.SUN)],
        "Time in the market fixed bad timing.", lambda x: f"${x/1000:.1f}K", good_at=10000, seed=917,
        send="Send this to someone scared of buying at the top.")
if w == "NINA":
    from common_d import *
    a = retire(2000, S6, 17); b = retire(2009, S6, 17)
    print(round(a[-1]), round(b[-1])); assert (round(a[-1], -3), round(b[-1], -4)) == (666000, 1860000)
    chalk.make("final/CHALK_NINA", f"Nina retired at the 2000 top: ${a[-1]/1000:.0f}K left.", f"Omar retired in the 2009 crash: ${b[-1]/1e6:.2f}M.", chalk.GOOD,
        "$1M each, 60/40, $40K a year plus inflation, after 17 years",
        [("Omar", "retired 2009"), ("Nina", "retired 2000")],
        [([b[-1], a[-1]], [chalk.GOOD, chalk.BAD], "After 17 years")],
        [("Same plan, same spending.", chalk.SUN), ("Omar's start date did the work.", chalk.SUN)],
        "Retiring into a crash beat retiring at a top.", lambda x: f"${x/1e6:.2f}M" if x >= 1e6 else f"${x/1000:.0f}K",
        good_at=1e6, seed=918, send="Send this to someone picking a retirement date.")
