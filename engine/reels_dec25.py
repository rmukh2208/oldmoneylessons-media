"""Dec 25 content run (15s stick, hopeful bed).
AA05: idea-lab Asset Allocation No. 05 (queue/daily/2026-12-24-aa05-glide-path/aa05_data.py), numbers imported as-is; Nora renamed Gwen (WAIT20 uses Nora).
DIV75: $10K in the S&P 500 from Jan 1975 to Dec 2025 (Shiller monthly, via ny21_data), dividends reinvested vs taken as cash, 1975 dollars."""
import sys, chalk
w = sys.argv[1]
if w == "AA05":
    sys.path.insert(0, '/home/claude/repo/oldmoneylessons-media/queue/daily/2026-12-24-aa05-glide-path')
    import aa05_data as A
    print(A.THEO_WINS, A.NS, A.MED_T, A.MED_N); assert (A.THEO_WINS, A.NS, round(A.MED_T, -4), round(A.MED_N, -4)) == (38, 59, 1380000, 1070000)
    chalk.make("final/CHALK_AA05", "Gwen cut her stocks from 80% to 20%.", f"Theo did the reverse: ahead {A.THEO_WINS} of {A.NS} times.", chalk.GOOD,
        "$10K a year for 40 years, after inflation, typical ending since 1928",
        [("Theo", "20% > 80% stocks"), ("Gwen", "80% > 20% stocks")],
        [([A.MED_T, A.MED_N], [chalk.GOOD, chalk.BAD], "Typical ending")],
        [("Gwen held the most stock", chalk.SUN), ("when her balance was smallest.", chalk.SUN)],
        "The average mix hid where the money sat.", lambda x: f"${x/1e6:.2f}M", good_at=1.2e6, seed=1242,
        send="Send this to someone setting up a target-date plan.")
if w == "DIV75":
    from ny21_data import s, idx, cpi
    P, D = s['SP500'], s['Dividend']; a, b = '1975-01-01', '2025-12-01'
    tr = idx[b] / idx[a] * cpi[a] / cpi[b] * 10000; pr = P[b] / P[a] * cpi[a] / cpi[b] * 10000
    sh = 10000 / P[a]; cash = sum(sh * D[m] / 12 * cpi[a] / cpi[m] for m in P.loc[a:b].index[1:])
    print(tr, pr, cash); assert (round(tr, -3), round(pr, -3), round(cash, -3)) == (588000, 152000, 43000)
    chalk.make("final/CHALK_DIV75", "Rae reinvested her dividends from 1975.", f"Her $10K grew to ${tr/1000:.0f}K after inflation.", chalk.GOOD,
        "S&P 500, $10K in Jan 1975, value at end of 2025, in 1975 dollars",
        [("Rae", "reinvested"), ("Don", "took cash")],
        [([tr, pr], [chalk.GOOD, chalk.BAD], "End of 2025")],
        [(f"Don took his as cash: ${pr/1000:.0f}K", chalk.SUN), (f"plus ${cash/1000:.0f}K in checks along the way.", chalk.SUN)],
        "The small checks did most of the growing.", lambda x: f"${x/1000:.0f}K", good_at=300000, seed=1243,
        send="Send this to someone taking dividends as cash.")
