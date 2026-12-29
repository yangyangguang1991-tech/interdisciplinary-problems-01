# One homogeneous graph for a closed interval of cluster weights

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-316](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-316)

## Graph and weights

Use [Heng Guo's eight-vertex graph](https://hexagonmath.org/pdf/2611.01368v1) on $0,\ldots,7$. In order, the five base groups are $\{0,1\}\times\{3,4,5\}$, $\{2\}\times\{3,4,5\}$, $\{6\}\times\{0,1\}$, $\{62\}$ and $\{7\}\times\{3,4,5\}$, each pair denoting an undirected edge. The two additional probes $01,67$ have positive activities $a,b$. Write $v_e$ for positive base activities. For probe state $i,j$ let
$$
 Z_{ij}=\sum_{S\subseteq E_{\rm base}} q^{k(S+i\,01+j\,67)-1}\prod_{e\in S}v_e
$$
where $k$ counts all components, including isolated vertices. Normalize the four masses $Z_{00},aZ_{10},bZ_{01},abZ_{11}$ by their sum $T$. Their determinant divided by $T^2$ is the inclusion covariance, by subtracting the product of the two marginals. The connected spanning law is obtained directly at $q=0$ with $0^0=1$.

## Polynomial orientation

Put $P=(Z_{10}Z_{01}-Z_{00}Z_{11})/(1-q)$. At $q=1$ all four $Z$ equal $\prod_e(1+v_e)$, so $P$ is a polynomial in all variables. Each single row has degree at most seven in $q$ and is multiaffine in the activities. Thus $P$ has degree at most thirteen in $q$ and at most two in each activity. The covariance is $-ab(1-q)P/T^2$. For $0\le q<1$ its sign is the opposite of that of $P$.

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

## A reproducible positive-coefficient allocation

Set $F=(\prod X_i^{2n_i})P$. For $S\subseteq\{1,\ldots,5\}$ form $H_S=2F_q+\sum_{i\in S}X_i^2F_{X_i}$. Each term $c q^j X^e$ contributes $2jc$ at $(j-1,e)$ if $j>0$ and $e_i c$ at $(j,e+\mathbf e_i)$ for $i\in S$. Construct $F$ by the reciprocal row products and cumulative summation in $q$ to divide by $1-q$. Among its $11417$ nonzero coefficients there are $22$ negatives at degree zero and two at degree one, none higher. Thus all coefficients of $H_S$ in degrees two and above are nonnegative.

The following finite integer algorithm specifies the certificate for both remaining degrees of each $H_S$, with no external payment table. Collect like terms first. Scale coefficients by $10^8$, write positive balances $a_u$ and absolute negative demands $b_e$. For every demand fix the list of pairs of initial positive keys $u,v$ with $u+v=2e$ and $u<e$ in lexicographic order. For each unprocessed demand compute
$$
 V_e=2\sum_{u,v}\lfloor\sqrt{a_u a_v}\rfloor .
$$
Choose the least pair $(V_e/b_e,e)$ in lexicographic order by rational comparison. Check $V_e>b_e>0$. For each listed pair deduct $x=\lceil a_u b_e/V_e\rceil$ and $y=\lceil a_v b_e/V_e\rceil$ from the respective balances, checking nonnegativity. Require the sum of $2\lfloor\sqrt{xy}\rfloor$ over this list to be at least $b_e$. Remove this demand, recompute the capacities, and repeat. Check a positive remaining balance sum in each row. Each list has disjoint pairs since $u$ determines its unique partner. The finite totals are $64$ rows, $576$ demands and $4664$ pairs counted with use. All square roots here mean integer square roots rounded down.

Indeed $xX^u+yX^v\ge2\lfloor\sqrt{xy}\rfloor X^e$ at positive reciprocal activities by the arithmetic-geometric mean inequality. The balance check prevents reuse. Each row is strictly positive by its leftover positive term. Therefore $H_S>0$ for all $q\ge0$ and positive $X$.

## Admissible motion

Let $0\le2X_i'\le X_i^2$ along a differentiable path with all $X_i>0$. Assign independent inclusion probabilities $p_i=2X_i'/X_i^2$ to the indices of a random subset $S$. Its expected $H_S$ equals $2F_q+\sum_i p_i X_i^2F_{X_i}=2\,dF/dq$. Positivity at all thirty-two corners therefore implies strict increase, including when some probabilities are zero or one. This computation uses the scaled polynomial $F$. Its positive scaling factor preserves signs but generally changes derivatives.

## Bundle and path identities

For a network on two terminals with private internal vertices, divide separated weights $q^k$ by $q^2$ and connected weights by $q$, retaining all edge factors. The ratio of the reduced connected sum to the reduced separated sum is its effective activity. This follows by gluing to an arbitrary configuration at the terminals and counting the components removed by identification. The connected case removes one component if both external terminals already communicate, and two otherwise. The separated case removes two. The reduced sums are polynomials with positive constant terms for a connected network, so replacement extends to zero.

A bundle of $m$ parallel edges of activity $v>0$ has effective activity $(1+v)^m-1$, by summing all nonempty subsets. For a chain of effective edges of reciprocal activities $x_i$, all edges present give connection. Omitting $j\ge1$ edges gives $j+1$ components and reduced exponent $j-1$, so the reciprocal effective activity is
$$
 X(q)=\frac{\prod_i(1+q x_i)-1}{q}=\sum_{j\ge1}e_j(x)q^{j-1}.
$$
Here $e_j$ is the elementary symmetric polynomial and $X(0)=\sum_i x_i$.

## The derivative of a series chain

For fixed positive $x_i$ all coefficients of $X$ are nonnegative, so $X'\ge0$. In $X^2$ the coefficient of $q^{j-2}$ includes a contribution $(2^j-2)e_j$ from all ways of splitting a $j$-element subset into two ordered nonempty disjoint parts. The remaining products have nonnegative coefficients. Since $2^j-2\ge2(j-1)$ for $j\ge2$, this proves $2X'\le X^2$ coefficientwise. Equivalently for joining subchains $X,Y$, the reciprocal is $Z=X+Y+qXY$. The inequalities on $X,Y$ imply $Z'\ge0$ and
$$
 Z^2-2Z'\ge qXY(X+Y)+q^2X^2Y^2\ge0.
$$
The argument covers constant parallel bundles as the individual segments.

## A single graph throughout the interval

Put $\tau=112075/10^{10}$ and $z^*=10^{-8}(3361440,7829674,53583,1531163,119260)$. Substitution in the reciprocal polynomial at $X_i^*=1/z_i^*$ gives $F(\tau,X^*)<0$. An exact sign check sums the terms $c\tau^j\prod_i(X_i^*)^{e_i}$ after multiplying by $10^{90}\prod_i(10^8 z_i^*)^{2n_i}$. All exponents $j$ are at most nine.

For common activity $v>0$ choose an integer $k$ and bundle activity $B=(1+v)^k-1$. Replace each base edge of group $i$ by a chain of $\ell_i=\lceil\log(1+\tau X_i^*)/\log(1+\tau/B)\rceil$ such bundles with private interior vertices. Give the probes activity $v$. At the endpoint the reciprocal activity satisfies
$$
 1+\tau X_i^*\le1+\tau X_i(\tau)<(1+\tau X_i^*)(1+\tau/B).
$$
As $k\to\infty$ the endpoint activities converge to the target, so a fixed finite $k$ makes the endpoint value strictly negative. Keep this graph unchanged. The series derivative bounds and admissible motion prove $F(q,X(q))\le F(\tau,X(\tau))<0$ on $[0,\tau]$. All reduction factors stay positive at zero. Thus the probe covariance is positive on the entire interval and its minimum is positive by continuity.

[Sources and related work](references.md)
