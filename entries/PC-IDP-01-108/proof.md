# The two-point certificate optimum

For two-point predictors on $0,z$ of mean $m$ with $0<m<z$ and $0.675\le z\le0.70$, the deterministic certificate optimum has two branches and is attained on both.

The four-constraint upper bound is sharp for the larger means. The other branch also requires the mixed test between the second and third records. Both branches admit one-dimensional record vectors.

## Setting

What can conditional resampling certify about the most frequent element? The numerical targets are benchmarks in an existing method. Stronger public estimates are cited.

## The certificate and its limits

For a finite family $\mathcal F$ closed under union with nonempty union, the frequency of $i$ is $\Pr(i\in A)$ for uniform $A\in\mathcal F$. The Frankl target is at least one half. The certificates here concern smaller constants. The conditional resampling argument and its five-class entropy estimates come from Yaoran Yang and Yutong Zhang. The bounds of Correia, Long, Shao and Zhou, and Dumitru give comparisons for this method.

Suppose a test uses the left side $(g_i+g_j)/2+\langle v_i,v_j\rangle$. Under $v_i'=v_i+w$, $g_i'=g_i-2\langle v_i,w\rangle-\lVert w\rVert^2$, expansion proves exact invariance. For independent identically distributed records the expected test value is $\mathbb E g+\lVert\mathbb E v\rVert^2$. Discarding the square before recentering can lose information.

For the proposed two-point calculation let $h(x)=-x\log x-(1-x)\log(1-x)$, $p=m/z$, $a=p^2(1-z^2)$, $b=2p(1-p)$, $c=(1-p)^2$, $s=2z/(1+z)$. These are the three sorted pair weights after multiplying by $1-xy$. Put $T=(2^{4/3}-1)^{-1}$ and $M=\log2-3\log((1+T)/2)$. The optimum in the deterministic inner-product certificate model is

$$
5p h(z)-6a[h(s)+s\log2]-6b h(z)+K.
$$

Write $A_0=\sqrt M$, $B_0=\sqrt{\log2}$ and set
$$
K=\begin{cases}
 a^2M/(a+c)+b\log2, & aA_0\ge(a+c)B_0,\\
 (aA_0+bB_0)^2/(a+b+c), & aA_0<(a+c)B_0.
\end{cases}
$$
Here $0<m<z$ and $0.675\le z\le0.70$. The last section gives both the upper bound and matching records. A negative value obstructs this certificate model only. It supplies no union-closed counterexample. The certificate checks concern rational data and directed error bounds. The entropy argument below uses both the coverage and pair checks.

## Entropy reduction and the deterministic record model

The conditional resampling device, the grouping into five classes and the supporting-plane method are due to Yang and Zhang. We state the reduction explicitly, using natural logarithms throughout.

**From sets to a single coordinate.** 
Let $X,Y$ be independent uniform family members and $Z=X\cup Y$. Read coordinates in a fixed order. At a given position let $x,y$ be the two conditional absence probabilities given the respective pasts. Write $m=\mathbb E x$, $e=\mathbb E h(x)$. Given these histories the union bit $J$ vanishes with probability $xy$. When it is one the three input states, in absence notation $10,01,00$, have unnormalized masses

$$
P=(x(1-y),(1-x)y,(1-x)(1-y)).
$$

At each coordinate fix a finite label law $\lambda$ independent of the two pasts. For each pair of pasts choose distributions $R_j$ on these states, with mixture $R=\sum_j\lambda_jR_j$ positive on the true support. Use the empty label on a vacant union bit. Otherwise give state $d$ label $j$ with probability $\lambda_j R_j(d)/R(d)$, independently over positions given the two sets. Write $G$ for the label word. Given $(Z,G)$ resample two independent input pairs $A,B$ from the conditional law. The four outputs are $U_{ij}=A_i\cup B_j$.

Given all pasts of the four inputs and the label word up to this position exclusively, let $z_0$ be the chance of $J=0$. Conditional on $J=1$ let $\nu$ be the law of states and label $(a,b,j)$, with reference $\nu^0=\lambda_j R^A_j(a)R^B_j(b)$. Combine these into the four classes $a,b\le2$ and one other class, with probabilities $q,\rho$. Write $t=z_0/(1-z_0)$, suppressing terms multiplied by $1-z_0$ when $z_0=1$. Define

$$
\begin{aligned}
 \Lambda(t,s)&=(t+s)\log(t+s)-t\log t-s\log s,\\
 W(t,q)&=\Lambda(t,1)+\sum_{i=1}^4(h(q_i)-\Lambda(t,q_i)),\\
 \Delta&=5e+6\mathbb E\sum_d P_d\log R(d)+\mathbb E[J(W(t,q)+3D(q\Vert\rho))].
 \end{aligned}
$$

Use zero for $0\log0$ and infinite divergence for failure of absolute continuity. Then

$$
\sum_{i,j} H(U_{ij})+3H(Z)-7H(X)\ge\sum_k\Delta_k .
$$

Indeed conditional independence and the preserved input marginals give

$$
H(A,B,G)=4H(X)+2H(G\mid X,Y)-H(Z)-H(G\mid Z).
$$

Its local term is the expectation of $h(z_0)+(1-z_0)H(\nu)$. Conditioning each output on the entire past only lowers its entropy contribution, and the sum of those conditional entropies is $3h(z_0)+(1-z_0)W(t,q)$ before averaging. Eliminating $3h(z_0)$ leaves

$$
5H(X)+6H(G\mid X,Y)-3H(G\mid Z)+\sum_k\mathbb E[J(W-3H(\nu))].
$$

Bound $H(G\mid Z)$ above by cross entropy against independent labels of law $\lambda$ at occupied sites. Expand half of $6H(G\mid X,Y)$ for each resampled pair using the label rule. The log terms at an occupied site combine to $3\log R^A(a)+3\log R^B(b)-3\log\nu^0(a,b,j)$. The first two terms use only the marginal of a single pair. The last combines with $-3H(\nu)$ to give $3D(\nu\Vert\nu^0)\ge3D(q\Vert\rho)$ by the log-sum inequality. The chain rule now proves the claim. Also for any vector function $v$ of the input past,

$$
\mathbb E[J\langle v^A,v^B\rangle]=\mathbb E[J\|\mathbb E(v^A\mid Z,G)\|^2]\ge0 .
$$

No independence after conditioning on all the pasts was used. At $e=0$ the bits are determined by their pasts and choosing point references on occupied states gives $\Delta=0$. For a nontrivial union-closed family all five outputs are family members and $H(X)=\log|\mathcal F|$. Thus the displayed entropy difference is nonpositive. A positive contribution at every positive-entropy position gives a contradiction. A singleton family with nonempty union already has frequency one.

**A checkable lower supporting plane.** 
For $r_i>0$ with $i\le4$ let

$$
T_0=(\prod_i(1+r_i)-1)^{-1},\quad \xi_i=T_0r_i,\quad \xi_5=1-\sum_{i\le4}\xi_i,\quad
 C_0=\frac{1+T_0}{\prod_{i\le4}(1-\xi_i)}.
$$

Put $C_i=C_0\xi_i^3(1-\xi_i)/(T_0+\xi_i)$ for $i\le4$ and $C_5=C_0\xi_5^3$. If $C_i\ge\exp(d)\rho_i^3$ in all five positions, then $W(t,q)+3D(q\Vert\rho)\ge d$.

To prove this minimize $W(t,q)-3H(q)$ over $t$ for interior $q$, writing $F(q)$ for the result. In this paragraph sums without limits use the first four coordinates. The equation is $\prod(1+q_i/t)=1+1/t$, since $W_t=\log(1+1/t)-\sum\log(1+q_i/t)$. The product minus one times $t$ decreases strictly from infinity to $1-q_5$, so this is a minimum with $W_{tt}>0$. At $\xi$ it occurs at $T_0$. Set

$$
M_0=\operatorname{diag}(1/q_i)+{\bf1}{\bf1}^{\mathsf T}/q_5,\quad
 a_i=(t+q_i)^{-1},\quad p_i=q_ia_i,\quad b_0=(\sum p_i-1/(1+t))/t.
$$

Implicit differentiation gives

$$
F''=3M_0-\operatorname{diag}(1/(1-q_i))-\operatorname{diag}(a_i)-aa^{\mathsf T}/b_0.
$$

Each subtraction is at most $M_0$. For the first, use $u_i^2/(1-q_i)\le\sum_{j\ne i}u_j^2/q_j$ for a zero-sum five-vector. Multiply by $q_i$, sum over all five indices and add $\sum_{i=1}^5u_i^2$ on both sides. The second is immediate. For the last, $M_0^{-1}=\operatorname{diag}(q_i)-(q_iq_j)$ reduces the test to $\sum p_i^2+t(\sum p_i)^2\ge1/(1+t)$. If $N$ counts four independent successes of probabilities $p_i$, the minimum equation gives $\Pr(N>0)=1/(1+t)$. The test becomes $\operatorname{Var}(N\mid N>0)\le\mathbb E(N-1\mid N>0)$. The conditional probabilities are proportional to the elementary symmetric functions $b_j$ of $q_i/t$ for $j=1,\ldots,4$. Clearing the square of their sum gives the difference

$$
(b_2^2-2b_1b_3)+2(b_2b_3-3b_1b_4)+2b_3^2+4b_3b_4+3b_4^2.
$$

The first bracket is the sum of squared pair products minus $2b_4$, nonnegative by complementary pairs. In the second bracket the terms with one shared variable already sum to $3b_1b_4$. This proves convexity. Differentiating at $\xi$ gives $\partial_iF=\log(C_i/C_5)$ and $F-\sum\xi_i\partial_iF=\log C_5$ by the minimum equation. The tangent bound yields $W-3H(q)\ge\sum_{i=1}^5q_i\log C_i$, also on the boundary by continuity for fixed $t$. Subtracting $3\sum_{i=1}^5q_i\log\rho_i$ proves the test.

**Closing the interval at small entropy.** 
For $0<e\le1/5000$, $m\ge0.5989$, use both references equal to the normalized true state law. Put $u=\mathbb E h(xy)$, $B_0=\mathbb E[x\sqrt{1-x}]$, $S=(x+y-2xy)/(1-xy)$ (zero at $xy=1$), $f(s)=s\sqrt{1-s^2}$. The first two terms of $\Delta$ total $6u-7e$ by the binary entropy chain rule. Write $w=\sum_{i\le4}q_i$, $a=S^AS^B$. At fixed $w$, concavity in the four masses places a minimum at a vertex. Then $h(z_0+(1-z_0)w)\ge(1-z_0)h(w)$ gives $W\ge h(w)$. Merging the four classes gives

$$
W+3D\ge h(w)+3D_2(w\Vert a)\ge-2\log(a^{3/2}+(1-a)^{3/2})\ge\tfrac83 a(1-a).
$$

The middle gap is twice the divergence to the normalized powers. For $v=a(1-a)$, set $r=3v-2v^{3/2}$. The last logarithm with its multiplier is $-\log(1-r)\ge2r/(2-r)$, whose excess over $8v/3$ is $2v(1-2\sqrt v)^3/(3(2-r))$. Using $1-cd\ge\sqrt{(1-c^2)(1-d^2)}$ and the conditional square identity followed by Cauchy--Schwarz gives

$$
\Delta\ge6u-7e+\frac8{3(1-m^2)}\{\mathbb E[(1-xy)f(S)]\}^2.
$$

Expand $xh(y)+yh(x)-h(xy)=xy\sum_{j\ge1}(1-x^j)(1-y^j)/(j(j+1))$. Cauchy--Schwarz reduces the sum to its diagonal values. At $x=y$ it is the double integral on $[x,1]^2$ of $\sum_{j\ge1}j(cd)^{j-1}/(j+1)$. Multiplying the series by $1-cd$ gives $1/2+\sum_{j\ge1}(cd)^j/((j+1)(j+2))\le(1+\sqrt{cd})/2$. Thus the integrand is bounded by $1/(2-c-d)$, giving $2(1-x)\log2$ after integration. Hence $u\ge2me-2(\log2)B_0^2$.

Under density $x/m$ the mean of $\sqrt{1-x}$ is $B_0/m$ and the expectation of $g(\sqrt{1-x})$ for $g(t)=t^2(1-2\log t)$ is at most $e/m$, since $h(x)\ge x(1-x)(1-\log(1-x))$. For $0<c\le1/183$ the tangent at $c$ lies below $g$ everywhere. Indeed $g$ is convex up to $1/\mathrm e$ then concave, and the tangent at one has ordinate at most $g(1/183)+g'(1/183)<1$. The mean is below $1/183$ since $g(1/183)>11.4/183^2>1/(5000\cdot0.5989)$. Using the tangent at the mean gives $B_0^2\le me/11.4$.

Since $S\ge x$ when $xy<1$, $\sqrt{1-S^2}\ge\sqrt{1-x^2}\sqrt{1-y}$. Apply this to $x(1-y)$ and exchange variables for the other term in $(1-xy)S$. Using $y(1-y)\le h(y)/2$ and $\sqrt2-\sqrt{1+x}\le(1-x)/2$ gives

$$
\mathbb E[(1-xy)f(S)]\ge2(1-m-e/2)_+(\sqrt2 B_0-e/4)_+ .
$$

Set $A=B_0/\sqrt e$. Thus

$$
\Delta/e\ge12m-7-8.3184 A^2+
 \frac{32(1-m-0.0001)_+^2}{3(1-m^2)}(\sqrt2 A-0.00354)_+^2 .
$$

This decreases in $A\ge0$ since $(1-m)/(1+m)<0.253$. At $A=\sqrt{m/11.4}$ the last positive part exceeds $0.320$. Using $(1-m-0.0001)_+^2\ge(1-m)(0.9998-m)$ gives the increasing lower bound

$$
(12-8.3184/11.4)m-7+\tfrac{32}3(0.320)^2(0.9998-m)/(1+m)>0 .
$$

The numerical comparisons use $0.693<\log2<0.6932$ from the odd series at $1/3$ and $\log183>7(0.693)+110/311>5.2$.

**Rectangles and entropy bands.** 
Use $\lambda=(4/5,1/5)$, and for a record $(s,a,u,g,v)$ let $s_0=s+u/2$, $s_1=s-2u$ and $R_j=(s_ja,s_j(1-a),1-s_j)$, requiring $0\le u\le\min(s/2,2-2s)$. The first four reference probabilities for a pair are $(ss'+uu')(a,1-a)\otimes(a',1-a')$. Test unordered pairs including repetitions with $d=(g+g')/2+\langle v,v'\rangle$. Then the conditional square identity gives

$$
\Delta\ge\mathbb E\Phi,\qquad
 \Phi=\tfrac52(h(x)+h(y))+6\sum_dP_d\log R(d)+(1-xy)g .
$$

Sorting by predictor is allowed because the permutation is determined by the pasts and permutes the four outputs. For a band $[\ell,r]$, nonnegative continuous piecewise affine multipliers $K,L,M$ with $L\le5/2$ give

$$
I(x,y)=(x-m_0)K(y)+(h(x)-\ell)L(y)+(r-h(x))M(y).
$$

On each rectangle with a single record and affine pieces the coefficient of $h(x)$ in $\Phi-I(x,y)-I(y,x)$ is $5/2-L(y)+M(y)\ge0$ and the rest is affine in $x$. The same holds in $y$. Thus a lower bound $\gamma$ at all four corners holds throughout. Independence gives the expectation lower bound

$$
\gamma+2((m-m_0)\mathbb E K+(e-\ell)\mathbb E L+(r-e)\mathbb E M)\ge\gamma
$$

when $m\ge m_0$. Symmetry permits covering only the ordered half square, testing full rectangles even on its diagonal.

The finite certificate uses 26 bands from $0.0002$ to $0.35$ at $m_0=0.597$ and 13 from $0.35$ to $0.70$ at $m_0=0.5989$. Thus it covers all larger entropies through $\log2$. Each split replaces a rectangle by four children, omitting the redundant upper-left part for diagonal squares. In the encoded tree byte 255 indicates subdivision and other bytes select records. The certificate uses 602356 corners and 29651 splits. The least reported scaled corner margin is 3633 in units of $10^{-12}$. The independent pair calculation checks 232199 unordered pairs including self-pairs. Both the covering test and the pair test are needed.

For the logarithms reduce by powers of two to $1\le u\le2$ and put $v=(u-1)/(u+1)\le1/3$. Use $2\sum_{j=0}^{28}v^{2j+1}/(2j+1)$ rounded down in units $10^{-24}$. If an odd power loses at most three units, the next loses at most $3/9+2/3+1<3$. Together with division the total is below 232 units and the tail is at most $2\cdot10^{24}3^{-59}/(59(1-1/9))<1$ unit. The allowance of 1000 units suffices. The rational tangent checks separately bound the exponential in the supporting-plane test. With these finite tests a family having every frequency at most $0.4011$ would have $m\ge0.5989$ at every coordinate and positive total entropy gap, the desired contradiction.

## Optimality for three deterministic records

Allow arbitrary finite common labels and arbitrary record vectors, with one deterministic record per sorted pair. Write $V(\rho)=\inf_{t,q}(W+3D)$ and impose the pair test with this exact right side. Let $A,B,C$ denote the sorted predictor pairs $(z,z),(z,0),(0,0)$, with weights $a,b,c$ as in the opening formula. Their normalized true laws are $(s/2,s/2,1-s),(z,0,1-z),(0,0,1)$. Write $D_i$ for divergence from the true law to the corresponding mixture, $G_i=g_i-6D_i$. The variable part of the objective is $aG_A+bG_B+cG_C$.

For $A,A$ take $q=\rho,t=T$. At fixed $t$ the derivative in a free coordinate of $W$ is $\log((1-q_i)/(t+q_i))$. Its maximum at $q_i=(1-T)/2$ gives $G_A+\|v_A\|^2\le M$. For $B,B$ condition the reference pair on neither state being two. The probability is $\sum_j\lambda_j(1-R_{B,j}(2))^2\ge(1-R_B(2))^2$. Consequently the grouped divergence costs at most $2D_B$, and $W(0,q)\le\log2$ on the remaining two classes. Thus $G_B+\|v_B\|^2\le\log2$. For $C,C$ and $A,C$ take all mass in class five and $t=0$. Its reference probability is at least $R_C(3)$ and $D_C=-\log R_C(3)$. Therefore $G_C+\|v_C\|^2\le0$ and $(G_A+G_C)/2+\langle v_A,v_C\rangle\le0$. Summing the three tests on $A,C$ with weights $a^2,2ac,c^2$ bounds $aG_A+cG_C$ by $a^2M/(a+c)$ after dropping $\|av_A+cv_C\|^2/(a+c)$.

For the first branch $aA_0\ge(a+c)B_0$, take the true mixtures with split parameters

$$
u_A=\sqrt{2(1-T)-s^2},\quad u_B=\sqrt{1/2-z^2},\quad u_C=0 .
$$

Use the split with label law $(4/5,1/5)$ above. Since $0.805<s<0.824$ and $0.6579<T<0.6580$, both radicands are positive, $u_A<0.191$ and $u_B<0.211$. Consequently $u_A<\min(s/2,2-2s)$ and $u_B<\min(z/2,2-2z)$. Use $v_A=-c\sqrt M/(a+c)$, $v_C=a\sqrt M/(a+c)$, $v_B=0$, and $g_A=M-v_A^2$, $g_B=\log2$, $g_C=-v_C^2$. For pairs with $C$ the right side is zero. The left sides at $A,C$ and $C,C$ vanish, and at $B,C$ the left side is $(\log2-v_C^2)/2\le0$ exactly because $aA_0/(a+c)\ge B_0$. For $A,A$ the four probabilities are $(1-T)/2$. The minimum equation follows from $(1+1/T)^3=16$, and the five tangent ratios $C_i/\rho_i^3$ all equal $\exp M$. For $B,B$ the two masses are equal and the binary divergence estimate gives $\log2$.

For $A,B$ the masses on the support are $w/2,w/2,1-w$ where $w=sz+u_Au_B\in[0.54,0.63]$. Put $Z_*=2(w/2)^{3/2}+(1-w)^{3/2}$ and $d=(w/2)^{3/2}/Z_*$. Use tangent point $(d,d,1-2d)$ on this face with minimum at $d^2/(1-2d)$. This follows by adding small positive masses in the two missing positions and taking limits on the support. The three coefficients are $d^2,d^2,(1-2d)^2$, so $V\ge-2\log Z_*$. The function $Z_*$ decreases throughout the interval and starts below $0.60$, giving $V>1>(M+\log2)/2$. All tests hold and $av_A+cv_C=0$. This proves the first branch.

For the second branch put $\gamma=(aA_0+bB_0)/(a+b+c)$. Then $0<\gamma<B_0<A_0$. Write $L_A=A_0,L_B=B_0$, $w_A=a,w_B=b$ and $\alpha_i=L_i-\gamma$ for $i=A,B$. The pair tests above give
$$
\begin{aligned}
 G_i+\|v_i\|^2&\le L_i^2,\qquad G_C+\|v_C\|^2\le0,\\
 G_i+G_C+2\langle v_i,v_C\rangle&\le0 \quad (i=A,B).
\end{aligned}
$$
Indeed the $B,C$ bound follows by taking all mass in class five as for $A,C$. For $i=A,B$ weight the diagonal test at $i$ by $d_i=w_i\gamma/L_i$ and the mixed test by $e_i=w_i-d_i$. Weight the diagonal test at $C$ by
$$
c-\sum_i e_i=\sum_i\frac{w_i\alpha_i^2}{\gamma L_i}
=\sum_i e_i^2/d_i\ge0,
$$
using $c\gamma=\sum_i w_i\alpha_i$. The scalar terms now sum to $aG_A+bG_B+cG_C$ and the vector terms to $\sum_i d_i\|v_i+(e_i/d_i)v_C\|^2$. Dropping these squares gives the upper bound $\sum_i d_iL_i^2=(aA_0+bB_0)^2/(a+b+c)$.

Keep the same reference splits and take $v_C=\gamma$, $g_C=-\gamma^2$, $v_i=-\alpha_i$, $g_i=L_i^2-\alpha_i^2$. The diagonal tests and the mixed tests with $C$ are equalities because $\alpha_i+\gamma=L_i$. The $A,B$ test has left side $(M+\log2-(\alpha_A-\alpha_B)^2)/2<1$, so the previous lower bound for its right side still suffices. The squares vanish and the second branch is attained. The first expression exceeds the second by $b(a+c)(B_0-aA_0/(a+c))^2/(a+b+c)$, strictly positive in this second range.

At $m=0.5988888,z=0.68792$ we have $a>0.39$, $c<0.017$, $A_0>1.12$ and $B_0<0.84$, so the first branch applies. The certified value is between $-109\cdot10^{-9}$ and $-108\cdot10^{-9}$. This excludes uniform positivity by the specified deterministic record argument only.

[Sources and related work](references.md) / [Typeset source](article.tex)

## Scope of the argument

The mean fixes the positive mass as $m/z$ and the remaining mass as $1-m/z$. These are interior probabilities under the stated assumptions. Endpoint certificates in the closed interval for $z$ still require checking all active inequalities.

## When four active constraints suffice
The law of the predictor is fixed by its mean. For a pair of independent predictors the masses of the three unordered types are $p^2,2p(1-p),(1-p)^2$ before multiplying by $1-xy$, with $p=m/z$. Thus the coefficient of the first record is $a$, not $p^2$. In the weighted sum of the two diagonal constraints and the mixed constraint on $A,C$, the scalar coefficients are $a(a+c)$ and $c(a+c)$. The vector terms give $\|av_A+cv_C\|^2$. Divide by $a+c>0$ and add the separate diagonal bound at $B$ with multiplier $b$. In the first branch the records satisfy $av_A+cv_C=0$ and $v_B=0$, so the discarded squares vanish. The two unused mixed tests are checked in the construction. This proves attainment even though using just the first four tests would not in itself imply feasibility.

## Application

On the two-point law the weights of $z$ and $0$ must be $m/z$ and $(z-m)/z$. They are positive in the stated range. Dropping two constraints enlarges the feasible set, so the four-constraint optimum is an upper bound. In the first branch the split attains that bound while passing all six tests. In the second branch the mixed test on $B,C$ strictly decreases the optimum. The argument includes both endpoints for $z$.

## Further results

[Exact two-point optimum with all mixed constraints](Additional-results.md) / [Rational bounds](two_point_bounds.py) / [Test results](two_point_bounds.txt)
