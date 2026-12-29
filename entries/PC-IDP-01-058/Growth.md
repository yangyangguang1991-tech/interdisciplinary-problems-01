# Ordered blocks and the number of prime factors

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-058](README.md) / [Main argument](proof.md) / [Sources](references.md)

Read the [fixed-shift proof](proof.md) and [normalization](Derivation.md) first. Write $C_p(k)=F_0$ for the odd count before dividing by signs or units.

## The order of growth for every odd part

The extraction in the fixed-shift proof gives more than a distinction between prime and composite parameters. Let $p=\prod_{i=1}^w q_i$ for odd primes $q_i$, with repetitions counted. For fixed $p>1$,
$$
 C_p(k)\asymp_p 2^k\varphi(M) k^{w-1},\qquad M=2^k+p .
$$
We give the upper bound from the directional factorization and a direct construction for the lower bound. The odd counting problem has prior work by Johnson, as cited in the references. No priority claim is made here.

### Upper bound from the direction count

At $s=0$ there are no deletions and $Q=g$ is bounded for fixed extracted data. A complete circuit is impossible for $p>1$. Every direction is on the unique simple cycle of growing segments, since a free direction would introduce a factor of two in $p$. Each directional factor has an integer value at one greater than one, and their product is $p$. Thus the cycle has $u\le w$ edges. Once the constant lengths are recorded, the $u$ growing lengths have prescribed sum and at most $(k+1)^{u-1}$ choices. One initial unit modulo $d$ fixes the cycle by the signed endpoint equations. The lift to $M$ has bounded cost for the fixed data, since the hole list has at most $p!g^p$ lifts and reconstruction permits no circuit exchange. There are at most $\varphi(M)$ initial units and $2^k$ sign choices. The finite-family argument in the uniformity proof applies with the common exponent $w-1$ because the bound $u\le w$ holds in every extracted family. This proves the upper bound.

### Lower bound by ordered blocks

Fix the order of the $q_i$. Choose a composition $k=\ell_1+\cdots+\ell_w$ with every $L_i=2^{\ell_i}>2p$. Put
$$
 X_i=\left(\prod_{h<i}L_h\right)\left(\prod_{h>i}q_h\right).
$$
In block $i$ take the weights $2^aX_i$ for $0\le a<\ell_i$. The subset sums are the box with radices $L_i$ evaluated by the linear form with coefficients $X_i$. Suppose two box points agree modulo $M$, so their coordinate differences satisfy
$$
 \sum_{i=1}^w d_i X_i=mM,\qquad |d_i|<L_i.
$$
Set $e_0=m$. Successive reduction gives integers $e_1,\ldots,e_w$ such that
$$
 d_i=e_{i-1}q_i-e_iL_i,\qquad e_w=-m .
$$
Indeed before step $i$ the remaining identity is
$$
 \sum_{j=i}^w d_j\left(\prod_{h=i}^{j-1}L_h\right)
                   \left(\prod_{h>j}q_h\right)
 =m\prod_{h=i}^w L_h+e_{i-1}\prod_{h=i}^w q_h .
$$
Reduce modulo $L_i$ and cancel the odd factor $\prod_{h>i}q_h$. Substitute the expression for $d_i$ and divide by $L_i$. After the last step the identity reads $0=m+e_w$. If $m>0$, then $e_i\ge0$ inductively, since $d_i<L_i$. This contradicts $e_w=-m$. Negating the equation treats $m<0$. For $m=0$ the strict difference bounds force all $e_i$ and $d_i$ to vanish.

To control repetitions after dilation, let $\nu$ count the folded classes of the weights and $U_2$ denote doubling. Telescoping gives
$$
 \nu-U_2\nu=\sum_i\delta_{[X_i]}-
               \sum_{i<w}\delta_{[q_{i+1}X_{i+1}]}-\delta_{[p]}.
$$
All indicated representatives lie in $(0,M/2)$. Indeed $X_1=p/q_1<p$, and for $i\ge2$ we have $p<X_i<q_iX_i$. Also $q_iX_i<X_{i+1}$ for $i<w$ because $L_i>2p\ge q_iq_{i+1}$, and $q_wX_w=q_w2^k/L_w<M/2$. Thus all the atoms are distinct. For $w=1$ only $X_1$ and $p$ occur. The image of the fixed unit $X_1$ under a dilation must be one of the $w$ positive folded atoms, leaving at most $2w$ choices for the dilating unit. Undo the dilation and sort the positive atoms to recover the $X_i$. Then $L_i=q_{i+1}X_{i+1}/X_i$ for $i<w$, and the product fixes $L_w$. This recovers the composition.

There are $\asymp_p k^{w-1}$ such compositions by subtracting their fixed lower bounds and counting weak compositions. Dilation supplies $\varphi(M)$ choices with multiplicity at most $2w$. Each folded list gives $2^k$ sets by independent signs, since zero and opposite pairs are excluded and changing a sign translates the subset sums. This proves the matching lower estimate.

For $p=1$ the single-hole argument above gives the exact count $C_1(k)=2^{k-1}\varphi(M)/k$ for large $k$. Indeed each unit circuit has $k$ folded members, since $2^k=-1\bmod M$ and $2^a+1<M$ for $0<a<k$. All such circuits are unit multiples of the binary list. The reconstruction argument leaves precisely $\varphi(M)/(2k)$ choices before restoring signs. Thus taking $w=0$ extends the order estimate to $p=1$. By the fixed-level propagation formula, for every fixed $s\ge0$,
$$
 C_{2^s p}(k+s)\asymp_{s,p}
       2^{k+\binom{s}{2}}M^s\varphi(M) k^{w-1}.
$$

## An unbounded range of levels

For fixed $p$ there exists a nondecreasing integer function $h_p(k)\to\infty$ with $h_p(k)\le k$ such that, uniformly for $1\le s\le h_p(k)$,
$$
 \frac{F_s}{(s+1)2^{\binom{s}{2}} M^s F_0}
   =1+O_p\left(\frac{\exp(\sqrt{k})}{M}\right).
$$
Indeed, the fixed-level estimate bounds each $e_j$ by a polynomial in $k$ divided by $M$, with a degree and a constant depending on $j,p$. Choose a strictly increasing sequence of thresholds $K_m\ge m$ so that for every $m$ we have $\sum_{j=1}^m e_j\le\exp(\sqrt{k})/M$ for all $k\ge K_m$. Put $h_p(k)=\max(\{0\}\cup\{m:K_m\le k\})$. The exact weighted identity gives
$$
 0\le \frac{a_s-B_s}{s+1}\le \sum_{j=1}^s e_j ,
 \qquad
 0\le 1-\frac{B_s}{s+1}\le\frac{ps/2+1}{M}.
$$
The two inequalities prove the assertion. The argument gives no explicit rate of growth for $h_p$ and does not cover an independently prescribed sequence of levels.
