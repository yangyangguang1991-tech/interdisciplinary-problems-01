"""Independent trial points and exact integer tests for Yang-Zhang Lemma 3.
Run with the same JSON input as r23src-yang.py. Only Python's standard library.
Floating point is used only for guessing. All acceptance criteria are integer.
"""
import sys,json,hashlib,math,itertools
data=sys.stdin.buffer.read()
assert hashlib.sha256(data).hexdigest()=='dc3b8fd5578d5348d27acc2fb1c7de2642c016f8bdfdafd09a1e23f04d3716eb'
D=10**16
def trial(masses):
    r=[x/masses[4] for x in masses[:4]]
    y=r[:]
    for _ in range(45):
        b1,b2,b3,b4=y
        p=b1+b2
        q=b3+b4
        a=b1*b2
        b=b3*b4
        u=a+b+p*q
        v=a*q+b*p
        w=a*b
        t=u+math.sqrt(v)+w**(1/3)
        for j in range(14):
            t1=t-((t-u)*t*t-v*t-w)/(3*t*t-2*u*t-v)
            if abs(t1-t)<=1e-14*t:
                t=t1; break
            t=t1
        z=[ri*((t+yi)/(1+sum(y[:i])+sum(y[i+1:])))**(1/3) for i,(ri,yi) in enumerate(zip(r,y))]
        if all(abs(yi-zi)<=2e-13*yi for yi,zi in zip(y,z)): break
        y=z
    L=10**40
    return [round(yi*L) for yi in y],round(t*L)
def exact(i,j):
    a,b,c,d,*u=i
    w,x,y,z,*v=j
    t=a*w+c*y
    P=[t*h*g for h in (b,D-b) for g in (x,D-x)]
    P.append(D**4-sum(P))
    assert min(P)>0
    numer,base=trial(P)
    assert min(numer)>0 and base>0
    r=base**4
    den=math.prod(base+n for n in numer)-r
    m=[n*base**3 for n in numer]
    m.append(den-sum(m))
    assert min(m)>0
    # Upper bound for exp(d), using (1-d/2^60)^(-2^60).
    cn=(d+z)*(D//2)+sum(a*b for a,b in zip(u,v))
    S=10**42
    delta=(D*D)<<60
    assert delta-cn>0
    E=-(-(delta*S)//(delta-cn))
    for _ in range(60):
        E=-(-(E*E)//S)
    # Compare each class using the tangent formula in Section 3.
    H=math.prod(den-k for k in m[:4])
    inv=(r+den)*S*D**12
    if not all(E*P[k]**3*H*(r+m[k]) <= inv*m[k]**3*(den-m[k]) for k in range(4)):return False
    return E*P[4]**3*H<=inv*m[4]**3
total=bad=0
for case in json.loads(data):
    A=case['records']
    assert len({len(r) for r in A})==1
    for i,j in itertools.combinations_with_replacement(range(len(A)),2):
        total+=1
        if not exact(A[i],A[j]):
            if bad<10:print('unverified',case['end'],i,j)
            bad+=1
    print('end',case['end'],'cumulative pairs',total,'unverified',bad,flush=True)
assert total==65387 and not bad
print('PAIR CERTIFICATE PASSED')
