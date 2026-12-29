# Uniform activity at a chosen positive cluster weight

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-303](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-303)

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

## Integer interpolation on the activity line

Take $10^8 z=(3361440,7829674,53583,y,119260)$. Each row multiplied by $10^{120}$ has integer coefficients and is affine in $y$ since only the edge $62$ is varied. The determinant divided by $1-q$ and multiplied by $10^{240}$ is $F(y)=Ay^2+By+C$, with coefficients in $\mathbb Z[q]$. Compute the product differences by univariate convolution of scaled rows, then replace each coefficient by its cumulative sum in increasing $q$ degree. This divides by $1-q$ since consecutive differences recover the original coefficients and the final sum vanishes. Thus
$$
 C=F(0),\quad 2A=F(2)-2F(1)+F(0),\quad B=F(1)-A-C.
$$
The coefficient signs in ascending degree through nine for $A,B,C,F(1531163)$ are respectively `++++++++00`, `-++++++++0`, `++++++++++`, `-+++++++++`. Higher degrees vanish. For endpoint checks write $D=10^{21}$ and $E_f(t)=\sum_{j=0}^{13}[q^j]f\,t^jD^{13-j}=D^{13}f(t/D)$. All these operations are integral.

## Feasibility for a positive fourth activity

For $q\ge0$, both $A,C$ are positive and strictly increasing. While $B<0$, the minimum occurs at $y=-B/(2A)>0$ with value $C-B^2/(4A)$. This is strictly increasing since $-B$ decreases. When $B\ge0$ the infimum is $C>0$. At $t=11207554721208725,11207554721208726$ the integer $E_B(t)$ is negative and $4E_A(t)E_C(t)-E_B(t)^2$ has signs minus and plus in order. Thus exactly one zero of the minimum occurs between the two parameters $t/D$. Below it two distinct real roots of the quadratic have positive sum and product, hence are positive. Any $y$ between them gives strictly positive covariance. At the zero there is exactly one feasible double root and no strict positive covariance. This optimizes only the specified activity line.

## Bundle and path identities

For a network on two terminals with private internal vertices, divide separated weights $q^k$ by $q^2$ and connected weights by $q$, retaining all edge factors. The ratio of the reduced connected sum to the reduced separated sum is its effective activity. This follows by gluing to an arbitrary configuration at the terminals and counting the components removed by identification. The connected case removes one component if both external terminals already communicate, and two otherwise. The separated case removes two. The reduced sums are polynomials with positive constant terms for a connected network, so replacement extends to zero.

A bundle of $m$ parallel edges of activity $v>0$ has effective activity $(1+v)^m-1$, by summing all nonempty subsets. For a chain of effective edges of reciprocal activities $x_i$, all edges present give connection. Omitting $j\ge1$ edges gives $j+1$ components and reduced exponent $j-1$, so the reciprocal effective activity is
$$
 X(q)=\frac{\prod_i(1+q x_i)-1}{q}=\sum_{j\ge1}e_j(x)q^{j-1}.
$$
Here $e_j$ is the elementary symmetric polynomial and $X(0)=\sum_i x_i$.

## Choosing a simple graph

Fix $q$ below the optimized transition and strictly positive. Take a positive $y$ in the feasible interval. For desired common activity $v>0$ a length-$l$ path has effective activity $w_l=q/((1+q/v)^l-1)\to0$. For each positive target activity $z$ use $m_l=\lfloor\log(1+z)/\log(1+w_l)\rfloor$ paths in parallel. The realized logarithm differs from $\log(1+z)$ by less than $\log(1+w_l)$, so the effective activities converge to the targets. Choose the same sufficiently large length for all five groups, so all multiplicities are positive and $l\ge2$. Give the paths private internal vertices, yielding a simple graph. Give each probe activity $v$. The determinant remains strictly negative by continuity of $P$ at the fixed $q$, giving positive covariance. The chosen length may depend on $q$.

[Sources and related work](references.md)
