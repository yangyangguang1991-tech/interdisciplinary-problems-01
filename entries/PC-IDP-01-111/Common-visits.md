# A finite check of the four-colour estimate for the Ising model

Yang-Guang Yang / [PC-IDP-01-111](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-111)

## Statement and conventions

On a finite zero-field Ising graph with nonnegative finite couplings put $G_{ab}=\langle\sigma_a\sigma_b\rangle$ and let $J$ be minus one half the four-spin cumulant at $a_1,a_2,a_3,a_4$. A current assigns nonnegative integral counts $n_e$ to edges, with weight $\prod_e K_e^{n_e}/n_e!$ and sources at vertices of odd total incident count. A source pair at a repeated site cancels. A vacuum current has no sources. Take the product law of one current with sources $a,d$ and one vacuum, multiplied by $G_{ad}$. If the correlation is zero use the zero measure. Let $M_{ad}(z,w)$ denote the mass where $z,w$ both belong to the union component $C$ of $a$. The claim is that, for real $b_z$ and $\kappa=(1+1/\sqrt3)/3$,
$$
 \left(\sum_z b_z\prod_{i=1}^4G_{a_i z}\right)^2
 \le \kappa J\sum_{ij|kl}\sum_{z,w}b_zb_w M_{a_i a_j}(z,w)M_{a_k a_l}(z,w).
$$
This is the common-visit estimate in [Huang, Proposition 3.1 and Lemma 4.1](https://hexagonmath.org/pdf/2612.01421v1#page=6). We check the sign argument by finite group enumeration and give an algebraic proof of the scalar optimization.

## Switching

Expanding each interaction exponential and summing the spins kills all terms with incorrect parity. Thus the total weight of currents with boundary $A$ divided by the vacuum weight $Z$ is the spin moment on $A$. In a product of $k$ such ratios fix the total $n$ and label the copies at each edge. The term is the number of colourings by $k$ colours with the prescribed boundaries, times $c_k(n)=Z^{-k}\prod K_e^{n_e}/n_e!$, by the multinomial formula. Absolute convergence follows by ignoring parity restrictions.

On any two colours, a fixed union admits a proposed first boundary exactly if each component sees an even number of these sites and the second boundary is forced by the total parity. Pair the proposed sites in each component and toggle membership along paths. Symmetric difference with one solution bijects all other solutions with the even subgraphs. Hence feasible boundaries give equal counts.

For four distinct marks, a two-colour total with these odd vertices either joins all four or groups them in two pairs. A split with all four sources in the first colour is always feasible. A split into two given pairs is feasible for every pairing in the first case and just the actual pairing in the second. Subtract the four-spin moment from the sum of the three pair products. Each connected total contributes twice its split count and a disconnected one contributes zero. In particular $J$ equals the mass of a four-mark meeting in any prescribed pair product.

## Four colours at fixed total

Let $L$ be the number of assignments with four sources in colour one and the other three colours even. For pairing $\pi$ let $R_\pi$ be the count with the pair containing mark one in colour one and the other pair in colour two, and two vacuum colours. Let $T$ count assignments of this latter kind in which the two source colours together join all marks. Fixing the vacuum colours first and using the preceding two-colour argument gives the same $T$ for each pairing and
$$
 L=\sum_\pi R_\pi-2T,\qquad R_\pi\ge T .
$$

To see $L^2\le\sum R_\pi^2$, identify four colours with the two-bit vectors and let $O_{ip}=(-1)^{i_1i_2+i\cdot p}/2$. At each vertex take eight independent uniform signs $s_p,t_p$, independently at different vertices. Form the sixteen real variables
$$
 \phi_{h,i}=\sum_p O_{ip}s_p t_{p+h}.
$$
Conditional on their absolute values, the signs at nonzero coordinates are uniform on a subgroup under componentwise multiplication. The complete finite check runs over all 256 inputs. Record the support and absolute values of $2\phi$, and count the masks of negative coordinates within each group. There are eight groups with four nonzero coordinates of magnitude four and eight masks of multiplicity two per group. One group has sixteen nonzero coordinates of magnitude two and 64 masks of multiplicity two. In each group the zero mask occurs and the exclusive-or of every pair of masks occurs. The program **moments.py** tests these assertions. Any mixed monomial either vanishes or has a sign which is a character of that subgroup. Its conditional mean is nonnegative, since a nontrivial character averages to zero.

Multiply the scalar products of the two endpoint vectors $\phi$ over the labelled edge copies, inserting one $\phi_{0,i}$ at each mark with four distinct indices $i$. The expectation is nonnegative by expansion and the preceding calculation. Orthogonality of $O$ makes the scalar product on edge $xy$ equal to
$$
 \left(\sum_p s_p(x)s_p(y)\right)\left(\sum_p t_p(x)t_p(y)\right).
$$
Indeed after summing in $i$ the two indices $p$ agree and then $p+h$ runs independently over all four colours. A choice of inserted colours $p_i$ imposes the same boundary on both copies. Expectations over signs give the square of the assignment count. The inserted colours must have even multiplicities. Equal colours contribute $-L^2/4$ after summing over the colour because the sum of all four index vectors vanishes and only one has $i_1i_2=1$. For each pairing the sum over the two colours without a distinctness constraint is zero by orthogonality. Removing equal colours gives $R_\pi^2/4$. This proves the assertion.

## A scalar reduction without angles

With $d_j=R_j-T$ the last inequality becomes $\sum_{j<k}d_jd_k\le T^2$. For $T>0$ put $x_j=d_j/T$ and write $s,p,d$ for their three elementary symmetric functions. Then $0\le p\le1$, $s\ge\sqrt{3p}$ and $d\le(p/3)^{3/2}$ by squaring differences and applying the arithmetic-geometric mean inequality to the three pair products. Thus
$$
 \sum_j T/R_j=(3+2s+p)/(1+s+p+d)\ge 3/(1+1/\sqrt3).
$$
Indeed multiply by the positive denominators and set $r=\sqrt p$. The resulting difference is bounded below by
$$
 \sqrt3+(2-\sqrt3)r+(1/\sqrt3-2)r^2-r^3/\sqrt3 .
$$
This polynomial is concave on $[0,1]$ with endpoint values $\sqrt3$ and zero. If $T=0$ at least two of the $R_j$ vanish.

## Common visits

Fix a site $z$. Let $S_z$ count colourings with sources $a_i,z$ in colour $i$. In an $R_\pi$ colouring group each source colour with a different vacuum colour. Use the indicator $I_z$ that both resulting marked components visit $z$. Fix the totals in the two groups. Splitting the two source marks in a group toward $z$ is feasible exactly on a visit and then gives the original number of splits. A permutation of the colours therefore gives $\sum I_z=S_z$ for each pairing, summing over its $R_\pi$ assignments.

Put $B=\sum b_z S_z$ and $Q_\pi=\sum(\sum b_z I_z)^2$ over these assignments. If $T=0$ then $B=0$. Otherwise Cauchy-Schwarz gives $B^2/R_\pi\le Q_\pi$. Sum and apply the scalar bound to obtain $B^2\le\kappa T\sum Q_\pi$. Take square roots, sum with weights $c_4(n)$ and apply Cauchy-Schwarz again. Summing $T$ gives $J$ since the two extra vacuum colours have total normalized mass one each. Summing $B$ gives the linear form on the left of the claim. The two groups now sum independently, so the second moments give exactly the two factors of $M$ on the right. This proves the claim for distinct marks. Attach a separate leaf of positive coupling at each source, retaining the observations at the old vertices. The leaf spin has conditional mean its parent spin times the hyperbolic tangent of the new coupling. Each weighted pair acquires the two corresponding factors by summing odd and even counts on leaf edges. The cumulant acquires the product of the four factors, and the paired visit masses together acquire the same product. This cancels the square of that product on the left. This removes coincidences, including marks coinciding with observations.

## The loss at the two observation sites

Write $\mathcal E_{ad}$ for the weighted integral defining $M_{ad}$, put $g=G_{zw}$ and let $g'$ be the correlation on the induced graph outside $C$, set to zero if either observation site is removed. Write $D=g-g'$. The following identities use Huang's two-visit correction, equations (9) and (10).

First $\mathcal E_{ad}\mathbf1_{z\in C}=G_{az}G_{dz}$. Hold the two-colour total fixed and switch the source pair $a,d$ toward $z$, using the feasibility rule. Next, expose $C$ and both currents inside it. All crossing counts vanish and both exterior currents are vacuum. Multiplication of their total weight by $g'$ replaces one exterior vacuum by a current with sources $z,w$. This counts exactly the states of the pair product $G_{ad}G_{zw}$ with distinct marked components. Thus $\mathcal E_{ad}D=J(a,d,z,w)$. For the moment take four distinct marks.

Switch $z,w$ between the two currents on the event that these sites are connected. After switching, the second current has sources $z,w$, forcing that connection. Before switching, the connection was either inside $C$ or in its complement. Conditional on $C$ the latter event has probability $(g')^2$ by the same switch in two vacuum currents. Consequently
$$
 M_{ad}(z,w)+\mathcal E_{ad}(g')^2
 =g\langle\sigma_a\sigma_d\sigma_z\sigma_w\rangle .
$$
Substituting $g'=g-D$ and the expression for $J$ gives
$$
 M_{ad}(z,w)=g(G_{az}G_{dw}+G_{aw}G_{dz})-\mathcal E_{ad}D^2.
$$
For repeated source sites, or sources at observations, attach leaves only at $a,d$ before applying this formula. Every term then has the same two hyperbolic tangent factors. If $z=w$, the identity follows directly from the single-visit formula and $D=\mathbf1_{z\in C}$. No division by a vanishing spin correlation is needed.

Now $D=g$ on the event of a visit to at least one site. For a nonnegative function $f$ put $h_z=\sum_a f(a)G_{az}$ and $M_f=\sum_{a,d} f(a)f(d)M_{ad}(z,w)$. Inclusion and exclusion give
$$
 (1-g^2)M_f\le 2g h_z h_w-g^2(h_z^2+h_w^2)\le 2g(1-g)h_z h_w .
$$
Use the single-visit bound $M_f\le\min(h_z^2,h_w^2)$ at $g=1$. In all cases $M_f\le 2g h_z h_w/(1+g)$. For nonnegative $b_z$, take square roots of the common-visit estimate and sum with the four endpoint weights $f$. Cauchy-Schwarz on the endpoint labels gives a factor $-U_4(f)/2$ from $J$, with $U_4(f)$ the fourth cumulant of the weighted spin sum. Each pairing contributes $M_f^2$. Therefore
$$
 \left(\sum_z b_z h_z^4\right)^2\le
 6\kappa[-U_4(f)]\sum_{z,w} b_zb_w h_z^2h_w^2
 \frac{G_{zw}^2}{(1+G_{zw})^2}.
$$

## An independent calculation

In the additional program **visits.py**, sum currents first by edge parity. After suppressing a common factor of $\cosh K_e$, an odd edge has weight $\tanh K_e$ and an even edge has weight one. An edge in the union is present if either parity is odd. When both are even, the conditional probability that both counts vanish is $1/\cosh^2K_e=1-\tanh^2K_e$. Thus the program enumerates all parity masks, then all choices of occupied edges on the doubly even positions. The four-spin moments come from the ratio of corresponding boundary sums. Three rational parameter choices include zero couplings. For each one, 256 ordered choices of marks check the two-visit identity and loss inequality. Two choices of observation weights per ordered tuple check the common-visit inequality, including weights of both signs. The test of $\kappa$ uses the sign before squaring. This amounts to 2304 groups of comparisons. The calculation is an independent test of special cases only.

Run **python -B visits.py** with Python 3.11 or later. The expected output is in **visits.txt**.

## Reproducing the sign certificate

Run **python -B moments.py** with Python 3.11 or later and assertions enabled. The finite step only concerns the local sign law. The counting and switching arguments establish its use at arbitrary finite volume.
