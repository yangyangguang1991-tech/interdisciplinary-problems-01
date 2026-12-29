# Degree and leading term for higher lifts

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-067](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-067)

The proposed degree at $s\ge2$, $p>1$ is $\Omega(p)$.

The argument below concerns eventual identities. The run is proved before the recurrence is used, since the existence of an appropriate run is an extra hypothesis in [Johnson's even-group chain results](https://zenodo.org/records/24760785). In the recurrence, lists are folded by individual signs. The unit group still acts on these folded lists. Equalities between ordinary counts and normalized counts include both operations.

## A unit run with zero binary labels

Fix $R=2^s$ with $s\ge1$, $p$ positive and odd, $t=Rp$, $n=k+s$, $M=2^k+p$ and $N=RM$. We count unordered lists of $n$ residues with all subset sums distinct, including the empty sum. An exceptional list omits $N/2$ and has at least two odd weights. Write weights in $\mathbb Z/M\times\mathbb Z/R$ using the two residue maps. The second coordinate is the label. For every fixed $m$ and all sufficiently large $k$, every exceptional list contains, after independent sign changes and scaling the first coordinate by a unit,

$$
                         (2^i,0),\qquad 0\le i<m.
$$

Changing a sign translates the subset sums. The conclusion concerns the original group, including the labels. We give the details because a run after projection alone is insufficient.

### Two bounds on logarithms.

Use uniform probability on a finite cyclic group and counting measure for its Fourier coefficients. In this proof write $e(x)=\exp(2\pi i x)$. For a sum $f$ of at most $t$ distinct characters whose largest coefficient has modulus one, suppose each quotient of two distinct characters has order at least $P$. Then for $0<\epsilon<1$,

$$
   \Pr(|f|<\epsilon)\ll_t\epsilon^\alpha+P^{-\alpha},
               \qquad \alpha=4^{1-t}.
$$

A single term is immediate. Otherwise choose a character with largest coefficient and a different character $\chi$. In $f(x+y)-\chi(y)f(x)$ the latter cancels, and the former has coefficient at least $\sqrt\epsilon$ in modulus except for $O(\sqrt\epsilon+1/P)$ of the shifts $y$, by counting equally spaced points on an arc. If both original values are small the difference has modulus below $2\epsilon$. Normalize by its largest coefficient and use induction at $2\sqrt\epsilon$, using the trivial bound if necessary. Averaging over $x,y$ bounds the square of the desired probability. Taking the square root gives the claimed exponent. Write $\log_*$ for the logarithm with value zero at a zero argument. If nonzero values have negative logarithm at most $A$, integration against $2u\,du$ at $\epsilon=\exp(-u)$ gives

$$
       \|\log_*|f|\|_2^2\ll_t1+A^2 P^{-\alpha}.
$$

For $Y$ uniform among $d$th roots, $d\mid N$, $\xi^N=1$ and $H<d/2$ one has

$$
 \left\|\log_*|1-\xi Y|+\Re\sum_{j=1}^{H}(\xi Y)^j/j\right\|_2
       \ll H^{-1/2}+\log(2N)/\sqrt d .
$$

Replace $\xi$ by $\rho\xi$ with $\rho=1-N^{-4}$. The change is $O(N^{-3})$ off the possible zero and $4\log N$ there. Expand the regularized logarithm. Removing the radial weight in the first $H$ terms costs at most $H/N^4$. Orthogonality up to $d$ bounds the next part by $H^{-1/2}$. The block from $jd+1$ to $(j+1)d$ has norm at most $\rho^{jd}/(j\sqrt d)$ for $j\ge1$. Summing proves the estimate.

### Boundedly many projected intervals.

Let $x_i$ denote weights modulo $M$. On $M$th roots put $F(z)=\log|\prod_i(1+z^{x_i})|$. Away from $1$ this is the logarithm of the modulus of the sum over the $t$ missing points, which never vanishes since $M$ is odd. At $1$ the change from the hole sum costs $O_t(n/\sqrt M)$ in norm. Fix an integer $B>8/\alpha$. Restrict the characters of the holes successively to the kernel of any nontrivial quotient of order below $n^B$ until none remains. Each restriction merges two characters, so the final subgroup has order $d\ge M/n^{Bt}$. On each coset merge equal restrictions and divide by the largest coefficient modulus, at most $t$. The normalized negative logarithm is at most $O_t(n^2)$ since all nonzero factors have modulus at least $2/M$ away from $1$. The first bound gives a bounded norm after removal of coset means. Those means contribute only frequencies divisible by $d$. Consequently the Fourier energy of $F$ on unit frequencies is $O_t(1)$.

On the group of units modulo $M$ folded by simultaneous identification of $x$ and $-x$, let $\lambda$ count projected unit weights and $V=2_*\lambda-\lambda$, where $2_*$ denotes pushforward by doubling. Put $b=1+\|V\|_1$ and $H=b^4$. For the following convolutions omit integers not coprime to $M$ and fold their residues. Set

$$
             A=\sum_{j\le H}'\delta_j/j,\qquad
             C=\sum_{j\le H}'\mu(j)\delta_j/j .
$$

Nonunit factors have no unit frequencies. For unit factors use the difference of the logarithms at $1-z^{2x}$ and $1-z^x$, restoring $\log 2$ at $1$. For each signed unit occurrence one gets the real Fourier series at $x$ or $2x$. Folding pairs the two equal coefficients at opposite frequencies, changing the squared norm by only a factor of two. The second bound applied to the combined signed multiplicities gives

$$
          \|V*A\|_2\ll_t 1+b(H^{-1/2}+n/\sqrt M)+n/\sqrt M=O_t(1).
$$

Indeed the coefficient at a unit frequency is $-1/2$ times the folded convolution up to the truncation error. Since $b\le 2n+1$, we have $2H^2<M$ eventually. Products up to $H^2$ do not alias and Mobius inversion is exact up to $H$. Thus

$$
 \|A*C-\delta_1\|_2^2\le\sum_{j>H}\tau(j)^2/j^2\ll(1+\log H)^3/H .
$$

Here $\tau$ counts divisors. On prime powers $\tau^2$ is bounded by the ordered four-factor count, whose sum up to $x$ is at most $x(1+\log x)^3$ by three harmonic sums. Sum over dyadic intervals. Convolving and using integrality now gives

$$
 \sqrt{b-1}\le\|V\|_2\ll_t 1+\log H+b(1+\log H)^{3/2}/\sqrt H.
$$

Hence $b$ is bounded in terms of $t$.

On each doubling orbit split the integer multiplicities into intervals at their upward jumps, first removing complete layers. There are boundedly many jumps counted with multiplicity. A full orbit has length at least $\log_2(M-1)$, so there are boundedly many complete layers as well. Each odd prime $\ell\mid M$ divides at most $\log_2 t$ weights. In fact take the norm of the subset-sum product at a primitive $\ell$th root, where the absolute value at each conjugate is at most $t$. Each divisible weight contributes $2^{\ell-1}$ and the other factors have nonzero integer norm. The number of distinct primes dividing $M$ is $O(n/\log n)$ by the factorial lower bound for their product. Thus $n-O_t(n/\log n)$ weights are covered by at most $r_0=O_t(1)$ projected intervals $[2^i x_P]$, $0\le i<l_P$. Give each occurrence its own position.

### A smaller grid for the phases.

Starting again at $d=M$, if a weight or a difference of holes has additive order $a$ with $1<a<n^B$ modulo $d$, replace $d$ by $d/a$. This merges holes or makes a new weight zero. For $d>t$ there is a full residue fiber, so if $z$ weights vanish then $2^z$ divides $N/d$ by counting the subsets in that fiber. Thus $z\le s$. At most $t+s$ steps are possible, since even that many leave $d>t$ eventually. Put $C_0=B(t+s)$ and $Q=N/d$. Then $d\ge M n^{-C_0}$ and $Q\le R n^{C_0}$. At most $O_t(\log n)$ extra weights are units modulo $d$ but nonunits modulo $M$, by the prime bound applied to the prime divisors of $M/d$.

For each unit $a$ modulo $Q$ choose one representative. On $Y^d=1$ put $Z=e(a/N)Y$ and

$$
                 F_a(Y)=\sum_w\log_*|1+Z^w|.
$$

The product equals minus the sum over holes, since $Z\ne1$. Some $Z$ in this coset is primitive by choosing the exponent coprime also to the remaining primes of $N$. At that point no weight gives a vanishing factor because the half-modulus is absent. On merging terms of the hole sum the largest coefficient modulus is between $(2/N)^n/t$ and $t$. Away from zeros the normalized negative logarithm is $O_t(n^2)$, so the first bound applies. Constant factors never vanish. Nonconstant factors vanish on a combined fraction at most $n^{1-B}$, where the total of individual logarithms and the normalizing logarithm are each $O_t(n^2)$. It follows that $\|F_a-\mathbb E F_a\|_2\ll_t1$ uniformly.

### Source positions suffice.

Take $H=n^6$, $T=\lfloor\log_2 H\rfloor$ and

$$
             W=\lceil(C_0+6r_0+s+10)\log_2 n\rceil.
$$

Trim $W$ positions from both ends of every projected interval, exhausting short intervals. Among positions equal after folding modulo $d$, retain one. Indeed, orient equal positions identically. If their multiplicities are $m_x$, selecting $\lfloor m_x/2\rfloor$ weights at each position yields subsets in one fiber. Hence $\prod_x\binom{m_x}{\lfloor m_x/2\rfloor}\le Q$, costing only $O_t(\log n)$ deletions since each factor is at least $2^{\lfloor m_x/2\rfloor}$. In every interval the retained set $I_P$ is a union of $O_t(\log n)$ intervals. Keep all weights in the Fourier sum.

Consider relations

$$
 h x_P=\sigma 2^\delta x_{P'}\pmod d,\quad
 h\le H\ \text{positive odd},\quad \sigma=\pm1,\quad |\delta|\le n+T .
$$

There are boundedly many per ordered pair. Partition the shifts into boundedly many ranges of diameter $k/2$ or less. Two relations in one range imply $h=\pm 2^{|\delta-\delta'|}h'$ or its reverse as integers since $H(1+2^{k/2})<d$. Oddness forces identical relations. For $h>1$ draw edges from retained $(P,i)$ to retained $(P',i+\delta)$. A directed path cannot revisit an interval. Between the first repetition the product of at most $r_0$ odd factors greater than one would be congruent to $\pm2^{i'-i}$ for positions in that interval. Clearing negative powers gives an integer equality since $H^{r_0}2^{n-2W}+1<d$. This is impossible. Negative shifts present no ambiguity because $d$ is odd, and clearing the negative power multiplies the odd product by at most $2^{n-2W}$. Depth and outdegree are bounded, so a positive fraction of retained positions have no incoming edge, by covering all vertices by the descendants of such sources. On each interval the sources form $O_t(\log n)$ intervals, by subtracting the boundedly many translates of retained sets.

Orient the weights on retained positions by $w_{P,i}\equiv 2^i x_P\bmod d$. Write $\xi_{P,i}=e(aw_{P,i}/N)$ there and zero elsewhere. Expand the unit factors of $F_a$ to $H$ by the second bound with phase $-\xi$. The aggregate norm error is $O(nH^{-1/2}+n^2/\sqrt d)=o(1)$. Nonunit factors give no unit frequency. Twice the coefficient at a retained source frequency $2^j x_{P'}$ has main term

$$
       D_{P',j}=\xi_{P',j}-\sum_{v=1}^T 2^{-v}\xi_{P',j-v}^{2^v}.
$$

Indeed the harmonics with absolute index $2^v h$ in a relation come from positions $j-\delta-v$, with sign positive for $v=0$ and negative otherwise, conjugated for $\sigma=-1$. If $j-\delta$ is retained, $h>1$ is excluded by the source condition and $h=1$ identifies the target itself by folded distinctness. Otherwise a contributing position $j-\delta$ lies in $[0,l_P+T)$ outside $I_P$. There are only $O_t(\log n)$ such positions, each costing at most $2/h$ per relation. The $O_t(\log n)$ unused unit weights can each be treated as a singleton interval. The same shift bound and geometric sum give bounded total cost per singleton. Thus on sources the other truncated contributions $E$ have $\|E\|_1\ll_t\log n$. Parseval gives $\|D+E\|_2\ll_t1$. Taking the inner product with $D$ and using $|D|\le2$ gives $\|D\|_2^2\ll_t\log n$.

When a predecessor is missing, $|D|\ge1/2$. If it is present but doubling fails modulo $N$, then

$$
 \Re(\overline{\xi_{P,j}}D_{P,j})\ge
 \tfrac12(1-\cos(2\pi a(w_{P,j}-2w_{P,j-1})/N)).
$$

The difference has order $u>1$ dividing $Q$. Averaging over units modulo $Q$ gives mean cosine $\mu(u)/\varphi(u)\le1/2$, by inclusion and exclusion on the primitive $u$th roots. Thus the mean square cost at each failure is at least $1/16$. Indeed the average of $\Re(\overline{\xi_{P,j}}D_{P,j})$ is at least $1/4$ by the geometric tail bound, and squaring the mean gives a lower bound for the mean square. Sum this estimate over all failed positions before averaging the uniform Parseval bound over $a$. There are only $O_t(\log n)$ failures. Splitting the source intervals there leaves a genuine run of length at least a constant times $n/\log n$. Its first coordinates are units modulo $M$ by construction. Discarding the first $s$ positions kills all labels. This proves the assertion.

## From marked runs to a finite recurrence

Continue with $R=2^s$, $t=Rp$, $M=2^k+p$, $N=RM$, $n=k+s$. Fix $m$ with $W=2^m>100R^2p$ and put $h=k-m$, $D=2^h$. Designate a run of $m$ terms as in the preceding proof, called the mark. We count folded lists, identifying a weight with its negative, while retaining its full pair of coordinates.

### Integer rows.

For large $k$ every label valuation $0,\ldots,s-1$ occurs. If valuation $a-1$ were absent, the product of subset-sum factors at a primitive $2^a$th root would be nonzero. Each factor has norm at least two since $\Phi_{2^b}(-1)=2$ for $b\ge2$, and a trivial phase gives the factor two itself. The product norm would be at least $2^n$ but at most $t^{\varphi(2^a)}$ by the holes. Thus each nontrivial label character annihilates the product. Every row of fixed label has $2^k$ sums and $p$ holes. Deleting any one odd label still permits every label, by taking one item of each valuation and comparing the least differing valuation.

Remove the mark. In each row the $D$ remaining subset sums are starts of disjoint cyclic intervals of length $W$ in $\mathbb Z/M$. Two starts at distance $j$ steps along this cyclic order differ by $jW+q$ for $0\le q\le p$. Multiplication by $D$ gives $-pj+Dq$ modulo $M$, of absolute value at most $pD$. Fix an odd-labeled remaining weight with scaled first coordinate $x$ and label $b$. For each label $\beta$ choose a scaled start $t_\beta$ avoiding that weight, with $t_0=0$. Then

$$
 t_{\beta+b}-t_\beta=x+e_\beta\bmod M,\qquad |e_\beta|\le pD.
$$

Adding around all $R$ labels gives $|Rx|_M\le RpD$, where $|\,\cdot\,|_M$ denotes distance from $M\mathbb Z$. Summing up to any label and using the within-row bound shows that each unscaled start $y$ satisfies $|RDy|_M\le3R^2pD$. Since three times this bound is below $M$, centered representatives add as integers when adding disjoint subsets. Orient the remaining weights so the centered representatives $v_i$ of $RD$ times their first coordinates are nonnegative. For $v_i=0$ take $0<\beta_i<R/2$, possible since zero and the half-modulus are absent. The same bound after orientation yields $\sum v_i\le3R^2pD$.

Let $S_\beta$ be the integer subset sums in row $\beta$. Consecutive starts now satisfy $v'=v-Rp+RDq$ as integers since the difference between the two sides is smaller in modulus than $M$. The step $-Rp$ has order $D$ modulo $RD$. Thus every row represents one residue class modulo $R$ exactly once modulo $RD$, and $S_\beta+RD\mathbb N_0$ is closed under addition of $Rp$. If $\gamma_\beta$ is the class for row $\beta$, then $\gamma_{\beta+b}=\gamma_\beta+x'$ modulo $R$ where $x'$ is the length of the chosen odd-labeled item. Every row has a representative omitting that item. Iterating the equality from $\gamma_0=0$ and using that $b$ generates the label group proves the assertion. Thus $\gamma_\beta=c\beta\bmod R$ for $c=x'b^{-1}\bmod R$.

Conversely suppose these two row conditions hold for oriented weights satisfying the valuation, parity and total length bounds. Put $P_\beta(T)=\sum_{v\in S_\beta}T^v$. The series $P_\beta/(1-T^{RD})$ has coefficients zero or one and is eventually the indicator of one residue class modulo $R$. Closure implies

$$
 (1-T^{Rp})P_\beta=(1-T^{RD})H_\beta
$$

with $H_\beta$ a polynomial of zeros and ones, and $H_\beta(1)=p$ by taking the limit. Read back the first coordinates as $v_i/(RD)$ modulo $M$. At nontrivial $M$th roots, multiplying $P_\beta$ by the mark sum $\sum_{j=0}^{W-1}T^{jRD}$ gives $-T^{-Rp}H_\beta$, since $RDW\equiv-Rp\bmod M$ and $Rp$ is coprime to $M$. At one the two nonnegative lists together have $DW+p=M$ terms. Fourier inversion gives exactly one occurrence of each residue in their union. Thus the restored lists are collision free. The bound on total length makes orientation reversible.

### Successive quotients.

Let

$$
 H(r,c)=\{(u,b)\in\mathbb Z\times\mathbb Z/r:u\equiv cb\bmod r\},
 \quad K_0=H(R,c),\qquad K_*=\mathbb Z(RD,0).
$$

The first row condition gives a unique subset decomposition of $K_0/K_*$. The following rank-two case of the Hajos factorization principle suffices. In any nontrivial finite abelian two-group of rank at most two with a unique subset decomposition there is a weight of order two. For a cyclic group a faithful character forces this. In rank two suppose instead the orders are $2^{e_i}\ge4$. Three quarters of all characters are nontrivial on $G[2]$, the subgroup killed by two. Each must send some weight to $-1$ by the product identity. The fraction of all characters doing this for weight $i$ while nontrivial on $G[2]$ is $2^{-e_i}-2^{1-e_i}/4$, since passing to $G/G[2]$ halves its order. Thus $\sum_i2^{-e_i}\ge3/2$. But the number $N_j$ with $e_i\le j$ is at most $\log_2|G[2^j]|\le2j$ by subset injectivity, with strict inequality for large $j$. Hence

$$
             \sum_i2^{-e_i}=\sum_{j\ge2}N_j2^{-j-1}<3/2,
$$

a contradiction. Quotient out an order-two weight and repeat. Reading the resulting chain in reverse gives successive index-two subgroups, at each step removing the unique remaining weight outside the next subgroup. Any such first choice works because the other weights fill that subgroup uniquely.

At depth $i$ with label image of size $r$, the subgroup consists of $(2^iu,(R/r)b)$ for $(u,b)\in H(r,c_i)$. Indeed the kernel of the label map is generated by $(2^ir,0)$ by the index. Multiplying by $r$ proves that the length is divisible by $2^i$, and after this division its residue modulo $r$ is additive in the current label. Write $c_i$ in $[0,r)$. The only two step types preserve or halve $r$.

An $A$ step preserves $r$ and chooses $2c'\equiv c_i\bmod r$. For $r>1$ this requires even $c_i$ and gives $c'=c_i/2+\epsilon r/2$ for $\epsilon=0,1$, denoted $A_\epsilon$. For $r=1$ use only $A_0$ with $c'=0$. The quotient bit and coordinate change on its kernel are

$$
        \rho(u,b)=(u-2c'b)/r\bmod 2,\qquad \pi(u,b)=(u/2,b).
$$

A $B$ step requires $r>1$ and takes $r'=r/2$, $c'=c_i\bmod r'$, $\rho(u,b)=b\bmod2$ and $\pi(u,b)=(u/2,b/2)$ on the kernel. There are $h$ steps of type $A$ and $s$ of type $B$. Each chosen weight $w=(u,b)$ in current coordinates satisfies $\rho(w)=1$, $u\ge0$ and, when $u=0$, $0<2b<r$.

### Tracking closure.

Start with the single required translation $(Rp,0)$. A translation $\tau$ must preserve the remaining sums enlarged by nonnegative multiples of the period. For each possible source bit the target bit is forced. Consequently replace each requirement by the following two, retaining multiplicities,

$$
 \begin{array}{c|cc}
 \rho(\tau)=0&\pi(\tau)&\pi(\tau)\\
 \rho(\tau)=1&\pi(\tau-w)&\pi(\tau+w).
 \end{array}
$$

Delete $(0,0)$. Reject negative lengths and zero length with nonzero label. Indeed the zero-length subset support would be invariant under a nonzero label translation and hence have zero sum at the primitive label character. Its product is nonzero since no zero-length weight has label $r/2$, and those subset labels are distinct. At termination the enlarged set in final coordinates is $\mathbb N_0$, so all remaining translations work.

At every step some requirement has bit one. Retaining trivial requirements temporarily, the table consists of the original translation plus each possible old prefix minus its uniquely determined new prefix, in current coordinates. This follows inductively from the update. If no bit flipped, selection of that position would be unchanged by translation by $(Rp,0)$, which generates the whole zero-label subgroup modulo $K_*$. Its selection would depend only on the original label. The label support $U$ after deleting the position and its translate by that label would partition the label group. Thus $|U|=R/2$. If all valuations remain, this is impossible. Otherwise the removed position was unique at some positive valuation, since there are at least two odd labels. One item of each remaining valuation already gives $R/2$ labels, hence all of $U$. A spare odd label sends that support into itself, forcing the full group. This proves the assertion.

A nontrivial bit-one requirement of length $v$ has child lengths $(v-u)/2$ and $(v+u)/2$. A bit-zero requirement gives $v/2,v/2$. The positive lengths of the requirements always sum to $t$ by the update. Thus $u$ is bounded by the least length with bit one, at most $t$. The original lengths sum to less than $t\,2^{h+s}=R^2pD$, supplying the needed bound. This also gives finite states.

### A unique path.

Use the first available subgroup in the order $B,A_0,A_1$. The first step cannot be $B$ for an exceptional list and thus $c$ is even. A subgroup is available exactly when one remaining weight lies outside it, subject to the step budgets. The reverse local test is as follows. After $A$ allow an immediate $B$ only after $A_0$ with odd chosen label. After $B$ impose no extra restriction. To verify it, let $o$ be the number of odd labels left after $A$ with $r>1$. Then $o\ge1$ since the subgroup still projects onto the labels. The other $A$ bit differs by the parity of the label. If the removed label is even, the other $A$ has at least two outside and $B$ was available exactly for $o=1$. If it is odd, $B$ was unavailable and the other $A$ was available exactly for $o=1$. A canonical suffix starts with $B$ exactly when $o=1$. This proves the local test by backward induction. While an $A$ step remains, both potential $A$ kernels contain the final period, so no period restriction was lost. When none remains only $B$ is possible. In reverse the initial priority restriction excludes a unique odd label and the $B$ steps supply every valuation. The original choice of $c$ is determined by an odd weight. Therefore each marked, normalized, folded list occurs exactly once. Distinct weight choices leading to the same state must retain their multiplicity.

## Polynomial counts, stabilizers and exact degrees

Let $E$ denote the exceptional count divided by $2^{n-1}\varphi(M)$, and $C$ its number of orbits under independent signs and unit multiplication. For a label unit $\alpha$ of square one let $E^\alpha$ have the same normalization as $E$ but require the folded list to be fixed by $(1,\alpha)$. Thus $E=E^1$.

### The label span.

Write $G_i=K_i/K_*$ and let $T_i$ be the subgroup generated by the current requirements in original coordinates. Let $P$ be the zero-label subgroup of $G_0$. For the emitted weights $w_i$ in original coordinates,

$$
 T_{i+1}=(T_i+\langle w_i\rangle)\cap G_{i+1},\qquad
 T_i=(P+\langle w_0,\ldots,w_{i-1}\rangle)\cap G_i .
$$

An active requirement gives both $\tau-w_i$ and $\tau+w_i$, hence $2w_i$. Reducing other generators to quotient bit zero proves the first equality. Since $T_0=P$ and $w_i\in G_i$, induction gives the second. If the first and last nonzero labels occur at $j,l$, then $T_i$ has nonzero label image for $j<i\le l$. Indeed both groups being intersected have nonzero image, their images contain the same unique element of order two, and the first group contains the kernel.

The number of positive requirements never decreases. Equality occurs only if every requirement is active and equals the weight, because a surviving zero-length child must be trivial. In original coordinates all surviving labels then double. Step $j$ must strictly increase the number, as the incoming labels are zero. Any $s$ successive equalities annihilate the labels, which is impossible before the last labeled weight has been processed. There are at most $t-1$ increases. In particular $l-j+1\le st$ and the lengths of labeled weights are $2^j\lambda_i$ with $0\le\lambda_i\le t2^{st}$. Some such length is positive because a label $R/2$ occurs and cannot have length zero.

### The first coordinate of a stabilizer.

Suppose $(u,\alpha)$ stabilizes a folded list. On the positive labeled lengths, $u\lambda_i\equiv\pm\lambda_{\sigma(i)}\pmod M$ for a permutation $\sigma$. Cross products are bounded independently of $k$, so all signed ratios are equal over the rationals for large $k$. Permutation forces this common ratio to be $\pm1$. Thus $u=\pm1$ modulo $Q=M/\gcd(M,\{\lambda_i\})\ge M/t$, since each positive $\lambda_i$ is a power of two times an integer at most $t$.

For this argument alone enlarge $m$ so $2^m>4t^2$ and $m>2\lceil\log_2(2t)\rceil+2$. Multiply zero-label representatives in the first coordinate by $D$. An ordinary position emitted by step $A$ after $a$ previous $A$ steps has label zero, $u_i=r d$ with $d$ odd in the step coordinates, and gives representative $2^a d$ since $2^i r=R2^a$. These values are below $tD<Q/2$. The mark gives $D,2D,\ldots,2^{m-1}D$, of which at most $\lceil\log_2(2t)\rceil$ are at least $Q/2$. Some mark below $Q/2$ must map to a representative below $Q/2$. The two coincide as positive integers since they agree up to sign modulo $Q$. That mark is a unit, so $u=\pm1$ modulo $M$ itself. This conclusion concerns the list and is independent of the mark used for counting.

### The label stabilizer.

Quotient by simultaneous negation to set $u=1$. The remaining group $H$ is a subgroup of the units modulo $R$. Its order is at most two when $s\le2$. Otherwise the roots of $x^2=1$ are $1,-1,\tau,-\tau$ with $\tau=1+R/2$, by the valuations of the consecutive even numbers $x-1,x+1$. An element $\alpha$ of order four would square to $\tau$ since odd squares are one modulo four. An odd label $b$ would give four distinct folded weights of equal length with labels $\alpha^i b$, $0\le i<4$, reorienting zero lengths if needed. The relation $b+\alpha^3b=\alpha b+\alpha^2b$ modulo $R$ contradicts injectivity. Thus all elements have square one.

If $|H|>2$, it contains both $-1$ and $\tau$. A positive length with odd label $b$ yields the four labels $b,-b,\tau b,-\tau b$ at that length and two equal pair sums. Hence every odd label is of length zero. Take two distinct such items with labels $b,\tau b$, reorienting as needed. Their difference gives $R/2$. For $a=s-2,\ldots,1$ in descending order, any positive length with label $z$ of valuation $a$ also has a partner with label $-z$. Their difference gives $2z$. The initial difference and the zero-length items already selected at higher valuations represent every multiple of $2^{a+1}$ by successive bit choices. This would give a collision, so select a zero-length item of valuation $a$. This produces $s$ zero-length items, whose distinct subset labels must fill the label group. Their product at the primitive label character cannot vanish because zero-length items of label $R/2$ are forbidden. This contradiction proves $|H|\le2$.

### Removing the mark.

For each of the $h$ steps of type $A$ record the odd multiplier $d=u_i/r$ if the label is zero, and a blank otherwise. Ignore $B$ steps. Append $m$ ones for the designated mark. The $k$ positions now describe all zero-label weights after multiplication by $D$. An ordinary representative and its double are below $M/2$. By their distinct valuations a doubling can go only to the next position with the same multiplier. The last marked double folds to $p$. Each run of $m$ terms starts at a unit, since a prime divisor of $M$ cannot divide all $m$ terms by the norm bound above. Thus the number of marks is exactly $k-b$ where $b$ counts positions at which the current run length is below $m$. Start with $m-1$ virtual copies of $p$ to account for crossing the last position. Reset to length zero on a blank and cap the length at $m$. A mark cannot be counted twice at one endpoint since doubling is bijective on the folded odd quotient.

There are $\varphi(M)/2$ choices of a folded unit start in the unnormalized group. Multiplying by a representative inverse is bijective for a fixed choice of representative. There are $2^n$ independent sign choices, since there are neither opposite pairs nor weights fixed by negation. Dividing by the number of marks, each normalized marked input contributes $1/(k-b)$ to $E$. The same holds for $E^\alpha$ since scaling commutes with the label action. An orbit contributes $\varphi(R)/|H|$ to $E^\alpha$ if $\alpha\in H$ and zero otherwise. Therefore

$$
 E=E^1,\qquad C=\frac{1}{\varphi(R)}\sum_{\alpha^2=1\bmod R}E^\alpha .
$$

To test fixedness keep a set of unmatched partners in the present length scale but with original labels. Remove a requested weight when read. Otherwise request its image under $\alpha$ unless it fixes itself, folding the image label if the length is zero. Before continuing, pending lengths must be even and pending labels must lie in the next label image. Halve those lengths. This test is exact since the action is an involution, the items are distinct and marked items are fixed. At termination require an empty set. All stored lengths are at most $t$.

### Contraction of loops.

Keep the current quotient, translations, permission for a $B$ step, run memory and pending partners as a state. Both $r$ and the number of requirements are constant on every directed cycle, so only $A$ steps occur and all requirements equal the emitted weight. Repeated doubling forces their labels to be zero on a cycle. The relation $c_i=2c_{i+1}\bmod r$ forces $c_i=0$ there. Thus one repeatedly emits $(rd,0)$ by $A_0$, with $d$ odd and $d\mid p$ since the number of requirements is $t/(rd)$. Permission is then fixed. Positive pending lengths cannot return under halving, new partners are never requested on these steps and the run memory is saturated. Consequently the only cycles are single self-loops, at most one per state, with no loss of a mark.

Contract the self-loops. For each accepting path in the remaining finite acyclic graph let $K=m+\#A$ and $g$ be the number of states with a loop visited, including a possible final state. Add the losses from the $m$ appended ones when computing $b$. A path with $g=0$ affects only $k=K$. Otherwise its contribution for $k\ge K$ is

$$
               \frac{1}{k-b}\binom{k-K+g-1}{g-1},
$$

by distributing the $k-K$ loop steps among the $g$ states. At fixed $b,\alpha$ the sum is an integer for all large $k$, since $b$ is determined by the number of marks and each actual orbit contributes an integer. For this fixed loss, each contributing orbit has exactly the same number of marks on every member, as multiplication by units and changes of signs transport the marked runs bijectively. Divide the total numerator polynomial by $k-b$. The quotient takes values with bounded denominators on integers and the remainder term tends to zero. Hence the remainder vanishes identically. This proves eventual polynomiality with rational coefficients, including when no path survives. It explains why retaining the mark denominator is essential.

### Upper bounds on the degree.

At a loop the translation labels vanish. Hence it occurs before all nonzero labels or after them, with $r=R$ or $1$ respectively, by the label span argument and the fact that every $B$ step emits a nonzero original label. Translation updates are additive on multisets. Thus the multiplicity $t/(rd)$ of one loop divides the multiplicity at any subsequent loop. In particular successive odd multipliers form a divisibility chain. With $r$ unchanged, staying at the same multiplier would preclude any increase in requirement count. All intervening steps would emit the same zero-label item in local coordinates. Since $c_i=0$ follows by backward iteration from the second loop, all these steps would be the same loop with unchanged memory. Thus the multiplier strictly decreases between distinct loops on each side. The possible change from $R$ to $1$ adds at most one step to the chain, giving $g\le\Omega(p)+2$, where $\Omega$ counts prime factors with repetitions. The degree is at most $\Omega(p)$ after division.

### Sharpness.

We exhibit paths for $E^1$. At $r=1$ a loop with odd multiplier $qd$, where $q$ is an odd prime, can reach the loop with multiplier $d$ by always choosing length $d$. In units of $d$ an even length splits into equal halves and an odd length splits into its two nearest halves, discarding zeros. Starting with one copy of $q$, the total remains odd so an active requirement always exists. The largest length above one strictly decreases until only ones remain. Extra repetitions saturate the run memory.

For $R\ge4$ first take $p=1$. The weights $2^i$ for $0\le i\le n-2$ together with $2^{n-1}+1$ are exceptional. Each exceeds the sum of the earlier weights in increasing order, the total is $2^n<N$ and the largest is below $N/2$. Hence $E$ is eventually positive. Since $g\le2$ and the sum is polynomial, some path must have two loops, one at each value of $r$. For general odd $p$ use the same mark length $m$ in this argument and multiply all local lengths of that path by $p$, replacing each $c_i$ by $pc_i\bmod r$. In fact $c_i$ may change representative, so the priority choice between $A_0$ and $A_1$ needs care. The following argument avoids assuming that their order is invariant.

In the $p=1$ construction take arbitrarily many ordinary repetitions at both loop states. Scale all original lengths and requirements by $p$ and leave labels unchanged. This preserves unique decomposition modulo $RD$ because $p$ is odd, and preserves closure on integer rows by scaling the nonnegative period multiples in each containment. The two long blocks have multiplier $p$. To see that canonical ordering still supplies both loops, the initial zero-label block with multiplier one in the unscaled list has $c=0$ and all later lengths divisible by the corresponding powers of two. Scaling preserves the indicated chain, though it can interchange the names of the two $A$ kernels. On that initial block $B$ cannot be taken since at least two odd labels remain. At a zero-label removal the other $A$ kernel has at least one further outside weight of odd label. Thus the initial steps are forced. The final block consists of zero-label items of lengths $pR2^a$ at consecutive ordinary positions $a$ after the labeled part. There the label image is trivial. To see that changes of order in the middle cannot consume this block early, take its first $A$ index to be $a_0$. For any step after $a<a_0$ previous $A$ steps, its first item and all later ones lie in both $A$ kernels because their lengths are divisible by $2R2^a$, and also in the $B$ kernel. At $a=a_0$ there are only as many $A$ steps left as items in the final block. No such item can be removed by $B$. Thus the rest of the steps of type $A$ must emit these items in order. The first and last labeled positions are at bounded distance by the span estimate, so after at most a bounded loss the final block consists of consecutive $A$ steps with $r=1$. Long repetitions in a finite graph force its loop with multiplier $p$. Appending the preceding prime descents gives $g=\Omega(p)+2$. The length and mark bounds above are valid since $m$ was chosen for the larger shift.

## Counting the top-degree paths

For $s\ge2$, write $P_{\max}$ for the number of accepting contracted paths for the identity with $\Omega(p)+2$ loop states, counting parallel edges separately. The construction above proves $P_{\max}>0$. The polynomial at each fixed loss has leading coefficient given by summing the leading coefficients of the numerator paths and dividing by the leading coefficient one of the mark count. A path with $g$ loop states has numerator
$$
 \frac{1}{(g-1)!}\prod_{\ell=1}^{g-1}(k-K+\ell).
$$
Therefore only the maximal paths contribute to degree $\Omega(p)$ in the normalized exceptional count, and their joint coefficient is $P_{\max}/(\Omega(p)+1)!$. The denominator $2^{k+s-1}\varphi(M)$ in that count agrees with the definition of $E^1$. The loop bound and positivity together establish the exact degree.

[Source notes and prior work](references.md)
