import csv, numpy as np, sys
D=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'data','')
def block(rows,title):
    for i,r in enumerate(rows):
        if r and title in r[0]:
            hdr=[h.strip() for h in rows[i+1][1:]]; d={}; j=i+2
            while j<len(rows) and rows[j] and rows[j][0].strip().isdigit():
                d[rows[j][0].strip()]=[float(x) for x in rows[j][1:]]; j+=1
            return hdr,d
def load(n):
    R=list(csv.reader(open(D+f'{n}_Industry_Portfolios.csv')))
    h,tr=block(R,'Average Value Weighted Returns -- Monthly'); _,nf=block(R,'Number of Firms in Portfolios'); _,sz=block(R,'Average Firm Size')
    return h,tr,nf,sz
MK={}
for r in csv.reader(open(D+'F-F_Research_Data_Factors.csv')):
    if len(r)>=5 and r[0].strip().isdigit() and len(r[0].strip())==6: MK[r[0].strip()]=(float(r[1])+float(r[4]))/100
def run(n,y0=1927,y1=2025,verbose=False):
    h,tr,nf,sz=load(n); out=[]
    for y in range(y0,y1+1):
        k=f'{y}01'; cap=[a*b if (a>0 and b>0) else 0 for a,b in zip(nf[k],sz[k])]; t=sum(cap)
        big=int(np.argmax(cap))
        rb=np.prod([1+tr[f'{y}{m:02d}'][big]/100 for m in range(1,13)])-1
        rm=np.prod([1+MK[f'{y}{m:02d}'] for m in range(1,13)])-1
        out.append((y,h[big],cap[big]/t*100,rb,rm))
    return out
if __name__=='__main__':
  for n in (10,12,30,49):
    o=run(n); gb=np.prod([1+x[3] for x in o]); gm=np.prod([1+x[4] for x in o])
    wins=sum(x[3]>x[4] for x in o)
    print(n,'big',round(gb),'mkt',round(gm),'ratio',round(gm/gb,2),'wins',wins,len(o), 'ann',round(gb**(1/len(o))-1,4),round(gm**(1/len(o))-1,4))
    # avg win margin vs loss margin
    d=[x[3]-x[4] for x in o]; print('   avg win',np.mean([v for v in d if v>0]),'avg loss',np.mean([v for v in d if v<=0]), 'median diff',np.median(d))
    # start-year sensitivity
    for y0 in (1927,1930,1940,1950,1960,1970,1980,1990,2000):
        oo=[x for x in o if x[0]>=y0]; print('   from',y0,round(np.prod([1+x[4] for x in oo])/np.prod([1+x[3] for x in oo]),2),sum(x[3]>x[4] for x in oo),len(oo))
