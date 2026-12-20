"""Dec 20 evening re-cut: FIRE03 (Cara cash cushion vs Nate) and D3 (Goldie gold 1980 vs Stan stocks) as 15s stick chalk, hopeful bed.
FIRE03 numbers from fire03_research.py exactly as build_fire03.py; D3 from Damodaran via common_d (RG, RS), 1980 to 2025 real."""
import sys, statistics as st, chalk
w = sys.argv[1]
if w == "FIRE03":
    exec(open('/home/claude/v2/fire03_research.py').read().split('if __name__')[0])
    starts, P, C = results(40)
    medP = st.median(P[s][-1] for s in starts); medC = st.median(C[s][-1] for s in starts)
    outP = sum(1 for s in starts if ro(P[s])); outC = sum(1 for s in starts if ro(C[s]))
    print(medC, medP, outC, outP, len(starts)); assert (round(medC / 1e6, 2) if medC > 100 else round(medC, 2)) in (1.02,) and (outC, outP, len(starts)) == (12, 9, 59)
    sc = 1e6 if medC < 100 else 1.0
    chalk.make("final/CHALK_FIRE03", "Cara kept 2 years of spending in cash.", f"She ended with less: ${medC*sc/1e6:.2f}M vs Nate's ${medP*sc/1e6:.2f}M.", chalk.BAD,
        "$1M, $40K a year plus inflation, typical of 59 forty-year retirements",
        [("Nate", "all in 60/40"), ("Cara", "2-year cash cushion")],
        [([medP * sc, medC * sc], [chalk.GOOD, chalk.BAD], "Typical left")],
        [(f"Cara also ran out more often:", chalk.BAD), (f"{outC} times vs Nate's {outP}.", chalk.BAD)],
        "The cushion felt safe. It cost her.", lambda x: f"${x/1e6:.2f}M", good_at=1.2e6, seed=1220,
        send="Send this to someone planning a big cash cushion.")
if w == "D3":
    from common_d import *
    g = s = 10000.0
    for y in range(1980, 2026): g *= 1 + RG[yi[y]]; s *= 1 + RS[yi[y]]
    print(round(g), round(s)); assert (round(g, -3), round(s, -3)) == (20000, 454000)
    chalk.make("final/CHALK_D3", "Goldie bought $10K of gold in 1980.", f"Stan bought stocks. Now: ${s/1000:.0f}K vs her ${g/1000:.0f}K.", chalk.GOOD,
        "After inflation, in 1980 dollars, dividends reinvested",
        [("Stan", "S&P 500"), ("Goldie", "gold")],
        [([s, g], [chalk.GOOD, chalk.BAD], "By 2025")],
        [("Goldie waited 31 years just to", chalk.BAD), ("get back to $10K.", chalk.BAD)],
        f"Same start, same amount. Stan has {s/g:.0f}x more.", lambda x: f"${x/1000:.0f}K", good_at=100000, seed=1221,
        send="Send this to the friend buying gold at record highs.")
