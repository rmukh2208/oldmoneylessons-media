"""QC round 1: independent recompute with pandas from the raw files (does not import ir02_data/build)."""
import pandas as pd, io
D='/home/claude/data/'
lines=open(D+'F-F_Research_Data_Factors.csv').read().split('\n')
start=[i for i,l in enumerate(lines) if l.startswith(',Mkt-RF')][0]
end=[i for i,l in enumerate(lines) if i>start and l.strip()=='' ][0]
ff=pd.read_csv(io.StringIO('\n'.join(lines[start:end])),index_col=0)
ff.index=pd.PeriodIndex([str(x).strip() for x in ff.index],freq='M') if False else pd.to_datetime([str(x).strip() for x in ff.index],format='%Y%m').to_period('M')
mkt=(ff['Mkt-RF']+ff['RF'])/100; rf=ff['RF']/100
a=pd.read_csv(D+'DFEDTAR.csv',parse_dates=[0],index_col=0).iloc[:,0]
b=pd.read_csv(D+'DFEDTARU.csv',parse_dates=[0],index_col=0).iloc[:,0]
tgt=pd.concat([a[a.index<='2008-12-15'],b[b.index>'2008-12-15']]).dropna()
d=tgt.diff().dropna(); d=d[d!=0]
hk=d[d>0].index; ct=d[d<0].index
print('first hikes since 1994:',[x.date() for x in hk if x>=pd.Timestamp('1994-01-01') and (hk[hk<x].max() is pd.NaT or (x-hk[hk<x].max()).days>365)])
firsts=[pd.Timestamp(x) for x in ['1994-02-04','1997-03-25','1999-06-30','2004-06-30','2015-12-16','2022-03-17']]
res=[]
for f in firsts:
    c=ct[ct>f].min(); # first cut after first hike
    # check no cut between first hike and last hike of cycle
    p0=f.to_period('M'); p1=c.to_period('M')
    sl=slice(p0+1,p1)
    s=(1+mkt[sl]).prod()-1; t=(1+rf[sl]).prod()-1
    # lag1 convention
    s1=(1+mkt[slice(p0,p1-1)]).prod()-1; t1=(1+rf[slice(p0,p1-1)]).prod()-1
    res.append((f.date(),c.date(),round(s*100,1),round(t*100,1),s>t,round(s1*100,1),round(t1*100,1),s1>t1))
for r in res: print(r)
print('stocks ahead lag0',sum(r[4] for r in res),'lag1',sum(r[7] for r in res),'of',len(res))
# hikes between first hike and first cut? ensures first cut follows last hike
for f in firsts:
    c=ct[ct>f].min(); print(f.date(),'last hike before cut',hk[(hk>=f)&(hk<c)].max().date(),'next hike after cut',hk[hk>c].min().date() if (hk>c).any() else None)
print('Sept 2026:',d['2026'].to_dict(),'prev hike',hk[hk<'2026-01-01'].max().date())
# switcher $10K Jan 1994 - Oct 2026, real
cpi=pd.read_csv(D+'CPIAUCSL.csv',parse_dates=[0],index_col=0).iloc[:,0]; cpi.index=cpi.index.to_period('M')
per=mkt['1994-02':'2026-10'].index
cash=pd.Series(False,index=per)
for f in firsts+[pd.Timestamp('2026-09-17')]:
    c=ct[ct>f].min() if (ct>f).any() else None
    p1=c.to_period('M') if c is not None else pd.Period('2026-10','M')
    cash[f.to_period('M')+1:p1]=True
hal=(1+mkt[per]).prod(); cal=(1+mkt[per].where(~cash,rf[per])).prod()
fx=cpi[pd.Period('1994-01','M')]/cpi[pd.Period('2026-10','M')]
print('Hal real',round(10000*hal*fx),'Cal real',round(10000*cal*fx),'cash months',int(cash.sum()),'of',len(per))
# 1987 cycle sensitivity
for s0,e0 in [('1987-01','1987-11'),('1987-04','1987-11'),('1987-01','1987-10'),('1987-04','1987-10'),('1986-12','1987-10')]:
    sl=slice(pd.Period(s0,'M')+1,pd.Period(e0,'M')); print('1987',s0,e0,round(((1+mkt[sl]).prod()-1)*100,1),round(((1+rf[sl]).prod()-1)*100,1))
print('last data',mkt.index[-1])
