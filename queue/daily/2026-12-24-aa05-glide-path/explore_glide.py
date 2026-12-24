import os, pandas as pd, numpy as np
d = pd.read_excel('data/histretSP.xls', 'Returns by year', header=None)
hdr=[str(x) for x in d.iloc[19]]; print(hdr[:5], hdr[20])
rows=d.iloc[20:]; rows=rows[pd.to_numeric(rows[0],errors='coerce').notna()].copy(); rows[0]=rows[0].astype(int)
rows=rows[(rows[0]>=1928)&(rows[0]<=2025)]; Y=rows[0].tolist()
S=rows[1].astype(float).values; TB=rows[3].astype(float).values; BD=rows[4].astype(float).values; INF=rows[20].astype(float).values
rs=(1+S)/(1+INF)-1; rb=(1+BD)/(1+INF)-1; rt=(1+TB)/(1+INF)-1
def run(k,N,path,bond=rb):
    v=0
    for t in range(N):
        v+=10000; w=path[t]; v*=1+w*rs[k+t]+(1-w)*bond[k+t]
    return v
for (a,b) in [(0.8,0.2),(0.9,0.4),(1.0,0.0),(0.9,0.3)]:
  for N in [30,40]:
    conv=np.linspace(a,b,N); rev=conv[::-1]; const=np.full(N,conv.mean())
    ks=range(len(Y)-N+1)
    C=np.array([run(k,N,conv) for k in ks]); R=np.array([run(k,N,rev) for k in ks]); K=np.array([run(k,N,const) for k in ks])
    print(a,b,N,len(C),'rev>conv',(R>C).sum(),'const>conv',(K>C).sum(),'rev>const',(R>K).sum(),
      'med',int(np.median(C)),int(np.median(R)),int(np.median(K)),'min',int(C.min()),Y[C.argmin()],int(R.min()),Y[R.argmin()],int(K.min()))
print('---risk, 80->20 vs 20->80, 40y')
N=40; conv=np.linspace(.8,.2,N); rev=conv[::-1]
def path_vals(k,path,bond=rb):
    v=0; out=[]
    for t in range(N):
        v+=10000; r=path[t]*rs[k+t]+(1-path[t])*bond[k+t]; v*=1+r; out.append(r)
    return out
wc=[];wr=[]
for k in range(len(Y)-N+1):
    a=path_vals(k,conv); b=path_vals(k,rev); wc.append(min(a[-5:])); wr.append(min(b[-5:]))
wc=np.array(wc); wr=np.array(wr)
print('worst 1yr in last5: conv',wc.min(),'rev',wr.min(), 'count <-20%', (wc<-.2).sum(),(wr<-.2).sum(), 'count <-10%',(wc<-.1).sum(),(wr<-.1).sum())
C=np.array([run(k,N,conv,rt) for k in range(len(Y)-N+1)]); R=np.array([run(k,N,rev,rt) for k in range(len(Y)-N+1)])
print('tbills rev>conv',(R>C).sum(), np.median(C),np.median(R))
C=np.array([run(k,N,conv) for k in range(len(Y)-N+1)]); R=np.array([run(k,N,rev) for k in range(len(Y)-N+1)])
for k in range(len(C)): print(Y[k], int(C[k]), int(R[k]), 'R' if R[k]>C[k] else 'C', round(R[k]/C[k],2))
