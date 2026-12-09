import pandas as pd, numpy as np, sys
df=pd.read_excel(sys.argv[1],'Returns by year',header=None).iloc[20:]
df=df[pd.to_numeric(df[0],errors='coerce').notna()]
d=pd.DataFrame({'y':df[0].astype(int),'nom':df[1].astype(float),'inf':df[20].astype(float),'real':df[21].astype(float)})
d=d[d.y<=2025]
print(d.tail(3)); 
chk=((1+d.nom)/(1+d.inf)-1-d.real).abs().max(); print('real check',chk)
eras=[(1928,1948),(1949,1968),(1969,1984),(1985,1999),(2000,2012),(2013,2025)]
for a,b in eras:
    s=d[(d.y>=a)&(d.y<=b)]
    g=np.prod(1+s.real)**(1/len(s))-1
    print(a,b,len(s),'arith %.1f%%'%(100*s.real.mean()),'cagr %.1f%%'%(100*g),'growth of $10k real: %.0f'%(10000*np.prod(1+s.real)), 'neg yrs',(s.real<0).sum())
