import sys, csv, statistics as st, chart15
from chart15 import *
exec(open('common_d.py').read())
w = sys.argv[1:]
if "MORT" in w:
    m = [(r["observation_date"], float(r["MORTGAGE30US"])) for r in csv.DictReader(open('/tmp/dl3/m.csv')) if r["MORTGAGE30US"] not in (".", "")]
    now = m[-1][1]; yrs = sorted({int(d[:4]) for d, _ in m}); ann = [st.mean([v for d, v in m if int(d[:4]) == y]) for y in yrs]
    h00 = sum(v > now for d, v in m if d >= "2000") / sum(1 for d, _ in m if d >= "2000") * 100
    print("MORT", now, st.median([v for _, v in m]), round(h00, 1))
    chart15.make("REEL_MORT15", "Freddie Mac 30-year fixed rate via FRED", f"{now:.2f}%", GOLD,
        "This is the median\nmortgage rate since 1971.", f"But it's higher than {100 - round(h00)}% of\nweeks since 2000.",
        [("Normal for history.", INK), ("High for anyone who bought after 2000.", GOLD)],
        line_chart(yrs, [(ann, GOLD, "")], yfmt=lambda v: f"{v:.0f}%"), mode="number_first", seed=101)
if "TBILL" in w:
    v = 10000.0; xs = [1927]; vals = [v]
    for y in range(1928, 2026): v *= 1 + RT[yi[y]]; xs.append(y); vals.append(v)
    below = sum(x < 10000 for x in vals[1:]); print("TBILL", round(v), below)
    chart15.make("REEL_TBILL15", "Damodaran (NYU Stern) 3-month T-bill returns; BLS CPI", f"\\${v:,.0f}", BLUE,
        "\\$10K in 3-month T-bills\nfor 98 years, after inflation.", f"Below where it started in\n{below} of those years.",
        [("Safe from crashes.", INK), ("Not safe from inflation.", GOLD)],
        line_chart(xs, [(vals, BLUE, "")], yfmt=lambda u: f"\\${u / 1000:.0f}K"), mode="line_moving", seed=102)
if "INTL" in w:
    exec(open('intl_data.py').read())
    a = b = 1.0; xs = [1969]; A = [a]; B = [b]
    for i, (s, e) in enumerate(zip(SP, EAFE)): a *= 1 + s / 100; b *= 1 + e / 100; xs.append(1970 + i); A.append(a); B.append(b)
    print("INTL", round(a), round(b))
    chart15.make("REEL_INTL15", "Novel Investor annual returns: S&P 500, MSCI EAFE, with dividends", f"\\${a:.0f} vs \\${b:.0f}", GOLD,
        "\\$1 in U.S. vs international\nstocks in 1970, by 2025.", "International was ahead in 31\nof the first 41 years.",
        [("U.S. (gold) has led since 2011.", GOLD), ("The leader can switch for decades.", INK)],
        line_chart(xs, [(A, GOLD, "S&P 500"), (B, BLUE, "Intl")], yfmt=lambda u: f"\\${u:.0f}", logy=True), mode="number_first", seed=103, big_size=104)
if "SWR" in w:
    import swr_age
    rows = swr_age.table(0.75); ages = [r['age'] for r in rows]; fail = [100 * (r['n'] - r['ok4']) / r['n'] for r in rows]
    print("SWR", [round(x, 1) for x in fail])
    ax_cats = [str(a) for a in ages]
    chart15.make("REEL_SWR15", "Damodaran (NYU Stern) S&P 500 and 10-year Treasury returns; BLS CPI", "1 in 5", GOLD,
        "Retire before 50 and the 4%\nrule ran out about 1 in 5 times.", "Share of start years since 1928\nwhere 4% ran out, by retirement age:",
        [("Historically, early retirees", INK), ("needed a lower rate to last.", GOLD)],
        bar_chart(ax_cats, fail, [GOLD if a <= 50 else BLUE for a in ages], lambda v: f"{v:.0f}%"), mode="number_first", seed=104)
if "RECOV" in w:
    cats = ["1916", "1929", "1937", "1973", "2000"]; vals = [7.8, 7.2, 8.2, 12.0, 12.8]
    chart15.make("REEL_RECOV15", "Shiller S&P 500 monthly data, dividends reinvested, CPI adjusted", "7 years", GOLD,
        "That's how long the 1929 crash\ntook to recover, after inflation.", "Years from peak to new high, by crash:",
        [("The scariest crash wasn't", INK), ("the slowest recovery.", GOLD)],
        bar_chart(cats, vals, [BLUE, GOLD, BLUE, BLUE, BLUE], lambda v: f"{v:.0f}y"), mode="number_first", seed=105)
if "HOLD" in w:
    ns = [1, 5, 10, 15, 20]; pct = []
    for n in ns:
        c = t = 0
        for s in range(1928, 2026 - n + 1):
            v = 1.0
            for y in range(s, s + n): v *= 1 + RS[yi[y]]
            t += 1; c += v < 1
        pct.append(100 * c / t)
    print("HOLD", [round(p, 1) for p in pct], t)
    chart15.make("REEL_HOLD15", "Damodaran (NYU Stern) S&P 500 returns with dividends; BLS CPI", "0 of 79", GOLD,
        "20-year stretches since 1928 where\nU.S. stocks lost money after inflation.", "How often stocks lost money,\nby years held:",
        [("The longer the hold,", INK), ("the rarer the loss.", GOLD)],
        bar_chart([f"{n}y" for n in ns], pct, [BLUE, BLUE, BLUE, BLUE, GOLD], lambda v: f"{v:.0f}%"), mode="number_first", seed=106)
if "INFL" in w:
    ys = [1970, 1980, 1990, 2000, 2010, 2020]; vals = []
    for s in ys:
        c = 1.0
        for y in range(s, 2026): c *= 1 + INF[yi[y]] / 100
        vals.append(100 / c)
    print("INFL", [round(v, 1) for v in vals])
    chart15.make("REEL_INFL15", "BLS CPI via Damodaran (NYU Stern)", f"\\${vals[0]:.2f}", GOLD,
        "What \\$100 from 1970\nbuys at 2025 prices.", "\\$100 of cash from each year,\nin 2025 dollars:",
        [("Cash held since 2000", INK), (f"lost {100 - vals[3]:.0f}% of its buying power.", GOLD)],
        bar_chart([str(y) for y in ys], vals, [GOLD] + [BLUE] * 5, lambda v: f"\\${v:.0f}"), mode="number_first", seed=107)
