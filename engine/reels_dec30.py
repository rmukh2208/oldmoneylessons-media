"""Dec 30 content run (15s stick, headline lines 7 words or fewer, one number each).
DOT20: DOT09 reworked onto the 2020 crash (Ops: S4 PANIC already covered 2008/09). $10K in the S&P 500 in Feb 2020 (Shiller monthly via ny21_data, after inflation).
  Jo holds. Dot sells at the Mar 2020 monthly low, holds 3-month T-bills (FRED TB3MS), buys back the month stocks regain her Feb 2020 level after inflation.
PAUSE00: $500 a month (today's dollars) into the S&P 500 from Jan 2000 to Dec 2025. Cleo buys every month. Vern stops buying while stocks are 20%+ below
  their prior after-inflation high, parks those $500s in T-bills, and puts the pile in once stocks regain that high."""
import sys, chalk
import pandas as pd
from ny21_data import real, cpi
tb = pd.read_csv('/tmp/dl2/tb3.csv', parse_dates=['observation_date']).set_index('observation_date')['TB3MS']
z = '2025-12-01'
def tbill(v, a, b):
    ms = pd.date_range(a, b, freq='MS')
    for d0, d1 in zip(ms[:-1], ms[1:]): v *= (1 + tb[d0] / 1200) * cpi[d0] / cpi[d1]
    return v
fk = lambda x: f"${x/1000:.1f}K"
w = sys.argv[1]
if w == "DOT20":
    a = '2020-02-01'; s = real.loc['2020-02':'2020-06'].idxmin(); low = 1e4 * real[s] / real[a]
    back = real.loc[s:][real.loc[s:] >= real[a]].index[0]; dot = tbill(low, s, back) * real[z] / real[back]; jo = 1e4 * real[z] / real[a]
    out_m = (back.year - s.year) * 12 + back.month - s.month
    print(s.date(), low, back.date(), out_m, dot, jo)
    assert (str(s.date()), str(back.date()), out_m, round(dot, -2), round(jo, -2)) == ('2020-03-01', '2020-08-01', 5, 14100, 18200)
    chalk.make("final/CHALK_DOT20", f"Dot sold in the COVID crash: {fk(dot)}.", f"Jo held on: {fk(jo)}.", chalk.GOOD,
        "$10K each in Feb 2020, S&P 500 with dividends, after inflation, end of 2025",
        [("Jo", "held on"), ("Dot", "sold, came back")],
        [([jo, dot], [chalk.GOOD, chalk.BAD], "End of 2025")],
        [(f"Dot was out for only {out_m} months.", chalk.SUN), ("She bought back once stocks were even.", chalk.SUN)],
        f"Five months out cost her {round((1 - dot / jo) * 100)}%.", fk, good_at=16000, seed=1253,
        send="Send this to someone thinking of selling.")
if w == "PAUSE00":
    ms = real.loc['2000-01-01':z].index; uC = uV = cash = 0.0; peak = 0.0; paused = False; pm = 0
    for i, m in enumerate(ms):
        if i: cash *= (1 + tb[ms[i-1]] / 1200) * cpi[ms[i-1]] / cpi[m]
        if not paused: peak = max(peak, real[m])
        uC += 500 / real[m]
        if not paused and real[m] <= 0.8 * peak: paused = True
        if paused and real[m] >= peak: paused = False; uV += cash / real[m]; cash = 0.0; peak = real[m]
        if paused: cash += 500; pm += 1
        else: uV += 500 / real[m]
    cleo, vern = uC * real[z], uV * real[z] + cash; put = 500 * len(ms)
    print(cleo, vern, pm, put, cash); assert (round(cleo, -3), round(vern, -3), pm, put, cash) == (570000, 444000, 167, 156000, 0.0)
    fK = lambda x: f"${x/1000:.0f}K"
    chalk.make("final/CHALK_PAUSE00", f"Vern paused buying in downturns: {fK(vern)}.", f"Cleo kept buying: {fK(cleo)}.", chalk.GOOD,
        "$500 a month each from 2000, S&P 500, after inflation, end of 2025",
        [("Cleo", "kept buying"), ("Vern", "paused in drops")],
        [([cleo, vern], [chalk.GOOD, chalk.BAD], "End of 2025")],
        [(f"Both put in {fK(put)}. Vern skipped", chalk.SUN), (f"{pm} months of buying, about 14 years.", chalk.SUN)],
        "The cheap months did the heavy lifting.", fK, good_at=500000, seed=1254,
        send="Send this to someone who stops investing in a slump.")
