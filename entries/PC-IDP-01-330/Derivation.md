# Uniform edge expansion from independent matchings

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-330](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-330)

## Expansion before removing parallel edges

Let $h\ge8$ be an integer, $N=d^{20h}$. Superpose $d$ independent uniform perfect matchings between two sets of size $N$. For a set of $s\le N$ vertices with side sizes $x\le y$ its boundary equals $ds-2e$ with $e$ internal edges counted with multiplicity. If the boundary is below $ds/20$ then $e\ge k=\lceil19ds/40\rceil$, requiring $x\ge19s/40$ and $y\le21s/40$. Fix $k$ of the $dx$ incidences on the smaller side. Within each matching the successive probabilities of hitting the larger side are bounded by $y/N$, by sampling without replacement. Independence between matchings and a union bound give
$$
 \binom{dx}k(y/N)^k
 \le(20\mathrm e)^{ds/40}(21s/(40N))^{19ds/40}
 \le e^{-ds/5}(s/N)^{19ds/40}.
$$
The binomial estimate uses $dx-k\le ds/40$, $dx\le ds/2$ and monotonicity of $(\mathrm e dx/t)^t$ up to $t=dx$. The last logarithmic constant is $(\log(20\mathrm e)+19\log(21/40))/40<-1/5$. Multiplication by $\binom{2N}s\le(2\mathrm e N/s)^s$ leaves at most $(2\mathrm e\,e^{-d/5})^s$ for large $d$. Summing the geometric series gives $o(1)$ uniformly in $h$.

The estimate counts edges with multiplicity. It survives intersection with any event of probability $1-o(1)$ by a union bound. Simplicity needs its own argument because repeated edges are allowed in the matching model.

[Sources and related work](references.md)
