# A high-noise crossing for symmetric Tsallis information

For the dictator and a two-bit AND up to sign changes, the limiting crossing order is $q_*=2+a_*$ where $(3/2)^{a_*}+(1/2)^{a_*}=4$.

The second-order coefficients give a simple root near $5.3581486$. The uniform comparison identifies the competing classes near this transition. At the opposite endpoint the fixed-dimension first crossing above order three changes its competing class at dimension five. The first orbit is unique for fixed dimension at sufficiently small noise. A multiplicatively periodic correction is obtained when the dimension grows in the specified window. An exact optimizer at intermediate noise is not asserted.

## Setting

When does a two-coordinate function overtake a dictator as the entropy order varies? The comparison of two functions can be established locally without a classification of all maximizers.

## The local crossing

Use the uniform sign cube, with $T_\rho$ independently flipping signs with probability $(1-\rho)/2$. For a sign function $f$ define

$$
K_q(t)=\frac{(1+t)^q+(1-t)^q-2}{2q(q-1)},\qquad
 J_q(f)=\mathbb E K_q(T_\rho f)-K_q(\mathbb E f).
$$

Take continuous limits at $q=1$. This is a positive multiple of the symmetric binary Tsallis entropy difference for $(1+f)/2$. Let $D=x_1$, $A=(1+x_1+x_2-x_1x_2)/2$. Put $a=q-2$ and $B(t)=K_q''(t)=((1+t)^a+(1-t)^a)/2$. For $A$ the centered noisy value is $Z=\rho(x_1+x_2)/2-\rho^2x_1x_2/2$. It takes the values $\rho-\rho^2/2,-\rho-\rho^2/2,\rho^2/2$ with weights $1/4,1/4,1/2$. Taylor expansion around $1/2$ gives

$$
J_q(A)-J_q(D)=\rho^2(B(1/2)/4-1/2)+\rho^4 L(q)+O(\rho^6),
$$

$$
L(q)=B(1/2)/8-B'(1/2)/8+B''(1/2)/48-B''(0)/24 .
$$

The expression is even in $\rho$ and analytic near zero uniformly for $q$ near the crossing. The equation for the quadratic coefficient has a unique root $a=a_*>1$ giving $q_*=2+a_*$ since the sum of powers is strictly convex, below four at one and increasing thereafter. Its derivative is nonzero there. Divide by $\rho^2$ and apply the implicit function theorem to obtain a local analytic crossing $Q(\rho)$ with quadratic correction $-4L(q_*)/\partial_q B(1/2)$ evaluated at $q_*$. This calculation alone compares the two candidates. Compare results of Le using the same normalization and mean constraint.

## A dimension-independent transition

The following argument allows arbitrary means. It also extends the lower endpoint of the proposed high-noise range a little and identifies the maximizers on a uniform interval immediately above the transition.

**Statement.** 
Write $r=|\rho|$. There exist constants $r_0,\eta>0$, independent of the dimension, for which the following assertions hold for $0<r<r_0$. The local solution $Q(r)$ defined above is the unique crossing at orders greater than three. For $49/100\le q<Q(r)$ only signed dictators maximize $J_q$. At $Q(r)$ the only additional maximizers are the two-bit functions in the orbit of $A$ under input sign changes, permutations and output negation. For $Q(r)<q<Q(r)+\eta$ exactly this latter orbit maximizes in every dimension at least two. At every higher order it still beats a dictator, without any assertion about other possible maximizers. The two-bit class requires two available coordinates. On the one-bit cube the only competitors to dictators are constants.

For $g=(1+f)/2$ and $b_q(p)=(1-p^q-(1-p)^q)/(q-1)$, substitution gives

$$
J_q(f)=\frac{2^{q-1}}{q}\big[b_q(\mathbb Eg)-\mathbb E b_q(T_\rho g)\big].
$$

At one take the continuous limit. We can use $r$ in place of $\rho$ by reversing the input, and $m=\mathbb Ef\ge0$ by negating the output. The proof uses no claim about other normalizations. The all-correlation half-order results reported by Le and by Vu Khac Ky concern a common order in this range. The balanced comparison of Javanmard, Mirrokni and Woodruff excludes $A$ by its mean.

### First-level weights and the two possible limits

Let $L=\sum b_i x_i$ be the linear Fourier projection of $f$, $w=\mathbb E L^2$, $O=(f(x)-f(-x))/2$, and $d=\Pr(O\ne0)$. Since $L$ is also the linear projection of $O$,

$$
w\le d\le1-m,\qquad \mathbb E(O-L)^2=d-w,\qquad
 w\le\sqrt3\,d^{3/2},\qquad w\le15^{1/3}d^{5/3}.
$$

The second bound on $d$ counts negative signs in antipodal pairs. For the last two bounds use $w=\mathbb E OL$, Holder's inequality and $\mathbb E L^{2j}\le(2j-1)!!\,w^j$ for $j=2,3$. Expand the power and pair up equal indices in each surviving monomial. Summing over all pairings counts each such nonnegative monomial at least once.

When $m\ge1/2$ and $w>1/10$ we also have

$$
w\le U(m)=1-m-(m-1/2)/25.
$$

Indeed if some $|b_i|\ge1/5$, at least half the inputs have $|L|\ge1/5$ by flipping that bit. Thus $d-w\ge(1/2-d)/25$. Otherwise, since $O$ is integer valued,

$$
1-2\pi^2(d-w)\le \mathbb E\cos(2\pi(L-O))
 =\prod_i\cos(2\pi b_i)\le \exp(-2\pi^2w).
$$

Here $\cos t\le\exp(-t^2/2)$ on $|t|<\pi/2$ follows by integrating $\tan t\ge t$ on the positive half. This gives $d-w>1/50$, enough for the claim.

Write $B_a(t)=((1+t)^a+(1-t)^a)/2$. We prove

$$
wB_a(m)\le1\quad(-151/100\le a\le a_*,\ m<1).
$$

At the lower endpoint put $b=1-m$. If $b\le1/10$, the sixth-moment bound gives

$$
w B_{-151/100}(m)\le
 \frac{15^{1/3}}2 b^{47/300}
 \left(1+\left(\frac{b}{2-b}\right)^{151/100}\right)<1 .
$$

Indeed $15^{1/3}<5/2$, $10^{-47/300}<3/4$, and the power in parentheses is at most $1/19$ before adding one. For $1/10\le b\le2/5$, use the fourth-moment bound to obtain at most
$9\sqrt3\,10^{1/100}/16<1$, since $b/(2-b)\le1/4$. Both strict comparisons can be checked by raising positive numbers to integer powers. On $[2/5,1]$ the bound from $w\le b$ is

$$
\tfrac12\big[b^{-51/100}+b(2-b)^{-151/100}\big].
$$

It is convex by differentiation, equals one at one and is less than one at $2/5$ (the two summands before halving are less than $17/10$ and $1/4$).

At the upper endpoint put $B=B_{a_*}$. We have $3<a_*<27/8$ by substitution and monotonicity. All nonconstant even Taylor coefficients of $B$ are positive, since the factors after the first four in each even binomial coefficient occur in an even number. From $B(1/2)=2$ it follows that $B(m)\le1+4m^2$ up to $1/2$. Consequently $wB(m)\le1-m(1-2m)^2$ there. For $m\ge1/2$ a weight at most $1/10$ suffices since $B(1)<6$. Otherwise use $U$. With $v=(1-m)/(1+m)\le1/3$,

$$
\begin{aligned}
 B'(1/2)&=\tfrac43 a_*(1-2^{-a_*})<\tfrac92\cdot\tfrac{10}{11}<104/25,\\
 B''(m)/B'(m)&=\frac{a_*-1}{1+m}\frac{1+v^{a_*-2}}{1-v^{a_*-1}}
 \le \tfrac{19}{8}\tfrac23\tfrac{4/3}{8/9}<3 .
 \end{aligned}
$$

Thus $(UB)'(1/2)<0$ and $(UB)''=UB''-52B'/25<0$ wherever $0\le U\le1/2$. This proves the upper endpoint. Convexity in $a$ proves the full range, with strict convexity when $m>0$. The bounds imply that approaching equality requires, along a subsequence, either $m\to0,w\to1$ or $m,w\to1/2,a\to a_*$.

In the latter case $d-w\to0$. Taking absolute values in the cosine product and reducing each coefficient to its nearest half-integer gives

$$
1-o(1)\le \left|\prod_i\cos(2\pi b_i)\right|
 \le \exp\left(-2\pi^2\sum_i {\rm dist}(b_i,\tfrac12\mathbb Z)^2\right).
$$

The squared norm of the rounded vector tends to $1/2$ and is a multiple of $1/4$. Eventually exactly two entries have absolute value $1/2$ and all others vanish. After symmetry $O$ therefore tends to $(x_1+x_2)/2$ in mean square, so these integer-valued variables agree except on a set of vanishing mass. Also $\Pr(f=-1,O=0)=(1-d-m)/2\to0$. Hence $\Pr(f\ne A)\to0$.

### Uniformity in the noise expansion

All constants here may be chosen uniformly for $49/100\le q\le2+27/8$. Write $F=T_r f$, $Z=F-m$. For $r\le1/\sqrt5$,

$$
\|Z\|_6\le\sqrt5 r,\qquad
 \|Z-rL\|_6\le5r^2\sqrt{1-w},\qquad
 \|T_r h-\mathbb Eh\|_2\le\sqrt5 r\|h\|_{6/5}.
$$

To see this, expand $\mathbb E_\epsilon(u+\epsilon v/\sqrt5)^6\le(u^2+v^2)^3$ for a uniform sign. Decompose the last bit as $u+\epsilon v$. After smoothing the other coordinates, use this inequality and the triangle inequality in $L^3$ on the two squares. Induction gives $\|T_{1/\sqrt5}h\|_6\le\|h\|_2$. Now use the multiplier $r^j$ on Fourier degree $j$, factoring the operator at $1/\sqrt5$. For the last estimate use self-adjointness to get the dual smoothing bound, then remove the mean and apply the remaining multiplier.

When $b=1-m\to0$, along the segment from $m$ to $F$ at fraction $s$ the distances to either endpoint are at least $(1-s)b$. The integral Taylor remainder is thus bounded using $\int_0^1(1-s)^{-51/100}\,ds=100/49$. Applying the dual estimate to $f-1$ supported on mass $b/2$ gives

$$
J_q(f)\le Cb^{-151/100}\mathbb E Z^2\le C' r^2 b^{47/300}.
$$

Constants are immediate. When $m$ stays away from one we have

$$
J_q(f)=\tfrac12 B_a(m)wr^2+O(r^3),\qquad K_q(r)=r^2/2+O(r^4).
$$

Indeed the Fourier expansion gives $\mathbb E Z^2=wr^2+O(r^4)$. The local third-order remainder is bounded by $C|Z|^3$. Away from that neighborhood the same bound follows from uniform boundedness of $K_q$ on the closed interval, by integrating its second derivative twice with the preceding endpoint estimate.

**Strictness near the dictator.** 
Along $m\to0,w\to1,r\to0$ write $D_0=1-w\ge m$. If it vanishes, $f=L$ and $L^2=1$ forces all cross terms to vanish. Otherwise

$$
\mathbb E Z^2\le r^2(1-D_0)+r^4 D_0,\qquad \|L^2-1\|_2\le C\sqrt{D_0}.
$$

For the second bound put $P=L^2-1=(L-f)(L+f)$. The smoothing estimate gives $\|P\|_4\le5\|P\|_2$ by first multiplying degree $j\le2$ by $5^{j/2}$. Use $\|P\|_2^2\le\|L-f\|_2\|L+f\|_4\|P\|_4$ and $\|L-f\|_2^2=D_0$.

If $m>r$, put $R(t)=K_q(t)-t^2/2$. The estimate $|R''(t)|\le Ct^2$ near zero and boundedness elsewhere give

$$
|R(m+Z)-R(m)-R'(m)Z|\le C(m^2 Z^2+Z^4).
$$

Hence the error beyond the quadratic comparison is $O(m^2r^2+r^4)=o(D_0 r^2)$. For $m\le r$ we have

$$
\|F^2-r^2\|_2\le\|F-rL\|_4\|F+rL\|_4+r^2\|L^2-1\|_2
 \le C(rm+r^2\sqrt{D_0}).
$$

Expand $K_q(\sqrt u)$ at $u=r^2$. Even analyticity near zero gives derivative $1/2+O(r^2)$ and a remainder bounded by $C(u-r^2)^2$ on $[0,1]$, increasing the constant off a neighborhood of zero. Use $|\mathbb EF^2-r^2|\le m^2+r^2D_0$ and subtract $K_q(m)=m^2/2+O(m^4)$. The error beyond the quadratic comparison is $O(r^2m^2+r^4D_0+m^4)=o(r^2D_0)$. In both cases $J_q(f)-K_q(r)\le-(1/2-o(1))r^2 D_0$.

**Strictness near the two-bit function.** 
Suppose $a\to a_*$, $r\to0$ and $0<\epsilon=\Pr(f\ne A)\to0$. Set $m_0=1/2$, $h=f-A$, $\delta=\mathbb Eh$, $V=T_r h-\delta$, $Z_0=T_r A-m_0=rL_0-r^2 x_1x_2/2$ with $L_0=(x_1+x_2)/2$. We have $|\delta|\le2\epsilon$, $\|V\|_2\le C r\epsilon^{5/6}$, $\|Z_0\|_\infty\le2r$. Here the first four derivatives of $K_q$ are uniformly bounded. Vary the mean first. The derivative of $\mathbb E K_q(s+Z_0)-K_q(s)$ between the two means is $B'_a(m_0)r^2/4+O(r^3+\epsilon r^2)$ by $\mathbb E Z_0=0$ and $\mathbb E Z_0^2=r^2/2+r^4/4$. Then vary the centered part. The linear term is $\mathbb E K'_q(m+Z_0)V$ with error $O(r^2\epsilon^{5/3})$. Write

$$
K'_q(m+Z_0)=K'_q(m)+B_a(m)r L_0+H,\qquad\|H\|_\infty\le Cr^2.
$$

The three nonconstant Fourier coefficients of $H$ are bounded by $Cr^2$, since only two bits occur. Thus $|\mathbb E HV|=|\mathbb E h(T_r H-\mathbb EH)|\le Cr^3\epsilon$. This retains a full power of $\epsilon$. By self-adjointness $\mathbb E L_0V=r\mathbb E L_0h$, giving

$$
\frac{J_q(f)-J_q(A)}{r^2}=
 \tfrac14 B'_a(m_0)\delta+B_a(m_0)\mathbb E L_0h+O(r\epsilon+\epsilon^{5/3}).
$$

Let $u,v,z$ be the probabilities of changes at double minus, double plus and mixed signs. Then $\delta=2(u-v-z)$ and $\mathbb E L_0h=-2(u+v)$. The coefficients of $u,v,z$ in the linear part are all strictly negative in the limit by $B(1/2)=2$ and $0<B'(1/2)<104/25$. Hence $J_q(f)<J_q(A)$.

### Uniqueness and the uniform conclusion

The local crossing has positive quadratic correction. Indeed $B'(1/2)>7/2$ and $B''(1/2)<2a_*(a_*-1)$ by substitution, so $L(q_*)<0$ in the preceding expansion, where $L(q)$ denotes the scalar fourth-order coefficient. For $a>1$, putting $t=\tanh v$ gives

$$
\partial_a\log B_a(t)=-\log\cosh v+v\tanh(av).
$$

Its derivative in $v>0$ is $-\tanh v+\tanh(av)+av/\cosh^2(av)>0$. Write $J_q(A)=\mathbb E[Z_0^2\int_0^1(1-s)B_a(m_0+sZ_0)\,ds]$ and use the corresponding integral with starting value zero and increment $r$ for $K_q(r)$. For small $r$ all arguments in the first integral are strictly larger than all in the second. The logarithmic derivatives are positive-weight averages of the displayed expression. Consequently $J_q(A)/K_q(r)$ increases strictly with $q>3$, proving uniqueness and the direction of strict comparison.

If no common $r_0,\eta$ existed, take $r\downarrow0$ and $49/100\le q\le Q(r)+o(1)$ with an unlisted function attaining at least the better available candidate value. The one-bit case is direct. Take a subsequence on which $m,w,a$ converge. The near-constant bound excludes $m\to1$. The leading comparison forces one of the two limits proved above, as the limiting $a$ is at most $a_*$. The first limit contradicts strictness near the dictator. In the second, rigidity and strictness near $A$ give a contradiction unless the function belongs to its orbit. The exact ratio comparison already treats that orbit. This proves the asserted common neighborhood and all equality cases. No effective value of $r_0$ or $\eta$ is claimed.

**Related work and parameter conventions.** 
The arbitrary-mean half-order case for all correlations is treated by Le. See also the asymmetric half-order result by Ky and the symmetric results of Javanmard, Mirrokni and Woodruff. The balanced higher-order problem studied by Ky fixes the mean. That restriction would exclude the two-bit competitor with mean one quarter here. The proof above varies the mean, takes a small positive absolute correlation and does not claim an all-noise comparison. The exact finite checks in `high-noise` concern specific dimensions and parameters only.

## The first crossing at small noise in fixed dimension

#### Question.

We now let $r=|\rho|$ approach one. This is the opposite endpoint from the expansion at $r=0$. The comparison uses the functional of the first section with arbitrary means. The cited work on balanced functions addresses a different constraint. For each fixed dimension $n\ge2$, define $Q_n(r)$ as the first order above three at which a function other than a signed dictator ties or exceeds a dictator. We will prove existence for $0<r<1$ and a two-term estimate with an explicit constant as $r$ increases to one.

#### A single crossing for a fixed competitor.

For a sign function $f$ put $m=|\mathbb E f|$ and $Y=|T_r f|$. Let

$$
              W(s)=\mathbb E(Y-s)_+-(m-s)_+-(r-s)_+
                      \qquad(0\le s\le1).
$$

Since $K_q$ is even and its value and derivative at zero vanish, twice integrating its second derivative gives

$$
               J_q(f)-J_q(D)=\int_0^1 W(s) B_{q-2}(s)\,ds .
$$

Here $B_a(s)=((1+s)^a+(1-s)^a)/2$. On $[0,\max(m,r)]$ the function $W$ is nondecreasing, since each negative hinge contributes slope one when active and the first slope lies between minus one and zero. Beyond that interval it is nonnegative. For $f$ other than a signed dictator,

$$
  2\int_0^1W(s)\,ds=\mathbb E Y^2-m^2-r^2
      \le -r^2m^2\le0
$$

with strict negativity of the integral. Indeed the Walsh expansion multiplies level $j$ by $r^j$. Equality throughout would require zero mean and only the first level. Squaring a linear sign function forces every pairwise product of its coefficients to vanish, giving a signed dictator. As $B_a$ is nonincreasing for $0\le a\le1$, the sign is strictly negative for $2\le q\le3$.

For $a'>a\ge1$ the ratio $B_{a'}(s)/B_a(s)$ is strictly increasing on the interior by the logarithmic derivative calculation above. If the integral at $a$ is nonnegative, multiply the integrand by this ratio and compare it with the constant ratio at the sign change of $W$. The resulting integral is strictly positive because $W$ takes both signs on sets of positive length. If $\max Y\le\max(m,r)$, monotonicity up to that point gives $W\le0$ everywhere. Otherwise the largest exponential base $1+\max Y$ in the original difference is strictly larger than $1+m$ and $1+r$ and has positive coefficient, so the difference eventually becomes positive. Continuity now proves that a finite crossing exists exactly in this latter case, and then is unique above three. For the two-bit function $A$ the maximum equals $(1+2r-r^2)/2$, greater than $1/2$ and $r$ for $0<r<1$. The minimum over the finite set of competitors therefore exists. Write $Q_f(r)=+\infty$ when there is no crossing.

#### A local expansion at the other endpoint.

Let $\delta=1-r$, $L=\log(1/\delta)$, $p=(1-m)/2$ and $c(p)=-\log(1-p)$. For a nonconstant competitor let $d(x)$ count the coordinates whose single flip at $x$ changes $f$. Set $I=\mathbb E d$ and $M_2=\mathbb E d^2$. In this paragraph $n$ is fixed. At each vertex a change of sign occurs with probability $\delta d(x)/2+O_n(\delta^2)$, by separating single flips from two or more flips. Thus $Y=1-\delta d(x)+O_n(\delta^2)$. For $q/L$ in any fixed compact subinterval of $(0,\infty)$ put

$$
                V_q(t)=((1+t)/2)^q+((1-t)/2)^q .
$$

The sign of the difference of the two information values is the sign of

$$
 \begin{aligned}
 \mathbb E V_q(Y)-V_q(r)-V_q(m)+V_q(0)
   ={}&\tfrac12 q\delta(1-I)+\tfrac18 q(q-1)\delta^2(M_2-1)\\
     &+O_n(q\delta^2+q^3\delta^3)+O_n((C_n\delta)^q)\\
     &-(1-p)^q-p^q+2^{1-q}.
 \end{aligned}
$$

For the Taylor error use the third derivative bound $q^3$ on $[1-C_n\delta,1]$ for $q\ge3$. The small base terms are bounded independently by $(C_n\delta)^q$. In the balanced case the last three terms cancel identically.

If $I>1$ the sign at $q=tL$ is negative for each fixed $t>0$ and small enough $\delta$. The last three terms are nonpositive by convexity. Hence $Q_f(r)/L\to\infty$. When $I\le1$, a nondictator is unbalanced by the Walsh identity $I=\sum_S|S|\widehat f(S)^2$, obtained by summing squared half-differences. If $I=1$, then $M_2>1$. Otherwise $d=1$ everywhere, giving adjacency eigenvalue $n-2$ for $f$ on the cube, hence only the first Walsh level. The two remaining cases give

$$
 \begin{aligned}
 I<1:\quad c(p)Q_f(r)&=L-\log L+\log\frac{2c(p)}{1-I}+o(1),\\
 I=1:\quad c(p)Q_f(r)&=2L-2\log L+\log\frac{2c(p)^2}{M_2-1}+o(1).
 \end{aligned}
$$

To verify each formula put its right side without the error term equal to $c(p)q$ and then add a fixed signed constant $\pm\epsilon$ to that product. The ratio of $(1-p)^q$ to the leading positive term tends to $e^{\mp\epsilon}$. All other terms are lower order, using $p<1/2$. The two signs bracket the unique crossing. Constant functions give zero information and can be omitted.

#### Which smaller class sizes can have $I<1$?

For a proportion $p=k/2^n$ let

$$
 T(p)=\sum_{j\ge0}2^{-j}\operatorname{dist}(2^jp,\mathbb Z).
$$

The minimum of $I$ is $2T(p)$ by the classical edge-isoperimetric theorem of Harper, Bernstein, Lindsey and Hart. See [Ellis, Keller and Lifshitz, Theorem 1.1](https://arxiv.org/pdf/1702.01675v2#page=2). Here is an elementary proof with the exact normalization. Let $E(k)$ be the sum of the binary digit counts of $0,\ldots,k-1$. This is the internal edge count of that initial binary interval by orienting edges towards smaller numbers. Write $E(0)=0$. For $a\le b$ one has

$$
                  E(a+b)\ge E(a)+E(b)+a.
$$

Indeed use induction on $a+b$, with $a=0$ immediate. The recurrences $E(2u)=2E(u)+u$ and $E(2u+1)=E(u)+E(u+1)+u$ follow by pairing consecutive integers. For even arguments $2u,2v$ double the claim for $u,v$. With one odd argument use the two rounded pairs, holding the even half fixed. The smaller halves sum to $a$. For $2u+1,2v+1$ apply induction to $(u,v+1)$ and $(u+1,v)$, with order exchanged as needed. The smaller halves sum to at least $2u$ and the recurrence supplies one extra unit. Splitting a cube into two halves with class sizes $a,b$ gives at most $\min(a,b)$ connecting internal edges. Induction on dimension proves optimality of the initial interval.

In direction of bit $j$ counted from the most significant, starting at zero, complete blocks of length $2^{n-j}$ give no crossing edges. The last partial block contributes its distance in cardinality from the nearer full or empty block. Dividing by $2^{n-1}$ and summing gives exactly $2T(p)$. The terms for $j\ge n$ vanish.

The elementary recursion $T(x)=\operatorname{dist}(x,\mathbb Z)+T(2x)/2$ gives

$$
 \begin{aligned}
 T(p)&=1/2+T(4p-1)/4 &&(1/4\le p\le1/2),\\
 T(p)&=3/8+(u+T(u))/8,\quad u=8p-1 &&(1/8\le p\le1/4).
 \end{aligned}
$$

The first line gives strict inequality over $1/2$ in the interior. In the second line $u+T(u)<1$ for $u<1/3$ because $T\le2/3$. To see the latter bound group successive terms in pairs and use $\operatorname{dist}(x,\mathbb Z)+\operatorname{dist}(2x,\mathbb Z)/2\le1/2$. For $u\ge1/2$, $T(u)\ge1-u$. For $1/3\le u\le1/2$, symmetry and the recursion give $T(u)=u+T(1-2u)/2\ge1-u$. Indeed $T(v)\ge2v$ for $0\le v\le1/3$. This follows from the first two terms for $v\le1/4$, and on $[1/4,1/3]$ the difference $T(v)-2v$ equals one quarter of the same difference at $4v-1$. Iterate until the argument is smaller than $1/4$ or use boundedness and the vanishing factor. Thus no $I<1$ occurs for $1/6\le p\le1/2$, and the initial intervals at $1/8\le p<1/6$ do have $I<1$.

#### The first crossing.

For $2\le n\le4$ the first competitor for all sufficiently small positive $\delta$ is the two-bit class, up to cube symmetries and complementation. For $I=1$ the largest possible minority mass for a nondictator is $1/4$. Equality in the minimal edge bound there forces a codimension-two face. For completeness, a set of $k$ vertices has at most $k\log_2(k)/2$ internal edges. Split it into parts of sizes $a\le b$ as above. The induction bound follows since the binary entropy at $a/k$ is at least $2a/k$ by concavity. Equality requires an empty half or equal halves with all crossing edges matched, so induction gives a subcube. At $p=1/4$, $I=1$ attains this bound and $M_2=3/2$. The cases $I<1$ have $p\le1/8$ in these dimensions. Their leading constant is larger because $(8/7)^2<4/3$. Thus with $c=c(1/4)$,

$$
                 c Q_n(r)=2L-2\log L+\log(4c^2)+o(1).
$$

For every fixed $n\ge5$ put $p_n=2^{-n}\lfloor 2^n/6\rfloor$ and $I_n=2T(p_n)$. The first competitors have minority mass $p_n$ and minimum edge boundary at that size, and

$$
 c(p_n) Q_n(r)=L-\log L+\log\frac{2c(p_n)}{1-I_n}+o(1).
$$

Indeed $5/32\le p_n<1/6$ and $(32/27)^2>4/3$, so this choice beats every $I=1$ competitor in the leading term. Among $I<1$ competitors the largest $p$ gives the least leading coefficient. For that $p$, the least $I$ gives the least constant term. Finiteness in a fixed dimension justifies both eliminations. The equality case below identifies the minimizing sets. To allow growing dimension we will need a separate error estimate.

#### Uniqueness of the first orbit.

There is in fact just one orbit of first competitors in every fixed dimension for all sufficiently small positive noise. For $n\ge5$ it consists of the functions whose minority set is an initial binary interval of size $\lfloor 2^n/6\rfloor$ up to coordinate permutations and flips, with either sign assigned to the minority. This uses the classical equality statement recorded by [Ellis, Keller and Lifshitz immediately after Theorem 1.3](https://arxiv.org/pdf/1612.06680#page=3). We include the deduction to specify the symmetries.

Induct on dimension for all cardinalities at once, starting with one bit. Complementation preserves the boundary, and flipping all bits carries a terminal interval to an initial one. Thus take $0<k\le2^{n-1}$ and an optimizer. Split it on any coordinate into sections of sizes $a\le b$. Equality in the edge proof requires that the sections be optimal in dimension $n-1$, that the smaller be contained in the larger after identifying the halves, and that $E(k)=E(a)+E(b)+a$. An empty section gives the assertion by induction. If $a>0$, put $M=2^{n-2}$. We must have $b\le M$. Otherwise $b=M+u$ with $u>0$, $u+a\le M$, and $E(M+j)=E(M)+j+E(j)$ for $0\le j\le M$ gives

$$
       E(k)-E(a)-E(b)-a=E(u+a)-E(a)-E(u)\ge\min(u,a)>0.
$$

Since $b\le M$, induction places the larger section in a face of its cube, which contains the smaller section too. The original set therefore lies in a half-cube. Inside that half it still attains $E(k)$, so another application of the induction hypothesis finishes the proof. The noise operator respects every listed symmetry. Thus all the copies really do tie.

## An oscillating correction in growing dimension

#### Statement.

Keep $\delta=1-r$, $L=\log(1/\delta)$ and put $c_*=\log(6/5)$. Suppose $n=n(\delta)$ is integer valued, $L2^{-n}\to0$ and

$$
       n\le\delta^{-\alpha},\qquad
       0<\alpha<2-\frac{\log(4/3)}{\log(6/5)} .
$$

For example $n=\lceil2\log_2 L\rceil$ is allowed. There is a positive continuous nonconstant function $R$ with $R(4z)=R(z)$ such that

$$
       c_* Q_n(1-\delta)=L-\log R(L/c_*)+o(1).
$$

The fluctuation is a property of the first crossing for the unrestricted means considered here. It does not prescribe an exact maximizing truth table at every noise level.

#### The profile at one sixth.

For $0<d\le1/24$ set $D(d)=1-2T(1/6-d)$. With $u=1/3-8d$ the recursion above gives

$$
 D(d)=\tfrac14(1-u-T(u))=2d+\tfrac14(2/3-T(u)).
$$

If $d\le1/96$, then $u\in[1/4,1/3]$ and $T(u)=1/2+T(4u-1)/4$. Consequently $D(4d)=4D(d)$. Extend by this rule to all $d>0$ and put $D(0)=0$. Uniform convergence gives continuity of $T$. On $1/96\le d\le1/24$, $0\le u\le1/4$, so $2u\le T(u)\le2/3$. Equality on the left requires $4u$ integral because all terms after the first two are nonnegative. Thus, on the extended domain,

$$
     2d\le D(d)\le6d,\qquad
     D(d)=6d\ (d>0)\ \Longleftrightarrow\
                         d=4^j/24\quad(j\in\mathbb Z).
$$

This also verifies continuity at zero. Define

$$
          R(z)=\max_{x\ge0}\frac{zD(x/z)}2 e^{-6x/5},
                     \qquad z>0.
$$

The objective is between $x e^{-6x/5}$ and $3x e^{-6x/5}$. Hence all maxima are attained in one fixed compact interval inside $(0,\infty)$, since the lower envelope is positive at $5/6$ and the upper one vanishes at both ends. Continuity and multiplicative periodicity follow. The upper bound $5/(2e)$ is attained exactly for $z=20\cdot4^j$, since then and only then the upper envelope is attained at its unique maximum $x=5/6$. This proves nonconstancy.

#### Uniform control, including functions close to a dictator.

Use $q=(L+y)/c_*$ with $y$ in a fixed bounded interval. Write $W_j$ for the squared Walsh mass on level $j$, $A=\sum_{j\ge2}(j-1)W_j=I-1+m^2$ and $v=(1-fT_r f)/2$ pointwise. Then

$$
\begin{aligned}
 2\mathbb E(v-\delta/2)
     &= -\delta m^2+\sum_{j\ge2}(r-r^j)W_j,\\
 4\mathbb E[(v-\delta/2)^2]
     &= \delta^2 m^2+\sum_{j\ge2}(r-r^j)^2 W_j .
\end{aligned}
$$

In the second line the expectation is of the square, by Parseval applied to $T_r f-r f$. The geometric sum gives
$(1-n\delta)(j-1)\delta\le r-r^j\le(j-1)\delta$.
Taylor expand $(1-v)^q+v^q$ about $\delta/2$. The magnitude of the first derivative there is $q(1+O(q\delta))$, with negative sign, and the second derivative is at most $q^2$ on the unit interval for $q\ge3$. Consequently

$$
  \mathbb E V_q(Y)-V_q(r)
      =\tfrac12 q\delta\{1-I+O(qn\delta)(m^2+A)\}.             \tag{*}
$$

This error, proportional to the deviation from the first level, is important for very small bias.

Choose $\eta>0$ so small that $p_0=1/4+\eta<1/2$ and $c(p_0)<(2-\alpha)c_*$. For $p\ge p_0$, $I-1\ge T(4p-1)/2\ge c_\eta m$ for some $c_\eta>0$, by the first distance term and $4p-1\ge4\eta$. Hence $m^2+A\le C_\eta(I-1)$, including the balanced case. Except at a dictator $I-1>0$ here. Formula (*) gives a strict loss, even before subtracting the nonnegative mean penalty $V_q(m)-V_q(0)$.

At any $p$, if $A>2$ the main term in braces is $m^2-A\le-A/2$, so there is again no win. For $A\le2$ the absolute error in (*) is $O(q^2n\delta^2)$. On $1/6\le p\le p_0$ the leading term is nonpositive. The penalty is uniformly $(1+o(1))(1-p)^q$ there and dominates the error because $c(p_0)/c_*<2-\alpha$. On $p<1/8$ the penalty dominates even $q\delta$ since $c(1/8)<c_*$. These comparisons use strict inequalities between the exponents, so powers of $L$ are harmless.

#### Optimization and the mesh.

It remains to consider $1/8\le p<1/6$. At each such size the initial interval realizes $1-I=D(d)$ with $d=1/6-p$, and no function has a larger value. In particular the interval satisfies $A\le2$. Set $x=qd$. Divide the information difference in the $V_q$ normalization by $(1-p)^q$. For $A\le2$, its upper bound, attained up to an additive $o(1)$ by the interval, is

$$
       e^y\frac{qD(x/q)}2 (1+6x/(5q))^{-q}-1+o(1).
$$

Indeed the Taylor error divided by the penalty is $O(q^2n\delta)$ uniformly. The terms $p^q$ and $2^{1-q}$ are negligible in this normalization. For bounded $x$ the power factor tends uniformly to $e^{-6x/5}$. For $0\le x\le q/24$ it is at most $e^{-x}$ by $\log(1+s)\ge s/(1+s)$, so large $x$ contribute uniformly little to the positive term.

The mesh in $x$ has spacing $q2^{-n}=o(1)$. It approaches every point of the fixed maximizing interval, uniformly in $q$. To see that replacing a maximum by a mesh point costs $o(1)$, divide $q$ by a power of four to put it in $[1,4]$ in the expression $qD(x/q)$. This leaves the expression unchanged and gives uniform continuity on compact $x$ intervals. Thus the largest normalized difference in the remaining range with $A\le2$ is $e^y R(q)-1+o(1)$. The same periodicity and continuity give $R(q)=R(L/c_*)+o(1)$. Taking $y=-\log R(L/c_*)\pm\epsilon$ gives a strict loss for every competitor at the lower value and a strict win for some interval at the upper one. The single-crossing result proves the assertion. No limiting interchange over unbounded dimension at fixed noise is used.

[Sources and related work](references.md) / [Typeset source](article.tex)

## Scope of the deduction

The function $f(a)=(3/2)^a+(1/2)^a$ is strictly convex. Since $f(0)=2$, $f(3)=7/2$ and $f(4)=41/8$, the equation $f(a)=4$ has one positive root in $(3,4)$ with positive derivative. This proves simplicity in the relevant range, independently of the noise expansion. The hinge difference has at most one sign change. Above order three the curvature ratios are strictly increasing in the absolute noisy value. In the small-noise limit the two-bit rule first wins through four dimensions, and a different boundary class wins from dimension five onward. The classical edge equality case identifies one orbit. For growing dimension a separate estimate controls the Taylor error by the mass off the first Walsh level with degree weights. The correction factor has multiplicative period four and reaches its upper bound exactly at twenty times integer powers of four.

## The first displacement of the crossing
Put $D(a)=((3/2)^a+(1/2)^a-4)/8$. This is the quadratic coefficient in the difference of the two information values. For the noisy centered two-bit variable the moments of orders two through four are $\rho^2/2+\rho^4/4$, $-3\rho^4/4$ and $\rho^4/2+O(\rho^6)$ respectively, obtained from its three values. Taylor expansion therefore gives the displayed $L(q)$. After division by $\rho^2$, analyticity in $\rho^2$ and $D'(a_*)>0$ give

$$
 Q(|\rho|)=2+a_*-\frac{L(2+a_*)}{D'(a_*)}\rho^2+O(\rho^4).
$$

Since $L(2+a_*)<0$, the crossing moves to larger order. This comparison is between the two indicated orbits and has no dimension dependence.

## Application

At $a=3$ the sum is $7/2<4$ and at $a=4$ it is $41/8>4$. Its second derivative is strictly positive and its derivative at one is positive because $(3/2)^3>2$. Thus exactly one root lies above one, it is simple and $5<q_*<6$. The sign change of the leading coefficient alone would not identify all maximizers.

## Local derivation

[Entry-specific derivation](Derivation.md)
