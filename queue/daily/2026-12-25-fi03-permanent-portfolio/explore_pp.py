import pandas as pd, numpy as np
d=pd.read_excel('/tmp/dl/histretSP.xls','Returns by year',header=None)
r=d.iloc[20:].copy(); r=r[pd.to_numeric(r[0],errors='coerce').notna()]; r[0]=r[0].astype(int); r=r[(r[0]>=1928)&(r[0]<=2025)]
Y=np.array(r[0]); S,TB,BD,G,INF=(r[c].astype(float).values for c in (1,3,4,7,20))
re=lambda x:(1+x)/(1+INF)-1
RS,RT,RB,RG=re(S),re(TB),re(BD),re(G)
PP=(RS+RT+RB+RG)/4; SF=0.6*RS+0.4*RB
def stats(name,R,y0=1972):
    m=Y>=y0; x=R[m]; w=np.cumprod(1+x); dd=(w/np.maximum.accumulate(np.r_[1,w])[1:]-1).min()
    print(f"{name:6} cagr {w[-1]**(1/len(x))-1:.4f} end$10k {10000*w[-1]:,.0f} worstyr {x.min():.3f} ({Y[m][x.argmin()]}) losing yrs {(x<0).sum()}/{len(x)} maxDD {dd:.3f} sd {x.std():.3f}")
for y0 in (1972,1975,1928):
  print('from',y0)
  for n,R in (('PP',PP),('60/40',SF),('stocks',RS),('gold',RG),('tbill',RT)): stats(n,R,y0)
def ret(R,k,n=30,w=0.04):
    v=1.0
    for t in range(n):
        v-=w
        if v<=0: return 0,t
        v*=1+R[k+t]
    return v,n
for y0 in (1972,):
  ks=[k for k in range(len(Y)) if Y[k]>=y0 and k+30<=len(Y)]
  for wr in (0.04,0.045,0.05):
    for n,R in (('PP',PP),('60/40',SF),('stocks',RS)):
      res=[ret(R,k,30,wr) for k in ks]
      print(wr,n,'ran out',sum(1 for v,t in res if v==0),'of',len(ks),'median end',np.median([v for v,t in res]).round(2))
# rolling 10y
for n in (10,20):
  ks=[k for k in range(len(Y)) if Y[k]>=1972 and k+n<=len(Y)]
  a=[np.prod(1+PP[k:k+n]) for k in ks]; b=[np.prod(1+SF[k:k+n]) for k in ks]; c=[np.prod(1+RS[k:k+n]) for k in ks]
  print(n,'PP beat 60/40',sum(x>y for x,y in zip(a,b)),'of',len(ks),'worst PP',min(a),'60/40',min(b),'stocks',min(c))
print('----')
def swr(R,k,n):
    lo,hi=0,0.2
    for _ in range(50):
        m=(lo+hi)/2; v,t=ret(R,k,n,m)
        if t==n: lo=m
        else: hi=m
    return lo
for y0 in (1972,1975,1928):
  for n in (30,40):
    ks=[k for k in range(len(Y)) if Y[k]>=y0 and k+n<=len(Y)]
    out=[]
    for nm,R in (('PP',PP),('60/40',SF),('stocks',RS)):
      s=[swr(R,k,n) for k in ks]; out.append(f"{nm} worst {min(s):.4f}({Y[ks[int(np.argmin(s))]]}) med {np.median(s):.4f}")
    print(y0,n,len(ks),' | '.join(out))
ks=[k for k in range(len(Y)) if Y[k]>=1972 and k+30<=len(Y)]
for nm,R in (('60/40',SF),('stocks',RS)):
  print(nm,[ (Y[k],t) for k in ks for v,t in [ret(R,k,30,0.05)] if v==0])
print('====')
for y0,y1 in ((1972,2025),(1975,2025),(1928,2025),(1928,1971)):
  for n in (5,10,15,20):
    ks=[k for k in range(len(Y)) if Y[k]>=y0 and Y[k]+n-1<=y1]
    a=np.array([np.prod(1+PP[k:k+n]) for k in ks]); b=np.array([np.prod(1+SF[k:k+n]) for k in ks]); c=np.array([np.prod(1+RS[k:k+n]) for k in ks])
    print(y0,y1,n,len(ks),'lost: PP',(a<1).sum(),'6040',(b<1).sum(),'stk',(c<1).sum(),'| 6040>PP',(b>a).sum(),'stk>PP',(c>a).sum(),'| worst',a.min().round(3),b.min().round(3),c.min().round(3),'| med',np.median(a).round(2),np.median(b).round(2))
i=list(Y).index(2008); print('2008',PP[i],SF[i],RS[i]); i=list(Y).index(2022); print('2022',PP[i],SF[i],RS[i],RG[i],RB[i])
m=Y>=1972; print('PP yrs worse than -10%',[(y,round(x,3)) for y,x in zip(Y[m],PP[m]) if x<-0.05])
print('####')
for y0 in (1981,1982):
  for n in (5,10,20):
    ks=[k for k in range(len(Y)) if Y[k]>=y0 and k+n<=len(Y)]
    a=np.array([np.prod(1+PP[k:k+n]) for k in ks]); b=np.array([np.prod(1+SF[k:k+n]) for k in ks])
    print(y0,n,len(ks),'lost PP',(a<1).sum(),'6040',(b<1).sum(),'6040>PP',(b>a).sum(),'worst',a.min().round(3),b.min().round(3), 'PP worst start',Y[ks[a.argmin()]], '6040 losers',[Y[k] for k,x in zip(ks,b) if x<1])
