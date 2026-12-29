# An induced-subgraph recursion for the connected counts

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-307](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-307)

## Graph and weights

Use [Heng Guo's eight-vertex graph](https://hexagonmath.org/pdf/2611.01368v1) on $0,\ldots,7$. In order, the five base groups are $\{0,1\}\times\{3,4,5\}$, $\{2\}\times\{3,4,5\}$, $\{6\}\times\{0,1\}$, $\{62\}$ and $\{7\}\times\{3,4,5\}$, each pair denoting an undirected edge. The two additional probes $01,67$ have positive activities $a,b$. Write $v_e$ for positive base activities. For probe state $i,j$ let
$$
 Z_{ij}=\sum_{S\subseteq E_{\rm base}} q^{k(S+i\,01+j\,67)-1}\prod_{e\in S}v_e
$$
where $k$ counts all components, including isolated vertices. Normalize the four masses $Z_{00},aZ_{10},bZ_{01},abZ_{11}$ by their sum $T$. Their determinant divided by $T^2$ is the inclusion covariance, by subtracting the product of the two marginals. The connected spanning law is obtained directly at $q=0$ with $0^0=1$.

## No enumeration of subdivision vertices

Fix a probe state. On each base edge use present weight one and absent weight its length from $l=(26,10,909,39,265)$ in group order. These weights count subdivisions because only zero or one edge may be missing from each path. For each probe give weight one to the prescribed state and zero to its other state. For a nonempty vertex subset $W$ let $T(W)$ be the product of present-plus-absent weights over its induced edges, and $C(W)$ the corresponding connected sum. Set $T(\varnothing)=1$. Fix $v=\min W$. For $D\subset W$ let $B(D,W)$ be the product of absent weights across the induced cut. Then
$$
 C(W)=T(W)-\sum_{v\in D\subsetneq W} C(D)\,B(D,W)\,T(W\setminus D).
$$
Indeed every disconnected configuration has exactly one component of $v$, and this component, the cut and the remaining induced graph use disjoint edge variables. The singleton value is one. The recursion in increasing cardinality gives on the full set, in order $00,10,01,11$,
$$
\begin{aligned}
 C_{00}&=2745995003438988821,& C_{10}&=48532505376895461077,\\
 C_{01}&=350363554127435316515,& C_{11}&=6192298626368348601635 .
\end{aligned}
$$
Every unbroken path connects its original endpoints and each piece of a broken path reaches an endpoint. Thus the recursion counts exactly the connected spanning configurations of the subdivision, and the sign follows by multiplying diagonally.

[Sources and related work](references.md)
