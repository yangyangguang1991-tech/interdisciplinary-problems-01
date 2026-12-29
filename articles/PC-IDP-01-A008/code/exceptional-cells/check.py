"""The exceptional-cell permutation test for the two remaining slopes."""
from itertools import permutations, combinations
rows={}
for a in permutations(range(4)):
    x=[i+a[i]-3 for i in range(4)]
    def exceptional(i,j):
        r,s=[h for h in range(4) if h not in (i,j)]
        return x[i]==x[j]!=0 and abs(x[r]-x[s])==2
    if not any(exceptional(i,j)for i,j in combinations(range(4),2)):continue
    slopes=[c for c in (-1,2) if any(j-i==c*(x[j]-x[i])for i,j in combinations(range(4),2))]
    rows[''.join(map(str,a))]=slopes
assert rows=={'0132':[], '1023':[], '1320':[-1], '2130':[2], '3021':[2], '3102':[-1]}
for key,s in rows.items():print(key,s)
print('PASS no permutation admits both slopes')
