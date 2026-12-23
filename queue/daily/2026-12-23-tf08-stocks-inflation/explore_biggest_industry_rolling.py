from explore_biggest_industry import *
for n in (10,12,30,49):
    o=run(n); s=[]
    for L in (10,20,30):
        c=0;N=0;rat=[]
        for i in range(len(o)-L+1):
            w=o[i:i+L]; gb=np.prod([1+x[3] for x in w]); gm=np.prod([1+x[4] for x in w]); c+=gm>gb; N+=1; rat.append(gm/gb)
        s.append(f'{L}y mkt ahead {c}/{N} med ratio {np.median(rat):.2f} min {min(rat):.2f} max {max(rat):.2f}')
    print(n,' | '.join(s))
# volatility / worst year 30
o=run(30); b=np.array([x[3] for x in o]); m=np.array([x[4] for x in o])
print('std',b.std(),m.std(),'worst',b.min(),o[b.argmin()][0],o[b.argmin()][1],m.min())
for x in o:
    if x[3]-x[4]<-0.2 or x[3]-x[4]>0.2: print(x[0],x[1],round(x[3]*100,1),round(x[4]*100,1))
print(run(30,2026,2026) if False else '')
