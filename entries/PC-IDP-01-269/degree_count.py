"""Independent labeled counts using a degree recurrence. Python 3.10+."""
from functools import lru_cache
from itertools import combinations
from collections import Counter
from math import factorial, prod

@lru_cache(None)
def realizations(degrees):
    # A sorted tuple describes one specified degree at each labeled vertex.
    if not degrees:
        return 1
    d, *rest = degrees
    if d >= len(degrees) or min(degrees) < 0:
        return 0
    return sum(realizations(tuple(sorted((v-int(i in pick) for i,v in enumerate(rest)),reverse=True)))
               for pick in combinations(range(len(rest)),d))

def partitions(n, total, limit):
    if n == 0:
        if total == 0:
            yield ()
        return
    for d in range(min(limit,total),(total+n-1)//n-1,-1):
        for tail in partitions(n-1,total-d,d):
            yield (d,)+tail

marks = range(4)
links = list(combinations(marks,2))
@lru_cache(None)
def extensions(left, room, deficits):
    if 2*room < sum(deficits):
        return 0
    if left == 0:
        return 1
    a,b = links[left-1]
    updated = tuple(max(0,v-int(i==a or i==b)) for i,v in enumerate(deficits))
    return extensions(left-1,room,deficits) + 2*extensions(left-1,room-1,updated)

@lru_cache(None)
def rows(needs, room, deficits):
    if sum(needs)>room or 2*room<sum(deficits):
        return 0,0
    if not needs:
        return 1,extensions(6,room,deficits)
    basic=expanded=0
    for t in range(needs[0],min(room,4)+1):
        for targets in combinations(marks,t):
            d = tuple(sorted(max(0,v-int(i in targets)) for i,v in enumerate(deficits)))
            a,b = rows(needs[1:],room-t,d)
            basic += a
            expanded += b
    return basic,expanded

def count(s, budget):
    basic=expanded=0
    for k in range(3*s-budget,budget-3):
        for degrees in partitions(s,2*k,s-1):
            needs = tuple(max(0,3-d) for d in degrees)
            if sum(needs)>budget-k:
                continue
            perm = factorial(s)//prod(factorial(j) for j in Counter(degrees).values())
            weight = perm*realizations(degrees)
            a,b=rows(needs,budget-k,(2,)*4)
            basic += a*weight
            expanded += b*weight
    return basic,expanded

for budget in (14,15):
    total=extended=0
    for s in range(6,budget-7):
        a,b=count(s,budget)
        print("Budget",budget,"unmarked",s,"labeled",a,"expanded with six pairs",b)
        total+=a
        extended+=b
    print("Total",total,extended)
