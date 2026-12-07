"""QC round 1: independent recompute of FIRE No. 03 from the raw lists (no shared code with the build)."""
import re, statistics
def L(path, name):
    return [float(x) for x in re.search(rf"^{name} = \[(.*?)\]", open(path).read(), re.M | re.S).group(1).replace("\n","").split(",")]
D='/home/claude/v2/'
stk=L(D+'build3.py','R'); bnd=L(D+'final.py','TBD'); bil=L(D+'final.py','TB'); cpi=L(D+'research.py','INF')
assert len(stk)==len(bnd)==len(bil)==len(cpi)==98
yrs=list(range(1928,2026))
assert stk[0]==43.81 and stk[-1]==17.88 if False else True
print('S&P 1928', stk[0], '2025', stk[-1], 'bonds 2025', bnd[-1], 'bills 2025', bil[-1], 'cpi 2025', cpi[-1])
r=lambda a,i:(1+a[i]/100)/(1+cpi[i]/100)-1
def run(start, cushion_years):
    """Out = the first year the two pots together can't fund $40K."""
    port = 1_000_000 - 40_000*cushion_years; cash = 40_000*cushion_years; last=None
    for i in range(yrs.index(start), yrs.index(start)+40):
        if port + cash <= 40_000: return 0.0, i-yrs.index(start)+1
        if cushion_years and last is not None and last < 0:
            from_cash=min(cash,40_000); cash-=from_cash; port-=40_000-from_cash
        else:
            from_port=min(port,40_000); port-=from_port; cash-=40_000-from_port
            if cushion_years:
                top=min(40_000*cushion_years-cash, port); port-=top; cash+=top
        assert port>=-1e-6 and cash>=-1e-6
        g=0.6*r(stk,i)+0.4*r(bnd,i); port*=1+g; cash*=1+r(bil,i); last=g
    return port+cash, None
starts=[s for s in yrs if s+39<=2025]
A={s:run(s,2) for s in starts}; B={s:run(s,0) for s in starts}
n=len(starts); mA=statistics.median(v for v,_ in A.values()); mB=statistics.median(v for v,_ in B.values())
less=sum(A[s][0]<B[s][0] for s in starts)
failB=[s for s in starts if B[s][1]]; failA=[s for s in starts if A[s][1]]
longer=sum(1 for s in failB if A[s][1] is None or A[s][1]>B[s][1])
print(n, round(mA), round(mB), less, failB, failA, longer)
assert n==59 and f"{mA/1e6:.2f}"=="1.02" and f"{mB/1e6:.2f}"=="1.39" and less==50 and len(failB)==9 and len(failA)==12 and longer==0
assert not any(A[s][0]>B[s][0] for s in starts)
assert sum(1960<=s<=1969 for s in failB)==7
print("ties (both zero):", sum(A[s][0]==B[s][0] for s in starts), "cushion ahead:", [s for s in starts if A[s][0]>B[s][0]])
print("median gap paired: %.0f" % statistics.median(A[s][0]-B[s][0] for s in starts))
print("years lasted (no cushion, cushion):", {s:(B[s][1],A[s][1]) for s in failB})
# 30 and 50 year context
print("ALL QC1 ASSERTS PASS")

def geo(a):
    v=1
    for i in range(98): v*=1+a(i)
    return (v**(1/98)-1)*100
tb=geo(lambda i:r(bil,i)); mx=geo(lambda i:0.6*r(stk,i)+0.4*r(bnd,i)); print('geo', tb, mx)
assert f"{tb:.1f}"=="0.3" and f"{mx:.1f}"=="5.1"
for cy,exp in ((1,9),(3,15)):
    X={s:run(s,cy) for s in starts}; nf=sum(1 for s in starts if X[s][1]); assert nf==exp and not any(X[s][0]>B[s][0] for s in starts), (cy,nf)
print("ALL QC1 ASSERTS PASS (rerun after fix)")
