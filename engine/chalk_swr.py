import chalk, swr_age
rows = swr_age.table(0.75); ages = [r['age'] for r in rows]; fail = [100 * (r['n'] - r['ok4']) / r['n'] for r in rows]
print("SWR chalk", [round(x, 1) for x in fail])
cols = [chalk.BAD if v > 10 else chalk.GOOD for v in fail]
chalk.make("final/CHALK_SWR", "Retire before 50 and the 4% rule", "ran out about 1 in 5 times.", chalk.BAD,
    "Share of start years since 1928 where 4% ran out, by retirement age",
    [(str(a), "") for a in ages], [(fail, cols, "")],
    [("At 60 or 65: about 6%.", chalk.GOOD), ("At 50 or younger: about 1 in 5.", chalk.BAD)],
    "Longer retirements needed lower rates.", lambda v: f"{v:.0f}%", good_at=10, lower_better=True, seed=112)
