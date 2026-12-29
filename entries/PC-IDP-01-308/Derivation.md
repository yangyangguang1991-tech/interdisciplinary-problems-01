# A strict improvement beyond the one-edge optimum

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-308](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-308)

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

## Changing all five groups

For $10^{18}z$ take
$$
\begin{aligned}
 (&33614465914836266,78296897532411714,535832704078626,\\
  &15311663888535275,1192598373591152).
\end{aligned}
$$
The same convolution with row scale $10^{270}$ gives the signs `-+++++++++` in ascending powers through nine for $10^{540}P$, followed by zeros. Its two scaled evaluations at $11207554721383137,11207554721383138$ have signs minus and plus, respectively. Thus strict increase gives one transition in that interval divided by $D$. Its excess over the line optimum exceeds $(11207554721383137-11207554721208726)/D=174411/D$. The full fifteen-dimensional problem includes this grouped choice. Consequently no point on the original line can be a global maximizer.

[Sources and related work](references.md)
