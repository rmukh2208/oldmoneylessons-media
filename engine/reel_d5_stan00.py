import simple
exec(open('common_d.py').read())
S = 2000; N = 26
A, B = retire(S, ST, N), retire(S, S6, N); X = list(range(S - 1, S + N))
cnt = {nm: sum(runout(retire(s, m, 30)) is not None for s in range(1928, 1996)) for nm, m in (("st", ST), ("s6", S6))}
print(dict(stan=round(A[-1]), max=round(B[-1]), low_stan=round(min(A)), cnt=cnt))
simple.make("REEL_D5_STAN00", "Stan retired in 2000, all in\nstocks. Max kept 40% in bonds.", "Both start with \\$1M and spend \\$40K a year.",
    f"Inflation adjusted. \\$40K a year, raised with inflation. Stan: S&P 500. Max: 60% S&P 500, 40% 10-year Treasuries. Since 1928, the all stock retiree ran out within 30 years in {cnt['st']} of 68 start years. The 60/40 one did in {cnt['s6']}. Past returns don't guarantee future results.",
    SRC_ALL, X, A, B, 1e6, ("Stan", "Max"), ([2000, 2005, 2010, 2015, 2020, 2025], ["2000", "2005", "2010", "2015", "2020", "2025"]),
    f"Stan's all stock plan is down to\n{km(A[-1])}. Max still has {km(B[-1])}.".replace("$", "\\$"), seed=45, put_label="start", hook_word="STARTS WITH")
