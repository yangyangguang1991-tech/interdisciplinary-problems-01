# A discrete norm bound for complete finite-field measurements

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [Entry](README.md) / [Paper](Discrete-gap.pdf) / [TeX](Discrete-gap.tex) / [Sources](references.md)

[Program](verify_gap.py) / [Output](verify_gap.txt)

## Result

Let $q=p^n$ for a prime $p\ge5$ and $n\ge1$. Use the coordinate basis and the $q$ quadratic bases over $\mathbb F_q$, with coordinates
$$
 q^{-1/2}\chi(ax^2+bx),\qquad
 \chi(x)=\exp(2\pi i\operatorname{Tr}(x)/p),
$$
where $a$ specifies a basis and $b$ a vector in it. For any density matrix $\rho$ write $\Delta$ for the sum of the $q+1$ Shannon entropies in natural units minus $(q+1)\log((q+1)/2)$. Set
$$
 T=\frac{p^2-1}{4(p-2)},\quad c=2\left\lfloor T/2\right\rfloor,\quad
 \theta=\frac{c}{p-1-c}.
$$
Then
$$
 \boxed{\displaystyle \Delta\ge \frac{1}{1200\,q^{1+2\theta}}.}
$$
The exponent is independent of the extension degree. It is $3$ for $p=5$, $2$ for $p=7$, $3/2$ for $p=11$ and $7/5$ for $p=13$. For $p\ge11$ it never exceeds $7/4$. This is a separation estimate. It does not identify a minimizing state.

The quadratic bases are the odd-characteristic construction of [Wootters and Fields](https://doi.org/10.1016/0003-4916%2889%2990322-9), in the form of [Klappenecker and Roetteler, Theorem 2](https://arxiv.org/pdf/quant-ph/0309120#page=3). The restricted sum estimate below is the two-summand case of [Dias da Silva and Hamidoune](https://doi.org/10.1112/blms/26.2.140). We retain the even integer multiplicities of ordered pairs in each conjugate group and use a weighted line count.

## From entropy to a rounded matrix

Write $m=(q+1)/2$ and let $E_{ji}$ be the basis projectors, $p_{ji}=\operatorname{tr}(\rho E_{ji})$. The additive character is nontrivial because its trace polynomial has degree $q/p<q$ and leading coefficient one. A nontrivial linear character sums to zero by translation. For $a\ne0$, squaring the modulus of the sum of $\chi(ax^2+bx)$, substituting $x=y+h$, and summing over $y$ kills every term except $h=0$, giving $q$. Thus the bases are mutually unbiased. Their traceless diagonal spaces are orthogonal and have total dimension $(q+1)(q-1)=q^2-1$. Projecting $\rho-I/q$ onto these spaces and taking squared norms gives
$$
 \rho=\sum_{ji}p_{ji} E_{ji}-I,\qquad \sum_{ji}p_{ji}^2=1+\operatorname{tr}(\rho^2).
$$
Set $t_{ji}=mp_{ji}$ and $s_{ji}=\mathbf1_{t_{ji}\ge1/2}$. For $f(t)=t(t-1-\log t)$ with $f(0)=0$, expansion yields
$$
 \Delta=m(1-\operatorname{tr}(\rho^2))+\frac1m\sum_{ji} f(t_{ji}).
$$
For $0<t<1/2$ one has $f(t)/t\ge\log2-1/2>1/6$. Here $\log2>2/3$ by strict Jensen on the integral of $1/x$ from one to two. For $t\ge1/2$, integrating the derivative $1-1/t$ from one to $t$ gives $t-1-\log t\ge (t-1)^2/(2\max(1,t))$. In particular $|t_{ji}-s_{ji}|^2\le4 f(t_{ji})$ throughout.

Put
$$
 H=m\rho,\qquad U=\frac{m}{q}I+\sum_{ji}s_{ji}(E_{ji}-I/q).
$$
Orthogonality gives $\|U-H\|_F^2\le4m\Delta$ because subtracting each row mean cannot increase the squared error. Take a basis $j$ minimizing $\sum_i f(t_{ji})$, at most $m\Delta/(q+1)=\Delta/2$. If $S=\{i:s_{ji}=1\}$, then $(|S|-m)^2\le 2q\Delta$ by Cauchy--Schwarz. We may assume $\Delta<1/(1200q)$, so $|S|=m$. In this basis, let $D$ be the sum of $|U_{xy}|^2$ outside $S\times S$. Since $U$ is Hermitian and $\rho^2\preceq\rho$,
$$
 D\le4\|U-H\|_F^2+4m^2\sum_{i\notin S}p_{ji}
 \le 16m\Delta+12m\Delta=28m\Delta.
$$
Here $\sum_{i\notin S}t_{ji}\le6\sum_i f(t_{ji})\le3\Delta$.

Any chosen basis may be used as the coordinate basis. For a quadratic basis first subtract its quadratic phase, then apply the finite Fourier transform. Linear characters become coordinate vectors, the former coordinates become linear characters, and completing the square sends each remaining quadratic basis to a quadratic basis up to phases and relabeling. For $x\ne y$ in the new coordinates,
$$
 qU_{xy}=\sum_a\sum_{b:s_{ab}=1}\chi((x-y)(a(x+y)+b)).
$$
If $x,y\in S$ are distinct, then $0<|U_{xy}|\le 3/2$. Indeed $\|U-H\|_F\le2\sqrt{m\Delta}<1/10$, the diagonal entries of $H$ on $S$ differ from one by at most $\sqrt{2\Delta}<1/10$, and every two-by-two principal minor of $H$ lies between zero and their sum $m^2(1-\operatorname{tr}(\rho^2))/2\le m\Delta/2$.

## Conjugate groups and line counts

Put $P=p-1$, $R=(p+1)/2$, $Q=3q/2$ and $L=2\log Q$. Every ordered pair of distinct points belongs to a unique affine prime-field line and has a unique midpoint. In a fixed line at a fixed midpoint there are $P$ such pairs. Their $qU_{xy}$ are the conjugates, with embeddings counted, obtained by multiplying $x-y$ by every prime-field unit and keeping $x+y$ fixed. Call a group occupied if it contains an internal pair in $S\times S$. All conjugates in an occupied group are nonzero. Their product is a nonzero rational integer, since $qU_{xy}$ is a cyclotomic integer. If $u$ pairs are internal, $u$ is even because reversal preserves membership. The arithmetic-geometric mean inequality on the external squared moduli gives
$$
 q^2\sum_{\text{external}} |U_{xy}|^2\ge
 F(u),\qquad F(u)=(P-u)\exp(-Lu/(P-u)),\quad F(P)=0.
$$
Here each internal factor in modulus is at most $Q$. Let $A$ be the sum of $F(u)$ over occupied groups on one line. Summing over lines gives $q^2 D\ge \sum A$.

If a line contains $r$ selected points, let $V$ count its occupied groups and $G=\sum u=r(r-1)$. For $r\ge2$,
$$
 V\ge v(r)=\min(p,2r-3).
$$
In fact the midpoints are half the sums of two distinct selected points. For $2r\ge p+3$, reflection about any midpoint leaves at least three points in the intersection, hence at least one distinct pair. For $2\le r\le R$, if these sums lay in a set $C$ of $2r-4$ residues, then $(X-Y)\prod_{b\in C}(X+Y-b)$ would vanish on the selected square. Its coefficient of $X^{r-1}Y^{r-2}$ is $\binom{2r-4}{r-2}/(r-1)\ne0$ modulo $p$. Reducing on an $r$ by $r-1$ subgrid by its two monic vanishing polynomials preserves this coefficient since each reduction lowers total degree. Interpolation would give the zero remainder, a contradiction.

There are $q(q-1)/(pP)$ lines, by counting ordered pairs of distinct points. For a uniformly chosen line,
$$
 \mu=\mathbb E r=pm/q,\qquad
 \mathbb E[r(r-1)]=P\mu/2,\qquad
 \mathbb E[(r-1)(R-r)]=\mu-R .
$$
The first two follow by counting selected points and ordered selected pairs. In particular $p/2\le\mu\le R$. We will prove for $p\ge11$ that
$$
 \mathbb E A\ge \frac{pP}{56} Q^{-2\theta}.
 \tag{1}
$$
For the estimates below observe that $T=(p+2)/4+3/(4(p-2))$, so $0\le T-c\le 11/6$ by the four odd residue classes modulo eight. Also $c\le 3P/10$. This follows from $T/P\le3/10$ for $p\ge17$, and $c=2$ for $p=11,13$.

## Large logarithms and the prime case

First suppose $L>p/4$ or $q=p$. The function $F$ is convex on $[0,P]$ by continuity and the identity $F''(u)=L^2P^2\exp(-Lu/(P-u))/(P-u)^3$ in the interior. Write
$$
 \gamma=\frac{1-F(c+2)/F(c)}2.
$$
The chord through the two consecutive even arguments $c,c+2$ lies below $F$ at every even argument, since none occurs strictly between them. Consequently
$$
 A\ge F(c)\{V(1+\gamma c)-\gamma G\}.
$$
We have $0<\gamma\le1/2$. For $2\le r\le R$,
$$
 \frac GV\le T_r=\frac{r(r-1)}{2r-3},\qquad
 T-T_r=(R-r)\left(\frac12-\frac3{2(p-2)(2r-3)}\right)\ge\frac{R-r}{3}.
$$
Since $1-\gamma(T-c)\ge1/12$, for $q=p$ the only line has $r=R$ and $A\ge(p-2)F(c)/12$, which implies (1).

For $L>p/4$ we have $F(c+2)/F(c)\le \exp(-2L/P)<\exp(-1/2)<5/8$, so $\gamma>3/16$. Using $V\ge r-1$ gives
$$
 A\ge \frac{F(c)}{16}(r-1)(1+R-r).
$$
For $r=0,1$ or $r\ge R+1$ the right side is nonpositive, so this holds on every line. Its average is at least $F(c)(p-3)/32$. Finally
$$
 (P-c)(p-3)\ge 4pP/7.
$$
For $p\ge17$ use $P-c\ge7P/10$ and $(p-3)/p\ge14/17$. For $p=11,13$ substitute $c=2$. This proves (1).

## Smaller logarithms in extensions

Now $q>p$ and $L\le p/4$. Let $h=T/(P-T)=(p+1)/(3p-9)\le1/2$ and $a=3L/p$. Write $b=Pv(r)-G$ for $r\ge2$. By convexity, $A\ge VF(G/V)$. For $b>0$ this gives
$$
 A\ge b\exp(-LG/b),
$$
since $x\exp(-LG/x)$ increases for positive $x$. We claim on every line that
$$
 A\ge \frac{p-3}{4} Q^{-2h}(r-1)(1+a(R-r)).
 \tag{2}
$$
Only $r\ge2$ with positive right side need consideration.

If $r\le R$, then $b-(p-3)(r-1)=(r-2)(p-r)\ge0$. Also
$$
 h-G/b=\frac{(1+h)(R-r)(r-r_*)}{b},\qquad
 r_*=\frac{3(p-1)}{2(p-2)}\le5/3.
$$
Here $r-r_*\ge (2r-3)/3$, $b\le P(2r-3)$ and $1+h\ge4/3$, giving $L(h-G/b)\ge4a(R-r)/27$. For $x\ge0$ one has $4\exp(4x/27)\ge1+x$, as follows by using the quadratic Taylor lower bound. Apply it to $x=a(R-r)$ to obtain (2).

For $r>R$ put $d=r-R$. The positivity assumption gives $ad<1$, so $d<p/(3L)<p/30$ since $q\ge121$ and $L>10$. Therefore $r<3p/5$, $v(r)=p$, and
$$
 b=(p-r)(p+r-1)\ge3p^2/5\ge(p-3)(r-1).
$$
Using $(1+h)R(R-1)=hP(p-2)$ gives
$$
 G/b-h\le (1+h)d(r+R-1)/b\le3d/p .
$$
Thus $\exp(L(h-G/b))\ge \exp(-ad)\ge 1-ad$, proving (2).

Taking expectations in (2) gives $\mathbb E A\ge(p-3)^2 Q^{-2h}/8\ge pP Q^{-2h}/16$, since $0<a\le1$, $\mu-R\ge-1/2$ and $2(p-3)^2\ge pP$. To compare the exponents, use $T/P\le1/3$, $c/P\le3/10$ and $T-c\le11/6$. They give
$$
 p(h-\theta)=\frac{pP(T-c)}{(P-T)(P-c)}\le9/2 .
$$
Hence $\exp(L(h-\theta))\le\exp(9/8)<7/2$, using $e<3$ and $\exp(1/8)<8/7$. This proves (1) also in this range.

## Constants and the two small characteristics

For $q>p\ge11$, (1) gives
$$
 28m\Delta\ge D\ge \frac{q-1}{56q} Q^{-2\theta}.
$$
As $m/(q-1)\le61/120$ and $\theta\le1/2$, the denominator constant is at most $28(61/120)\cdot56\cdot(3/2)<1200$. For $q=p\ge11$, use the stronger $A\ge(p-2)F(c)/12$ above. Since $(p-2)(P-c)\ge pP/2$ we may replace $56$ by $24$, and $m/(q-1)\le3/5$ suffices.

For $p=5,7$ one has $c=2$. On lines with $2\le r\le R$, some occupied group has $u=2$ because $G/V\le T_r\le T<4$ and all positive counts are even. This also holds in prime dimensions, where $r=R$. In extensions
$$
 \mathbb E[(r-1)(r-R-1)]=R+1-2\mu\le -(p-3)/2 .
$$
The polynomial is negative only for $2\le r\le R$, with magnitude at most two for $p=5$ and four for $p=7$. Thus at least half the lines contribute $F(2)$. Since $(p-3)/(2pP)\ge 1/21$, we obtain $28m\Delta\ge (q-1)Q^{-2\theta}/(21q)$. The denominator constant is at most $28(3/4)\cdot21\cdot(3/2)^2<1200$.

Finally $c/P\le3/11$ for $p\ge37$ by $T/P=(p+1)/(4(p-2))$. Direct substitution at $p=11,13,17,19,23,29,31$ yields the same bound. Therefore $\theta\le3/8$ whenever $p\ge11$, as asserted.

## Reproduction

Run `python -B verify_gap.py` with assertions enabled. Compare with `verify_gap.txt`. The finite checks cover arithmetic in the proof, line subsets and a selection of plane subsets. They do not test all quantum states.

## An affine-plane improvement in extension fields

We retain the notation of the discrete norm bound. Let $p\ge23$ be a prime congruent to seven modulo eight, let $q=p^n$ with $n\ge2$, and put
$$
 \theta_*=\frac{p-7}{3(p+1)}.
$$
In these dimensions an additional bound is
$$
 \boxed{\displaystyle
 \Delta\ \ge\ \frac{1}{225\,p^2(p-1)\,q^{1+2\theta_*}} .}
$$
Use the maximum of this and the preceding estimate. The extra factor depending on the characteristic means that the new bound need not improve the old one in low degrees. For every fixed characteristic in this class the exponent of $q$ drops from $5/3+16/(3(3p-5))$ to $5/3-16/(3(p+1))$. For instance the two exponents at $p=23$ are $7/4$ and $13/9$.

The point is to find a positive fraction of lines with between two and $R-1$ selected points. The tangent count used below is related to the incidence estimates for tangency sets discussed in [Bishnoi, Mattheus and Schillewaert, Minimal multiple blocking sets, page 5](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v25i4p66/pdf/#page=5). We give the affine calculation including the case of exactly $(p^2+1)/2$ selected points.

### A plane count

Take any subset of an affine plane over $\mathbb F_p$. Write $w$ for its size, $r_\ell$ for its size on line $\ell$ and $N$ for the number of lines with $2\le r_\ell<R$. Let $M=(p^2+1)/2$. We claim that
$$
 p^2N\ge (w-p^2/4)(M+1-w).                                      \tag{3}
$$
Only the integers $p^2/4<w\le M$ matter. Counting incidences and ordered pairs gives
$$
 \sum_\ell r_\ell=(p+1)w,\qquad
 \sum_\ell r_\ell(r_\ell-1)=w(w-1),\qquad
 \sum_\ell(r_\ell-w/p)^2=w(p-w/p).
$$
For every selected point $x$ we also have
$$
 \sum_{\ell\ni x}(R-r_\ell)=M-w
$$
since the $p+1$ lines through it count $x$ repeatedly and every other point once.

First let $d=M-w\ge1$. If $N_1$ is the number of lines with a single selected point, the variance formula gives
$$
 \frac{N_1}{w}\le\frac{p-w/p}{(w/p-1)^2}
 \le\frac{12p}{(p-4)^2}\le\frac45 .
$$
The middle rational bound decreases from $p=23$ onwards. At least $w/5$ selected points lie on no singleton line. At each such point the lines counted by $N$ contribute at least $d$ to the sum of deficits, because the other lines through that point contribute nonpositive terms. Thus
$$
 NR^2/4\ge\sum_{2\le r_\ell<R}r_\ell(R-r_\ell)\ge wd/5 .
$$
Since $4p^2\ge10R^2$ and $2d\ge d+1$, this implies (3).

It remains to treat $w=M$. Suppose $N=0$. Let $N_0$ count empty lines and put $E=\sum_{r_\ell>R}(r_\ell-R)$. The incidence identities now give
$$
 \begin{aligned}
 R N_0+(R-1)N_1-E&=(p+1)(R-1),\\
 (R-1)N_1&=\sum_{r_\ell>R}r_\ell(r_\ell-R)\ge(R+1)E.
 \end{aligned}
$$
In particular $E\le p-1$. If one line has $R+d$ selected points, with $1\le d\le R-2$, each of those points must lie on a singleton line to offset its negative deficit. Consequently the other lines above size $R$ through that point have combined excess at least $R-1-d$. These other lines are distinct for different points of the original line. It follows that
$$
 E\ge d+(R+d)(R-1-d)=R(R-1)-d^2\ge3R-4>p-1,
$$
a contradiction. All lines above size $R$ must therefore be full. Say there are $b$ such lines. The second counting identity gives $N_1=pb$, and the first gives $(R-1)N_1\le(p+1)(R-1)+p-1$, so $N_1\le p+3$ and $b\le1$. If $b=0$ then every line has size zero or $R$, contradicting $M\equiv1\bmod R$ in any parallel class. If $b=1$ then none of the lines parallel to the full line is a singleton. In fact each singleton must meet a full line at its selected point by the zero deficit sum there. Thus $M-p$ would be divisible by $R$, whereas $M-p\equiv2\bmod R$. This proves $N\ge1$ and hence (3) when $w=M$.

### From planes to conjugates

Choose an affine two-dimensional plane uniformly in $\mathbb F_q$ viewed over $\mathbb F_p$, and take its intersection with the selected set $S$ of size $m=(q+1)/2$. Put $\nu=\mathbb E w$. The affine group is transitive on points and on ordered pairs of distinct points. Thus
$$
 \nu=p^2m/q,\quad
 \mathbb E[w(w-1)]=p^2(p^2-1)\frac{m(m-1)}{q(q-1)},\quad
 \operatorname{Var}w=p^2\frac{m}{q}\left(1-\frac m q\right)\frac{q-p^2}{q-1}\le p^2/4 .
$$
For $n=2$ the plane is the whole space and $N\ge1$. For $n\ge3$ we have $p^2/2\le\nu\le p^2/2+1/(2p)$. Taking expectations in (3) gives
$$
 \mathbb E N\ge
 \frac{(\nu-p^2/4)(M+1-\nu)-\operatorname{Var}w}{p^2}
 \ge\frac{1-1/p}{8}\ge\frac19 .
$$
A random line in the random plane is uniform among all affine lines. At least a fraction $1/(9p(p+1))$ of the lines therefore have $2\le r<R$.

Here $c=(p+1)/4$ is even. On any of these lines, the average number of ordered internal pairs per occupied midpoint is at most
$$
 T_{R-1}=\frac{(p-1)(p-3)}{4(p-4)}
 =c-\frac{p-7}{4(p-4)}<c.
$$
Indeed $T_{r+1}-T_r=2r(r-2)/((2r-1)(2r-3))\ge0$ for $r\ge2$. Hence at least one occupied midpoint has $u\le c-2$. As $F$ is decreasing, this group contributes at least $F(c-2)=(3(p+1)/4)Q^{-2\theta_*}$. If $\Delta\ge1/(1200q)$ the new conclusion already holds. Otherwise the rounding and norm argument yields
$$
 28m\Delta\ge D\ge
 \frac{q-1}{q}\frac{1}{12p^2(p-1)} Q^{-2\theta_*}.
$$
Since $q\ge529$, $m/(q-1)\le265/528$ and $(3/2)^{2\theta_*}<(3/2)^{2/3}<4/3$. The denominator constant is bounded by $28\cdot12\cdot(265/528)(4/3)<225$, proving the claim.

### A bound independent of the characteristic

For every prime $p\ge11$ and every $n\ge1$ it follows that
$$
 \boxed{\displaystyle\Delta\ge\frac{1}{1200\,q^{5/3}(2\log q)^{3/4}}.}
$$
In fact if $p$ is not seven modulo eight then $c\le(p-1)/4$ by substitution in the definition of $c$, giving the stronger exponent bound $1+2\theta\le5/3$ without the logarithm. Otherwise $p\ge23$ and $16/(3(3p-5))\le2/p$. If $p\ge2\log q$ the factor $q^{2/p}\le e<3<(2\log q)^{3/4}$ suffices. For $p<2\log q$ we necessarily have $n\ge2$. Take the geometric mean of the two lower bounds with weight $\lambda=(p+1)/(4(p-1))$ on the plane bound and $1-\lambda$ on the original one. The exponent becomes exactly $5/3$. The denominator prefactor is at most
$$
 1200(3p^3/16)^\lambda
 \le 1200p^{3/4}\left(\frac3{16}p^{6/(p-1)}\right)^{1/4}
 \le 1200p^{3/4}.
$$
For the last inequality $\log p/(p-1)$ decreases and $23^{6/22}\le23^{1/3}<3$. Substituting $p<2\log q$ proves the assertion.

**Reproduction.** Run `python -B plane_gap.py` with Python 3.11 or later and assertions enabled. Compare the result with `plane_gap.txt`. The program checks the rational constants, the midpoint improvement and the affine count directly on finite examples. It uses no input files and needs only the Python standard library.

[Program](plane_gap.py) / [Output](plane_gap.txt)
