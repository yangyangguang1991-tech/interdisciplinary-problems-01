# An explicit crossing at the independent endpoint

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-311](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-311)

## Graph and weights

Use [Heng Guo's eight-vertex graph](https://hexagonmath.org/pdf/2611.01368v1) on $0,\ldots,7$. In order, the five base groups are $\{0,1\}\times\{3,4,5\}$, $\{2\}\times\{3,4,5\}$, $\{6\}\times\{0,1\}$, $\{62\}$ and $\{7\}\times\{3,4,5\}$, each pair denoting an undirected edge. The two additional probes $01,67$ have positive activities $a,b$. Write $v_e$ for positive base activities. For probe state $i,j$ let
$$
 Z_{ij}=\sum_{S\subseteq E_{\rm base}} q^{k(S+i\,01+j\,67)-1}\prod_{e\in S}v_e
$$
where $k$ counts all components, including isolated vertices. Normalize the four masses $Z_{00},aZ_{10},bZ_{01},abZ_{11}$ by their sum $T$. Their determinant divided by $T^2$ is the inclusion covariance, by subtracting the product of the two marginals. The connected spanning law is obtained directly at $q=0$ with $0^0=1$.

## Polynomial orientation

Put $P=(Z_{10}Z_{01}-Z_{00}Z_{11})/(1-q)$. At $q=1$ all four $Z$ equal $\prod_e(1+v_e)$, so $P$ is a polynomial in all variables. Each single row has degree at most seven in $q$ and is multiaffine in the activities. Thus $P$ has degree at most thirteen in $q$ and at most two in each activity. The covariance is $-ab(1-q)P/T^2$. For $0\le q<1$ its sign is the opposite of that of $P$.

## Two mergers

For $q>0$ use the probability law of the base with the probes absent. Let $X,Y$ indicate connectivity within each of the two tested pairs, and $I$ indicate that the endpoints form two distinct components each containing one endpoint of each probe, allowing other unmarked vertices. Write $h=1-q$. Forcing the first edge divides the weight by $q$ precisely when $X=0$. Thus $Z_{10}/Z_{00}=\mathbb E(1-hX)/q$, with the corresponding expression for $Y$. When both individual insertions merge, the second merge is redundant exactly for $I=1$. This replaces the joint multiplier $q^{-2}$ by $q^{-1}$ on that event. Consequently
$$
 \frac{Z_{11}}{Z_{00}}=\frac{\mathbb E[(1-hX)(1-hY)-hI]}{q^2},
 \qquad
 \operatorname{Cov}({\bf1}_{01},{\bf1}_{67})
 =\frac{ab Z_{00}^2 h}{q^2 T^2}\left(h\operatorname{Cov}(X,Y)-\mathbb E I\right).
$$

## A quantitative lower bound at one

Taking the limit in the polynomial identity gives $P(1)=Z_{00}(1)^2\mathbb E_{q=1}I$. With exactly $06,13,37$ open the components containing marks are $\{0,6\}$ and $\{1,3,7\}$. This contributes $v_{06}v_{13}v_{37}/\prod_e(1+v_e)$ to the crossing probability. Hence
$$
 P(1)\ge v_{06}v_{13}v_{37}\prod_e(1+v_e)>0.
$$
The full covariance vanishes at one and its derivative there is $abP(1)/T(1)^2>0$. It therefore approaches zero from negative values immediately to the left.

[Sources and related work](references.md)
