"""Cut tests for the one-spare-edge proof. No external inputs. Python 3.11+."""
from itertools import product
from collections import Counter


def words(seq, size):
    if len(seq) == size:
        yield seq
        return
    for v in range(2, max(seq, default=1)+2):
        yield from words(seq+(v,), size)


def deletions(arcs):
    """Find edges deletable while preserving three paths, via every cut."""
    vs = max(max(i, j) for i, j, _ in arcs)+1
    eligible = set(range(len(arcs)))
    for side in range(1, 1 << vs, 4):
        crossing = {k for k, (i, j, both) in enumerate(arcs)
                    if (((side >> i) ^ (side >> j)) & 1) and
                    (both or ((side >> i) & 1))}
        assert len(crossing) >= 3
        if len(crossing) == 3:
            eligible.difference_update(crossing)
    return eligible


def test(r):
    counts = Counter()
    for w in words((), 6-r):
        s = w[:3]
        t = w[:r]+w[3:]
        if set(s[r:]) & set(t[r:]):
            continue
        core = list(zip(s[r:], t[r:]))
        # Terminal links have the same directed cut effect in either model.
        ends = [(0, v, False) for v in s]+[(v, 1, False) for v in t]
        vs = range(2, max(w)+3)
        spare = [(0, v, False) for v in vs]+[(v, 1, False) for v in vs]
        spare += [(i, j, u) for i in vs for j in vs if i != j
                  for u in [False, True] if i < j or not u]
        for e in spare:
            aa = list(s)+([e[1]] if e[0] == 0 else [])
            bb = list(t)+([e[0]] if e[1] == 1 else [])
            if sum((Counter(aa) & Counter(bb)).values()) != r:
                continue
            for modes in product([False, True], repeat=len(core)):
                arcs = ends+[(i,j,u) for (i,j),u in zip(core,modes)]+[e]
                b = deletions(arcs)
                assert len(arcs)-1 in b
                if len(b) > 1:
                    i,j,_ = arcs[min(b)]
                    assert all((x,y) == (i,j) or (u and (x,y)==(j,i))
                               for x,y,u in (arcs[k] for k in b))
                counts[len(b)] += 1
    print("Short paths", r, "samples", sum(counts.values()),
          "omissible counts", sorted(counts.items()))


if __name__ == "__main__":
    for r in (0, 1):
        test(r)
    print("Finite tests of three-path packings only.")
