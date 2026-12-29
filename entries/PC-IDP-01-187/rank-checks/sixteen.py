"""Remaining kernels for up to sixteen edges above cycle rank six."""
import sys, gzip, hashlib
from collections import Counter
from generate import expansions, extend, requests

def extra(path):
    total=Counter()
    digest=hashlib.sha256()
    K=[(2,((0,1),)*3)]
    with gzip.open(path,'wb',compresslevel=2) as out:
        for r in range(3,11):
            bound=17-r
            K=extend(K,bound)
            if r<=6: continue
            counts=Counter()
            for n,g in K:
                for v,d,h in expansions(n,g,bound):
                    assert v<=bound and len(h)==v+r-1 and len(h)<=16
                    counts['cores']+=1
                    data=bytearray([v,len(h),d])
                    data.extend(x*16+y for x,y in h)
                    for S in requests(v,d):
                        counts[len(S)]+=3
                        counts['sets']+=1
                        counts['work']+=1<<(len(h)-1)
                        a,b,c=S[:3];e=S[3] if len(S)==4 else 15
                        data.extend((7,16*a+b,16*c+e))
                    data.append(0)
                    digest.update(data);out.write(data)
            total.update(counts)
            print(r,len(K),counts['cores'],counts[3],counts[4],counts['sets'],counts['work'],flush=True)
    print('Cores',total['cores'],'requests',total[3]+total[4],'sets',total['sets'])
    print('Uncompressed SHA-256',digest.hexdigest())
if __name__=='__main__':
    extra(sys.argv[1])
