# Two reduction depths for distinct subset sums

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-058](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-058)

## The two maps

Fix $k\ge1$, a positive odd integer $p$, and $M=2^k+p$. At level $s\ge0$ let $F_s$ count unordered sets of $k+s$ residues modulo $2^sM$ with distinct subset sums, including the empty sum. Keep signs and dilations distinct unless they produce the same set. Binary weights show $F_0>0$. At level $s>0$ write $m=2^sM$.

- If $m/2$ occurs, remove it and project the remaining weights modulo $m/2$. Call this operation $H$.
- If exactly one odd residue occurs, remove it and divide the even residues by two modulo the new modulus $m/2$. Call this operation $O$.

For $H$, equality of two projected sums would make their original difference zero or $m/2$, and in the second case one could add the removed weight to one side. Conversely each lower weight has two lifts. Distinct lower subsets are distinguished by projection, and using the new weight separates the two copies of each subset. None of the lifts duplicates a weight or the half-modulus since the lower weights are distinct and nonzero. For $O$, doubling is injective into the even subgroup, and the parity of each sum distinguishes whether it uses the new odd weight. Both reductions therefore give admissible lower sets, with $2^{k+s-1}$ and $2^{s-1}M$ inverse choices respectively.

If both apply at level $s\ge2$, the deleted weights differ. Parity survives projection, and division of the half-modulus produces the new half-modulus. The two orders give exactly the same set two levels lower. At level one simultaneous availability means the unique odd weight is $M$. The two lower sets are related by multiplication by two modulo $M$ and need not coincide.

Apply all possible $H$ reductions first, then all possible $O$ reductions. If the half-modulus is absent, applying $O$ at level $s\ge2$ cannot create it, by doubling the hypothetical lower half-modulus. The terminal level $j$ and the two operation counts $a,b$ give $j+a+b=s$. This order makes the triple unique. Let $E_j$ count sets at level $j>0$ admitting neither reduction.

## Joint count

Put $N_s=2^{\binom{s}{2}}M^s F_0$, $r=2^k/M$ and $e_j=E_j/N_j$. If $C_s(j,a,b)$ counts the sets with the stated triple, then
$$
 \frac{C_s(j,a,b)}{N_s}=
 \begin{cases}
  r^a e_j & j>0,\\
  r^a(1-1/M) & j=0,\ b>0,\\
  r^s & j=0,\ b=0 .
 \end{cases}
$$

To reconstruct a system start at its terminal set and undo the $b$ odd reductions first. At levels at least two no half-modulus can appear in this process, since the lower set has none and the new odd weight cannot be the half-modulus. From level zero the first odd lift must omit $M$ among the $M$ odd choices, giving the correction. Then undo the $a$ half-modulus reductions without restriction. The deterministic reductions recover each choice, so there is no multiplicity from interleavings. Dividing the inverse counts for $O,H$ by $N_i/N_{i-1}=2^{i-1}M$ gives respectively $1,r$, apart from the level-one correction. This proves the formula.

## Uniform relative error

Let $S_m=\sum_{i=0}^{m-1}r^i$ for $m\ge0$ and put $B_s=r^s+(1-1/M)S_s=1+(r-1/M)S_s$. The joint count gives
$$
 \eta_s=\frac{F_s}{N_s B_s}-1
       =\sum_{j=1}^s e_j\,\frac{S_{s-j+1}}{B_s}.
$$
This error is nondecreasing at fixed $k,p$. Write $c=r-1/M>0$. For $s\ge j$ the numerator of the difference of two successive weights after clearing the positive denominators is
$$
 r^{s-j+1} B_s-c r^s S_{s-j+1}
 =r^{s-j+1}(1+cS_{j-1})>0 .
$$
Split $S_s$ after $j-1$ terms to see this. The new term $e_{s+1}/B_{s+1}$ is nonnegative. Strict increase holds precisely when some $E_j>0$ for $1\le j\le s+1$. Taking a limit at fixed $k,p$ by monotone convergence, allowing infinity, gives
$$
 \sup_{s\ge0}\eta_s=\frac{1}{1-1/M}\sum_{j\ge1}e_j .
$$

For any finite upper level $L=L(k)$ the worst relative error about the standard count is exactly $\eta_L$. Under uniform sampling the probability of $j>0$ is $\eta_s/(1+\eta_s)$. This also equals the total variation distance between the joint law and its conditioning on $j=0$, since conditioning removes the mass of the excluded event and rescales the rest. Thus $\eta_L\le\epsilon$ controls that distance simultaneously for $0\le s\le L$ by $\epsilon/(1+\epsilon)$. These equivalences give no automatic decay of the residuals.

## Depth distribution

Conditional on $j=0$, the probability of $a=i$ is $(1-1/M)r^i/B_s$ for $0\le i<s$, and $r^s/B_s$ for $i=s$. Let $k,s\to\infty$ with $\delta=p/M\to0$. If $s\delta\to\lambda<\infty$, then $a/s$ converges in law to the distribution on $[0,1]$ with density proportional to $\exp(-\lambda x)$. Indeed $i\log r=-i\delta+O(s\delta^2)$ uniformly for $i\le s$, the endpoint has mass $O(1/s)$ and the normalized sums are Riemann sums. This includes the uniform law when $\lambda=0$. If $s\delta\to\infty$, then $\delta a$ tends in law to the exponential distribution of mean one. For fixed $x\ge0$ put $d=\lceil x/\delta\rceil$. Eventually $d\le s$, and the conditional probability of $a\ge d$ is $r^d B_{s-d}/B_s$. The ratio of the two $B$ terms tends to one because $r^{s-d},r^s\to0$ and $\delta B_s\to1$, while $r^d\to\exp(-x)$. Both conclusions pass to the unconditioned law if $\eta_s\to0$.

## Context and reproduction

The counting problem comes from [Cambie, Gao, Kim and Liu](https://arxiv.org/abs/2308.03748). See also [Johnson on odd shifts](https://zenodo.org/records/24755355). The inverse counts and their scalar recurrence appear in [the associated entry](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-058). The joint calculation requires no odd-shift classification or asymptotic input.

Run **python -B depths.py** with Python 3.11 or later and assertions enabled. Compare with **depths.txt**. Each row gives $k,p,L$, the number of valid sets and those stopping at positive level across levels zero through $L$, the number of nonempty joint cells, the number of commuting squares encountered and the number of final-level overlaps encountered. The last two counts include repeated visits from different starting sets. The program constructs sums directly, checks each cell against the formula and checks monotonicity with exact rational operations.
