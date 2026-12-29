# Attribution of the graph and the subdivision mechanism

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-298](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-298)

## Graph and weights

Use [Heng Guo's eight-vertex graph](https://hexagonmath.org/pdf/2611.01368v1) on $0,\ldots,7$. In order, the five base groups are $\{0,1\}\times\{3,4,5\}$, $\{2\}\times\{3,4,5\}$, $\{6\}\times\{0,1\}$, $\{62\}$ and $\{7\}\times\{3,4,5\}$, each pair denoting an undirected edge. The two additional probes $01,67$ have positive activities $a,b$. Write $v_e$ for positive base activities. For probe state $i,j$ let
$$
 Z_{ij}=\sum_{S\subseteq E_{\rm base}} q^{k(S+i\,01+j\,67)-1}\prod_{e\in S}v_e
$$
where $k$ counts all components, including isolated vertices. Normalize the four masses $Z_{00},aZ_{10},bZ_{01},abZ_{11}$ by their sum $T$. Their determinant divided by $T^2$ is the inclusion covariance, by subtracting the product of the two marginals. The connected spanning law is obtained directly at $q=0$ with $0^0=1$.

## What is inherited from the source

[Guo, version 1](https://hexagonmath.org/2611.01368v1) records the contribution under Heng Guo and credits GPT-6 Astra with finding the counterexample and Gemini 4 Carbon with preparing the draft. The graph, the positive edge-covariance example and the use of subdivision to obtain homogeneous activities belong to that source. Its provenance statement does not constitute independent validation.

In the connected spanning law replacing an edge by a path of length $l$ with private interior vertices gives one way to transmit the connection, and $l$ ways to break it without isolating an interior component. The latter have a single omitted edge, since two omissions would isolate the intervening segment. Factoring out $l$ leaves effective activity $1/l$. Applying this to all fifteen edges therefore evaluates the same four polynomials at reciprocals of the path lengths up to a common positive factor, which cancels in the covariance. Improving a length vector or isolating a different threshold does not confer priority for the underlying example. A cographic consequence addresses complements of spanning sets and leaves the analogous question for spanning forests distinct.

[Sources and related work](references.md)
