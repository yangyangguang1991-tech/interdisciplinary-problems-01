# A dimension-independent transition at high noise

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-168](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-168)

For sufficiently small nonzero absolute correlation and $49/100\le q<Q(|\rho|)$, only signed dictators maximize $J_q$. In dimensions at least two the two-bit orbit ties them exactly at the crossing and is the only maximizing orbit on a uniform interval just above it.

## Scope and related work

[David LaPierre, Theorem 1](https://hexagonmath.org/pdf/2612.06201v1#page=1) gives the arbitrary-mean interval $[1/2,2+a_*]$ for dictator optimality simultaneously at every correlation, including equality cases. The same endpoint equation and two-bit obstruction occur there, with earlier work credited in that source. The functional here is $2^{q-1}/q$ times the entropy drop in that theorem. The quantifiers below are local in correlation. They allow a varying crossing $Q(r)$, classify the first maximizing orbit immediately above it, and allow the lower endpoint $49/100$ only for small $r$. There is no priority claim for the constant $2+a_*$ or for the half-order theorem.

## The local crossing

Use the uniform sign cube, with $T_\rho$ independently flipping signs with probability $(1-\rho)/2$. For a sign function $f$ define

$$
K_q(t)=\frac{(1+t)^q+(1-t)^q-2}{2q(q-1)},\qquad
 J_q(f)=\mathbb E K_q(T_\rho f)-K_q(\mathbb E f).
$$

Take continuous limits at $q=1$. This is a positive multiple of the symmetric binary Tsallis entropy difference for $(1+f)/2$. Let $D=x_1$, $A=(1+x_1+x_2-x_1x_2)/2$. Put $a=q-2$ and $B(t)=K_q''(t)=((1+t)^a+(1-t)^a)/2$. For $A$ the centered noisy value is $Z=\rho(x_1+x_2)/2-\rho^2x_1x_2/2$. It takes the values $\rho-\rho^2/2,-\rho-\rho^2/2,\rho^2/2$ with weights $1/4,1/4,1/2$. The centered moments of orders two, three and four are $r^2/2+r^4/4$, $-3r^4/4$ and $r^4/2+O(r^6)$, respectively, for $r=|\rho|$. The first moment vanishes and the average is even in $\rho$ by reversing both inputs. Taylor expansion around $1/2$ gives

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

The characters $\prod_{i\in S}x_i$ form an orthonormal basis by independence, and $T_r$ multiplies each by $r^{|S|}$. This also gives self-adjointness and Parseval in the estimates below. All constants here may be chosen uniformly for $49/100\le q\le2+27/8$. Write $F=T_r f$, $Z=F-m$. For $r\le1/\sqrt5$,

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

When $D_0=0$, Parseval gives $f=L$ and $L^2=1$ forces $b_i b_j=0$ for distinct indices by the quadratic Walsh coefficients. The sole nonzero coefficient is $\pm1$, giving precisely the dictator orbit. Otherwise $0<D_0$ and $m\le D_0$ by the antipodal bound. For the second bound put $P=L^2-1=(L-f)(L+f)$. The smoothing estimate gives $\|P\|_4\le5\|P\|_2$ by first multiplying degree $j\le2$ by $5^{j/2}$. Use $\|P\|_2^2\le\|L-f\|_2\|L+f\|_4\|P\|_4$ and $\|L-f\|_2^2=D_0$.

If $m>r$, put $R(t)=K_q(t)-t^2/2$. The estimate $|R''(t)|\le Ct^2$ near zero and boundedness elsewhere give

$$
|R(m+Z)-R(m)-R'(m)Z|\le C(m^2 Z^2+Z^4).
$$

Hence the error beyond the quadratic comparison is $O(m^2r^2+r^4)=o(D_0 r^2)$. For $m\le r$ we have

$$
\|F^2-r^2\|_2\le\|F-rL\|_4\|F+rL\|_4+r^2\|L^2-1\|_2
 \le C(rm+r^2\sqrt{D_0}).
$$

Expand $K_q(\sqrt u)$ at $u=r^2$. Even analyticity near zero gives derivative $1/2+O(r^2)$ and a remainder bounded by $C(u-r^2)^2$ on $[0,1]$, increasing the constant off a neighborhood of zero. Use $|\mathbb EF^2-r^2|\le m^2+r^2D_0$ and subtract $K_q(m)=m^2/2+O(m^4)$. The error beyond the quadratic comparison is $O(r^2m^2+r^4D_0+m^4)=o(r^2D_0)$. For clarity, when $m>r$ division of the error by $r^2D_0$ costs at most a constant times $(m^2+r^2)/D_0\le2m$. When $m\le r$, use $m^4/r^2\le m^2$ and $m^2/D_0\le m$, interpreting the first expression as zero for $m=0$. In both cases $J_q(f)-K_q(r)\le-(1/2-o(1))r^2 D_0$.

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

Let $u,v,z$ be the probabilities of changes at double minus, double plus and mixed signs. Then $\delta=2(u-v-z)$ and $\mathbb E L_0h=-2(u+v)$. Their three coefficients are $B'_a(m_0)/2-2B_a(m_0)$, $-B'_a(m_0)/2-2B_a(m_0)$ and $-B'_a(m_0)/2$. As $u+v+z=\epsilon$ the error divided by their total mass tends to zero. The coefficients of $u,v,z$ in the linear part are all strictly negative in the limit by $B(1/2)=2$ and $0<B'(1/2)<104/25$. Hence $J_q(f)<J_q(A)$.

### Uniqueness and the uniform conclusion

The local crossing has positive quadratic correction. Indeed $B'(1/2)>7/2$ and $B''(1/2)<2a_*(a_*-1)$ by substitution, so $L(q_*)<0$ in the preceding expansion, where $L(q)$ denotes the scalar fourth-order coefficient. For $a>1$, putting $t=\tanh v$ gives

$$
\partial_a\log B_a(t)=-\log\cosh v+v\tanh(av).
$$

Its derivative in $v>0$ is $-\tanh v+\tanh(av)+av/\cosh^2(av)>0$. Write $J_q(A)=\mathbb E[Z_0^2\int_0^1(1-s)B_a(m_0+sZ_0)\,ds]$ and use the corresponding integral with starting value zero and increment $r$ for $K_q(r)$. For small $r$ all arguments in the first integral are strictly larger than all in the second. The logarithmic derivatives are positive-weight averages of the displayed expression. Consequently $J_q(A)/K_q(r)$ increases strictly with $q>3$, proving uniqueness and the direction of strict comparison.

If no common $r_0,\eta$ existed, take $r\downarrow0$ and $49/100\le q\le Q(r)+o(1)$ with an unlisted function attaining at least the better available candidate value. The one-bit case is direct. Take a subsequence on which $m,w,a$ converge. The near-constant bound excludes $m\to1$. The leading comparison forces one of the two limits proved above, as the limiting $a$ is at most $a_*$. The first limit contradicts strictness near the dictator. In the second, rigidity and strictness near $A$ give a contradiction unless the function belongs to its orbit. The exact ratio comparison already treats that orbit. This proves the asserted common neighborhood and all equality cases. No effective value of $r_0$ or $\eta$ is claimed.

**Related work and parameter conventions.**
The arbitrary-mean half-order case for all correlations is treated by Le. See also the asymmetric half-order result by Ky and the symmetric results of Javanmard, Mirrokni and Woodruff. The balanced higher-order problem studied by Ky fixes the mean. That restriction would exclude the two-bit competitor with sign mean $1/2$, equivalently minority probability $1/4$, here. The proof above varies the mean, takes a small positive absolute correlation and does not claim an all-noise comparison.

## The quantifiers in uniform exclusion
Let $r=|\rho|$. Failure of a common neighborhood would supply for every integer $k$ a dimension, $0<r_k<1/k$, an order $q_k\in[49/100,Q(r_k)+1/k]$ and a third orbit reaching at least the better of the two candidate values. Normalize the mean to be nonnegative. Passing to a subsequence gives convergent orders, means and first-level weights in bounded intervals. The endpoint estimate keeps the limiting mean below one, so the uniform expansion applies. The limiting equality cases leave the dictator or the two-bit class. Rigidity puts the functions within the applicable strict neighborhood after symmetries. In either case their third-orbit assumption contradicts the strict comparison. This yields one neighborhood for all dimensions in which the scalar comparison determines the maximizers.

For $0<r<1$ the one-bit comparison is strict because $K_q''>0$ on $(-1,1)$ and hence $K_q(r)>K_q(0)=0$, while constants have zero information. In dimensions at least two there are two available values after exclusion of all other orbits. Near $q_*$ the derivative of their difference divided by $r^2$ is strictly positive by the implicit-function calculation. This fixes the direction at the tie and proves the assertions with constants independent of dimension.

[Source notes and prior work](references.md)

## Endpoint control

The remainder $R(t)=K_q(t)-t^2/2$ is uniformly bounded on the closed interval over the compact order range. Use a bound on $R''$ only in a fixed neighborhood of zero. When $|m+Z|$ is outside this neighborhood and $|m|$ is at most half its radius, $|Z|$ is bounded below by half that radius. Then $R(m+Z),R(m),R'(m)$ and $Z$ are bounded, so a fixed multiple of $Z^4$ absorbs the Taylor remainder. No uniform endpoint bound for the second derivative is needed.
