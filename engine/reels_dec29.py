"""Dec 29 content run (15s stick, one headline line per person).
FIRE06B: idea-lab FIRE No. 06 (queue/daily/2026-12-28-fire06-guardrails/fire06_data.py), numbers imported as-is (Mona two-way guardrails from $50K vs Ezra fixed $40K, 59 forty-year retirements 1928 to 1986).
DOT09: $10K in the S&P 500 in Jan 2008 (Shiller monthly via ny21_data, after inflation). Jo holds. Dot sells in Mar 2009, holds 3-month T-bills (FRED TB3MS), buys back the month stocks regain her Jan 2008 level after inflation."""
import sys, chalk
import pandas as pd
w = sys.argv[1]
fm = lambda x: f"${x/1e6:.2f}M"
if w == "FIRE06B":
    sys.path.insert(0, '/home/claude/repo/oldmoneylessons-media/queue/daily/2026-12-28-fire06-guardrails')
    import fire06_data as F
    m, e = F.MED_TOT_M * 1e6 if F.MED_TOT_M < 100 else F.MED_TOT_M, F.MED_TOT_E * 1e6 if F.MED_TOT_E < 100 else F.MED_TOT_E
    print(m, e, F.EZRA_OUT, F.MONA_OUT, F.NS, F.MORE); assert (round(m, -4), round(e, -4), F.EZRA_OUT, F.MONA_OUT, F.NS, F.MORE) == (1860000, 1600000, 9, 0, 59, 47)
    chalk.make("final/CHALK_FIRE06B", f"Mona spent with guardrails: {fm(m)}.", f"Ezra spent a fixed $40K: {fm(e)}.", chalk.BAD,
        "$1M each, 60/40, typical total spent over 40 years, after inflation",
        [("Mona", "guardrails"), ("Ezra", "fixed $40K")],
        [([m, e], [chalk.GOOD, chalk.BAD], "Typical total spent")],
        [(f"Ezra ran out in {F.EZRA_OUT} of {F.NS} retirements.", chalk.SUN), ("Mona never did, but had lean years.", chalk.SUN)],
        "Flexing both ways let her spend more.", fm, good_at=1.7e6, seed=1251,
        send="Send this to someone who swears by the 4% rule.")
if w == "DOT09":
    from ny21_data import real, cpi
    tb = pd.read_csv('/tmp/dl2/tb3.csv', parse_dates=['observation_date']).set_index('observation_date')['TB3MS']
    a, s, z = '2008-01-01', '2009-03-01', '2025-12-01'
    low = 1e4 * real[s] / real[a]; after = real.loc[s:]; back = after[after >= real[a]].index[0]
    v = low; ms = pd.date_range(s, back, freq='MS')
    for d0, d1 in zip(ms[:-1], ms[1:]): v *= (1 + tb[d0] / 1200) * cpi[d0] / cpi[d1]
    dot = v * real[z] / real[back]; jo = 1e4 * real[z] / real[a]
    print(low, back.date(), dot, jo); assert (round(low, -2), str(back.date()), round(dot, -2), round(jo, -2)) == (5600, '2012-03-01', 23300, 45400)
    fk = lambda x: f"${x/1000:.1f}K"
    chalk.make("final/CHALK_DOT09", f"Dot sold in the 2009 crash: {fk(dot)} by 2025.", f"Jo held on: {fk(jo)} by 2025.", chalk.GOOD,
        "$10K each in Jan 2008, S&P 500 with dividends, after inflation",
        [("Jo", "held on"), ("Dot", "sold, came back")],
        [([jo, dot], [chalk.GOOD, chalk.BAD], "End of 2025")],
        [("Dot waited until stocks got back", chalk.SUN), ("to her buy price, 3 years after selling.", chalk.SUN)],
        "Waiting to feel safe cost her about half.", fk, good_at=30000, seed=1252,
        send="Send this to someone thinking of selling.")
