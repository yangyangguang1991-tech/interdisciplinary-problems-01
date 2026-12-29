# Cut discrepancy under sparse switching

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-346](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-346)

## Exposure with prescribed row sums

Superpose $d$ independent uniform perfect matchings between two classes of size $N=d^{20h}$, $h\ge8$. For subsets $U,V$ on the respective sides, $e(U,V)$ has expectation $d|U||V|/N$. Expose the $dN$ matching images one at a time. Two possible images at one exposure are coupled by exchanging the two labels in the remaining completion including the current slot. At most two incidences change, bounding each increment of the conditional expectation by two. The martingale bounded-difference inequality gives
$$
 \Pr\big(|e(U,V)-d\lvert U\rvert\lvert V\rvert/N|>d^{3/4}N\big)
 \le2\exp(-\sqrt d\,N/8).
$$
A union bound over $4^N$ choices tends to zero. Thus the discrepancy property can be imposed together with simultaneous expansion and short-cycle bounds of probability tending to one.

If at most $(4d)^{2h}$ short cycles are repaired by one switch each, at most $4(4d)^{2h}$ edge occurrences change. This is $o(dN)$, uniformly for $h\ge8$. The further $O(d)$ edge deletions to make ports are also $o(dN)$. For activity $c/d$ the resulting weighted discrepancy in one orientation is at most $c d^{-1/4}N+o(N)$. In the symmetric two-sided matrix each cut separates into two oriented rectangles, so the full discrepancy is $o(N)$. Simplicity after repairs gives maximum entry $c/d\to0$. These are deterministic matrix estimates and by themselves do not prove a giant-component limit.

[Sources and related work](references.md)
