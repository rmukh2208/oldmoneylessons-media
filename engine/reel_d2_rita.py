import simple
exec(open('common_d.py').read())
S = 1973; N = 30
A, B = retire(S, TB, N), retire(S, S6, N); X = list(range(S - 1, S + N))
cnt = {nm: sum(runout(retire(s, m, 30)) is not None for s in range(1928, 1996)) for nm, m in (("tb", TB), ("s6", S6))}
ro = runout(A); print(dict(rita_out_year=S + ro - 1, max_end=round(B[-1]), cnt=cnt))
simple.make("REEL_D2_RITA", "Rita retired in 1973 with safe\nT-bills. Max kept 60% in stocks.", "Both start with \\$1M and spend \\$40K a year.",
    f"Inflation adjusted. \\$40K a year, raised with inflation. Rita: 3-month T-bills. Max: 60% S&P 500, 40% 10-year Treasuries. Since 1928, the all T-bill retiree ran out within 30 years in {cnt['tb']} of 68 start years. The 60/40 one did in {cnt['s6']}. Past returns don't guarantee future results.",
    SRC_ALL, X, A, B, 1e6, ("Rita", "Max"), ([1975, 1985, 1995, 2005], ["1975", "1985", "1995", "2005"]),
    f"Rita's safe plan ran out in {S + ro - 1}.\nMax still had {km(B[-1])}.", seed=42, put_label="start", hook_word="STARTS WITH")
