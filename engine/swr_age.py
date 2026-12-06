"""SWR by retirement age (plan to age 95). Real returns, annual rebalance, S&P 500 + 10y Treasuries, no fees/taxes."""
import statistics as st
from fire_research import max_swr, N
AGES=[35,40,45,50,55,60,65]
def table(mix):
    rows=[]
    for age in AGES:
        yrs=95-age
        sw=[(1928+a,x) for a in range(N) if (x:=max_swr(a,yrs,mix)) is not None]
        vals=[x for _,x in sw]; worst=min(sw,key=lambda t:t[1])
        ok4=sum(x>=0.04 for x in vals)
        rows.append(dict(age=age,yrs=yrs,n=len(vals),worst=worst[1],worst_year=worst[0],median=st.median(vals),ok4=ok4,
                         p10=sorted(vals)[len(vals)//10]))
    return rows
if __name__=="__main__":
    print("N years",N, "first", 1928, "last", 1928+N-1)
    for mix in (0.6,0.75,1.0):
        print(f"--- {int(mix*100)}% stocks")
        for r in table(mix):
            print(f"age {r['age']} ({r['yrs']}y): worst {r['worst']:.2%} ({r['worst_year']}), p10 {r['p10']:.2%}, median {r['median']:.2%}, 4% lasted {r['ok4']}/{r['n']}")
    # $ per $1M at worst case, 75/25
    for r in table(0.75): print(r['age'], round(r['worst']*1e6,-2), "per $1M; needed for $40k:", round(40000/r['worst'],-3))
