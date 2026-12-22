import csv
def load(f):
    r=list(csv.reader(open(f)))[1:]
    return {row[0][:7]:float(row[1]) for row in r if row[1] not in ('','.')}
y=load('data/GS10.csv'); c=load('data/CPIAUCNS.csv')
months=sorted(y)
def add(m,k):
    Y,M=int(m[:4]),int(m[5:]); t=Y*12+M-1+k; return f"{t//12}-{t%12+1:02d}"
res=[]
for m in months:
    e=add(m,120)
    if e in c and m in c:
        inf=(c[e]/c[m])**0.1-1
        res.append((m,y[m],inf*100,y[m]-inf*100))
print(len(res),res[0],res[-1])
beat=sum(1 for r in res if r[3]>0); print('beat',beat,len(res))
for lo,hi in [(4.5,5.5),(4.75,5.25),(4,6)]:
    b=[r for r in res if lo<=r[1]<hi]
    print(lo,hi,len(b),sum(1 for r in b if r[3]>0),min(b,key=lambda r:r[3]),max(b,key=lambda r:r[3]))
    # by years
    yrs={}
    for r in b: yrs.setdefault(r[0][:4],[]).append(r[3])
    print({k:(len(v),round(min(v),1),round(max(v),1)) for k,v in yrs.items()})
