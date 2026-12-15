import os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
import csv, math
def load_ff(path=DATA+'/F-F_Research_Data_Factors_daily.csv'):
    rows=[]
    with open(path) as f:
        for line in f:
            p=[x.strip() for x in line.split(',')]
            if len(p)==5 and p[0].isdigit() and len(p[0])==8:
                rows.append((p[0], (float(p[1])+float(p[4]))/100, float(p[4])/100))
            elif rows and not (p[0].isdigit()): 
                if len(rows)>1000: break
    return rows
rows=load_ff()
# build total return index
idx=[];lvl=1.0
for d,r,rf in rows:
    lvl*=1+r; idx.append((d,lvl,rf))
years={}
for d,l,rf in idx: years.setdefault(int(d[:4]),[]).append((d,l,rf))
def yearstats(y):
    prev=years[y-1][-1][1]
    pts=years[y]
    peak=prev; mdd=0; trough_d=None
    first10=None
    for d,l,rf in pts:
        peak=max(peak,l); dd=l/peak-1
        if dd<mdd: mdd=dd; trough_d=d
        if first10 is None and dd<=-0.10: first10=d
    ret=pts[-1][1]/prev-1
    return dict(year=y, ret=ret, mdd=mdd, trough=trough_d, first10=first10)
S=[yearstats(y) for y in range(1927,2026)]
if __name__=='__main__':
    n=len(S); big=[s for s in S if s['mdd']<=-0.10]
    up=[s for s in big if s['ret']>0]
    print('years',n,S[0]['year'],S[-1]['year'])
    print('10%+ drop years',len(big),'ended up',len(up))
    import statistics
    print('median intra-year drop all years',statistics.median(s['mdd'] for s in S))
    print('years ended up overall',sum(s['ret']>0 for s in S))
    for th in (0.05,0.10,0.15,0.20):
        b=[s for s in S if s['mdd']<=-th]; print(th,len(b),sum(s['ret']>0 for s in b))
    for s in big: print(s['year'],round(s['mdd']*100,1),round(s['ret']*100,1),s['first10'])
    # recent 25/50 yrs
    for a in (1976,2001):
        b=[s for s in big if s['year']>=a]; print('since',a,len(b),sum(s['ret']>0 for s in b), len([s for s in S if s['year']>=a]))

# ---- constants for the Reel (computed, never typed) ----
import statistics as _st, csv as _csv
N_YEARS = len(S); Y0, Y1 = S[0]['year'], S[-1]['year']
THS = (0.10, 0.20, 0.30)
UP = [sum(1 for s in S if s['mdd'] <= -th and s['ret'] > 0) for th in THS]
DOWN = [sum(1 for s in S if s['mdd'] <= -th and s['ret'] <= 0) for th in THS]
N10 = UP[0] + DOWN[0]
MED_DROP_ALL = _st.median(s['mdd'] for s in S)
MED_DROP_UPYEARS = _st.median(s['mdd'] for s in S if s['ret'] > 0)
N_UPYEARS = sum(s['ret'] > 0 for s in S)
_sp = [(a, float(b)) for a, b in _csv.reader(open(DATA+'/sp500.csv')) if a[:2] == '20' and b not in ('', '.')]
_y26 = [x for x in _sp if x[0][:4] == '2026']; _e25 = [x for x in _sp if x[0][:4] == '2025'][-1]
SP_PEAK = max(_y26, key=lambda x: x[1]); SP_TROUGH = min([x for x in _y26 if x[0] > SP_PEAK[0]], key=lambda x: x[1])
SP_DROP = SP_TROUGH[1] / SP_PEAK[1] - 1; SP_LAST = _y26[-1]; SP_YTD = SP_LAST[1] / _e25[1] - 1
