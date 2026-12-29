# Prime factors and the next term of the count

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-067](README.md) / [Main argument](proof.md) / [Sources](references.md)

The [translation recurrence](Derivation.md) defines the states, labels, marks and transitions used below.

## Prime factors in the leading coefficient

Keep $p$ odd and $s$ fixed. Let $M=2^k+p$ and let $F_j$ count all admissible sets of $k+j$ weights modulo $2^j M$. Write $E_j$ for the exceptional count at level $j\ge1$ and put
$$
 P_p(k)=\frac{F_0}{2^{k-1}\varphi(M)},\qquad
 Z_{j,p}(k)=\frac{E_j}{2^{k+j-1}\varphi(M)}.
$$
Thus $Z_{s,p}$ is the identity count $E^1$ above. In this section $q$ denotes an odd prime. Write $p=\prod_q q^{a_q}$ and $w=\sum_q a_q$. Define $A_q,B_q,H_j$ to be the eventual constant values of $P_q,Z_{1,q},Z_{j,1}$ respectively, with $j\ge2$. The odd counts are also the subject of Johnson's counting work listed in the references. We derive the needed leading terms directly from the translation recurrence.

Set
$$
 A_p^*=\prod_{q\mid p}\frac{A_q^{a_q}}{a_q!},
 \qquad \Lambda_p=\sum_{q\mid p}a_q\frac{B_q}{A_q}.
$$
Empty products equal one and empty sums equal zero. For $k\to\infty$ we have
$$
\begin{aligned}
 P_p(k)&=A_p^* k^{w-1}+O_p(k^{w-2}),\\
 Z_{1,p}(k)&=A_p^*\Lambda_p k^{w-1}+O_p(k^{w-2}),\\
 Z_{s,p}(k)&=H_s A_p^* k^w+O_{s,p}(k^{w-1})\qquad(s\ge2).
\end{aligned}
$$
For $p=1$ the first two functions are eventually $1/k$ and zero. In particular the preceding path count satisfies
$P_{\max}=(w+1)!\,H_s A_p^*$ for $s\ge2$.

### The graph without mark memory

For the identity action take the quotient, translation multiset and permission bit from the unique path construction. Omit the run memory. Count separate choices of a weight or subgroup as separate edges. The cycle and divisibility arguments under the headings on loop contraction and degree apply unchanged. Delete all self-loops while remembering their vertices. A path from an allowed initial state can stop at any state with $r=1$.

At $s=0$ use the single row with $r=1$ and count all sets. Here is why the same construction applies. The bounds on projected intervals through the estimate on $2_*\lambda-\lambda$ apply with $R=1$, since they use only the odd projection and its holes. The resulting bounded number of intervals covers $k-O_p(k/\log k)$ positions. One interval thus contains $m$ successive doubled units for large $k$. There are no binary labels to clear. In the integer row argument the empty sum is in the only row, so comparison with zero directly gives $|Dy|_M\le pD$ for every start. The class parameter is zero. The subgroup is cyclic modulo the period, with only the $A_0$ step available. Translation by $p$ generates the entire quotient modulo $D$, so no position can keep its bit everywhere under translation. This supplies the active requirement at every step. Removing the mark counts $2^k$ sign choices and $\varphi(M)/2$ unit starts, giving precisely $P_p$. For $p=1$ only the loop at length one occurs and every endpoint is a mark.

A path after loop deletion that visits $g\ge1$ loop vertices has $\binom{k-K+g-1}{g-1}$ realizations for $k\ge K$, with $K=m+\#A$ on the deleted path. Each loop repeats one nonblank multiplier. The number of lost marks on each repeated block is at most $m$, and the number of other positions is bounded for fixed $s,p,m$. Thus every realization has weight $1/k+O_{s,p,m}(k^{-2})$. The contribution of this path is
$$
 \frac{k^{g-2}}{(g-1)!}+O_{s,p,m}(k^{g-3}).
$$
A path with no loops contributes for just one value of $k$. This calculation requires no independence between mark losses and block lengths. For odd $p>1$ the stabilizer argument involving positive labeled lengths is unavailable. Instead let the units modulo $M$ modulo sign act on a folded list. Its stabilizer acts freely on the unit starts of marks. Multiplication by two permutes all folded units. Each cycle has length greater than $k$, since $2^k+1<M$. Thus among the $k$ items of the list at least one mark fails to extend at its right end. The number of such marks is bounded by $b$, because shifting each of their starts one step forward gives a distinct item that cannot start a mark. Consequently the stabilizer order is bounded independently of $k$. Each orbit contributes the reciprocal of that order to $P_p$. Hence the denominators of $P_p$ are bounded. In particular for prime $q$, convergence of $P_q$ to the number of two-loop paths implies eventual equality with that integer.

### Breaking a path at its loop vertices

Denote the loop at label order $r$ and multiplier $d$ by $(r,d)$. Its requirements are $t/(rd)$ copies of $(rd,0)$, its class is zero and permission holds exactly when $r=1$. The largest value of $g$ is $w+1$ in the odd case, by the strict divisibility chain and the prime descents in the sharpness argument. The earlier bounds and constructions give $w+1$ for $s=1,p>1$ and $w+2$ for $s\ge2$.

To attain these bounds one must visit $(R,p)$ first and $(1,1)$ last. Indeed the strict drops must consume all $w$ prime factors, one at a time. When $s=1$ the path must also see both orders to attain the bound. A path staying only on the $r=R$ side of the loop list would have to reach $(2,1)$ and then complete the label change without any further multiplier drop. Starting from $(2,1)$ this is impossible. A path seeing loops only at $r=1$ would have to reach $(1,p)$ from the initial state, which for $R=2$ is already $(2,p)$. In the first case, a nonzero label cannot be emitted at $(2,1)$. Zero length is excluded, and length two would give a forbidden zero-length translation with nonzero label. The only nonloop choice is $A_1$ with $(2,0)$, which leaves odd class and no permission for $B$, hence no continuation.

No extra prefix is possible. To reach $(R,p)$ the number of requirements must stay one. Backward iteration gives zero class throughout, and equality in the requirement count forces emission of the same zero-label weight at each preceding step. These steps were loops. The only outgoing step at $(1,1)$ is its loop, so there is no extra suffix either.

Consider consecutive loop vertices. If the label order stays fixed, every emission between them has zero label by the label span argument. At $r=R>1$ a later $B$ is still necessary. The class stays zero by backward iteration, and all steps use $A_0$. Dividing every length by $r$ gives the odd recurrence. With a prime drop $qd\to d$, all the resulting lengths are divisible by $d$. In fact one can work backwards from the last vertex. An inactive parent length is twice a child length, and for an active parent the sum and difference of the two child lengths recover the parent and emitted lengths, including a discarded zero. There is an active parent at each step.

Divide through by the odd number $d$ and keep just one of the $p/(qd)$ identical initial copies with its descendants. Each copy evolves identically, and requiring the minimum over all copies gives the same bound as requiring it over one. Conversely replicate the multiset, multiply the lengths by $d$ and restore the scale $r$. The parity tests, admissible choices and loop condition are preserved both ways. The segment thus corresponds bijectively to a maximal path for $(s,p)=(0,q)$. Its two loop vertices give coefficient one per path, so there are $A_q$ choices. The construction of prime descents shows $A_q>0$.

The single change of label order has multipliers $qd\to d$ for $s=1$ and $d\to d$ for $s\ge2$. In the latter case all $w$ strict drops are needed on the two constant-order parts. The same backward argument shows divisibility of the lengths by $d$ even during a change of label order. Remove the identical copies as above, retaining one initial requirement. Divide lengths by $d$ and multiply every label, including the emitted label, by $d^{-1}$ modulo its current order $r$. Keep the class $c$ and subgroup choice unchanged.

To verify this change, use the inverse map $(x,z)\mapsto(dx,dz\bmod r)$. It preserves $x\equiv cz\bmod r$. The $A$ bit $(x-2c'z)/r\bmod 2$ is multiplied by the odd number $d$ with an even correction from reducing the label. The $B$ bit is unchanged, and halving an even label commutes with this map at the new order $r/2$. On zero-length emissions choose the allowed sign again. This interchanges the two children of an active requirement when a sign is reversed and leaves the multiset unchanged. The excluded half-order label maps to itself. Permission depends only on the step and label parity. The transformation is invertible and preserves the loop condition. Hence this segment has $B_q$ choices for $s=1$ and $H_s$ choices for $s\ge2$, each counted by a two-loop path for $(1,q)$ or $(s,1)$ respectively.

### Combining the counts

All joins have specified full states in the graph without run memory. The $w$ prime drops have $w!/\prod_q a_q!$ possible orders. In the odd case their product of multiplicities is $\prod_q A_q^{a_q}$. Divide by $w!$ to obtain $A_p^*$. For $s=1$ choose which drop changes the label order and replace its multiplicity $A_q$ by $B_q$. Summing gives the factor $\Lambda_p$. For $s\ge2$ insert the change of order at any of the $w+1$ junctions, including the ends. Its multiplicity is $H_s$. Division by $(w+1)!$ gives $H_s A_p^*$. This counts the placements once in the path total.

### Consequences for the total count

Write $\rho=2^k/M$, $S_i=\sum_{v=0}^{i-1}\rho^v$, and $D_s=F_s/(2^{\binom{s}{2}}M^s F_0)$. Substituting the normalizations in the exact difference recurrence gives
$$
 D_s=1+(\rho-1/M)S_s+
 \sum_{j=1}^s 2^{j-\binom{j}{2}} S_{s-j+1}
       \frac{Z_{j,p}(k)}{M^j P_p(k)} .
$$
Since $S_s=s-ps(s-1)/(2M)+O_{s,p}(M^{-2})$ and $Z_{1,p}/P_p=\Lambda_p+O_p(k^{-1})$, for fixed $s\ge1$ this gives
$$
 D_s=s+1+\frac{2s\Lambda_p-s-ps(s+1)/2}{M}
       + O_{s,p}\bigl((Mk)^{-1}+k/M^2\bigr).
$$
If one keeps the entire level-one term, the next leading term has a coefficient independent of $p$. Indeed $H_2=2$. In the graph for $(2,1)$ at the loop $(4,1)$ the first nonloop step must be $A_1$ with $(4,0)$ or $(0,1)$. The new class is two and permission is absent. The next class must be odd, forcing permission for a subsequent $B$. Hence $A_0$ with odd label is required. Its bit and bound force $(2,3)$ in both cases. The two ensuing $B$ steps each require $(1,1)$ since the class is odd and the least active length is one. These reach $(1,1)$ as a loop vertex, exhausting the two paths. Thus $Z_{2,p}/P_p=2k+O_p(1)$, and every fixed $j\ge3$ gives $Z_{j,p}/P_p=O_{j,p}(k)$. For fixed $s\ge2$,
$$
 D_s-1-(\rho-1/M)S_s-
 \frac{2 S_s Z_{1,p}(k)}{M P_p(k)}
 =\frac{4(s-1)k}{M^2}+O_{s,p}(M^{-2}).
$$

### Finite checks

Run `python -B top_terms.py` beside `flags.py` with Python 3.10 or newer. The program computes maximal path multiplicities by backward induction in the graph without mark memory, factors the coefficients as above and compares with the full polynomial using mark memory. These checks share the transition rules. They test the contraction and factorization, with no dependence of the proof on the examples. For $q=3,5,7,11$ the pairs $(A_q,B_q)$ are respectively $(1,2),(3,12),(7,42),(25,252)$. In particular $B_q=(q-1)A_q$ fails already at $q=11$.
