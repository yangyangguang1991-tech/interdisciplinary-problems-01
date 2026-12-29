# The additive growth exponent

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-018](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-018)

For additive cores the proposed form is $C_{\rm add}(h)=b(h)h^{\lambda+o(1)}$, with comparison roots approximately $0.43226$ and $0.47733$.

The coordinate argument uses the pairing idea of [Cambie, Gao, Kim and Liu](https://arxiv.org/pdf/2308.03748). The counting convention below is increasing lists without labels. Logarithms without a base are natural.

## Stable integer templates

Let $0<a_1<\cdots<a_n$ have subset sums separated by at least one for any two distinct subsets. Write $S_i=\sum_{j\le i}a_j$, $h_i=1+S_i-2^i$ and $h=h_n$. Then $h_i\ge0$ by packing. The first step is a finite bound for stabilization of the integer counts.

**A coordinate estimate.**
Put $N=1+S_k$, $a=a_k$. If $a<2^{k-1}$, the preceding subset sums in $[0,2a-1]$ are one-separated even on the circle of circumference $a$. Their positive pairwise differences $d$ satisfy $d\ge1$, $|d-a|\ge1$ and $2a-d\ge1$. Thus at most $\lfloor a\rfloor$ fit, so some preceding sum exceeds $2a-1$ and $N>3a$. The integer pairing version is due to Cambie, Gao, Kim and Liu.

Thicken all sums to unit intervals. The uncovered portion of $[0,N]$ has length $h_k$. Integrating its first Fourier character yields

$$
h_k\ge\frac{\sin(\pi/N)}{\pi/N}\prod_{j=1}^k 2\cos(\pi a_j/N).
$$

The chord of $\log_2(2\cos(\pi x))$ on $[0,1/3]$ gives a product at least $2^{k-3+3/N}$. For $N\ge2$ the sinc factor is at least $1-\pi^2/(6N^2)>1-1/N\ge2^{-3/N}$, the last bound by convexity on $[0,1/2]$. Hence $h_k>2^{k-3}$. Contraposition and $h_{k-1}=h_k+2^{k-1}-a_k$ imply by descent

$$
h\le2^{i-3}\quad\Longrightarrow\quad 2^{i-1}\le a_i\le2^{i-1}+h.
$$

**A finite list.**
Now take integers. Let $F(n,h)$ count increasing positive integer lists of length $n$ with distinct subset sums and total $2^n-1+h$. Denote its eventual constant value, once established, by $C(h)$. Let $m=4+\lceil\log_2(\max(1,h))\rceil$ and $n\ge m+h+1$. Enumerate $m$-element blocks $B$ consisting of $2^j(1+2u_j)$ for $0\le j<m$, $u_j$ nonnegative integers, with $c=2\sum_j2^ju_j\le h$. Let $T$ be the sum of the subset-sum set of $B$ with itself, allowing repetition. Enumerate ordered compositions of $h-c$ into positive parts, including the empty one for zero. Starting with $z=c$, accept a part $d$ precisely if $z-1-d\notin T$ and update $z$ to $z+d$. Pad between the block and the positive parts by unmodified powers of two to obtain length $n$. At position $i>m$ use $2^{i-1}$ plus the corresponding displacement.

To prove completeness, high displacements are nonnegative and total at most $h$. If a zero follows a high position $i$, the prefix sums through $i$ are distinct modulo $2^i$, since their span is below $2^{i+1}$ and a difference $2^i$ would collide after the next addition. Thus the prefix covers every residue. Evaluating the product of its generating factors at a primitive $2^i$-th root forces a weight congruent to $2^{i-1}$. By the coordinate estimate and ordering, only $a_i=2^{i-1}$ is possible. Positive high displacements therefore form a terminal segment of length at most $h$. At least the first high position is unmodified. The same residue argument at each order $2^j$, $1\le j\le m$, forces the low block to have all valuations $0,\ldots,m-1$.

Conversely these valuations preclude cancellation of the least valued term in a nonzero signed sum modulo $2^m$. Adding the unmodified powers preserves the property at successive levels. For a prefix of sum $2^k-1+z$, a collision with the next weight $2^k+d$ is equivalent, by complementation, to two old subset sums adding to $z-1-d$. Only low-block weights can enter this test since the target is less than $h$. This proves sufficiency. Sorting recovers the block and the positive segment uniquely. Thus $C(h)$ is computable by a finite sum independent of $n$.

**Translation series.**
Continue each block by unmodified powers forever. Its finite subset sums form $D$, containing every integer from $c$ on. Indeed the block sums give one representative modulo $2^m$ and have maximum $2^m+c-1$. Complementation gives $y\in D$ exactly when $c-1-y\notin D$, also for integers outside the initial interval. Put $A(D)=\{s\ge0:s+D\subset D\}$, allowing equality of sets. Then $s\in A(D)$ precisely when $c-1-s\notin D+D$. For any admissible high step put $E=z-c$ and $s=d-E$. A negative $s$ would give a target between $c$ and $h$, already represented in $D$. Thus $E$ updates to $2E+s$. The first positive displacement fixes the start of the finite tail. Reversing its translation parameters and padding by zeroes at higher indices gives

$$
\sum_{h\ge0} C(h)z^h
 =\sum_{(u_j)} z^c\prod_{i\ge0}\sum_{s\in A(D)}z^{2^i s}.
$$

Here the sum ranges over finite-support words indexed by valuations. Every coefficient is finite.

Let $b(h)$ count unordered representations of $h$ by powers of two, allowing repeated parts. This counts equivalently nonnegative sequences $(d_i)$ of finite support with $\sum_i 2^i d_i=h$. The unmodified core alone contributes $b(h)$ by the translation formula.

Use $B(z)=\prod_{j\ge0}(1-z^{2^j})^{-1}$, and for a finite odd-part word $w$ put $P_w(z)=\prod_{\ell\ge0}\sum_{s\in A(D)}z^{2^\ell s}$. Write $D_0=D$ and $S_0=A(D_0)$, and let $D_i$ denote the corresponding sumset formed by the sequence $2^jw_{i+j}$ for $j\ge0$.

**Comparison with binary partitions.**
Take $j=\lfloor\log_2(h/\log_2 h)\rfloor$ and $t=j/h$ for large $h$. Let $V_j(u)=u^j/(j!\,2^{j(j+1)/2})$. For integral $u\ge0$ we have $b(u)\ge V_j(u)$. Indeed, round down the multiplicities in the simplex for parts $2,4,\ldots,2^j$ and fill with ones. Each lattice point accounts for volume at most one. The upper estimate $b(h)\le e^{th}B(e^{-2t})$ follows by first choosing the parts at least two of total at most $h$. The multiplicity of one is then uniquely determined. Exponential weighting with the factor $e^{th}$ gives weight at least one to every such choice. Since $2^jt$ is bounded above and away from zero, the expansion $-\log(1-e^{-v})=-\log v+O(v)$ on the first $j$ factors and the summable tail give

$$
b(h)\le e^{th}B(e^{-2t})\ll V_j(h)e^j j!/j^j\ll V_j(h)\sqrt j .
$$

**A matching scale for the lower comparison.**
For each $i$ choose a legal shift $2^i v_i\in S_0$ with $v_i$ odd and eventually one. The partitions with these parts inject into the tail words. Expand the multiplicity of each part in binary, using the indicated subset of parts in each column. All sums are legal translations by addition and have unique expansions by the least valuation argument. Write $P^*(z)=\prod_i(1-z^{2^i v_i})^{-1}$, $c_*=\sum_i2^i(v_i-1)$. Then

$$
B=P^*Q,\qquad Q=\prod_i(1+z^{2^i}+\cdots+z^{(v_i-1)2^i}).
$$

The subset sums of these parts cover every integer at least $c_*$ by the residue argument. Thus, for any monomial of degree $d$ in $Q$, appending a fixed representation of $c_*+d$ injects the partitions counted by $[z^{h-c-c_*-d}]P^*$ into those at $h-c$. Summing separately over the $\prod_i v_i$ monomials gives

$$
[z^{h-c}]P_w\ge [z^{h-c}]P^*\ge b(h-c-c_*)/\prod_i v_i .
$$

**The additive share.**
If $D_0$ is additive, $S_0=D_0$ and $P_w=P^*$ with $v_i=w_i$, by the same binary expansion in both directions. Write $p(n)=[z^n]P^*$ and $q_d=[z^d]Q=q_{c-d}$. For each $0\le d\le c$ exactly one of $c-d,d-1$ lies in $D_0$ by complement symmetry. Accordingly $p(h-c)$ is bounded by either $p(h-d)$ or $p(h-1-(c-d))$ by appending a representation. Multiplying by $q_d$ and summing gives $p(h-c)\prod w_i\le b(h)+b(h-1)\le2b(h)$. Additivity passes to $D_{i+1}$ by considering even pairs. Also $2w_i\in D_i$ implies $w_i\in D_{i+1}$, so $w_i\ge w_{i+1}$. Summing by multiplicity gives

$$
C_{\rm add}(h)\le 2b(h)\prod_{\substack{3\le w\le h+1\\ w\ {\rm odd}}}(1-1/w)^{-1}
 \ll \sqrt h\,b(h)
$$

by the odd harmonic sum.

## Growth of additive words and sparse failures

Read the modified odd digits $w_1,\ldots,w_n$ from high valuation to low, including internal ones but starting at $w_1\ge3$. In this section $D_0=\mathbb N_0$ and $D_i=2D_{i-1}\cup(w_i+2D_{i-1})$. Let $c=\sum_i2^{n-i}(w_i-1)$. An insertion fails when $w_i\notin D_{i-1}$. The even-even and odd-odd sums show that $D_i$ is additive only if $D_{i-1}$ is additive and $w_i\in D_{i-1}$. Conversely these conditions handle all three parities of pairs. Thus additive final sets are exactly words with no failures.

### A continuous partition function.

Write $W(H)=1+\sum\prod_i w_i^{-1}$ over nonempty additive words of cost at most $H$. For each $i\ge2$, membership gives exactly one expansion

$$
 w_i=w_{i-1}+\sum_{j\le i-2}2^{i-1-j}e_{ij}w_j+2^{i-1}a_i,
 \qquad e_{ij}\in\{0,1\},\quad a_i\in\mathbb N_0 .
$$

Successive parities recover the bits and then the quotient. In particular the word is nondecreasing. For real $T>0$ define $Z(T)$ as follows. For each length $n$ integrate on $1\le x_1\le\cdots\le x_n\le e^T$ with measure $\prod_i dx_i/(2x_i)$. Take the expectation over independent fair bits $e_{ij}$ of the indicator of all inequalities

$$
       x_i\ge x_{i-1}+\sum_{j\le i-2}2^{i-1-j}e_{ij}x_j .
$$

Sum over $n\ge0$, including mass one for the empty word. Cutting at $e^T$ in the integral of length $T+U$, dropping interactions across the cut and rescaling the second interval gives $Z(T+U)\le Z(T)Z(U)$. Also $1\le Z(T)\le e^{T/2}$ by the simplex volumes. Dividing a long interval into fixed-length intervals and one remainder gives
$\lambda=\lim_{T\to\infty}\log Z(T)/T=\inf_{T>0}\log Z(T)/T$.

### Two explicit comparisons.

Put $I(a,s)=\frac12\int_a^\infty du/(u(2+u)^s)$ and $I(a,b,s)=I(a,s)-I(b,s)$. Then $\lambda$ lies between the roots obtained by setting the spectral radius of the first matrix and the scalar in the second formula equal to one:

$$
 M_s=\begin{pmatrix}I(3/4,2,s)&I(2,s)\\I(1,2,s)&I(2,s)\end{pmatrix},
 \qquad Q_s=\frac{1+2sI(1,s)}{8s^2}.
$$

Both decrease strictly from infinity to zero in the indicated comparisons. For the first, use monotonicity of positive matrices and the lower right entry near zero. For the second the integral representation below gives monotonicity.

For the lower bound take $1\le x_1\le2$, and at depth $i$ put $S=\sum_{j\le i}2^{i-j}x_j$, $r=x_i/S$. Write the next point as $uS$. Its random minimum allowed $u$ lies in $[r,1]$ and has expectation $(1+r)/2$. Distinguish the states $r\le1/2$ and $r>1/2$. The next state is the first exactly for $u\le2$ since $S'=(2+u)S$. Discount by $(S/S')^s$. Convexity and decrease of $I(a,2,s)$ in $a\le1$ and Jensen's inequality give the matrix lower bound. For $s$ below the first root truncate $u$ at some $B>2$ keeping the spectral radius above one. Weight nodes by the positive right eigenvector and by $S^{-s}$. Integrated child weight dominates parent weight, including the expectations over the new bits. Stop at the first $S>e^T/(2+B)$. The stopping depth is bounded for fixed $T$ since $S$ at least doubles. Then $S\le e^T$ and the resulting leaves give $Z(T)\gg_s e^{sT}$.

For the upper bound put $g_i=\log(x_i/x_{i-1})$, $x_0=1$. In rows $i=3,5,\ldots$ retain only the bit $e_{i,i-2}$. On a one it requires $g_i\ge\log(1+2e^{-g_{i-1}})$. The disjoint pairs of gaps contribute to the Laplace integral of $Z$ at $s$ a factor per pair of

$$
 \frac{1+\int_0^1(1+2v^{1/s})^{-s}\,dv}{8s^2}.
$$

Indeed integrate the second gap first with density $e^{-sg}/2$, average over the bit, and use $v=e^{-sg_{i-1}}$. Substituting $u=v^{-1/s}$ gives $Q_s$. The at most two unpaired gaps have finite integrals. Integrating the final slack in $T$ contributes $1/s$. Thus $Q_s<1$ gives a finite Laplace integral and $\lambda\le s$.

For reproducibility substitute $z=2/(2+u)$ and expand $1/(1-z)$ to obtain

$$
          2I(a,s)=(2+a)^{-s}\sum_{j\ge0}
                  \frac{(2/(2+a))^j}{s+j}.
$$

After $n$ terms the omitted series before the prefactor is at most $z_0^n/((s+n)(1-z_0))$ with $z_0=2/(2+a)$. The rational enclosure procedure encloses the prefactor by the series for twice the inverse hyperbolic tangent at $(1+a)/(3+a)$ and the exponential series, with geometric tail bounds. The diagonal entries of $M_s$ are below one at both endpoints tested. The sign of $\det(I-M_s)$ changes from negative to positive between $0.43226$ and $0.43227$. The sign of $1-Q_s$ changes the same way between $0.47733$ and $0.47734$. In particular $\lambda>0.4$.

### From integer words to the integral.

In $[Y,Ye^L)$ restart the word with no previous constraints, summing $\prod w_i^{-1}$ over additive words. For fixed $L$ this sum tends to $Z(L)$ as $Y\to\infty$. At fixed length split all odd integers by residues modulo $2^{\max(1,n-1)}$. Conditional on earlier residues, each new odd residue modulo $2^{i-1}$ chooses the $i-2$ bits bijectively by successive parities. The remaining condition is precisely nonnegativity of the quotient. Riemann sums on each residue grid therefore have the stated limit. Equalities and constraint boundaries are hyperplanes of measure zero. Doubling the weight of each letter gives an unconstrained nondecreasing sum bounded by $\prod_{Y\le w<Ye^L,\ w\ {\rm odd}}(1-2/w)^{-1}=O_L(1)$ for large $Y$, proving a uniform geometric length tail. Restarting at successive intervals of log length $L$ relaxes the constraints. Initial bounded digits have a finite product since all are at least three. As $w_i\le H+1$, this proves $\limsup\log W(H)/\log H\le \log Z(L)/L$ for every $L$.

### Mass away from the two ends.

Fix $\epsilon>0$. Restrict the continuous integral to words satisfying, for every $i$,

$$
 i\log3\le\log x_i+\epsilon T,\qquad
 (n-i)\log2\le T-\log x_i+\epsilon T .
$$

The discarded mass is $o(e^{\lambda T})$. For a failure of the first inequality cut at $u=\lceil\log x_i\rceil$ capped at $T$. There must be at least $a(u-1+\epsilon T)$ points to its left, with $a=1/\log3$. Dropping restrictions in this part and weighting each point by $2a$ bounds that mass by
$\exp(a(1-\log(2a))u-a\log(2a)\epsilon T+O(1))$.
The complementary interval contributes at most $K_\eta e^{(\lambda+\eta)(T-u)}$ for every $\eta>0$ by the limit just proved. For the second failure cut at $\lfloor\log x_i\rfloor$ and apply the same estimate to the final interval with $a=1/\log2$. The two rates $a(1-\log(2a))$ are below $0.4$, and $2a>1$. Taking $\eta$ sufficiently small compared with $\epsilon$ and summing over $O(T+1)$ cuts proves the claim. Retained words have $n=O(T)$ and mass at least $(1-o(1))e^{\lambda T}$.

### Reverse rounding with an arbitrary initial set.

This version also works after earlier failures. Let $A$ be the set of legal translations of the initial infinite sumset, and take an integer $S\ge1$ at least its finite weight sum, so $[S,\infty)\cap\mathbb Z\subseteq A$. The empty initial word permits $S=1$. When $w\in A$, the new translation set after insertion is exactly $2A\cup(w+2A)$. Indeed the extra test $a+w\in A$ for an odd translation $w+2a$ follows by closure under addition. Also $A$ lies in the sumset since zero is represented.

Set $M=Se^{2\epsilon T}$, $q_1=2$, $q_i=2^{i-1}$ for $i\ge2$. Define successively

$$
 E_i=q_i(S+1)+\sum_{j<i}2^{i-1-j}E_j,\qquad \Delta_i=E_i-q_i .
$$

Take the smallest $w_i\ge Mx_i+\Delta_i$ in the odd residue class specified by the row bits and the previous rounded letters, modulo $q_i$. Then $w_i\le Mx_i+E_i$. The reserve in $\Delta_i$ leaves quotient at least $S$ in the row expansion, and the first letter is already at least $S$. By induction every inserted letter is a legal translation, hence succeeds. The recurrence gives $E_i\le 2\cdot3^i(S+1)$ by substitution. The first end condition gives $w_i=Mx_i(1+O(e^{-\epsilon T}))$ uniformly. Given the rounded output one recovers every bit. Each inverse coordinate has width at most $q_i/M$. The probability of its mask times the density factor $1/2$ is $1/q_i$, so the inverse mass is at most $(1+o(1))\prod_i w_i^{-1}$, using $n=O(T)$. The second end condition bounds $2^n S+\sum_i2^{n-i}w_i$ by $Se^{(1+3\epsilon+o(1))T}$, including the initial term by taking $i=1$ and using $x_1\ge1$.

With the empty initial word take $T=\log H/(1+4\epsilon)$. The rounded words have cost at most $H$ eventually. Letting $\epsilon$ tend to zero proves $\log W(H)/\log H\to\lambda$. For each additive word the coefficient comparisons of this manuscript put its contribution between $b(h-2c)/\prod w_i$ and $2b(h)/\prod w_i$. If $c\le h/(\log h)^2$, the simplex estimates with $j=\lfloor\log_2(h/\log_2 h)\rfloor$ give
$b(h-2c)/b(h)\gg(1-2c/h)^j/\sqrt j=h^{-o(1)}$.
Using this smaller cutoff below and $H=h$ above proves the claimed additive exponent without a local limit assumption.

### Rational numerical bounds

Use $64$ terms at each occurrence of the positive $z_0$-series, with the stated tail bound. To enclose $\log(2+a)$ use $128$ terms $2u^{2j+1}/(2j+1)$ from $j=0$ with $u=(1+a)/(3+a)$, adding at most $2u^{257}/(257(1-u^2))$ on the upper side. For $v=s\log(2+a)$ here $0<v<1$. Enclose $e^v$ by the sum through degree 32 and add at most $v^{33}/(33!(1-v/34))$ on the upper side. Invert the positive interval for the prefactor. In computing $I(a,b,s)$ use the upper endpoint of the subtrahend for the lower difference and conversely. The signs of the two determinant bounds then decide which side of one contains the larger eigenvalue, since the smaller eigenvalue is at most the smaller diagonal entry.

## Transferring the rate

Halving the even-even sums at each step shows that every shorter prefix in reverse valuation order of an additive word remains additive. Thus the continuous mass bounds pertain to exactly the required words. The upper and lower coefficient comparisons use cutoffs $h$ and $h/(\log h)^2$ whose logarithms differ by $2\log\log h=o(\log h)$. Both tend to infinity, and their exponents therefore agree. This yields $\log(C_{\rm add}(h)/b(h))/\log h\to\lambda$.

[Source notes and prior work](references.md)
