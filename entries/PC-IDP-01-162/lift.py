"""Test mixed row pairs whose common parity polynomial is nonzero modulo nine."""
from collections import defaultdict
from itertools import product

def candidates(modulus,step,ratio,models):
    middle = (1+ratio)*pow(2,-1,modulus) % modulus
    delta = (middle-1) % modulus
    options = defaultdict(set)
    inputs = defaultdict(list)
    for u,v,e,f0,f1,f2 in models:
        t = []
        poly = 0
        for i,z in enumerate((f0,f1,f2)):
            d = -delta if e==i else delta
            a,b = middle*u+d*v, middle*v+d*u
            t.extend([(z+a)%modulus,(z-a)%modulus,(z+b)%modulus,(z-b)%modulus])
            a += step*u
            b += step*v
            poly ^= ((1<<((z+a)%modulus)) ^ (1<<((z-a)%modulus)) ^
                     (1<<((z+b)%modulus)) ^ (1<<((z-b)%modulus)))
        if not poly:
            continue
        key = tuple(sorted(t))
        options[key].add(poly)
        inputs[key,poly].append((u,v,e,f0,f1,f2))
    allowed=[]
    for key,values in options.items():
        for p in values:
            for i in range(1,modulus):
                if i%3 and (((p<<i)|(p>>(modulus-i))) & ((1<<modulus)-1)) in values:
                    allowed.extend(inputs[key,p])
                    break
    return allowed

def all9():
    return product(range(9),range(9),range(3),range(0,9,3),range(1,9,3),range(2,9,3))

def lift(rows):
    for u,v,e,x,y,z in rows:
        for a,b,c,d,f in product((0,9,18),repeat=5):
            yield u+a,v+b,e,x+c,y+d,z+f

def main():
    if not __debug__:
        raise SystemExit("Enable assertions.")
    total=0
    for step,ratio in product((0,3,6),(1,4,7)):
        rows = candidates(9,step,ratio,all9())
        expected = { (3,4):540, (3,7):540, (6,4):756, (6,7):756 }
        assert len(rows)==expected.get((step,ratio),0)
        counts=[]
        for i,j in product((0,9,18),repeat=2):
            w = candidates(27,step+i,ratio+j,lift(rows))
            counts.append(len(w))
        total+=sum(counts)
        print(step,ratio,len(rows),counts,flush=True)
    assert total==0
    print('Lifted rows retained',total)

if __name__=='__main__':
    main()
