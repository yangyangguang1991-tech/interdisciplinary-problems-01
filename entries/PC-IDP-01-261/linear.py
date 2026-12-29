"""The extra linear three-site test for the two interior calculations."""
import hubs
import marked


def three():
    stats = [0,0]
    rows = hubs.transfer()
    parts = sorted({p for row in rows.values() for p,r,d in row})
    assert len(parts)==5
    for pat in hubs.representatives(3):
        local = {(p,r):hubs.gadget(p,r,pat)
                 for p in parts for r in parts}
        for (edges,order), row in rows.items():
            totals = [0]*26
            for (p,r,d),v in row.items():
                for j,e,c in local[p,r]:
                    if j in (4,5):
                        totals[d+e] += v*c
                    elif j==6:
                        totals[d+e] -= 2*v*c
                        totals[d+e+1] += v*c
                    elif j==7:
                        totals[d+e] -= v*c
            assert min(hubs.transform(totals))>=0, (pat,edges,order)
            stats[0] += 1
            stats[1] += int(any(totals))
    print('Three covering vertices',*stats,flush=True)


def four():
    stats = [0,0]
    for ix,t in marked.columns({marked.INDEX[marked.D,marked.D]:1}):
        for mask,u in marked.edges(t):
            vals = [0]*len(marked.STATES)
            for j,w in u.items():
                vals[j] = w*marked.FACTORS[marked.RANK[j]]
            for s,patterns in marked.FORM.items():
                if s[0]!=s[2]:
                    continue
                a,b,e,k,z,f = [sum(vals[j]*c for j,c in ans) for ans in patterns[4:]]
                result = marked.Y*(a+e-f-2*z) + marked.X*(b+k+z)
                assert marked.check(result,sum(ix)+7),(ix,mask,s)
                stats[0] += 1
                stats[1] += int(bool(result))
    print('Four covering vertices with all three sites in the cover',*stats)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    three()
    four()
