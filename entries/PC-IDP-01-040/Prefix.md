# The prime prefix and its length

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-040](README.md) / [Main argument](proof.md) / [Sources](references.md)

## A direct proof of the prime prefix bound

Here is a proof of the normal form used for odd prime shifts. The classification and its counting applications have prior work by Jamar Johnson, as cited in the references. We include this argument to make the exhaustion and uniqueness steps explicit. Throughout, $p$ is a fixed odd prime, $n$ is sufficiently large in terms of $p$, and $N=2^n+p$. Equivalence permits a common unit multiplier and independent changes of signs. Brackets denote residues folded up to sign.

We prove that every admissible list is equivalent to a unique list of the form
$$
      2^id_i\ (0\le i<h),\qquad 2^i\ (h\le i<n),
$$
with odd $1\le d_i\le p$, and either $h=0$ or $d_0\ne p$ and $d_{h-1}\ne1$. In fact for $h\ge2$ we obtain the bound
$$
                  2^{h+1}\le(p-1)(p-3).
$$

### A long run of units

Use the uniform probability norm on $\mathbb Z/N$ and counting measure on its frequencies. Write $e(t)=\exp(2\pi i t)$. Let $a_i$ be the weights, $H$ the set of $p$ holes and
$$
 F(x)=\sum_i\log|1+e(a_i x/N)|,\qquad S(x)=\sum_{y\in H}e(yx/N).
$$
At $x\ne0$ we have $F(x)=\log|S(x)|$ by the subset identity. The odd modulus ensures nonvanishing. Each factor has modulus at least $2/N$, so $\log|S|\ge-O_p(n^2)$ everywhere.

We first bound the sum of squares of the Fourier coefficients of $F$ at unit frequencies. For at most $p$ distinct characters on a finite cyclic group with coefficients of maximum modulus one and pairwise ratios of order at least $U$, their sum $f$ satisfies
$$
 \Pr(|f|<\epsilon)\ll_p \epsilon^\alpha+U^{-\alpha},
 \qquad \alpha=4^{1-p},\quad 0<\epsilon<1 .
$$
For one term this is immediate. In the inductive step cancel a term other than a largest term by subtracting its character value at $y$ times $f(x)$ from $f(x+y)$. For all but $O(\sqrt\epsilon+U^{-1})$ of the shifts $y$ the largest original term retains coefficient of modulus at least $\sqrt\epsilon$, by spacing of roots of unity. If both samples are small the normalized difference has modulus at most $2\sqrt\epsilon$. Apply the bound for one fewer term, using the trivial bound at large thresholds. Averaging and taking square roots proves the claim because $x,x+y$ are independent.

Choose an integer $B>5/\alpha$ and put $U=n^B$. Restrict the hole characters successively to the kernel of a ratio of order strictly between one and $U$ and merge equal restrictions. Each step decreases the number, so the final subgroup has order $d\ge N/U^p>1$. On every coset merge the restricted characters with their phases, discard zero coefficients and divide by the largest coefficient modulus. This modulus is positive and at most $p$. Thus the normalized negative logarithm is at most $O_p(n^2)$, while the positive part is at most $\log p$. Integrating the small-value bound at $\epsilon=e^{-u}$ against $2u\,du$ up to $O_p(n^2)$ gives a bounded second moment, since $n^4U^{-\alpha}=o(1)$. Consequently $\log|S|$ minus its coset means has bounded norm. The means have Fourier support on multiples of $d$, and correcting the value at zero costs $O_p(n/\sqrt N)$ in norm. Parseval gives the claimed bound on unit frequencies.

Let $\lambda$ count the unit weights in the multiplicative group of units modulo sign, $V=2_*\lambda-\lambda$ with $2_*$ push-forward by doubling, $b=1+\|V\|_1$ and $J=b^4$. On this group set
$$
 A=\sum_{j\le J}'\frac{\delta_{[j]}}j,\qquad
 C=\sum_{j\le J}'\frac{\mu(j)\delta_{[j]}}j ,
$$
where the prime restricts to units and $\mu$ is the Mobius function. We claim $\|V*A\|_2=O_p(1)$ for multiplicative convolution.

To see this, set $\mathcal L(x)=\log|1-e(x/N)|$ off zero and $\mathcal L(0)=0$. Then
$$
 \left\|\mathcal L(x)+\sum_{j\le J}\frac{\cos(2\pi jx/N)}j\right\|_2
 \ll J^{-1/2}+\frac{\log(2J)}{\sqrt N}.
$$
Indeed for distance $t$ from $x/N$ to the nearest integer with $0<t\le1/J$, the cosine sum is $\log J+O(1)$ by the quadratic bound on $1-\cos$, and the logarithm is $\log t+O(1)$. For $t>1/J$ the logarithm equals the negative infinite cosine sum by radial convergence of the logarithm series and summation by parts. The tail is $O(1/(Jt))$ by the geometric sum. The squares of these error bounds average to $O(1/J)$ off zero by comparison with the integrals of $(1+|\log(Jt)|)^2$ on $(0,1/J]$ and $(Jt)^{-2}$ beyond. Zero gives the remaining term.

Nonunit weights give no unit frequencies by periodicity. For a unit $a$ use $\mathcal L(2ax)-\mathcal L(ax)$ with a correction $\log2$ at zero. Summing the approximation with the signed weights $V$ costs
$O(bJ^{-1/2}+b\log(2J)/\sqrt N+n/\sqrt N)=O(1)$ in norm. At a unit frequency the resulting coefficient is $-1/2$ times the folded convolution $V*A$. This proves the claim.

Since $b\le2n+1$ we have $2J^2<N$ eventually. Products up to $J^2$ do not alias under folding. Mobius inversion cancels all products from $2$ to $J$ and hence
$$
 \|A*C-\delta_{[1]}\|_2^2\le
       \sum_{j>J}\frac{\tau(j)^2}{j^2}
       \ll\frac{(1+\log J)^3}{J}.
$$
Here $\tau(j)$ counts divisors. On prime powers its square is bounded by the ordered four-factor count. That count summed up to $x$ is at most $x(1+\log x)^3$ by three harmonic sums, giving the displayed estimate by dyadic summation. Integrality and the convolution triangle inequality now give
$$
 \sqrt{b-1}\le\|V\|_2\ll_p
 1+\log J+b(1+\log J)^{3/2}/\sqrt J .
$$
Thus $b=O_p(1)$.

For a prime $\ell\mid N$ at most $\log_2 p$ weights are divisible by $\ell$. Multiply the subset identity over the nonidentity $\ell$th roots in absolute value. Each divisible weight contributes $2^{\ell-1}$ and every other weight contributes one by permutation of the roots. The holes give at most $p^{\ell-1}$. Since $N$ has $O(n/\log n)$ distinct prime divisors by the factorial bound, there are $n-O_p(n/\log n)$ unit weights. Admissibility precludes repetitions up to sign. Each folded doubling cycle on units has length greater than $n$ since $2^n+1<N$. Thus the occupied positions are a bounded number of runs, by the variation $\|V\|_1$. One run contains any prescribed fixed number of consecutive terms for large enough $n$.

### From a run to odd digits

Fix $m$ with $W=2^m>100p$. Normalize a run of length $m$ to $1,2,\ldots,2^{m-1}$ in doubling order, using signs and a unit. Put $D=2^{n-m}$. The other subset sums are the starts of $D$ disjoint cyclic intervals of length $W$. Two starts separated by $j$ steps in cyclic order differ by $jW+q$ with $0\le q\le p$. After multiplication by $D$ this is $-pj+Dq$ modulo $N$. Comparing with the empty sum therefore puts every centered start in $[-pD,pD]$. Centered starts add as integers for disjoint subsets because $3pD<N$. Negate any weights outside the run necessary to orient their centered values positively. This translates the intervals and the bound still holds in the new orientation.

Let $S$ be the resulting integer sums from the other weights after scaling by $D$. Consecutive starts satisfy $v'=v-p+Dq$ as integers, since the possible discrepancy has modulus smaller than $N$. They traverse every residue modulo $D$ exactly once, as $p$ is odd. Also $S+D\mathbb N_0$ is closed under addition of $p$ since $v+p$ equals the preceding start plus a nonnegative multiple of $D$. At a primitive $2^i$th root for $1\le i\le n-m$, the generating product of $S$ vanishes, forcing one weight of valuation $i-1$. This accounts for all $n-m$ weights.

At each step remove the current odd weight $u$ and divide the others and the period by two. Keep a multiset of nonnegative translations preserving the integer sums enlarged by nonnegative multiples of the period. Initially it consists of $p$. An even translation $x$ gives two copies of $x/2$ on the remaining sums. An odd one gives $(x-u)/2$ and $(x+u)/2$ by applying it to sums respectively without and with $u$. The smaller is nonnegative by applying the translation to zero. The translations still sum to $p$, so at least one is odd and $u\le p$. This proves the digit bound. The scaled run itself now gives the final $m$ ordinary powers.

Remove any leading digit $p$ by multiplying by the inverse of two, since $p/2\equiv-2^{n-1}\bmod N$, and change its sign. Absorb trailing ones into the ordinary tail. The reduced prefix length $h$ is at most $n-m$. With modulus $2^h$, write $b_r$ for the unique prefix sum representing $r$. These exist by the distinct valuations. Necessarily $b_{r+p}\le b_r+p$, since otherwise $b_{r+p}-b_r-p$ is a positive multiple of $2^h$ below $p2^h<2^n$. Adding the complementary tail sum up to $2^n$ to $b_{r+p}$ would give a collision modulo $N$ with $b_r$.

### The conductor bound and uniqueness

Suppose $h\ge2$. The preceding inequality says that the prefix sums enlarged by nonnegative multiples of $2^h$ are closed under addition of $p$. Remove $d_0$ and halve as above. The new sums, enlarged by nonnegative multiples of $L=2^{h-1}$, are closed under addition of both
$$
 A=(p-d_0)/2,\qquad B=(p+d_0)/2.
$$
These are positive coprime integers since $A+B=p$ is prime. Every integer $x\ge C=(A-1)(B-1)$ is a nonnegative combination of $A,B$. Choose $0\le j<A$ with $jB\equiv x\bmod A$. Then $x-jB\ge1-A$ is a multiple of $A$, hence nonnegative. The enlarged sums contain zero and therefore contain every such $x$. The ordinary sums before enlargement are the least members of their residue classes modulo $L$, so each is at most $C+L-1$. The sum of all the remaining prefix weights is at least $2L-1$, since the last digit is odd and exceeds one. Hence
$$
 2^{h-1}=L\le C=\frac{(p-2)^2-d_0^2}{4}
                  \le\frac{(p-1)(p-3)}4 .
$$

The prefix is consequently bounded for fixed $p$. The ordinary tail forms a maximal directed run under folded doubling. Its end doubles to $[p]$, absent by reduction and the distinct valuations. For $h>0$ its start has predecessor $[2^{h-1}]$, absent since the last prefix digit exceeds one. For $h=0$ a predecessor in the tail would give a folded cycle of length at most $n$, already excluded. These comparisons use that the bounded prefix representatives and $p$ are below $N/2$ for large $n$. The tail is longer than half the list, hence is the unique longest run. A folded unit equivalence preserves its length and must send its first item to the corresponding first item. Thus $h$ agrees and the unit is $\pm1$. The bounded prefix entries then agree term by term by their valuations. This proves uniqueness and the asserted stabilizer.
