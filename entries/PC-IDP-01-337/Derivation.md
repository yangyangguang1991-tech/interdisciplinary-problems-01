# Reliability of a finite interface in a large block

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-337](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-337)

## Local port reliability

On a finite connected host use weights $q^{k-1}v^{|A|}$ for an edge set $A$ with $k$ components, with $0^0=1$. Assume $a\le v\le b$, $a>0$, $0\le q\le Q$. Conditional opening odds for a single edge are $v$ if its endpoints already communicate and $v/q$ otherwise. At zero a necessary connection is forced. The same lower bound $\rho=a/(a+\max(1,Q))$ on opening probability holds under an additional increasing constraint such as terminal connection, since it can only exclude a closed alternative at fixed other edges. Averaging gives the bound under partial exposure.

Suppose a block on $2N$ vertices has maximum degree $d$, at most $Cd$ designated ports, and internal boundary at least $ds/40$ on every $s$-set for $s\le N$. If the ports fail to communicate internally, some port has internal open component of size $s\le N$. For a fixed port there are at most $d^{2s-2}$ connected sets of size $s$ containing it, by encoding a depth-first traversal of a spanning tree. For each, sequential exposure bounds the probability all internal boundary edges are closed by $(1-\rho)^{ds/40}$. Therefore the probability of failure is at most
$$
 \varepsilon_d=Cd\,\frac{(1-\rho)^{d/40}}{1-d^2(1-\rho)^{d/40}}=e^{-\Omega(d)}
$$
for large $d$, without a factor for the total size of the block.

In applying this bound at a specified interface, two adjacent blocks fail jointly or separately with probability at most $2\varepsilon_d$ by the union bound. Conditioning on success of every block in a very long strip would entail a different estimate. No independence between blocks has been assumed.

[Sources and related work](references.md)
