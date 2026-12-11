"""Buffett's 90/10 instruction tested: 90% S&P 500 + 10% 3-month T-bills vs 60% S&P 500 + 40% 10-yr Treasuries.
Damodaran annual returns 1928-2025, real via CPI. $1M start, fixed real withdrawal taken at start of each year,
rebalanced yearly, no fees or taxes. Every rolling start year with a full window."""
import sys, os, statistics as st
sys.path.insert(0,'/home/claude/v2'); _c=os.getcwd(); os.chdir('/home/claude/v2')
from mix_research import RS, RB, RT
os.chdir(_c)
N=len(RS); Y0=1928
MIX={'90/10':lambda k:0.9*RS[k]+0.1*RT[k], '60/40':lambda k:0.6*RS[k]+0.4*RB[k],
     '100':lambda k:RS[k], '40/60':lambda k:0.4*RS[k]+0.6*RB[k]}
def run(m,a,n,w):
    v=1.0; low=1.0
    for k in range(a,a+n):
        v-=w
        if v<=0: return 0.0, k-a, low
        v*=1+MIX[m](k); low=min(low,v)
    return v, None, low
def table(n,w):
    out={}
    for m in MIX:
        rs=[(Y0+a,)+run(m,a,n,w) for a in range(N-n+1)]
        out[m]=dict(periods=len(rs), fails=sum(r[2] is not None for r in rs),
            failyears=[r[0] for r in rs if r[2] is not None],
            med=st.median(r[1] for r in rs), worst=min(r[1] for r in rs), low=min(r[3] for r in rs),
            rows=rs)
    return out
if __name__=="__main__":
    for n in (30,40):
      for w in (0.04,0.045,0.05):
        t=table(n,w); print(n,w)
        for m,d in t.items(): print('  ',m,d['periods'],'fails',d['fails'],d['failyears'][:12],'med',round(d['med'],3),'worst',round(d['worst'],3),'lowest',round(d['low'],3))
    t=table(30,0.04)
    more=sum(a[1]>b[1] for a,b in zip(t['90/10']['rows'],t['60/40']['rows'])); print('90/10 ended higher',more,'of',t['90/10']['periods'])

def yearly(m): return [MIX[m](k) for k in range(N)]
def worst_year(m):
    r=yearly(m); k=min(range(N),key=lambda i:r[i]); return Y0+k, r[k]
def max_dd(m):
    v=1; pk=1; dd=0
    for x in yearly(m):
        v*=1+x; pk=max(pk,v); dd=min(dd,v/pk-1)
    return dd
def end_of_year_variant(m,a,n,w):
    v=1.0
    for k in range(a,a+n):
        v*=1+MIX[m](k); v-=w
        if v<=0: return False
    return True
