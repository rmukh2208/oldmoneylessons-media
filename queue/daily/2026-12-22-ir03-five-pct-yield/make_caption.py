"""Caption for IR03, every number from ir03_data."""
import os, calendar, ir03_data as D
n, l = D.NED, D.LOU
mon = lambda m: f"{calendar.month_name[int(m[5:])]} {m[:4]}"
l46 = sorted({r[0][:4] for r in D.ROWS if 4.0 <= r[1] < 6.0 and r[3] <= 0})
def runs(ys):
    ys = [int(y) for y in ys]; out = []; s = p = ys[0]
    for y in ys[1:]:
        if y != p + 1: out.append((s, p)); s = y
        p = y
    out.append((s, p)); return " and ".join(f"{a} to {b}" if a != b else f"{a}" for a, b in out)
s1, s2 = D.SENS[(4.75, 5.25)], D.SENS[(4.0, 6.0)]
td = D.TODAY_DATE; tdm = f"{calendar.month_abbr[int(td[5:7])]} {int(td[8:])}"
cap = f"""Ned and Lou both bought 10-year Treasuries paying {n[1]:.2f}%. Only Lou beat inflation.

The 10-year yield is back near 5% ({D.TODAY_Y:.2f}% on {tdm}). Ned bought in {mon(n[0])}. Prices rose {n[2]:.1f}% a year over the next 10 years, so his yield trailed inflation by about {abs(n[3]):.1f} points a year. With the interest reinvested, his $10,000 ended up buying what ${D.real_with_interest(n):,.0f} did in {n[0][:4]}. Lou bought in {mon(l[0])} at the same {l[1]:.2f}%. Inflation ran {l[2]:.1f}% a year, and his $10,000 grew to ${D.real_with_interest(l):,.0f} in {l[0][:4]} dollars.

Since {mon(D.FIRST)}, the 10-year yield averaged {D.LO:g}% to {D.HI:g}% in {D.NB} months. In {D.BEAT} of them, the yield beat the next 10 years of inflation, by up to {D.BEST[3]:.1f} points a year. All {D.LOST} that lost were bought {D.LOSE_Y0} to {D.LOSE_Y1} as inflation climbed, trailing by up to {abs(D.WORST[3]):.1f}. The months cluster in about five stretches of history, so it's a few decades of evidence, not {D.NB} separate tests.

5% wasn't special: across every month at any yield, {D.ALL_SHARE}% beat the inflation that followed, about the same as this group's {round(100*D.BEAT/D.NB)}%. A {D.TODAY_Y:.2f}% bond beats inflation only if prices rise less than about that a year for 10 years. TIPS (inflation-protected Treasuries) adjust their principal with CPI, but their fixed rate is usually lower, so in a low-inflation decade like Lou's a regular Treasury can come out ahead.

Which would you rather lock in: a fixed rate, or a smaller rate plus inflation?

\u231b Old Money Lessons: market history, one chart a day.
Educational only, not financial advice. Past returns don't guarantee future results.
Notes: yield = monthly average 10-year constant-maturity yield (approximates a bond bought that month); inflation = CPI-U, not seasonally adjusted, per year over 10 years; points = yield minus inflation; purchases {mon(D.FIRST)} to {mon(D.LAST)}. Dollars assume interest reinvested at the purchase yield, before taxes. Other ranges: at 4.75% to 5.25%, {s1[1]} of {s1[0]} months beat inflation; at 4% to 6%, {s2[1]} of {s2[0]} (losers bought {runs(l46)}). Of all same-yield pairs, Ned and Lou sit closest to their group's median. Illustrations; real data.
Source: FRED (St. Louis Fed) GS10 and DGS10, BLS CPI-U via FRED.

#interestrates #bonds #treasury #inflation #investing #personalfinance #moneylessons"""
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'caption.txt'), 'w').write(cap)
print(cap); print(len(cap))
import re; assert not re.search('[\u2013\u2014]', cap) and not re.search(r'\d-\d', cap)
