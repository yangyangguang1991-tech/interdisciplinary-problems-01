# A recurrence with marked translations

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-069](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-069)

A state consisting of translated layers in the quotient generates marked lifts without repetition when the mark and a canonical order are fixed.

Fix $s\ge1$, $R=2^s$, odd $p\ge1$, $M=2^k+p$, $N=RM$, and $k+s$ residues with injective subset sums, no half-modulus and at least two odd residues. In coordinates modulo $M$ and $R$, assume the folded list carries a designated run $(2^i,0)$ for $0\le i<m$ with $2^m>100R^2p$ and $k$ sufficiently large. This is a marked-input assertion. The second coordinate is called the label.

## From marked runs to a finite recurrence

Continue with $R=2^s$, $t=Rp$, $M=2^k+p$, $N=RM$, $n=k+s$. Fix $m$ with $W=2^m>100R^2p$ and put $h=k-m$, $D=2^h$. Designate a run of $m$ terms as specified above, called the mark. We count folded lists, identifying a weight with its negative, while retaining its full pair of coordinates.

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

## Why both children are retained

Write an old sum in the form $x+\epsilon w$ where $x$ is in the quotient kernel and $\epsilon\in\{0,1\}$. Under translation by $\tau$ the new bit must be $\epsilon'=\epsilon+\rho(\tau)\bmod2$. The displacement required on the kernel is $\tau+(\epsilon-\epsilon')w$, giving both rows of the update. Equal children contribute distinct source bits, which accounts for the retained multiplicity. Conversely these containments for the two possible source bits imply containment of the union. In the reverse direction two paths for the same marked list have the same first available subgroup and the same unique outside item. Cancelling it gives equal suffixes by induction. Thus the count uses a fixed mark and the prescribed priority, without dividing by a permutation factorial.

[Source notes and prior work](references.md)
