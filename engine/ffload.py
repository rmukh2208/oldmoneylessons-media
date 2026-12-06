def block(path, title):
    L=open(path, encoding='latin-1').read().splitlines()
    i=[k for k,l in enumerate(L) if title in l][0]
    hdr=None; rows=[]
    for l in L[i+1:]:
        p=[x.strip() for x in l.split(',')]
        if hdr is None:
            if len(p)>1 and not p[0]: hdr=p[1:]; continue
            continue
        if not p[0].isdigit(): break
        rows.append((int(p[0]), [float(x) for x in p[1:]]))
    return hdr, rows
