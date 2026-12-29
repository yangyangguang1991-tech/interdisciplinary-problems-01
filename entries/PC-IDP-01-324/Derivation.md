# Two rational checks of the insertion formula

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-324](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-324)

## Graph and weights

Use [Heng Guo's eight-vertex graph](https://hexagonmath.org/pdf/2611.01368v1) on $0,\ldots,7$. In order, the five base groups are $\{0,1\}\times\{3,4,5\}$, $\{2\}\times\{3,4,5\}$, $\{6\}\times\{0,1\}$, $\{62\}$ and $\{7\}\times\{3,4,5\}$, each pair denoting an undirected edge. The two additional probes $01,67$ have positive activities $a,b$. Write $v_e$ for positive base activities. For probe state $i,j$ let
$$
 Z_{ij}=\sum_{S\subseteq E_{\rm base}} q^{k(S+i\,01+j\,67)-1}\prod_{e\in S}v_e
$$
where $k$ counts all components, including isolated vertices. Normalize the four masses $Z_{00},aZ_{10},bZ_{01},abZ_{11}$ by their sum $T$. Their determinant divided by $T^2$ is the inclusion covariance, by subtracting the product of the two marginals. The connected spanning law is obtained directly at $q=0$ with $0^0=1$.

## Two mergers

For $q>0$ use the probability law of the base with the probes absent. Let $X,Y$ indicate connectivity within each of the two tested pairs, and $I$ indicate that the endpoints form two distinct components each containing one endpoint of each probe, allowing other unmarked vertices. Write $h=1-q$. Forcing the first edge divides the weight by $q$ precisely when $X=0$. Thus $Z_{10}/Z_{00}=\mathbb E(1-hX)/q$, with the corresponding expression for $Y$. When both individual insertions merge, the second merge is redundant exactly for $I=1$. This replaces the joint multiplier $q^{-2}$ by $q^{-1}$ on that event. Consequently
$$
 \frac{Z_{11}}{Z_{00}}=\frac{\mathbb E[(1-hX)(1-hY)-hI]}{q^2},
 \qquad
 \operatorname{Cov}({\bf1}_{01},{\bf1}_{67})
 =\frac{ab Z_{00}^2 h}{q^2 T^2}\left(h\operatorname{Cov}(X,Y)-\mathbb E I\right).
$$

## Computing the four rows

For each subset of the fifteen base edges merge the corresponding vertex labels. Let $k$ be the number of distinct final labels minus one. Let $a_0,b_0$ be the indicators that the two endpoints of the respective probes have different labels. Let $i_0$ indicate that both indicators are one and the two unordered sets of endpoint labels agree. The exponents in rows $00,10,01,11$ are
$$
 k,\quad k-a_0,\quad k-b_0,\quad k-a_0-b_0+i_0.
$$
Indeed in the last case exactly one merge is redundant when $i_0=1$. Store these exponents together with the five counts of absent edges. There are respectively $900,860,956,895$ distinct keys after collecting identical terms. A record of multiplicity $m$, absence vector $u$ and exponent $k'$ contributes
$$
 m q^{k'}\prod_{j=1}^5 z_j^{n_j-u_j},\qquad n=(6,3,2,1,3)
$$
for group activities $z_j$. Equivalently multiply the row by $\prod_j X_j^{n_j}$ with $X_j=1/z_j$ to obtain the monomial $m q^{k'}X^u$.

## Comparing probabilities with a common denominator

Use the activities $10^{-8}(3361440,7829674,53583,1531163,119260)$ in group order. At either $q=1/100000$ or $q=112075/10^{10}$ every subset has rational mass. Write $q=n/d$ in positive integers and multiply each $Z$ by $10^{120}d^7$. The contribution of a subset of exponent $j$ is then the product of its selected activity numerators times $10^{8(15-|S|)}n^j d^{7-j}$. In the base row separately accumulate totals $W,W_X,W_Y,W_{XY},W_I$ with the corresponding indicator weights. The scaled rows satisfy the integer identity
$$
 n^2(Z_{11}Z_{00}-Z_{10}Z_{01})
 =(d-n)^2(W_{XY}W-W_XW_Y)-d(d-n)W_IW,
$$
where all rows on the left use the same scale. This follows by multiplying the insertion formula by $n^2T^2/(ab)$ and restoring the common row scale. It checks the covariance for every positive pair of probe activities simultaneously. In particular the two parameter choices require no numerical tolerance. For each of the two cluster weights, use the three pairs $(a,b)=(1,1),(3/17,2/5),(1/1000,1/1000)$. In each case the joint mass divided by $T$ minus the product of the marginals equals $ab(Z_{11}Z_{00}-Z_{10}Z_{01})/T^2$. Positivity is common to the three substitutions because the determinant is positive at both tested cluster weights.

[Sources and related work](references.md)
