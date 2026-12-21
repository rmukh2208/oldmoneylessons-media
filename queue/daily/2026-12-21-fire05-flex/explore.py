import pandas as pd, numpy as np
d = pd.read_excel('data/histretSP.xls', 'Returns by year', header=None)
hdr=[str(x) for x in d.iloc[19]]
rows=d.iloc[20:].copy(); rows=rows[pd.to_numeric(rows[0],errors='coerce').notna()]; rows[0]=rows[0].astype(int); rows=rows[(rows[0]>=1928)&(rows[0]<=2025)]
S=rows[1].astype(float).values; BD=rows[4].astype(float).values; INF=rows[20].astype(float).values
RS=(1+S)/(1+INF)-1; RB=(1+BD)/(1+INF)-1; M=.6*RS+.4*RB; N=len(M)
def sim(a,H,w0,rule,cut=.1):
    v=1.0; base=w0; tot=0; prev=None; spends=[]
    for k in range(a,a+H):
        s=base
        if rule=='perm' and prev is not None and prev<0: base*=1-cut; s=base
        if rule=='temp' and prev is not None and prev<0: s=base*(1-cut)
        if v<s: return None,tot+v,spends,k-a+1
        v-=s; tot+=s; spends.append(s)
        v*=1+M[k]; prev=M[k]
    return v,tot,spends,None
for H in (30,40):
  st=N-H+1
  for rule,w0 in [('fix',.04),('fix',.05),('temp',.05),('perm',.05),('temp',.045),('perm',.045),('perm',.04),('temp',.04)]:
    R=[sim(a,H,w0,rule) for a in range(st)]
    outs=sum(r[3] is not None for r in R); tots=[r[1] for r in R]; minsp=[min(r[2]) if r[2] else 0 for r in R]
    print(H,rule,w0,'out',outs,'/',st,'median total',round(np.median(tots),3),'worst min spend',round(min(minsp),4), 'median min',round(np.median(minsp),4))
print('----')
for H in (30,40):
  st=N-H+1
  for cut in (.05,.1):
    F=[sim(a,H,.05,'perm',cut) for a in range(st)]; X=[sim(a,H,.04,'fix') for a in range(st)]
    more=sum(f[1]>x[1] for f,x in zip(F,X))
    endF=np.median([f[0] or 0 for f in F]); print("flo outs",sum(f[3] is not None for f in F)); endX=np.median([x[0] if x[0] is not None else 0 for x in X])
    lastF=np.median([f[2][-1] for f in F])
    neg=[sum(M[k]<0 for k in range(a,a+H)) for a in range(st)]
    # year Flo's spending falls below Fix's 0.04
    below=[next((i+1 for i,s in enumerate(f[2]) if s<.04),None) for f in F]
    print(H,cut,'Flo more total in',more,'/',st,'medTot',round(np.median([f[1] for f in F]),3),round(np.median([x[1] for x in X]),3),'medEnd',round(endF,2),round(endX,2),'med last spend',round(lastF,4),'neg yrs median',np.median(neg),min(neg),max(neg),'below40 median yr',np.median([b for b in below if b]), sum(b is None for b in below))
    if H==40 and cut==.1:
      for a in range(st): print(1928+a, round(F[a][1],2), round(X[a][1],2), X[a][3], round(F[a][2][-1],3), round(F[a][0] or 0,2))
