# Distinct modular subset sums for growing even shifts

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-058](README.md) / [Paper](Uniform.pdf) / [TeX](Uniform.tex) / [Sources](references.md)

## Statement

For a positive odd integer $p$ and a positive integer $k$ put $M=2^k+p$. Let $F_j$ count unordered $(k+j)$-element subsets of $\mathbb Z/(2^j M)$ with pairwise distinct subset sums, including the empty sum. Count actual sets without identifying unit multiples or sign choices. For $j>0$ let $E_j$ count those with neither the half-modulus nor exactly one odd weight. Put
$$
 N_j=2^{\binom j2}M^j F_0,\qquad r=2^k/M,\qquad
 S_j=\sum_{i=0}^{j-1}r^i,\qquad B_j=1+(r-1/M)S_j .
$$

**Theorem.** For $k\ge2$, uniformly over all $s\ge1$ and odd $p\ge1$ satisfying
$$
                        (2^s p)^{12}(\log_2 k)^{16}\le k,                  \tag{1}
$$
we have, as $k\to\infty$,
$$
 0\le\frac{F_s}{N_s B_s}-1\le 2^{-k+O(p\log k)},\qquad
 \frac{F_s}{(s+1)N_s}=1+O\left(2^{-k+Cp\log k}\right)
$$
for an absolute $C$. For fixed $p$ the errors are $O_p(k^{C_p}/2^k)$ for some $C_p$, uniformly over this same range of $s$. This includes every fixed shift and allows the number of lifts to grow. For any fixed $0<\delta<1/12$, condition (1) eventually holds throughout $2^s p\le k^\delta$. No threshold for the first valid rank is asserted.

This result uses the elementary count at the odd modulus only through its normalization and a lower bound. The modular problem is due to [Cambie, Gao, Kim and Liu](https://arxiv.org/abs/2308.03748). For earlier work by Jamar Johnson see [odd-shift classification](https://doi.org/10.5281/zenodo.24755355), [exact odd counts](https://doi.org/10.5281/zenodo.24755584), [effective runs at odd shifts](https://doi.org/10.5281/zenodo.24757927) and [rigidity for prescribed runs at even shifts](https://doi.org/10.5281/zenodo.24760785). Our run starts with a unit in the odd quotient and zero label in the power-of-two factor. The proof makes quantitative the Fourier and subgroup arguments of [the companion entry on higher lifts](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-067). An interpolation estimate on finite groups gives a polynomial dependence on the number of missing residues. We control how many positions a single source can reach and count exceptional lists without computing a finite transition graph. All estimates needed for the theorem are proved below. No priority claim is made.

## The elementary branches

At level $j>0$ write $U_j=2^{j-1}M$ and $L_j=2^{k+j-1}$. If $U_j$ occurs, removing it and projecting the other weights modulo $U_j$ preserves injectivity. Indeed a difference of $U_j$ between sums can be canceled using the removed weight. Conversely each smaller weight has two independent lifts, giving $L_j F_{j-1}$ sets. If exactly one weight is odd, remove it and divide the others by two. Conversely parity separates subsets using the added odd weight, giving $U_j F_{j-1}$ sets. For $j=1$ the intersection has size $F_0$ since the odd weight must be $M$. For $j\ge2$ the half-modulus is even and survives division as the lower half-modulus, so the intersection has size $U_j L_{j-1}F_{j-2}$.

Write $a_j=F_j/N_j$, $e_j=E_j/N_j$. Inclusion and exclusion give $a_0=1$, $a_1=1+r-1/M+e_1$, and $a_j-a_{j-1}=r(a_{j-1}-a_{j-2})+e_j$ for $j\ge2$. Summing the successive differences gives
$$
 a_s=B_s+\sum_{j=1}^s e_j S_{s-j+1}.                              \tag{2}
$$
We shall bound the individual errors with absolute constants.

## Quantitative run lemma

Fix any level $1\le j\le s$ and abbreviate
$$
 R=2^j,\quad t=Rp,\quad n=k+j,\quad N=RM=2^n+t .
$$
Use coordinates modulo $M$ and $R$, calling the latter the label. All constants below are absolute throughout (1). An exceptional set counted by $E_j$ has at least two odd weights, since the even subgroup has size $N/2<2^n$ for large $k$.

**Lemma.** For
$$
 m=1+\lceil\log_2(100R^2p)\rceil
$$
every exceptional set, for all sufficiently large $k$ under (1), contains after sign changes and a common unit dilation of the first coordinate the run $(2^i,0)$ for $0\le i<m$.

We use uniform averages on a finite group for the norm of a function and counting measure for the norm of its Fourier coefficients. Thus Parseval has no factor. Arrays of masses, including those on the folded unit group below, have counting norms and ordinary unnormalized convolution. Write $\mathbf e(x)=\exp(2\pi i x)$ and set $\log_*0=0$, using the ordinary logarithm for positive arguments.

### Two estimates for logarithms

We first prove a small-value bound that permits the number of terms to grow. In this estimate $2\le t\le n$, and we set
$$
 L=n^8,\qquad K=32tL,\qquad P=64t^2 K^{t-1},\qquad \eta=1/P .
$$
Consider $f=\sum_{j=1}^l a_j\chi_j$ on a finite abelian group, with $1\le l\le t$, $\max_j |a_j|=1$ and every quotient $\chi_i/\chi_j$ for $i\ne j$ of order at least $P$. We claim that
$$
             \Pr\{|f|<\eta^{t-1}/4\}\le (l-1)/L.                   \tag{3}
$$
The case $l=1$ is immediate. For $l\ge2$ divide the characters by $\chi_1$. Partition the circle into $K$ equal arcs. For two independent uniform group elements the vectors of the $l-1$ remaining phases fall into identical boxes with probability at least $K^{-(l-1)}$ by Cauchy-Schwarz. Their difference $y$ in the group is uniform and, in this event, each ratio to $\chi_1$ at $y$ has an argument in $[-1/K,1/K]$ in turns. On the other hand, for each pair the probability that their arguments at $y$ have circular separation below $\eta$ is at most $2\eta+1/P$ by the quotient order. The union bound over the pairs is strictly below $K^{-(l-1)}$ by the choice of $P$. Hence some $y$ gives clustered phases with all mutual separations at least $\eta$.

After a common rotation and sorting, the arguments at this $y$ are $0=u_1<\cdots<u_l\le 2/K$. The values on any progression $x+hy$, $0\le h<L$, therefore have the same moduli as $\sum_j b_j\mathbf e(hu_j)$ with $\max_j|b_j|=1$. The following determinant calculation allows arbitrary sample positions.

For $1\le r\le l$, $0\le z_1\le\cdots\le z_r\le 2/K$ and $0\le x_1\le\cdots\le x_r\le L$, write
$$
 D_r(z,x)=\det(\mathbf e(z_j x_i))_{i,j=1}^r,\quad
 \Delta(z)=\prod_{i<j}(z_j-z_i),\quad
 V_r(x)=\frac{\Delta(x)}{\prod_{h=1}^{r-1}h!}.
$$
We have
$$
 \tfrac12 B_r(z,x)\le |D_r(z,x)|\le B_r(z,x),\qquad
 B_r(z,x)=(2\pi)^{\binom r2}\Delta(z)V_r(x).
$$
Indeed factor the first phase out of each row and subtract successive rows, working upwards. Expanding by the first column and integrating the derivative of each difference gives, for $z'=(z_2-z_1,\ldots,z_r-z_1)$,
$$
 D_r(z,x)=\mathbf e(z_1\textstyle\sum_i x_i)(2\pi i)^{r-1}
      \prod_{j=2}^r(z_j-z_1)
      \int_{x_1}^{x_2}\cdots\int_{x_{r-1}}^{x_r} D_{r-1}(z',v)\,dv .
$$
Iterate down to a single exponential. After factoring $(2\pi i)^{\binom r2}\Delta(z)$, the remaining integrand has argument in turns between zero and $rL z_r\le 1/16$. In fact the successive first frequencies telescope to $z_r$, and each sum of positions is at most $rL$. Thus the real part of the integrand is at least $1/2$. The volume of the iterated domain is $V_r(x)$ since the same adjacent row differences in the determinant of $x_i^{j-1}$ give
$$
 \Delta(x)=(r-1)!\int_{x_1}^{x_2}\cdots\int_{x_{r-1}}^{x_r}\Delta(v)\,dv .
$$
This proves the bounds including the cofactor cases.

Choose any $l$ distinct integer sample positions $x_i$ in increasing order from $[0,L)$. The inverse of their evaluation matrix has each absolute row sum at most $2\eta^{-(l-1)}$. In fact, bounding its $j,i$ entry by the cofactor estimate divided by the determinant lower bound gives
$$
  \frac{2}{(2\pi\eta)^{l-1}}\,
  \frac{(l-1)!}{\prod_{a\ne i}|x_i-x_a|}
  \le \frac{2}{(2\pi\eta)^{l-1}}\binom{l-1}{i-1}.
$$
Summing in $i$ proves the assertion. Thus $l$ values of modulus below $\eta^{t-1}/4$ would force every $|b_j|<1$, impossible. Averaging the count of small samples over the initial point $x$ gives (3).

If the logarithms of nonzero values of $f$ are bounded below by $-A$ with $A\ge0$, then
$$
 \|\log_*|f|\|_2\le C t^2\log n+A\sqrt{t/L}.                     \tag{4}
$$
Indeed the exceptional set has probability at most $t/L$ and outside it the negative part is at most $\log 4+(t-1)\log P=O(t^2\log n)$. The positive part is at most $\log t$.

For $d\mid N$, uniform $Y$ on $d$th roots, $\xi^N=1$ and $1\le H<d$, we also use
$$
 \left\|\log_*|1-\xi Y|+\Re\sum_{a=1}^{H}\frac{(\xi Y)^a}{a}\right\|_2
       \le C\big(H^{-1/2}+n/\sqrt d\big).                         \tag{5}
$$
Replace $\xi$ by $\rho\xi$ with $\rho=1-N^{-4}$. The logarithm changes by $O(N^{-3})$ off a zero by root spacing, and by $4\log N$ at a possible zero of probability $1/d$. Expand the regularized logarithm by the convergent power series. Dropping the radial weights through $H$ costs at most $H/N^4$. Orthogonality bounds the block from $H+1$ through $d$ by $H^{-1/2}$ in norm. Each block $ad+1$ through $(a+1)d$, $a\ge1$, has norm at most $\rho^{ad}/(a\sqrt d)$. Their sum is at most $4\log N/\sqrt d$, proving (5).

### A large divisor and two Fourier bounds

Let $w$ range over the weights and let $\mathcal H$ be the $t$ missing residues. On each nontrivial $N$th root $Z$,
$$
 \prod_w(1+Z^w)=-\sum_{x\in\mathcal H} Z^x .                      \tag{6}
$$
With $P$ as in (3) write $B=\log P/\log n$ and $C_0=B(t+j)$. Starting at $d=M$, whenever a weight or difference of holes has additive order $a$ with $1<a<P$ modulo the current $d$, divide $d$ by $a$. Each such operation makes a new weight zero or merges two hole classes. For $d>t$ there is a residue class modulo $d$ containing no hole. The number of subset sums in it is $N/d$, divisible by $2^b$ if $b$ weights vanish modulo $d$. Hence $b\le j$. Even $t+j$ divisions would leave $d\ge M n^{-C_0}>t$, since
$$
 B=O(t),\qquad C_0=O(t^2),\qquad C_0\log n=o(k).
$$
Thus we stop before that many divisions. Put $Q=N/d$. We have $d\ge M n^{-C_0}$, $Q\le R n^{C_0}$ and $\log Q=O(t^2\log k)$.

On the $M$th roots define $F(Z)=\sum_w\log |1+Z^w|$, which is finite as $M$ is odd. At $Z=1$ replacing it by the log modulus of the hole sum costs $O(n/\sqrt M)$ in norm. Partition this grid into cosets of the $d$th roots. On each coset merge equal characters of the hole sum, then normalize by the largest coefficient modulus, which is at most $t$ and positive. By (6) and root spacing, all nonzero values of the normalized sum have negative logarithm at most $O(n^2)$. The same is true at one by the direct hole count. Distinct characters have quotient order at least $P$. By (4) the norm after subtracting the coset mean is $O(t^2\log k)$, since $n^2\sqrt{t/L}=O(1)$ and subtracting a mean removes the normalizing constant. The coset means have Fourier support on multiples of $d$, so
$$
 \|\widehat F\|_{2,\ {\rm unit\ frequencies\ mod}\ M}\le C t^2\log k.             \tag{7}
$$

For every unit $a$ modulo $Q$, choose a representative coprime to $N$ by avoiding the remaining prime factors using the Chinese remainder theorem. On $Y^d=1$ put
$$
 F_a(Y)=\sum_w\log_*|1+\mathbf e(aw/N)Y^w|.
$$
Since $Q$ is even the argument $Z=\mathbf e(a/N)Y$ never equals one. At $Y=1$ all factors are nonzero since $Z$ is primitive there and the half-modulus is absent. Thus the largest merged coefficient modulus of the hole sum lies between $(2/N)^n/t$ and $t$. Constant factors never vanish, and the other factors vanish on a combined fraction at most $n/P$ by the order bound. On the remaining points $F_a$ minus the logarithm of that largest modulus equals the logarithm of the normalized hole sum in modulus. On the exceptional points their difference with the zero convention is $O(n^2)$ by root spacing. Applying (4) as before gives
$$
                  \|F_a-\mathbb E F_a\|_2\le C t^2\log k.          \tag{8}
$$

### Intervals modulo the odd factor

Each odd prime $\ell\mid M$ divides at most $\log_2 t$ of the weights. Indeed, multiply absolute values in (6) over all nontrivial $\ell$th roots. Each divisible weight contributes $2^{\ell-1}$, and each other weight contributes one since the roots are permuted and $(X^\ell-1)/(X-1)$ has value one at $-1$. The hole sums contribute at most $t^{\ell-1}$. If $M$ has $u$ distinct prime divisors, then $u!\le M$. For all sufficiently large $k$ one has $u\le 2k/\log_2 k$ since $\log_2(u!)\ge u\log_2 u-O(u)$ by integration and $\log_2 M=k+o(1)$. Consequently the number of weights that are nonunits modulo $M$ is at most $k/6$ by $\log_2 t\le(\log_2 k)/12$.

On the multiplicative group of units modulo $M$ folded by $x\sim -x$, let $\lambda$ count the projected unit weights. Write $V=2_*\lambda-\lambda$ with $2_*$ the pushforward by doubling. For $H_0=n^4$ define two sums on this group
$$
 A=\sum_{h\le H_0}'\frac{\delta_{[h]}}{h},\qquad
 C'=\sum_{h\le H_0}'\frac{\mu(h)\delta_{[h]}}{h},
$$
where the prime omits nonunits and $\mu$ is the arithmetic Moebius function. A nonunit weight contributes no unit Fourier frequency to $F$. For a unit weight use
$$
 \log|1+Z^w|=\log_*|1-Z^{2w}|-\log_*|1-Z^w|+(\log2)\mathbf1_{Z=1}.
$$
Apply (5) with $d=M$, $\xi=1$, using that $Z^w$ runs through the grid. The main term at a unit frequency $x$ is $-(V*A)([x])/2$ by expanding the real parts, with $*$ multiplicative convolution. The aggregate norm error is $O(nH_0^{-1/2}+n^2/\sqrt M)$. Thus (7) gives $\|V*A\|_2=O(t^2\log k)$.

As $2H_0^2<M$, products up to $H_0^2$ do not alias even after folding. Moebius inversion cancels all terms through $H_0$ except the identity. With $\tau(h)$ the divisor count,
$$
 \|A*C'-\delta_{[1]}\|_2^2
 \le\sum_{h>H_0}\frac{\tau(h)^2}{h^2}
 \le C\frac{(1+\log H_0)^3}{H_0}.
$$
Indeed $(u+1)^2\le\binom{u+3}3$ for nonnegative integers $u$, so $\tau^2$ is at most the number of ordered factorizations into four positive factors. Summing that count through $x$ gives at most $x(1+\log x)^3$ by summing over three factors. The tail bound follows by dyadic summation. Using the triangle inequality for convolution, $\|C'\|_1\le1+\log H_0$ and $\|V\|_1\le2n$ gives
$$
 \|V\|_2\le\|V*A\|_2\|C'\|_1+\|V\|_1\|A*C'-\delta_{[1]}\|_2
          \le C t^2\log^2 k .
$$
Integrality now gives $\|V\|_1\le\|V\|_2^2$.

On each folded doubling orbit decompose the multiplicities into positive integer layers. A nonfull layer splits into consecutive occupied intervals, whose starts over all layers count the upward jumps with multiplicity. A full layer has length at least $\log_2(M-1)$ by $M\mid 2^l\pm1$ for its length $l$. Cutting full layers once each, all unit occurrences therefore lie in
$$
              b=O(t^4\log^4 k)
$$
intervals $[2^i x_I]$, $0\le i<l_I$, with $x_I$ a unit. Give each occurrence its own position and orient it so its weight equals $2^i x_I$ modulo $M$. Changing signs leaves all log moduli unchanged and merely translates subset sums. In particular (8) is unchanged.

### A long string of isolated frequencies

Set
$$
 H=n^6,\quad T=\lfloor\log_2 H\rfloor,\quad
 W=\left\lceil(C_0+6b+j+20)\log_2 n\right\rceil
        =O(t^4\log^5 k).
$$
Trim $W$ positions at each end of every interval, discarding short intervals entirely. Among remaining positions with equal folded residues modulo $d$ retain just one. To bound this loss orient equal folded residues identically for this count. If their multiplicities are $m_x$, choosing exactly $\lfloor m_x/2\rfloor$ items at each position class gives subsets in one residue class modulo $d$. By injectivity their number is at most $Q$. Since $\binom m{\lfloor m/2\rfloor}\ge2^{\lfloor m/2\rfloor}$ by choosing one from each of $\lfloor m/2\rfloor$ disjoint pairs, the loss is at most $2\log_2 Q$. The loss from trimming was at most $2bW=O(t^8\log^9 k)=o(k)$ by (1), while $\log Q=o(k)$. Thus at least $k/2$ positions remain for large $k$. Write $I^*$ for the set of retained indices in interval $I$. In total these sets have at most $b+2\log_2 Q$ contiguous pieces.

Join a retained position of frequency $x$ by a directed arrow to a retained position of frequency $y$ whenever $hx\equiv\pm y\bmod d$ for an odd $1<h\le H$. A source has no incoming arrow. No directed walk can visit one interval twice. Indeed, between a first repetition there are at most $b$ arrows. Their product multiplier is odd, greater than one and at most $H^b$. The two indices differ by at most $n-2W$. Cancellation of the common unit would give an equality modulo $d$ of an odd multiplier with a signed power of two, after clearing possible negative powers. This is impossible since
$$
                        H^b(1+2^{n-2W})<d
$$
by the choice of $W$ and $d\ge M n^{-C_0}$.

Moreover, from each source **at most one position in each interval is reachable**, including the source itself. Indeed the two path products are odd and at most $H^b$. If their endpoints in an interval differ by $\Delta\ge0$ indices, one product is congruent to the other times $\pm2^\Delta$ modulo $d$. The same strict size bound gives equality over the integers, forcing $\Delta=0$. Every vertex of this finite acyclic graph is reachable from a source. Hence there are at least $k/(2b)$ sources.

For each ordered interval pair $I,J$ there are absolutely boundedly many relations
$$
 h x_I=\sigma 2^\delta x_J\pmod d,\qquad
 h\le H\ \text{positive odd},\quad \sigma=\pm1,\quad |\delta|\le n+T .
$$
Partition the shifts into a bounded number of ranges of diameter at most $k/2$. Two relations within a range give an integer equality after cancellation as $H(1+2^{k/2})<d$. Oddness forces identical shifts and then identical multipliers and signs. The source indices on $J$ arise by subtracting from $J^*$ the translates of $I^*$ by such shifts for $h>1$. Thus over all intervals they form $O(b(b+\log Q))$ contiguous pieces.

### Recovering the labels

Fix a representative $a$ as in (8). Set $\xi_{I,i}=\mathbf e(aw_{I,i}/N)$ for the oriented weight at a retained position, and set $\xi_{I,i}=0$ elsewhere. Apply (5) with phase $-\mathbf e(aw/N)$ to the terms of $F_a$ whose weights are units modulo $d$, replacing $Y$ there by $Y^w$. The total norm error is $O(n H^{-1/2}+n^2/\sqrt d)$. Other terms have no unit frequencies. For a source $(J,l)$, twice the truncated Fourier coefficient at $2^l x_J$ has the principal part
$$
             D_{J,l}=\xi_{J,l}-\sum_{v=1}^{T} 2^{-v}
                                   \xi_{J,l-v}^{2^v}.
$$
Let $E$ be the vector of the remaining truncated contributions on the sources. We claim
$$
          \|E\|_1\le C t^8(\log k)^{10} .                        \tag{9}
$$

First, among the weights which are units modulo $d$ but were never in the intervals modulo $M$, each has a prime divisor in common with $M/d$. There are $O(\log Q\log t)$ such weights by the prime-divisor estimate. Together with trimmed and duplicated positions this gives $O(bW+\log Q\log t)$ unretained unit terms. Each costs $O(1+\log H)$ in the sum of absolute truncated coefficients. This contributes $O(t^8\log^{10} k)$ in all.

For a retained origin in $I$ and a harmonic of absolute index $2^v h$ with $h$ odd, the relation above forces the origin index to be $l-\delta-v$. The contribution has modulus $2^{-v}/h$. If $l-\delta$ belongs to $I^*$, then $h>1$ is excluded by the source condition. For $h=1$ the retained position must be the source itself by folded distinctness. Thus $I=J$, $\delta=0$ and $\sigma=1$ since $d$ is odd. The sign from the logarithmic expansion is positive at $v=0$ and negative at $v>0$, giving exactly $D_{J,l}$. Otherwise $l-\delta$ does not belong to $I^*$. Let $d_I$ count the positions of $I$ removed as duplicates after trimming. Since $l-\delta-v$ is retained and $0\le v\le T$, we have
$$
                  W\le l-\delta<l_I-W+T .
$$
In this range at most $d_I+T$ indices are outside $I^*$. For each relation the sum over all $v$ at any such index costs at most $2/h$. Since $\sum_I d_I\le 2\log_2 Q$ and each ordered interval pair has boundedly many relations, the total cost is $O(b\log Q+b^2T)=O(t^8\log^9 k)$. This proves (9).

As source frequencies are distinct, (8), (5) and Parseval give $\|D+E\|_2\le C t^2\log k$. Since $|D_{J,l}|\le2$, taking the inner product with $D$ gives $\|D\|_2^2\le\|D\|_2\|D+E\|_2+2\|E\|_1$. Absorbing half the square on the right gives
$$
                 \|D\|_2^2\le C t^8(\log k)^{10} .
$$
If the preceding index is absent from the retained set then $|D_{J,l}|\ge1/2$. Otherwise the sum of the coefficients with $v\ge2$ is at most $1/2$, so
$$
 \Re(\overline{\xi_{J,l}}D_{J,l})\ge
 \tfrac12\big(1-\cos(2\pi a(w_{J,l}-2w_{J,l-1})/N)\big).
$$
A failed doubling modulo $N$ gives a difference of order $u>1$ dividing $Q$, since the difference vanishes modulo $d$. Averaging over the units $a$ modulo $Q$ gives mean cosine $\mu(u)/\varphi(u)\le1/2$. Indeed reduction maps the units onto those modulo $u$ with equal fibers by the Chinese remainder theorem. The sum of primitive $u$th roots is $\mu(u)$ by inversion of the complete root sums. For $u=2$ the average is $-1$, and otherwise $\varphi(u)\ge2$. The mean square cost of a failure is therefore at least $1/16$ by Cauchy-Schwarz.

Split the contiguous source pieces at failures of doubling. There are at most $O(t^8(\log k)^{10})$ resulting strings, since the norm bound is uniform over $a$. There were at most $O(b(b+\log Q))=O(t^8\log^8 k)$ pieces before splitting. The source count gives a genuine run modulo $N$ of length at least $c k/(t^{12}(\log k)^{14})$. By (1) this is at least a constant times $\log^2 k$, exceeding $m+j=O(\log k)$ for large $k$. Discarding its first $j$ terms makes every label zero, while the odd projections remain units. Multiplying the first coordinates by a unit gives the required mark. This proves the lemma.

## Encoding the remaining weights

Fix a mark as in the lemma and put $W_0=2^m$, $D_0=2^{k-m}$, so $M=W_0D_0+p$. We count only lists with this normalized mark. The aim is an upper bound. It is enough that every list admits an encoding.

### Rows and integer representatives

Every valuation $0,\ldots,j-1$ occurs among the nonzero labels. Otherwise for some $1\le h\le j$ no factor in (6) vanishes at a primitive $2^h$th root. The product of each factor over all primitive conjugates has modulus at least two. For a phase of order $2^a$ with $a\ge2$ use the polynomial $X^{2^{a-1}}+1$ at $-1$, with repetitions for the fibers of the reduction map. A trivial phase contributes two at each conjugate. This would force $2^n\le t^{\varphi(2^h)}$, impossible since $R\log_2 t=o(k)$. One item of each valuation gives all labels exactly once by comparing the least differing valuation. These items can be chosen outside the mark, even after deleting any one odd weight since there are at least two.

Remove the mark and choose one pivot of each valuation. Fix any subset of the other $k-m$ weights. Exactly one subset of the pivots then places the total in a prescribed row. Injectivity gives exactly $D_0$ distinct first coordinates in each row. Each starts a cyclic interval of length $W_0$ when the mark is restored. These intervals are disjoint and leave $p$ holes. Two starts $l$ steps apart differ by $lW_0+q$ modulo $M$ with $0\le l<D_0$ and $0\le q\le p$. Multiplication by $D_0$ gives $-pl+D_0 q$, of magnitude at most $pD_0$.

Fix an odd weight with label $b$ and scaled first coordinate $x$ after multiplication by $D_0$. In each label row $\beta$ choose a scaled start $t_\beta$ avoiding that weight, with $t_0=0$. Thus
$$
             t_{\beta+b}-t_\beta=x+e_\beta\bmod M,\qquad
             |e_\beta|\le pD_0 .
$$
Summation over the $R$ rows gives $|Rx|_M\le RpD_0$ where $|\cdot|_M$ denotes distance to $M\mathbb Z$. Every row is reached in fewer than $R$ steps because $b$ is odd. Summing along the steps, multiplying by $R$ and using the within-row bound once more gives $|RD_0 y|_M\le3R^2pD_0$ for every unscaled start $y$.

Orient the remaining weights so the centered representatives $v$ of their first coordinates multiplied by $RD_0$ are nonnegative. At $v=0$ take the label strictly between zero and $R/2$, possible by excluding zero and the half-modulus. The preceding bound still holds after reorientation by the same argument. Three times the bound is below $M$, so centered representatives add as integers for disjoint subsets. Therefore the integer subset sums all lie in $[0,3R^2pD_0]$.

For consecutive starts in the same row their integer values satisfy $v'=v-Rp+RD_0 q$. The modular identity is exact over the integers by the bounds just proved. The step $-Rp$ has order $D_0$ modulo $RD_0$, so each row represents exactly one residue class modulo $R$, each value in that class occurring once modulo $RD_0$. Its class is $c\beta\bmod R$ for some $c$. Indeed, adding the chosen odd weight from a start avoiding it increments the row class by a constant, starting at zero. Also the sum set enlarged by nonnegative multiples of $(RD_0,0)$ is closed under translation by $(Rp,0)$, since adding $Rp$ to a start gives its predecessor plus a nonnegative period multiple.

### A sequence of subgroups

Write
$$
 K_0=\{(v,b)\in\mathbb Z\times\mathbb Z/R:v\equiv cb\bmod R\},
 \qquad K_*=\mathbb Z(RD_0,0).
$$
The remaining subset sums represent every element of $K_0/K_*$ exactly once. This group has order $RD_0=2^{n-m}$ and rank at most two.

We recall the elementary rank-two factorization argument. In a nontrivial finite abelian two-group $G$ of rank at most two having unique subset representations, some weight has order two. In the cyclic case evaluate the product of the subset factors at a faithful character. In rank two suppose all orders are $2^{e_i}\ge4$. Among all characters, three quarters restrict nontrivially to $G[2]$, the subgroup annihilated by two. Each such character must take value $-1$ on some weight because its sum over $G$ vanishes. For weight $i$ the fraction doing so while nontrivial on $G[2]$ is
$$
               2^{-e_i}-2^{1-e_i}/4=2^{-e_i-1},
$$
since the weight has half its order in $G/G[2]$. These counts follow by reducing characters to a cyclic subgroup, or by the cyclic decomposition of $G$. Thus $\sum_i2^{-e_i}\ge3/2$. But if $N_h$ counts the weights with $e_i\le h$, injectivity gives $2^{N_h}\le |G[2^h]|\le 2^{2h}$, strictly below the last bound for large $h$. Hence
$$
        \sum_i2^{-e_i}=\sum_{h\ge2}N_h2^{-h-1}
               <\sum_{h\ge2}2h\,2^{-h-1}=3/2 ,
$$
a contradiction.

Quotient by the order-two weight and repeat. In the quotient the remaining representations are unique because any collision can be canceled using that weight. Reversing the order yields a chain
$$
               K_0\supset K_1\supset\cdots\supset K_{n-m}=K_*
$$
of indices two. At step $i$ the weight $w_i$ being read is the sole remaining one outside $K_{i+1}$.

Let $r_i$ be the size of the label image of $K_i$. It either remains constant or halves at each step, and there are $j$ halvings. The zero-label kernel in $K_i$ is generated by $(2^i r_i,0)$ by the index. Multiplication of any element by $r_i$ shows that its length is divisible by $2^i$. Thus
$$
 K_i=\{(2^iu,(R/r_i)b):u\equiv c_i b\bmod r_i\}
$$
for some $c_i$ modulo $r_i$, by additivity of the length residue on the cyclic label image. If $r_{i+1}=r_i$, inclusion requires $c_i=2c_{i+1}\bmod r_i$. If $r_{i+1}=r_i/2$, it requires $c_i=c_{i+1}\bmod r_{i+1}$. Reading backwards from $r_{n-m}=1$, there are at most
$$
                         R\binom{n-m}{j}                          \tag{10}
$$
possible chains, including the choice of $c$.

### Few steps with a choice

Start with the single translation $(Rp,0)$. At step $i$ retain a multiset of translations in $K_i$ sending the remaining sums enlarged by nonnegative multiples of $(RD_0,0)$ into that same set. For each translation $\tau$ take the following children, ignoring copies of $(0,0)$.
$$
 \begin{cases}
 \tau,\tau &\tau\in K_{i+1},\\
 \tau-w_i,\tau+w_i &\tau\notin K_{i+1}.
 \end{cases}                                                      \tag{11}
$$
Indeed the old source bit is zero or one and the new bit is determined by the quotient $K_i/K_{i+1}$. Subtracting the new prefix from the old prefix plus the translation gives the required rule. This also proves inductively that these are the translations generated by all old prefixes, except for zeros which would always stay zero.

Every retained translation has positive length. A negative length fails on the empty sum. A zero length with nonzero label would permute the zero-length subset labels by translation. Their sum at the primitive label character would have to vanish, whereas their generating product cannot vanish because no zero-length weight has label $R/2$.

At every step some translation is outside $K_{i+1}$. Otherwise adding $(Rp,0)$ would never flip the current bit, by (11). Modulo $K_*$ this translation generates the whole zero-label subgroup because $p$ is odd. Hence the current bit would be determined by the label alone. The label support $U$ after deleting this bit and its translate by that bit's label would partition the label group, forcing $|U|=R/2$. If all valuations remain then $U$ is the entire group. Otherwise the bit was unique at a positive valuation. One item of each remaining valuation already produces $R/2$ labels, hence all of $U$. A spare odd item then translates $U$ into itself, forcing $U$ to be the entire group again.

At step $i$ divide all lengths by $2^i$. Their sum for the translations remains $t$ by (11), since the next scale doubles. Thus their number is at most $t$ and the scaled length of $w_i$ is at most $t$ by any outside translation. The number of translations never decreases. Equality requires that every translation be outside and equal $w_i$, because precisely one child of each must be zero. Then $w_i$ is forced. At most $t-1$ steps can increase the number, and each such step has at most $(t+1)R$ weight choices in the current scale.

For a fixed chain, specifying the increasing steps and their weights therefore reconstructs the entire oriented list. The first coordinate is recovered by dividing by $RD_0$ modulo the odd $M$. Restoring the odd unit dilation and all signs costs at most $\varphi(M)2^n$. Multiple choices of a mark or a subgroup chain can only overcount. We have proved
$$
 E_j\le 2^n\varphi(M)\, R\binom{n-m}j
           \sum_{i=0}^{t-1}\binom{n-m}i\big((t+1)R\big)^i .        \tag{12}
$$

## Error estimate and consequences

The binary list of $k$ weights $2^i$ for $0\le i<k$ is admissible modulo $M$. Each prescribed folded list is obtained from at most $2k$ dilating units because the image of one must be one of its signed entries. All $2^k$ choices of signs are distinct, since zero, order-two weights and opposite pairs are excluded. Thus $F_0\ge 2^{k-1}\varphi(M)/k$. Dividing (12) by $N_j$ now gives
$$
 0\le e_j\le 2^{-kj+O(t\log k)},\qquad t=2^j p .                    \tag{13}
$$
Indeed the binomial and choice factors in (12) have logarithm $O((j+t)\log k)$ and $M\ge2^k$.

For large $k$ under (1), $r-1/M\ge1/2$ and hence $S_{s-j+1}/B_s\le2$. In (2) the $j=1$ term after division by $B_s$ is at most $2^{-k+O(p\log k)}$. The terms $j\ge2$ together are at most $2^{-2k+O(k^{1/12}\log k)}$ since $s=O(\log k)$, so the first estimate follows. Also
$$
 0\le s+1-B_s
 \le \frac{ps(s-1)}{2M}+\frac{(p+1)s}{M}
$$
by $1-r^i\le i(1-r)$. Since $s=O(\log k)$ this error is bounded by $2^{-k+O(p\log k)}$ as well, proving the remaining assertions.

More generally, for any fixed nonnegative integer $a$, the contribution through $a$ lifts gives an expansion uniform for the same growing range $s>a$.
$$
 0\le\frac{F_s}{N_s B_s}-1-
      \sum_{j=1}^{a} e_j\,\frac{S_{s-j+1}}{B_s}
       \le 2^{-k(a+1)+O_a(p\log k)} .
$$
Indeed the term $j=a+1$ has the indicated bound by (13), while the later terms together are at most $2^{-k(a+2)+O(k^{1/12}\log k)}$. This gives an explicit guarantee on truncating the lift expansion even when no formula for the odd count is supplied.

## Reproduction

Run `python -B uniform_odd.py` with Python 3.11 or later and assertions enabled. Compare standard output with `uniform_odd.txt`. The program enumerates ordinary sets at small ranks and checks (2) exactly. It also constructs exceptional examples with the prescribed mark length, checks the interval and row conditions, builds the subgroup chains from the remaining subset representatives and replays (11). The examples use the binary perturbation model of [Cambie, Gao, Kim and Liu](https://arxiv.org/abs/2308.03748), with the largest binary weight increased by one. These finite examples check the combinatorial identities. They do not test the asymptotic interpolation estimate or determine a threshold for the theorem.
