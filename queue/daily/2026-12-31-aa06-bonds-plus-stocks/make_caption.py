"""Caption for Asset Allocation No. 06, Burt (all bonds) vs Opal (20% stocks). Every number from aa06_data."""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aa06_data as D
Kd = lambda v: f"${v / 1000:.1f}K"
P0 = lambda v: f"{abs(v) * 100:.0f}%"
L = D.LOSS; SW = D.SWEEP
# clusters of Burt's losing 10-year starts
starts = [D.Y[a] for a, v in enumerate(D.E['burt', 10]) if v < 1]
runs = []; 
for y in starts:
    if runs and y - runs[-1][1] <= 1: runs[-1][1] = y
    else: runs.append([y, y])
runtxt = ", ".join(f"{a} to {b}" for a, b in runs[:-1]) + f" and {runs[-1][0]} to {runs[-1][1]}"
assert D.NOMINAL[10] == (0, 0) and D.OPAL_ONLY10 == 0 and D.OPAL_AHEAD30 == D.N30
assert all(abs(SW[w][1] - SW[0][1]) < 0.005 for w in (0, .1, .2, .3, .4, .5))
l30 = [D.Y[a] for a, v in enumerate(D.E['burt', 30]) if v < 1]; assert l30 == list(range(l30[0], l30[-1] + 1))
cap = f"""Burt put $10K in bonds in {D.W30}. After inflation, 30 years later it was worth {Kd(D.BURT_W)}. Opal split her $10K into 20% stocks and 80% bonds and had {Kd(D.OPAL_W)} after the same 30 years.

Burt and Opal are made up; the returns are real. Burt holds only 10-year Treasuries. Opal holds 20% S&P 500 stocks and 80% Treasuries, reset every year. Every amount is after inflation, with no fees or taxes.

Across every 10-year stretch from 1928 to 2025, bonds alone lost buying power in {L['burt', 10]} of {D.N10}. The 20% stock mix lost in {L['opal', 10]}, and each of those was a losing stretch for bonds alone too. Held 30 years: {L['burt', 30]} of {D.N30} for bonds alone (all starting {l30[0]} to {l30[-1]}, one long era), {L['opal', 30]} for the mix. Both had the same worst single year: {D.WORSTYR['burt'][1]}, down about {P0(D.WORSTYR['burt'][0])} after inflation.

Why it matters: how safe a mix looks depends on which risk you count. Before inflation, no 10-year stretch of bonds alone lost money. After inflation, the losing ones started {runtxt}. Adding stocks didn't make the worst single year deeper until past half in stocks: about {P0(SW[0][1])} up to 50%, {P0(SW[.6][1])} at 60%, {P0(SW[1.0][1])} at all stocks ({SW[1.0][2]}). And the 20% mix still lost in more 10-year stretches than a 60/40 ({SW[.6][0]}) or all stocks ({SW[1.0][0]}).

Send this to someone who thinks bonds never lose.

⌛ Old Money Lessons: market history, one chart a day.
Educational only, not financial advice. Past returns don't guarantee future results.
Notes: lump sum, year-end values, U.S. only. The stretches overlap, so they are not independent tests. {D.W30} was the worst 30-year start for bonds alone; Opal's worst was {D.OPAL_WORST30_Y} ({Kd(D.OPAL_WORST30)}). With 3-month T-bills in place of Treasuries: {D.TBILL[10][0]} vs {D.TBILL[10][1]} losing 10-year stretches, {D.TBILL[30][0]} vs {D.TBILL[30][1]} at 30 years.
Source: Damodaran (NYU Stern) annual returns 1928 to 2025, 10-year Treasuries, S&P 500 with dividends, CPI.

#assetallocation #bondinvesting #investinghistory"""
assert "–" not in cap and "—" not in cap
assert not re.search(r"\d-\d", cap)
assert len(cap) <= 2200, len(cap)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'caption.txt'), 'w').write(cap)
print(len(cap)); print(cap)
