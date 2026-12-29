# Certification of the local transition maximum

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-319](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-319)

## Graph and weights

Use [Heng Guo's eight-vertex graph](https://hexagonmath.org/pdf/2611.01368v1) on $0,\ldots,7$. In order, the five base groups are $\{0,1\}\times\{3,4,5\}$, $\{2\}\times\{3,4,5\}$, $\{6\}\times\{0,1\}$, $\{62\}$ and $\{7\}\times\{3,4,5\}$, each pair denoting an undirected edge. The two additional probes $01,67$ have positive activities $a,b$. Write $v_e$ for positive base activities. For probe state $i,j$ let
$$
 Z_{ij}=\sum_{S\subseteq E_{\rm base}} q^{k(S+i\,01+j\,67)-1}\prod_{e\in S}v_e
$$
where $k$ counts all components, including isolated vertices. Normalize the four masses $Z_{00},aZ_{10},bZ_{01},abZ_{11}$ by their sum $T$. Their determinant divided by $T^2$ is the inclusion covariance, by subtracting the product of the two marginals. The connected spanning law is obtained directly at $q=0$ with $0^0=1$.

## Polynomial orientation

Put $P=(Z_{10}Z_{01}-Z_{00}Z_{11})/(1-q)$. At $q=1$ all four $Z$ equal $\prod_e(1+v_e)$, so $P$ is a polynomial in all variables. Each single row has degree at most seven in $q$ and is multiaffine in the activities. Thus $P$ has degree at most thirteen in $q$ and at most two in each activity. The covariance is $-ab(1-q)P/T^2$. For $0\le q<1$ its sign is the opposite of that of $P$.

## Independent activity perturbations 
Use the center $z^0$ with five numerators

$$
\begin{gathered}
 33614465914836266,\quad78296897532411714,\quad535832704078626,\\
 15311663888535275,\quad1192598373591152
\end{gathered}
$$

over $10^{18}$. Even if each of the fifteen edge activities is allowed to vary independently within relative error $10^{-25}$ about its assigned center, the transition satisfies

$$
11207554721383137<10^{21}q_c<11207554721383138 .
$$

In the larger box of relative radius $10^{-10}$ there is still exactly one interior transition, without asserting the same narrow bracket there. In each assertion the weights are arbitrary fixed points of the box as $q$ varies.

Here are the certificate and the verification of its sufficiency. At the center let $A_j,B_j$ be cumulative sums through degree $j$ of the products $Z_{10}Z_{01},Z_{00}Z_{11}$ respectively after multiplying by $10^{540}$. For $R=10^{10},10^{25}$ put

$$
L_j=(R-1)^{30}A_j-(R+1)^{30}B_j,\qquad
 U_j=(R+1)^{30}A_j-(R-1)^{30}B_j .
$$

Each summand has degree at most thirty in the individual activities and a nonnegative coefficient before subtraction. These integers therefore enclose every coefficient of $10^{540}R^{30} P$ throughout the box. The degree is at most 13 since each row has degree at most seven and the numerator vanishes at one.

The integer comparisons are $U_0<0$, $\sum_{j=0}^{13}L_j>0$ and $S_i=\sum_{j=1}^i j L_j>0$ for each $1\le i\le13$. The derivative is bounded below, in the same scaling, by

$$
(1-q)\sum_{i=1}^{12}S_i q^{i-1}+S_{13}q^{12}>0
        \quad(0\le q\le1).
$$

Thus the zero exists and is unique. For the smaller box evaluate the polynomial with coefficients $U_j$ at the lower endpoint and that with coefficients $L_j$ at the upper. Their signs are negative and positive. All endpoint evaluations clear the denominator by multiplying by $10^{21\cdot13}$. The calculation enumerates all $32768$ subsets and uses no numerical root solver for certification. Grouping equal powers at the center is valid because the independent perturbations are bounded term by term before collecting. This does not settle monotonicity on the entire fifteen-dimensional orthant or the largest possible transition.

## A strict local maximum with fifteen free activities

Here is a certificate for a local optimization problem on the fixed eight-vertex graph of Guo. The probes are unchanged. Use the five edge groups in the order of the activity table above. For full precision let $(c_1,\ldots,c_5,q_0)$ be the following integers in row order, each divided by $10^{60}$. The subscript on $q_0$ in this section denotes the rational reference value only.

$$
\begin{array}{r}
33614465914836256300134787475277872732557753593545814885613\\
78296897532411693214894503646381736211475516844414557534245\\
535832704078625425074724326043784942997505175409875535617\\
15311663888535274817547071413011987695972792443042198907014\\
1192598373591151447045168479110504724630759850540234573906\\
11207554721383137849521847106919680349533455339566168156
\end{array}
$$

Put $v_i=c_{j(i)}(1+x_i)$ for each of the fifteen edges separately, where $j(i)$ is its group, and write $q=q_0(1+y)$. In the entire closed box $\|x\|_\infty\le10^{-12}$, the transition $q_c(x)$ from positive to negative probe covariance has a unique maximizer. It is strictly interior, with $\|x\|_2<10^{-32}$ at the maximizer. Its maximum value $q_{\rm loc}$ satisfies

$$
A<10^{50}q_{\rm loc}<A+2,\qquad
  A=1120755472138313784952184710691968034953345533.
$$

All fifteen coordinates are free. No optimization over graphs or over activities outside this box is asserted.

## Determinant and normalization

In this section $P$ denotes a locally normalized determinant difference. It differs from the earlier polynomial by the factor $(1-q)/S$ on the stated box. The reference normalization $S$ is specified below.

For a subset of the fifteen base edges and a fixed probe state $a,b$, let the exponent be the number of components after inserting the prescribed probes, minus one. Write $Z_{ab}$ for the sum of $q$ to this exponent times the product of the selected base activities, omitting the two probe activities. Put

$$
S=(Z_{10}Z_{01}+Z_{00}Z_{11})(0,0),\qquad
 P=(Z_{10}Z_{01}-Z_{00}Z_{11})/S
$$

in the coordinates $(x,y)$. Thus $S>0$ is fixed and the sign of $P$ is opposite to that of the covariance. Each center activity differs relatively by less than $10^{-14}$ from the center in the fifteen-activity calculation (relative to the new value). Hence this whole box is inside the old relative $10^{-10}$ box, since $(10^{-12}+10^{-14})/(1-10^{-14})<10^{-10}$. The single-transition result there applies pointwise throughout.

## Checks at a rational point

The finite derivative test requires at $(0,0)$

$$
\begin{gathered}
 |P|<10^{-60},\quad |P_{x_i}|<10^{-60},\qquad
 4\cdot10^{-7}<P_y<5\cdot10^{-7},\\
                 P_{xx}-4\cdot10^{-8}I\ \text{is positive definite}.
 \end{gathered}
$$

For clarity, a monomial of value $w$ at the center with exponent vector $\nu$ in the sixteen multipliers has derivatives $w\nu_i$ and $w(\nu_i\nu_j-{\bf1}_{i=j}\nu_i)$. The code sums these data over all $32768$ base subsets in each of the four probe states and uses the product rule. Each single table has common denominator $10^{60\cdot22}$ from fifteen edges and at most seven component powers. The extra zeroth index in the computation records values. When one index is zero the product formula counts a first derivative twice, and when both are zero it counts the value four times. The program divides out these factors. For the matrix test, clear denominators, divide by a common positive integer and use fraction-free symmetric elimination. The update $(a_{00}a_{ij}-a_{i0}a_{0j})/d$ uses $d=1$ initially and the preceding pivot thereafter. All divisions are checked. Each updated matrix is a positive multiple of the Schur complement if the current and preceding pivots are positive. All fifteen pivots are positive, proving the assertion by completing squares.

## From one point to an entire box

Each product monomial has total degree at most $44$, activity exponents at most two, and $q$ exponent at most fourteen. Before subtraction the sum of the absolute center weights normalized by $S$ is one. For a relative change bounded by $u=10^{-12}$ or $10^{-46}$, the change of any remaining multiplier product from one is at most $(1+u)^{44}-1<45u$ by binomial expansion. Thus on the stated activity box and $|y|\le10^{-46}$, the change of each entry of $P_{xx}$ is at most $4\cdot45\cdot10^{-12}$. The operator norm change is at most fifteen times this amount. Also the change in $P_y$ is at most $14\cdot45\cdot10^{-12}$. Consequently

$$
P_{xx}\succeq 2\cdot10^{-8}I,\qquad P_y>3\cdot10^{-7}.
$$

At $x=0$ alone, varying $y$ changes each component of $P_x$ by at most $2\cdot45\cdot10^{-46}$. In particular $\|P_x(0,y)\|_2<10^{-42}$.

For each such $y$ let $m(y)$ be the minimum of $P(x,y)$ on the compact box. The minimizer is unique by strict convexity. Integrating the Hessian along a segment gives

$$
P(x,y)\ge P(0,y)-10^{-42}\|x\|_2+10^{-8}\|x\|_2^2 .
$$

Thus the minimizer has norm at most $10^{-34}$ and lies in the interior. The drop from $P(0,y)$ is at most $10^{-76}$ by minimizing the quadratic. The minimum is continuous by uniform continuity and increases by at least $3\cdot10^{-7}$ times the increment in $y$, by taking minima in the uniform pointwise comparison. At $y=-10^{-46}$ the center is negative. At $y=10^{-46}$ the center exceeds $3\cdot10^{-53}-10^{-60}$, so the minimum is positive. There is exactly one zero of $m$. At this zero all activity vectors except the unique minimizer have strictly positive determinant difference. The single-transition property therefore places their transitions strictly below the one at the minimizer. Rounding the two rational endpoints outwards proves the displayed bracket. Since permutations of the symmetric vertices preserve the box and the objective, uniqueness forces equal values within every edge orbit, without assuming that symmetry in the optimization.

## Necessity of the minimum argument

At a stationary point of the implicit transition $P(x,y(x))=0$, the gradient $P_x$ vanishes because $P_y>0$. Differentiating once more gives $D^2 y=-P_{xx}/P_y$, negative definite at the certified point. This certifies strict local curvature. To deduce uniqueness on the closed box one must also exclude boundary extrema. The preceding lower bound gives the explicit boundary separation $10^{-8}\|x\|_2^2-10^{-42}\|x\|_2>0$ whenever $\|x\|_\infty=10^{-12}$. It applies at the zero of the minimum, and the single-transition sign then excludes every boundary point as a maximizer. There is no conclusion outside the specified box.

[Sources and related work](references.md)

## Nesting the parameter boxes

For each of the five coordinates the relative difference of centers is below $2\cdot10^{-15}$. A relative change at most $10^{-12}$ at the refined center changes the coarse value by at most $2\cdot10^{-15}+(1+2\cdot10^{-15})10^{-12}<10^{-10}$ in relative terms. Thus the entire refined box lies in the single-transition range. The curvature test establishes only a local maximum.
