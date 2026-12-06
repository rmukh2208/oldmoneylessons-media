"""QC round 1: independent recompute (pandas, raw FRED CSVs)."""
import pandas as pd
def rd(s):
    d=pd.read_csv(f'/home/claude/v2/fred/{s}.csv');d.columns=['date','v'];d['date']=pd.to_datetime(d.date);d['v']=pd.to_numeric(d.v,errors='coerce');return d.dropna().set_index('date').v
u=rd('UMCSENT'); r=rd('USREC')
assert u.index[-1]==pd.Timestamp('2026-10-01') and u.iloc[-1]==48.0
m=u['1978':]; assert len(m)==(2026-1978)*12+10
starts=r[(r==1)&(r.shift()==0)]['1978':].index; endsx=r[(r==0)&(r.shift()==1)]['1978':].index
res={}
for B,A in [(12,6),(24,12),(6,0),(0,0),(18,12)]:
    lags=[]
    for s,e in zip(starts,endsx):
        w=m[(m.index>=s-pd.DateOffset(months=B))&(m.index<=e-pd.DateOffset(months=1)+pd.DateOffset(months=A))]
        lo=w.idxmin(); lags.append((lo.year-s.year)*12+lo.month-s.month)
    res[(B,A)]=lags
print(res)
assert res[(12,6)]==[3,7,2,5,10,1]
pl=m[:'2024-03']; assert pl.idxmin()==pd.Timestamp('2022-06-01') and pl.min()==50.0
assert r['2021-06':'2023-06'].sum()==0
print('reading at each recession start', [u[s] for s in starts])
print('2026 min', m['2025':].min(), m['2025':].idxmin(), 'USREC last', r.index[-1].date(), r.iloc[-1])
print('readings lower than 50.0 since online:', m[m<50.0].index.strftime('%Y-%m').tolist())
