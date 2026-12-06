"""Asset allocation research, 1928-2025, real returns, annual rebalance."""
import re, statistics as st
grab=lambda f,n:[float(x) for x in re.search(rf"^{n} = \[(.*?)\]",open(f).read(),re.M|re.S).group(1).split(",")]
S=grab('build3.py','R'); B=grab('final.py','TBD'); T=grab('final.py','TB'); I=grab('research.py','INF')
N=len(S); assert N==len(B)==len(T)==len(I)==98
real=lambda nom:[(1+n/100)/(1+i/100)-1 for n,i in zip(nom,I)]
RS,RB,RT=real(S),real(B),real(T)
def series(ws):
    return [ws*s+(1-ws)*b for s,b in zip(RS,RB)]
def stats(r):
    v=[1.0]
    for x in r: v.append(v[-1]*(1+x))
    cagr=v[-1]**(1/len(r))-1
    pk=v[0]; mdd=0; 
    for x in v: pk=max(pk,x); mdd=min(mdd,x/pk-1)
    worst=min(r); wy=1928+r.index(worst)
    neg=sum(x<0 for x in r)
    roll10=[ (v[k+10]/v[k])**0.1-1 for k in range(len(r)-9)]
    neg10=sum(x<0 for x in roll10)
    sd=st.pstdev(r)
    return dict(cagr=cagr,end=v[-1],worst=worst,wy=wy,mdd=mdd,neg=neg,neg10=neg10,n10=len(roll10),sd=sd,worst10=min(roll10))
if __name__=="__main__":
    for w in [0,.1,.2,.3,.4,.5,.6,.7,.8,.9,1]:
        s=stats(series(w))
        print(f"{int(w*100):>3}% stk: real CAGR {s['cagr']*100:5.2f}%  $1->{s['end']:8.1f}  worst yr {s['worst']*100:6.1f}% ({s['wy']})  max DD {s['mdd']*100:6.1f}%  down yrs {s['neg']:2d}  neg 10y {s['neg10']}/{s['n10']}  worst10 {s['worst10']*100:5.2f}%  sd {s['sd']*100:4.1f}")
    s=stats(RT); print(f"T-bills: real CAGR {s['cagr']*100:.2f}% worst {s['worst']*100:.1f}% mdd {s['mdd']*100:.1f}% neg10 {s['neg10']}/{s['n10']}")
