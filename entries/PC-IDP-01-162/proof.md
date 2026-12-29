# Decision tests for families of crossing matchings

In the residual array, crossing matchings are decidable for fixed integral steps. With step lengths free, the two slopes may also vary as given rational functions of one rational parameter. Two freely varying slopes are decidable if the exceptional rank loci left by elimination consist only of points, lines and conics. Can the full classification at arity thirty-six be completed?

A common-mean obstruction now rules out two jointly closed groups. Smith form gives a fixed-step test. For varying directions each matching is encoded by a slope and a common binary projection level. Local field decision and simultaneous approximation settle each open rank chart and every one-parameter family. Inheritance of two marginal shapes forces one of eight rational lines in the stated exceptional-cell case. At three a closed group is impossible for distinct slopes integral at three when one matching is internal with both coordinate projections nonzero. A cubic identity and a common-factor argument now exclude any internal noncoordinate matching at three under the residual array hypotheses, including parallel steps of distinct binary levels. The signed-moment and column-contrast arguments exclude an internal coordinate matching as well. In the nine-cell array both matchings must therefore cross cell boundaries. Resultants handle isolated rank drops. A small-zero descent decides the conics and rational parametrization reduces them to the one-variable case. Higher-degree exceptional loci can remain.

## Proofs and computations for this entry

Incidence pruning forces a finite list of slope ratios in the surviving cases. A quotient of the two-color pencil controls exceptional curves. The ordered complementary-axis family is excluded for all $2^{18}$ matching choices. For complementary directions with every edge changing cells, the only arrays before binary restrictions have $\rho=\sigma=3$ in the two reciprocal conventions of the classification and are translates and common dilates of one template. A constant binary valuation of the short gaps in either matching, or the binary conditions on pairs and triples alone, rules out this template. The row arguments treat two matchings along a common axis. A separate finite obstruction excludes a row matching together with a difference-diagonal matching when every edge changes cells and the stated binary conditions hold. Matchings that include edges within cells remain outside these tests.

[Incidence tests and a complementary pair of directions in the nine-cell array](Incidence.md) / [PDF](Incidence.pdf) / [TeX](Incidence.tex)

[contrasts.py](contrasts.py) / [Output](contrasts.txt)  

[Two ternary digits of complementary crossing directions](Profiles.md) / [PDF](Profiles.pdf) / [TeX](Profiles.tex)

[profiles.py](profiles.py) / [Output](profiles.txt)  

[Exclusion of complementary full crossings in the nine-cell array](Full-crossings.md) / [PDF](Full-crossings.pdf) / [TeX](Full-crossings.tex)

[lifting.py](lifting.py) / [Output](lifting.txt)  

[Exact classification of the complementary full crossings](Rigidity.md) / [PDF](Rigidity.pdf) / [TeX](Rigidity.tex)

[rigidity.py](rigidity.py) / [Output](rigidity.txt)  

[A direct obstruction to two full crossing matchings along one axis](Along-rows.md) / [PDF](Along-rows.pdf) / [TeX](Along-rows.tex)


[When the two row matchings have the same direction](Shared-edges.md) / [PDF](Shared-edges.pdf) / [TeX](Shared-edges.tex)


[A row crossing and a difference-diagonal crossing cannot coexist](Diagonal.md) / [PDF](Diagonal.pdf) / [TeX](Diagonal.tex)

[Node.js program](diagonal.cjs) / [Output](diagonal.txt)

## Setting

When can near-maximal sums be approximated by a bounded number of progressions? The construction is elementary. The converse involves an analytic reduction and arithmetic of masks.

## A direct construction

For fixed nonzero integer coefficients $c_1,\ldots,c_h$ put $S_c(A)=\sum_i c_i A$, $n=\#A$, and $V_c(n)=\prod_v\binom{n+k_v-1}{k_v}$ where $k_v$ is the multiplicity of the signed value $v$. Approximation asks for $V_c(n)-\# S_c(A)+\#(S_c(A)\triangle U)=o(n^h)$ on a sequence with $n\to\infty$ and $U$ a union of boundedly many finite progressions. Write $w_i=\lvert c_i\rvert/\gcd_j\lvert c_j\rvert$. Multiplicative rank means affine dimension of their prime valuation vectors. A mask is the Laurent polynomial whose exponents are the vectors of the finite set and whose coefficients count multiplicities.

Suppose the $w_i$ are distinct powers $B^{e_i}$ and the finite exponent set $E$ tiles $\mathbb Z$ by translations $T$ with unique representations. Shift so that $\min E=0$, $\max E=L$. Let $A$ consist of all integers with arbitrary base-$B$ digits on $T\cap[0,m]$ and zero elsewhere. Each digit position belongs to at most one translate $e_i+(T\cap[0,m])$, and every position in $[L,m]$ occurs. Negative coefficients only translate the resulting digit box, by replacing digits with their complements. All $n^h$ sums are distinct. The outer positions are contained in two strips of total length at most $2L$, so before rescaling the box is a union of at most $B^{2L}$ progressions of step $B^L$. This proves sufficiency for every arity without any limiting measure argument.

For $E=\{0,a,b,a+b\}$ with distinct positive coprime $a,b$, suppose $a$ is odd and $v_2(b)=s>0$. Modulo $2^{s+1}$ the two bit positions zero and $s$ are provided by $a,b$. Taking the other bits freely gives a direct complement by the least differing bit. If both are odd, any tiling is periodic because the tile equation determines the next indicator from the preceding $a+b$ indicators and also determines the previous one. In a period of length $N$ the complement has size $N/4$. The mask $(1+x^a)(1+x^b)$ vanishes among primitive binary orders only at order two. Thus the complement mask is divisible by $\Phi_{2^j}$ for every $2\le j\le v_2(N)$. Evaluating at one contradicts $v_2(N/4)=v_2(N)-2$.

## An obstruction in two coordinates

Set $u=(1,0)$, $v=(0,2)$, $w=(2,2)$ and take the union of $\{0,v\}+\{0,3w\}$ and $u+\{0,3v\}+\{0,w\}$. At heights $0,2,6,8$ the horizontal gaps are $1,3,5,3$. Their oddness supplies divisibility by $1+X^u$. Each piece supplies the factors for $v,w$ since the step multipliers are odd. The three binomials are relatively prime in pairs because the directions are nonparallel. Apply $(x,y)\mapsto(x+2y,x+4y)$. The steps become $(1,1),(4,8),(6,10)$ and both coordinates have three different binary valuations. A direct sum with a two-point factor along $u$ would have equal gaps on every occupied horizontal line, impossible before the injective transformation and hence afterwards. This refutes the weakened algebraic test.

For an extra check on the residual planar problem, encode the two perfect matchings by edge colors on the same vertices. Their union, counting coinciding edges twice, consists of even alternating cycles. Along each cycle every linear projection has zero sum of oriented edge differences by telescoping. Conversely compatible vector differences on a cycle determine positions up to a common translation by partial sums. This supplies linear constraints also for cross-group cycles, while distinctness, valuations and simultaneous occupancy remain separate.

## The matching obstruction at arity thirty-six

This section works with an explicit residual array. The hypotheses are part of the problem here. In particular the argument does not assume that every approximate sumset has already been reduced to this array.

Let $p$ be an odd prime, specializing to three. In integral coordinates $s,t$ put $x=s+t$. The $p^2$ cells indexed by $i,j$ have four points each, with $s,t$ divisible by $p^\alpha$ and the residues after division equal to $i,j$ modulo $p$. The multiset of $s$ in a cell depends only on $i$, and that of $t$ only on $j$. Each group $G_r$, defined by $i+j=r$, decomposes on lines of constant $x$ into pairs in a cell with $s$ difference of binary valuation $\beta$, and polygons of $p$ points, one per cell in the group, with all $s$ congruent modulo $2^{\beta+1}$. Use $v_p$ for prime valuation, extended by infinity at zero. Suppose two binary steps $h,k$ have nonzero $x$ projection. Each supplies a perfect matching with displacement an odd multiple of its step. In the parallel case assume the steps have distinct binary levels in their common primitive direction.

**When both matchings preserve groups.** 
A sufficient test for preservation by $h$ is $v_p(x(h))>\min(v_p(s(h)),v_p(t(h)))$. Indeed both coordinates of an actual displacement are divisible by $p^\alpha$, so their sum is then divisible by $p^{\alpha+1}$. The test $v_p(x(h))>\alpha$ also works for integer multipliers.

Each group has zero, two or four polygons. At most one has four. For such a group each cell has the same list of $x$ values, so its coordinate means satisfy $a_i+b_{r-i}=\text{constant}$. The constant is independent of $r$ by summation. Two groups would give a nonzero period of the $b$ list, impossible because the column means divided by $p^\alpha$ have different residues modulo $p$, as four is invertible there.

If the binary levels of the two projections differ, use the coarser pairing to split each residue class at that level into equal children. Each child has even size by the finer pairing. Half the sum of one child size per parent is $p$, odd. Thus some parent has both sizes congruent to two modulo four. Each of these children contains a finer parent of size two modulo four, giving two odd children. This forces four distinct $x$ values of odd multiplicity, hence four polygons, in every group. This is impossible. Write $\delta$ for the common level. The steps must therefore be nonparallel.

For one group, its two-variable mask is divisible by both step binomials, since each displacement multiplier is odd. The factors are coprime in the Laurent polynomial ring, since in primitive coordinates for one direction its univariate factors cannot divide the binomial in the other direction. Projection to $x$ thus makes $F(z)=\sum_{w\in G_r}z^{x(w)}$ divisible by $(1+z^{2^\delta})^2$. If all multiplicities were even, the same monic divisor would divide $F/2$ over the integers after clearing a Laurent monomial. At one this would imply $4\mid2p$. Hence at least $p-1$ groups have two polygons at distinct levels $A,B$ and one pair per cell at $C_i$. Modulo two we get $1+z^{2^{\delta+1}}\mid z^A+z^B$ and thus $v_2(A-B)\ge\delta+1$.

The polygon points occupy the same binary child and exhaust half the group, so every match is with a pair point and $v_2(A-C_i)=v_2(B-C_i)=\delta$. Both points of a pair cannot map to the same polygon, since the translation would be identical, preserving a difference of valuation $\beta$. Write $u_i,u'_i$ for the $s$ values of the points mapped to $A$ by $h,k$, and $\lambda_h=s(h)/x(h)$ and similarly for $k$. Then

$$
u_i-u'_i+(\lambda_h-\lambda_k)(A-C_i)\equiv0\pmod {2^{\beta+1}} .
$$

The second summand has the same valuation for every cell. Thus the matchings choose the same member everywhere or opposite members everywhere. Agreement would give $pA=\sum_i C_i=pB$ by summing the two target multisets, a contradiction. Consequently

$$
\begin{gathered}
 v_2(\lambda_h-\lambda_k)=\beta-\delta,\\
 \sum_i(u_i-u'_i)=(\lambda_k-\lambda_h)(pA-\sum_i C_i)
               =-(\lambda_k-\lambda_h)(pB-\sum_i C_i).
 \end{gathered}
$$

The sum on the left has valuation exactly $\beta$ since $p$ is odd. This proves $2\sum_i C_i=p(A+B)$ and $v_2(A-B)=\delta+1$.

**The group mean rules out simultaneous preservation.** 
There is one more constraint on these necessary equations. In fact *at most one* group can be closed under both matchings. Let $\mu_r$ be the mean of $x$ in $G_r$. Since each cell has size four, its row and column lists give

$$
\mu_r=\frac1p\sum_i(a_i+b_{r-i})=\mu
$$

independent of $r$. It is important that averaging over $p$ cells alone need not preserve the expected residue. We show that a group closed under both matchings nevertheless satisfies

$$
\mu\in p^\alpha\mathbb Z_{(p)},\qquad
          \mu/p^\alpha\equiv r\pmod p ,
$$

where $\mathbb Z_{(p)}$ denotes the rational numbers with denominator prime to $p$.

All the preceding projection arguments up to the count of polygons work on a single closed group. In the unequal-level case they force four polygons there. In the equal-level case parallelism is excluded by the step assumption, so the squared binomial argument forces either four polygons or two polygons at distinct levels. With four polygons each cell has the same four levels, and their mean gives the asserted residue since $p$ is odd. With two polygons the two opposite matching choices and summation just proved give

$$
4p\mu=p(A+B)+2\sum_i C_i=2p(A+B).
$$

Thus $\mu=(A+B)/2$, again with the asserted residue. Two closed groups would give two distinct residues for the same rational number. In particular the nonparallel within-group possibility is excluded as well. This argument uses equality of the marginal lists, in addition to the divisibility of the projected masks.

**A crossing count.** 
Call an edge crossing if its endpoint groups differ, and count each color separately. Every group that is not closed has at least two incident crossing ends, since each matching leaves an even number of points in that group for outside partners. There are therefore at least $p-1$ crossing edges in total. A crossing displacement has $v_p(\Delta x)=\alpha$ and $v_p(\Delta s)\ge\alpha$, so its slope $\Delta s/\Delta x$ is $p$-integral. For such a slope any noncrossing edge lies in a single cell, since $v_p(\Delta x)>\alpha$ then forces $v_p(\Delta s)>\alpha$ and likewise for $\Delta t$.

A stronger count holds under the following additional hypotheses. The directions are nonparallel, both slopes are $p$-integral, and one matching, say $h$, has no crossing and has both coordinate projections nonzero. If there is one jointly closed group, there are at least $p(p-1)$ crossing edges of the other matching. To see this, in the closed group both matchings are internal to every cell. The four points form a parallelogram, since two nonparallel matchings cannot agree on an edge and the alternating four-cycle closes separately in the two independent directions. Every row and every column occurs in that group. Thus every $s$ list and every $t$ list is centrally symmetric.

Consider another group. Four polygons are impossible by the residue of the common mean. Suppose there are two at distinct levels $A,B$. In any cell at level $C$ of the remaining pair, the $h$ matching must take its two points to the two polygons, since a step cannot have zero $x$ displacement. If the initial $s$ values are $u,v$ with the first matched to $A$, the four $s$ values are

$$
u,\quad v,\quad u+\lambda_h(A-C),\quad v+\lambda_h(B-C).
$$

Central symmetry pairs these into two equal sums. The three possibilities give $A+B=2C$, $A=B$, or $2(u-v)+\lambda_h(A-B)=0$, using $\lambda_h\ne0$. The analogous calculation for $t$ replaces $u,v,\lambda_h$ by $C-u,C-v,1-\lambda_h$. If $A+B\ne2C$, adding the last equations forces $A=B$, a contradiction. Hence every cell in the group has mean $(A+B)/2$, again impossible by the common mean residue. It follows that in every other group all $x$ multiplicities in each cell are even. If the second matching also stayed in any such cell, projection of its two binomial factors and division of the mask by two would give an integer polynomial of mass two divisible by a polynomial of value four at one. The divisors can be used before projection since the directions are nonparallel. Thus at least two ends per cell must cross in the second color, proving the bound. For $p=3$ this gives six edges under these extra hypotheses. It does not exclude arrays in which matching edges cross groups.

**A finite decision procedure allowing crossings.** 
Fix the rational step directions and integer step vectors. The following statement covers any finite system of homogeneous integer linear equalities in the point coordinates and auxiliary variables, exclusions of finitely many proper rational hyperplanes, and local conditions at two and $p$. Allow fixed residue conditions and comparisons of valuations of integer linear forms with integer offsets, including comparison with fixed levels. This includes the array and the two matching requirements above at fixed directions. The procedure needs no a priori upper bound on coordinate size or on finite valuations.

Enumerate the labelings of the four points per cell, permutations implementing the equal lists, the polygon and pair partitions and the two perfect matchings. For a matched pair impose the two coordinate equations for its displacement using an integer multiplier, and require that multiplier odd. The equations impose consistency around all alternating cycles automatically. Distinctness can be expressed by a finite disjunction of linear nonvanishings. Branch on which tested forms are exactly zero. Add those equalities, handle their infinite levels separately, and require all remaining tested forms to be nonzero. If the resulting rational subspace lies in any excluded hyperplane, discard the branch. Use Smith normal form of the equality matrix to parameterize its full integer kernel by an integral basis, writing its coordinates as $y$. The basis is saturated since the column operations are unimodular.

Here is the bound making this finite. Work at a prime $\ell$ separately. For each subset of the remaining row forms in kernel coordinates take the nonzero Smith factors of its matrix. Let $D$ be the maximum of their $\ell$-valuations, including zero as a possible maximum. Put $B$ greater than every fixed level, every absolute bound in a comparison of two levels after moving offsets to one side, and every fixed residue exponent. For $m$ row forms a feasible list of finite valuations can be chosen with maximum at most

$$
B+m(D+B+2).
$$

Indeed sort the distinct levels above $B$, adjoining $B$ as a starting level. If successive values $a<b$ have gap greater than $D+B+2$, let $H$ consist of the rows with levels at least $b$. In Smith coordinates for $H$, every coordinate corresponding to a nonzero diagonal factor is divisible by $\ell^{b-D}$. Set these coordinates to zero to obtain $y_0$ in the kernel of $H$. The difference $y-y_0$ is divisible by $\ell^{b-D}$ in the original coordinates too. Replace $y$ by

$$
y_0+(y-y_0)/\ell .
$$

Every high valuation drops by exactly one. All low valuations and fixed residues stay unchanged because $b-D-1>a$. The gap still exceeds every relevant offset. This proves termination by descent of the sum of levels. Zero rows have already been removed. If a common level such as $\beta$ is specified only by equality to another finite valuation, use that form as its representative.

Search kernel coordinates modulo $\ell$ to the power one greater than the bound. This decides the local conditions by retaining only residues where every nonzero tested row has a finite recorded level. Combine a successful residue at each prime by the Chinese remainder theorem. If $y_*$ is the result and $M$ the product of the two moduli, take

$$
y_*+M(t,t^2,\ldots,t^d)
$$

in kernel dimension $d$. Each excluded hyperplane removes at most $d$ integers $t$ because its defining linear form is not identically zero on the kernel. Trying one more than the sum of these bounds suffices. Dimension zero is checked directly. The converse is immediate by reduction of an integral solution, applying the level descent locally before combining the residues. This proves decidability for fixed steps, even when a matching must cross groups. It gives no bound on the possible rational directions. It also does not replace any independent mask or approximation hypothesis by a matching condition.

### Allowing the matching directions to vary

Here is a decision result with no bound on the heights of the two directions. In the residual array just defined, allow the integral step of each matching to be chosen. Suppose its two slopes, in $(x,s)$ coordinates, are specified rational functions of one common rational parameter, evaluated away from poles. Feasibility of the array is decidable. This includes all parallel directions at once, or one fixed rational direction with the other arbitrary. With two independent rational parameters the same argument decides existence on the region of generic matrix rank for each labeling. Exceptional algebraic curves remain.

**Eliminating the step lengths.** 
Orient every matching pair arbitrarily and write $d_e=\Delta x_e$. For one matching with slope $\lambda$ the necessary and sufficient tests are

$$
\Delta s_e=\lambda d_e,\qquad d_e\ne0,\qquad
       v_2(d_e)=v_2(d_{e_0})\quad\text{for every edge }e
$$

with one fixed reference pair $e_0$. Indeed, if the slope is $a/b$ in lowest terms with $b>0$, every integral displacement in $(x,s)$ equals $m_e(b,a)$ for an integer $m_e$. All $m_e$ have the same binary valuation $l$ precisely under the displayed test. Then $2^l(b,a)$ is an integral step with odd multipliers. Returning to $(s,t)$ uses a unimodular transformation. If the slopes agree, enforce the additional requirement of different binary levels by requiring unequal valuations of the two reference projections. The denominator $b$ is then common.

**Separating equations from local conditions.** 
Enumerate the finite labeling data as in the fixed-step argument. Point coordinates form a vector $Y$. Equal lists, equal polygon or pair projections, and the two systems of slope equations are homogeneous linear equations

$$
C(T)Y=0
$$

after clearing slope denominators. Here $T$ is the rational parameter. Any further required equality of projections can be included in the labeling. Express distinctness by disjunctions of nonzero coordinate differences. Include nonzero reference projections and the necessary slope exclusions. Treat equal and unequal slopes separately. For the parallel family use the extra level test above.

All remaining array conditions can be checked at $2$ and $p$ on open sets. Require coordinates integral at both primes. At $p$ use the stated residues modulo $p^{\alpha+1}$. If $\alpha$ is free, divide the original integral coordinates by $p^\alpha$ to use level zero, which does not change any binary comparison. At $2$, if $\beta$ is free, introduce a nonzero local scalar $b_*$ integral at two, of valuation $\beta$. Require each pair difference divided by $b_*$ to be a unit and polygon differences divided by $2b_*$ to be integral. This also works in the absence of pairs. Fixed levels use fixed powers instead. Equalities of finite valuations are unit tests on ratios. Divisibility conditions accepting a zero numerator are still open because the valuation ring is open. Nonzero tests and nonvanishing denominators are open as well.

**Decision on a rank chart.** 
Compute the rank $r$ over $\mathbb Q(T)$ by elimination. Choose any nonzero $r$-minor $D(T)$, using $1$ if $r=0$. Where $D$ and all slope denominators are nonzero, solving for pivot coordinates expresses every solution uniquely as $Y=B(T)U$ with $U$ free. The other equations follow since all larger minors vanish identically. Exclude also the roots of the slope difference numerator if that polynomial is nonzero. If the slopes agree identically, keep the entire chart with the parallel condition.

Substitute this parametrization. At each prime $\ell=2,p$ the existence of local parameters is a first-order question over $\mathbb Q_\ell$. We use the fixed-prime decidability theorem of Ax and Kochen and independently Ershov, as described in the references. In the ring language membership of $y$ in $\mathbb Z_\ell$ can be expressed by asking whether $1+\ell y^2$ is a square for odd $\ell$, or $1+8y^2$ for $\ell=2$. For integral $y$ the square root lifts from one, using the odd derivative at odd primes or the criterion of being one modulo eight at two. The latter follows by lifting an odd root modulo $2^k$ for $k\ge3$ by adding either zero or $2^{k-1}$ to correct its square modulo $2^{k+1}$. Negative valuation gives an odd negative valuation of the expression, except at $v_2(y)=-1$, when it is three modulo eight. This proves the tests. Ratios are handled by multiplication and nonzero denominators.

Both local answers must be positive, and together they suffice. Around each local solution take an open box in the free variables, including the parameter, preserving the local tests. A local auxiliary variable can be held fixed. Rational vectors meet both boxes simultaneously. Indeed multiply both local centers by a common power of $2p$ to make them integral at the respective primes, choose integer coordinates by the Chinese remainder theorem to the required precisions, and divide back. The rational solution $Y$ obtained by substitution is integral at $2,p$. A common positive multiple of its denominators can therefore be chosen coprime to $2p$ and congruent to one modulo $p^{\alpha+1}$ by modular inversion. Multiply $Y$ by this integer. The equations, nonvanishings, binary tests and cell residues persist. The step construction now supplies integral vectors. If an explicit witness is desired, rational enumeration after a positive decision terminates by this argument.

**Exceptional parameters.** 
For one parameter the omitted zeros of nonzero polynomials are finite. List their rational roots by the rational root theorem, discard poles, and solve the remaining constant matrices by the same local argument. A defined parameter value at infinity can be handled separately. This proves the decision assertion. For two free slopes the chart argument still works verbatim with a pair of parameters. Taking all maximal minors leaves only the common rank-drop locus and the separately treated parallel locus. The former is contained in a finite union of plane algebraic curves when the generic rank is positive. A supplied rational parametrization can be tested on its image by the one-parameter result. The argument does not assume that every exceptional curve has such a parametrization or that local points alone guarantee a rational point on a curve. No enumeration of all labelings at arity thirty-six is claimed.

## An obstruction for rectangular coefficient lists

Let $P,Q>1$ be multiplicatively independent integers. Take finite sets $I,J$ of nonnegative integers containing zero, of sizes $r,s\ge2$. Use all coefficients $P^iQ^j$ for $(i,j)\in I\times J$, each multiplied by every member of the same fixed nonempty list of positive integers. Choose signs independently in the list of coefficients. For each fixed number of progressions, the approximation error defined at the start is bounded below by a positive constant times $n^h$ for large $n$. The constants need not be effective. We give the compression, valuation and kernel arguments in detail. These methods and the coprime case are due to Jamar Johnson in the cited work. The two successive convolutions below keep separate coordinates for primes that divide both bases.

**Compression of the progressions.** 
Suppose there is a sequence with error $o(N)$ where $N=n^h$. Write $C=\prod_v k_v!$, $\Delta=V_c(n)-\#S_c(A)$. Permutations of equal signed coefficients partition the input into $V_c(n)$ orbits with at most $C$ elements each, and $CV_c(n)=N+O(N/n)$. A set of outputs $W$ receives at most $C(\#W+\Delta)$ inputs. In particular if $A'$ consists of the inputs in any progression of length $m$,

$$
(\#A')^h\le C(1+(m-1)\textstyle\sum_\nu|c_\nu|+\Delta)
$$

by restricting every position to $A'$. Pass to a subsequence on which lengths divided by $N$ have limits and discard the progressions of length $o(N)$. The others have lengths comparable to $N$. Each receives a positive fraction of inputs by the symmetric difference bound.

For two retained progressions $a,b$, fixing all positions except the first allows a positive fraction of first inputs to map into $a$ after a translation. Do this separately for the second position and $b$. Their product with unrestricted remaining inputs still has positive density, so some progression $c$ receives a positive fraction of this product. Fixing all but the first position again, a positive fraction lies in a preimage of an intersection of translates of $a,c$. If the steps are $d_a,d_c$ this intersection has length at most $1+O(N\gcd(d_a,d_c)/\max(d_a,d_c))$ by the least common multiple rule. The preimage under multiplication by the coefficient is a progression no longer than this. The previous inequality bounds the reduced step ratio. The same holds for $b,c$, hence for $a,b$, by multiplying the reduced ratios. The least common multiple $d$ of all retained steps therefore has bounded ratio to each. Split by residues and merge overlapping or adjacent pieces of equal residue to obtain boundedly many disjoint progressions with common step $d$.

Divide inputs and outputs by $dN$. The output law differs by $o(1)$ in total variation from the measure of mass $C/N$ at every progression point. Filling orbits to $C$, removing excess orbits and adjusting the union cost $O(1/n)$, $C\Delta/N$ and $o(1)$ respectively. By fixing all but one input, cover all but $o(n)$ input points by boundedly many intervals of bounded length. Assign each covered point to one interval and write it as left endpoint plus bounded offset. Replace the endpoints by variables. Require that every pair of fully covered input tuples with outputs in the same progression preserve their output difference. This consistent linear system has boundedly many columns, bounded integer coefficients and bounded right sides. Set nonpivot variables to zero and solve on an invertible minor. Its integer determinant has modulus at least one, so the new endpoints are uniformly bounded. Send uncovered points to zero. Each used output progression is translated as a whole, unused ones can be translated to start at zero, and overlaps after translation count with multiplicities. The new output agrees with the corresponding pushforward except on tuples of probability $o(1)$.

Pass to a weak limit of the compactly supported input laws and limits of all translated endpoints. Products converge weakly, and the output limit has a finite step density of heights in $C\mathbb N_0$ by Riemann sums. Grouping the additional multipliers gives independent compactly supported $Y_{ij}$ with identical characteristic function moduli, since changing signs conjugates factors. Their weighted sum with weights $w=P^iQ^j$ has this step density.

**A univariate factor.** 
Let $F_{ij}(u)=\mathbb E e^{uY_{ij}}$. By analytic continuation $G(u)=F_{ij}(u)F_{ij}(-u)$ is independent of the indices. Put

$$
H(u)=u\prod_{i,j} F_{ij}(wu),\qquad
 J_*(u)=H(u)H(-u)=-u^2\prod_{i,j}G(wu).
$$

Integrating the step density writes $H=c_0 e^{\tau u}L(e^{\beta u})$ where $\beta$ is an integer basis of the group of exponent differences and $L$ is an integral Laurent polynomial. Also $H(0)=0$ and $H'(0)=1$.

We need the following elementary division fact for finite exponential sums with real exponents. If their quotient is entire it is bounded in each closed vertical strip. Otherwise translate vertically along a sequence with unbounded values, taking convergent subsequences of the phases and real parts. The limiting denominator is nonzero as a function by independence of distinct exponentials. A small circle around the limiting real part avoiding its zeros and the maximum modulus principle give a contradiction. Far to the left, factoring the lowest denominator term and expanding geometrically gives an absolutely convergent series with locally finite exponents bounded below in the generated group. Vertical long averages after multiplication by $e^{-\lambda u}$ recover each coefficient. Rectangular contour integration using the strip bound moves the average to any vertical line. Far to the right the highest terms give growth at most $O(e^{C_1\Re u})$, so coefficients with $\lambda>C_1$ vanish. This proves the quotient is a finite exponential sum in the same group.

For each $w$ choose some other $w'\ne w$. The single quotient $\big(\prod_w J_*((w/w')u)\big)/J_*(u)$ is entire since the corresponding numerator copies supply all $G(wu)$ and the order at zero suffices. Clear the rational scale denominators by $T$. The division fact gives a Laurent polynomial in $e^{\beta u/T}$. Rational independence gives the resulting identity in independent variables. Thus on the smooth germ $L(e^x)=0$ at the origin some $L(e^{a x})$ vanishes identically for $a=\pm w/w'$. Indeed the product vanishes and the local analytic graph has an integral domain of germs. The graph over its tangent space has no first nonlinear homogeneous term of degree $j\ge2$, as otherwise $a^j=a$. The germ is a hyperplane with integral normal by differentiation of $L$. Choose unimodular coordinates using the primitive normal, orienting the corresponding first exponent $\xi$ positively. The first variable minus one divides $L$ exactly once. Let $m_t$ be the multiplicity of the cyclotomic polynomial of order $t$ in this first variable. It counts the pure factor at any primitive root by rationality, $m_1=1$, and the support is finite.

**Window of zeros.** 
Use all primes dividing $PQ$ as separate coordinates. Write $A,B$ for the valuation vectors of $P,Q$ and $M(z)=m_{\prod_p p^{(-z_p)_+}}$. It vanishes when a coordinate is below a fixed $-L_0$. Write $[v]$ for translation of the argument by the valuation vector of $v$. Let $w_*=P^{\max I}Q^{\max J}$, and set

$$
\mathcal A=\sum_w[w],\qquad \mathcal B=[1/w_*]\mathcal A-1,\qquad
 \mathcal E_k=[1/w_*]\sum_{\ell=0}^{2k}(-\mathcal B)^\ell .
$$

Then $\mathcal E_k\mathcal A=1+\mathcal B^{2k+1}$. Every term of $\mathcal B$ decreases the coordinate sum and increases no coordinate. Thus $g=\lim_k\mathcal E_k M$ stabilizes pointwise, has the same lower cutoff and satisfies $\sum_{i,j}g(z+iA+jB)=M(z)$.

For $t=n\prod_p p^{z_p}$, $n\ne0$ integral and coprime to $PQ$, we have

$$
0\le 2g(z)\le\operatorname{ord}_{u=2\pi\mathrm i t/\xi}G(u).
$$

Indeed, let translations now act multiplicatively on functions by rational dilations, with negative coefficients denoting reciprocal factors. Applying $\mathcal E_k$ to $J_*$ gives a nonzero constant times

$$
u^{2d_k}G(u)\,(\mathcal B^{2k+1}\star G)(u),\qquad
 d_k=\frac{1+(rs-1)^{2k+1}}{rs}.
$$

Here $d_k$ is the coefficient sum of $\mathcal E_k$. The expression is entire and all tail factors are eventually nonzero at the specified point since the dilations tend uniformly to zero. Clearing the dilations by a common denominator $T$ gives a Laurent polynomial by the division fact. In the first variable the pure multiplicity at $e^{2\pi\mathrm i t/T}$ is exactly $2(\mathcal E_kM)(z)$, since the dilation $\lambda$ contributes $m_{\operatorname{den}(\lambda t)}$ from each sign, with denominator in lowest terms. Nonzero power substitutions are unramified there and preserve nonzero Laurent polynomials in the other coordinates. This multiplicity is nonnegative and restriction to the exponential curve can only increase it. Thus a positive $g(z)$ forces Fourier zeros at $t/\xi$ for all the sites.

**Two groups of primes.** 
Split primes into $U,V$ across a strict gap in the slopes $B_p/A_p$, with infinite slopes last. Such a gap exists by independence. Put $d=A_U$, $e=B_V$, $D=\prod_U p^{A_p}$ and $E=\prod_V p^{B_p}$. These are coprime integers larger than one. The numbers $\ell=\max_U B_p/A_p$, $b=\max_V A_p/B_p$ satisfy $\ell b<1$. Choose positive $\alpha,\gamma$ with $\alpha>\ell\gamma$ and $\gamma>b\alpha$. For large $L$ call $(a,c)$ interior if both entries differ from $(\alpha L,\gamma L)$ by at most a sufficiently small fixed multiple of $L$. The strict inequalities then have margins linear in $L$. Use a slightly smaller neighborhood whenever shifts are needed.

Write $z=(v,w)$ in these groups, $k_D(v)=\min_U\lfloor v_p/A_p\rfloor$ and define $k_E(w)$ analogously. Put

$$
X(z)=\sum_{j\in J}g(z+jB),\qquad
 Y(z)=\sum_{i\in I}g(z+iA).
$$

In the nonnegative orthant each window contains exactly one unit, so $g=XY$. To solve $\sum_{i\in I}X(z+iA)=M(z)$ for the highest term, back substitute using the lower cutoff. Only $M(z-tA)$ for $0\le t\le k_D(v)+L_0+1$ can occur in $X(z)$, since beyond that bound a shallowest coordinate kills every term. Thus $X(v,w)=X_0(v)$ once $w\ge(k_D(v)+L_0+1)A_V$. Symmetrically $Y(v,w)=Y_0(w)$ once $v\ge(k_E(w)+L_0+1)B_U$. On nonnegative arguments

$$
\sum_{i\in I}X_0(v+i d)=1,\qquad \sum_{j\in J}Y_0(w+j e)=1 .
$$

For a fixed sufficiently large $C_0$, truncating $v,w$ from above at $ad,ce$ coordinatewise determines the entire window whenever

$$
k_D(v)<a-C_0,\qquad k_E(w)<c-C_0 .
$$

Indeed any unknown coordinate in the first group remains nonnegative in the back substitutions for $X$. Unknowns in the second group remain nonnegative by $c>ba$ with linear margin. Only the negative parts matter for $M$. For $Y$ use $a>\ell c$. Increasing $C_0$ absorbs all fixed shifts in the window. The same argument determines the one-group marginals under the respective single depth restriction.

**Interior estimate.** 
Project the law of any $Y_{ij}/\xi$ to the circle to get $\mu$. Write $H_m$ for the order $m$ subgroup, $U_0$ for an arc of length $\delta$,

$$
u(m)=\sum_{x\in H_m}\mu(U_0+x),\quad
 \theta=1/(rs),\qquad B_\delta=(\delta\log(2/\delta))^\theta .
$$

For $m\delta$ small, $u(m)\ll B_\delta m^\theta$. Indeed the pushforward under multiplication by $m$ puts this mass on $mU_0$. Sum $rs$ independent copies with weights $P^iQ^j$. An arc of length $O(m\delta)$ receives at least $u(m)^{rs}$. At frequency $k\ne0$ the characteristic function has modulus $O(1/(m|k|))$ by the common moduli and the step density. A translated Fejer kernel of order $n\asymp1/(m\delta)$ with sufficiently small proportionality constant is at least a constant times $n$ on the arc. Its integral is $O(1+m^{-1}\log n)$, giving the claim. Set $L=\lfloor c_*\log(1/\delta)\rfloor$ with $c_*$ sufficiently small that all subgroup orders used below, including fixed multiples, are at most $\delta^{-1/2}$. Their logarithms are $O(L)$ with constants chosen before $c_*$.

We show for interior $(a,c)$ that

$$
u(D^a E^c)\ll B_\delta (D^a E^c)^\theta e^{-\epsilon L}
$$

for some $\epsilon>0$. Along $d$ the binary sequence $X_0$ is periodic from its initial point, with a common period for all rays. Indeed each state of length $\max I$ determines the next and previous bits by the window rule, so the finite state recurrence is reversible on its occurring states. Take a large period multiple $R$, put $N=D^R$, and let $\mathcal S$ consist of nonzero residues whose first-group valuations $v$ satisfy $k_D(v)<R-C_0$ and $X_0(v)=1$. Truncation makes this independent of the lift. It is symmetric. Except for the boundedly many multiples of $D^{R-C_0-\max I}$, each frequency is sent into $\mathcal S$ by some multiplier $D^i$.

If a probability on $H_N$ has Fourier zeros on $\mathcal S$, the sum of $r$ independent copies weighted by $D^i$ has at most a bounded number of nonzero Fourier coefficients. Its atom at zero is $O(1/N)$ by inversion. Thus the original atom is at most $(C/N)^{1/r}$. Maximizing this atom with equality constraints for normalization and the indicated sine and cosine moments is a feasible finite linear program. Its dual minimizes the constant term of a polynomial dominating the indicator of zero. By strong duality and division by this positive constant we get a nonnegative trigonometric polynomial $\Phi$ on $H_N$, with mean one, spectrum in $\{0\}\cup\mathcal S$ and $\Phi(0)\ge(N/C)^{1/r}$. Obtain $\Psi$ for $M_1=E^{R'}$ analogously. Fix the periods large enough to choose

$$
N^\theta<\beta_1<\Phi(0),\qquad M_1^\theta<\beta_2<\Psi(0).
$$

First take $a,c$ multiples of $R,R'$ and put $A_0=D^aE^c$. On the first axis use

$$
\sigma_k=\sum_{x\in H_{N^{k+1}}}(\Phi(N^k x)-1)\delta_x
$$

and on the second use $\sigma'_l$ defined with $\Psi,M_1$. Summing along fibers shows that the first multiplier is supported on frequencies $N^k n$ with $n\bmod N\in\mathcal S$. For $0\le k,l\le H_*=\lfloor c_1 L\rfloor$ with small fixed $c_1>0$, a common surviving frequency $n$ gives depths of $A_0n$ in $[a,a+(k+1)R)$ and $[c,c+(l+1)R')$. Both marginals have stabilized by the linear margins. Periodicity and the spectra force both to be one, so $\widehat\mu(A_0 n)=0$. The pushforward of $\mu$ by $A_0$ convolved with $\sigma_k*\sigma'_l$ is the zero measure by Fourier uniqueness.

Sum these identities on $A_0U_0$ with weights $\beta_1^{-k}\beta_2^{-l}$. Coprimality gives a unique pair of axis coordinates at each center. At a point first appearing at layer $t$, the first undiscounted coefficient is at least $-1$, and every later coefficient is $\Phi(0)-1$. Its discounted sum is $O(\beta_1^{-t})$ and nonnegative unless $t>H_*-C_1$ for a fixed $C_1$, since $(\Phi(0)-1)/(\beta_1-1)>1$. The second axis has the same property. The origin coefficient is bounded below by a positive constant. For first levels $t,v$ the aggregate arc mass is at most $u(A_0N^{t+1}M_1^{v+1})$. Thus the coarse bound gives

$$
\frac{u(A_0)}{B_\delta A_0^\theta}
 \ll\sum_{\substack{0\le t,v\le H_*\\\max(t,v)>H_*-C_1}}
       (N^\theta/\beta_1)^t(M_1^\theta/\beta_2)^v .
$$

Both ratios are below one. Rounding the exponents up to period multiples costs bounded factors by divisibility monotonicity. This also allows multiplication by fixed integers supported on the chosen primes.

**From the interior to one face.** 
For positive integers $A_0,M_0$ on these primes and weight $T=P^iQ^j$, take the following nonnegative measure on $\mathbb Z/M_0\mathbb Z$ and average under all units:

$$
\rho_T(j)=\sum_{\substack{x\in H_{A_0M_0}\\ A_0x=j/M_0}}
 (T_*\mu)(TU_0+x).
$$

Here $T_*$ denotes the multiplication pushforward. The mass at zero is $u(TA_0)\ge u(A_0)$ and the total is $u(TA_0M_0)$ by taking preimages. For the unnormalized Fourier transform put $s_k=\gcd(k,M_0)$, $b_k=\gcd(M_0,\operatorname{rad}(M_0)s_k)$. Then

$$
|\widehat\rho_T(k)|\le u(TA_0 b_k)\ll B_\delta(A_0 s_k)^\theta .
$$

Indeed unit averaging at modulus $p^j$ annihilates a point $x$ unless $p^{j-1}$ divides $kx$, as is seen by subtracting the sum over multiples of $p$ from the complete sum. Surviving points have additive order dividing $b_k$ and the set of primes is fixed. Moreover $\widehat\rho_T(k)=0$ if $\widehat\mu(TA_0 t)=0$ for every integral lift with $\gcd(t,M_0)=s_k$. To see this replace the arc by a variable Borel set. In the weighted translation sum the circle Fourier coefficients contain a character sum on $H_{A_0M_0}$ forcing the frequency to be $A_0 t$ with $t\equiv\pm k\bmod M_0$ before unit averaging. Averaging preserves the indicated gcd class, so Fourier uniqueness gives the assertion.

For $b'\mid E^c$ put $A_0=D^a b'$, $m=D^{\lfloor\kappa L\rfloor}$, $n=E^c/b'$, $M_0=mn$, with $\kappa$ small enough to stay interior on increasing $a$ by $\lfloor\kappa L\rfloor$ and $\kappa\log D<rs\epsilon$. Use frequency pairs $(f,k)$ modulo $m,n$ with respective gcds $s_f,s_k$. Mark a frequency as terminal in its coordinate if $m/s_f\mid D^{C_0}$ or, respectively, $n/s_k\mid E^{C_0}$. There are boundedly many terminal frequencies per coordinate. All lifts $t$ with the same gcds have valuations of $A_0t$ truncated at the enlarged interior corner equal to

$$
a d+v_U(s_f),\qquad v_V(b's_k).
$$

Here $v_U,v_V$ are valuation vectors. This holds even if $b',n$ are not coprime. A nonterminal coordinate satisfies the corresponding strict depth restriction.

Set $W=*_{i\in I}\rho_{P^i}$ and $Z(y)=W(0,y)$. If both coordinates are nonterminal and $Y_0(v_V(b's_k))=1$, then $\widehat W(f,k)=0$. Indeed the first depth is at least $a$, so $Y$ has stabilized to $Y_0$. Truncation fixes the same index $i$ with $g(z+iA)=1$ for all lifts. This common choice is necessary to kill a factor. Inverting in the first coordinate and using $r\theta=1/s$ yields

$$
|\widehat Z(k)|\ll B_\delta^r(A_0s_k)^{1/s}
 \begin{cases}
 m^{-(1-1/s)},&k\text{ nonterminal and }Y_0(v_V(b's_k))=1,\\
 1,&\text{otherwise}.
 \end{cases}
$$

The first case retains only boundedly many frequencies. The second uses $m^{-1}\sum_f s_f^{1/s}\le\sum_{d'\mid m}(d')^{1/s-1}=O(1)$.

Enlarge the second terminal thickness to $C_0+\max J+1$. Outside this range each $E^jk$ is originally nonterminal, and the second marginal window forces at least one improved factor. Indeed the valuations after adding $je$ to those of $b'$ times a lift give $v_V(b'\gcd(E^jk,n))$ on truncation. Also $\gcd(E^jk,n)\le E^js_k$. Inside the enlarged terminal range use instead

$$
|\widehat Z(k')|\le\|W\|_1
 \ll B_\delta^r(A_0mn)^{1/s}e^{-r\epsilon L}
$$

for all $k'$ by the interior bound. Convolving the pushforwards of $Z$ under the multipliers $E^j$ and retaining the all-zero input gives

$$
\begin{aligned}
 u(A_0)^{rs}&\le Z(0)^s\le n^{-1}\sum_{k\bmod n}
     \prod_{j\in J}|\widehat Z(E^jk)|\\
 &\ll B_\delta^{rs} A_0\left[\tau(n)m^{-(1-1/s)}+m e^{-rs\epsilon L}\right].
 \end{aligned}
$$

Here $n^{-1}\sum_k s_k\le\tau(n)$, the divisor count. For $n=1$ use just the interior estimate. All divisor counts are polynomial in $L$ on this fixed set of primes. Thus both terms decay exponentially. This proves the interior bound with a possibly smaller positive exponent for $D^a b'$ uniformly in $b'\mid E^c$. Interchanging the two groups gives it also for $a'E^c$, $a'\mid D^a$.

**Return to the origin.** 
Take $A_0=1,M_0=D^a E^c$ and convolve all $rs$ measures. Outside both terminal ranges the window and truncation supply one fixed zero factor. In a terminal range the corresponding group of prime exponents of $Tb_k$ differs from the full group by bounded amounts. Round up that group to the full shifted power and bound the other by a divisor of its shifted power. The resulting multiple is $O(s_k)$, so the one-face bound saves $e^{-\epsilon_1 L}$ on every factor for some $\epsilon_1>0$. Inversion at zero now yields

$$
\mu(U_0)^{rs}\le M_0^{-1}\sum_{k\bmod M_0}
 \prod_{i,j}|\widehat\rho_{P^iQ^j}(k)|
 \ll B_\delta^{rs}\tau(M_0)e^{-rs\epsilon_1 L}.
$$

Since $L$ is proportional to $\log(1/\delta)$ up to rounding, each site gives mass $O(\delta^{\theta+\epsilon_2})$ to intervals of length $\delta$ for some $\epsilon_2>0$. Fixed scaling and projection preserve this upper bound. Near the left endpoint of the weighted sum every site must be within $\delta$ of its own left endpoint since the weights are positive. Independence gives $o(\delta)$ mass, whereas the first positive step gives a positive multiple of $\delta$. This contradiction proves the obstruction.

## A six-edge lower bound for two slopes modulo three

Here both slopes $\lambda,\eta$ in $(x,s)$ are rational, distinct, integral at three and congruent to $2$ modulo three. We prove that there are at least six crossing edges in total, with the colors counted separately. This removes the need for a closed group or a prescribed color without crossings in this residue class. We also obtain a reduction to one slope parameter for some other labelings.

#### Counting incidences.

Call a cell intact if both matchings stay in the cell at all four points. A noncrossing edge is internal to a cell by integrality. Modulo three after the common scaling, a crossing changes the two cell indices by the same nonzero amount, because $\lambda\equiv1-\lambda\equiv2$, and likewise for $\eta$. Each crossing therefore stays on a line $i-j=\mathrm{constant}$ and leaves both its row and its column. Each color has an even number of crossing ends in each cell.

In an intact cell the two matchings form a parallelogram. Indeed a common edge is impossible and the two displacements sum to zero separately on the alternating cycle. In particular the marginal lists are centrally symmetric. The four $x$ values have a unique minimum and a unique maximum since both edge projections are nonzero. The group containing the cell therefore has either four polygons or two polygons at distinct levels. With two polygons at $A,B$ the remaining pair has level $(A+B)/2$ by symmetry.

Suppose there are at most five crossings. Every row and column contains an intact cell. Otherwise the three cells of one row or column would each contribute at least two crossing ends, with no edge counted twice. Thus every marginal list is centrally symmetric. A group with four polygons has constant cell mean. In a group with two distinct polygon levels, any cell in which just one whole matching stays internal also has pair level $(A+B)/2$, by the central symmetry calculation in the crossing count. Both coordinate projections are nonzero for each of our slopes. Call a cell of this group exceptional if its pair level differs from that midpoint. Both colors must cross there.

At most one group has constant cell mean, since the common mean would identify its residue. If only one color crosses, any group with two distinct polygon levels has constant mean. The other nonconstant groups have no intact cell and cost at least three crossing edges each when counted by half the number of incident ends. This is impossible. If both colors cross, each has two or three crossing edges. On any active line a color needs at least two edges by evenness at every cell. Hence each color uses just one line. Each line meets a group once, so each group has at least one intact cell. The two or more nonconstant groups must therefore have two distinct polygon levels and an exceptional cell. The two active lines must coincide. In each of two such groups there is exactly one exceptional cell and two intact cells. The exceptional cells have different rows and different columns. In each exceptional cell each color uses exactly two crossing ends, since the even positive degree there is at most three. Thus one internal edge of each color remains.

#### The possible marginal shapes.

For an intact cell of such a group put $d=|A-B|/2>0$. Its four $x$ values have offsets $-d,0,0,d$ about their mean. Both parallelogram steps have absolute $x$ projection $d$. After centering, the marginal lists, with independent choices of signs, are

$$
       \tfrac d2(\pm\lambda\pm\eta),\qquad
       \tfrac d2(\pm(1-\lambda)\pm(1-\eta)).
$$

The two groups have a common intact row in the sense that each has an intact cell in that row. Equality of the nonzero diameters of its $s$ lists gives the same $d$ for both groups. Each row and column of either exceptional cell is covered by an intact cell of the other group. Consequently the two displayed lists apply in each exceptional cell as well.

Divide centered coordinates by $d$. Denote the two slopes by $a,b$. Label the four positions of the first list by the sign vectors of $(\pm a\pm b)/2$ and use the analogous labeling for the second list with parameters $1-a,1-b$. These are labels of positions even if some values coincide. In each list mark the two positions belonging to the repeated $x$ level. The two marked differences have equal absolute value because their sum with the appropriate signs is zero. The remaining two $x$ levels differ by two.

In one list call the marked pair opposite if its sign vectors differ in both signs, and adjacent if they differ in just one. An adjacent pair in the first list has gap $|a|$ or $|b|$ and its complement has the same gap. For an opposite pair the two gaps are $|a+b|$ and $|a-b|$ in some order. In the second list the same rules hold with slopes $1-a,1-b$. If both pairs are opposite, the two marked $x$ values sum to zero after centering. Since they agree, their level is the mean of the cell, hence the midpoint of the other two levels. This contradicts exceptionality.

If both pairs are adjacent, their common gap must be one. Indeed the two remaining coordinate differences each have the same absolute size as the marked differences and must sum to a number of absolute value two. Thus one of $a,b$ has absolute value one and one of $1-a,1-b$ has absolute value one. With the assumed residues, this forces the unordered pair $\{-1,2\}$.

Suppose only the first pair is opposite. The remaining gap in the adjacent list equals the marked gap in the opposite list. Thus two signed numbers, one from $\{\pm(a+b)\}$ and one from $\{\pm(a-b)\}$, sum to a number of absolute value two. This forces $|a|=1$ or $|b|=1$. By the residues and relabeling take $a=-1$. Then $b\equiv2$ at three and $b\ne-1$. The adjacent gap is a unit at three. The marked first gap must be $|b-1|$ because $|b+1|$ is divisible by three in the sense that $b+1$ is in $3\mathbb Z_{(3)}$. The common gap cannot equal two, since $b=3,-1$ are excluded. The marked positions of the second list therefore have values $1\pm(1-b)/2$ up to simultaneous reversal of both coordinates. The marked $x$ levels are both one. The other positions have second coordinates $-1\pm(1-b)/2$ and first coordinates $\pm(1+b)/2$. The choice giving difference two between the two remaining levels is unique, since $b\ne\pm1$. The four points in $(x,s)$ coordinates are

$$
 \left(1,\tfrac{b-1}{2}\right),\quad
 \left(1,\tfrac{1-b}{2}\right),\quad
 \left(0,\tfrac{1+b}{2}\right),\quad
 \left(-2,\tfrac{-1-b}{2}\right).
$$

The five slopes between different levels are $-1,-b,b/3,1/3,(1+b)/2$. Equality with $b$ would require $b\in\{-1,0,1/3,1\}$, all excluded. Thus the required internal edge of slope $b$ is missing. If only the second pair is opposite, interchange $s,t$. This replaces each slope by its complement to one, preserving both the residue condition and distinctness, so the same argument applies.

It remains to test the unordered pair $\{-1,2\}$. Both centered lists are $-3/2,-1/2,1/2,3/2$. Index the first in increasing order by $i=0,1,2,3$, the second by a permutation $\pi$. Thus $x_i=i+\pi(i)-3$. Among the 24 permutations, the ones with a repeated nonzero value and remaining difference two are exactly

$$
 0132,\quad1023,\quad1320,\quad2130,\quad3021,\quad3102 .
$$

To reproduce the list, choose the two equal positions $i<j$, impose $\pi(i)-\pi(j)=j-i$, and try the two orders of the leftover entries. Testing $j-i=\rho(x_j-x_i)$ for all six pairs gives respectively no slope, no slope, $-1$, $2$, $2$, $-1$ among the required slopes $\rho\in\{-1,2\}$. No permutation admits both internal edges. This proves the crossing bound.

#### A decision consequence without fixing the residues of the slopes.

Consider any labeling with nonparallel slopes and two distinct polygon levels in a group having an exceptional cell. Suppose its row and column lists inherit the displayed shapes with this same $d$ from intact cells with two distinct polygon levels. This is guaranteed, for example, when the group has an intact cell and a chain of such intact cells, linked by common rows or columns, reaches each of those two lists. Along the chain the positive diameters propagate $d$. The adjacent and opposite cases above, before any use of residues in the case split, force at least one of the two slopes to lie in the set $\{-1,0,1,2\}$. These are eight explicit rational lines in the two-slope plane. These can each be parametrized by one rational variable. The one-parameter decision procedure above now includes the rank drops on those lines. This last reduction uses no congruence of the slopes to $2$. It leaves labelings without the indicated inheritance condition and gives no exhaustive classification at arity thirty-six.

## An exclusion by the common binary valuation

This argument concerns the exceptional cells with inherited lists just described. It does not use a congruence of either slope at three. We spell out a local version to distinguish assumptions on a single cell from the global classification.

#### Proposition.

Let the two distinct rational slopes be $a,b$. Suppose $a,b\notin\{0,1\}$, so both coordinate projections of each direction are nonzero. In each of two cells use coordinates $(s,t)$ and $x=s+t$. Translate the cells separately to center their coordinates. Assume the following conditions.

1. One cell is a parallelogram with two steps of $x$ projection $d>0$ and slopes $a,b$ in $(x,s)$. Its repeated middle level is a pair.
2. In the other cell the $s$ and $t$ lists are the respective centered lists of the first, counted with multiplicity. A marked pair has equal $x$ values and the two remaining $x$ values differ by $2d$ in absolute value.
3. The second cell contains an edge of each slope between unequal $x$ levels. The absolute $s$ differences of the two repeated pairs have the same finite binary valuation.

Then the marked level in the second cell is its center. In particular that cell cannot be exceptional. The two internal edges need not be disjoint from one another.

#### Binary scale.

Divide both cells by $d$. The centered lists are

$$
           (\pm a\pm b)/2,\qquad (\pm(1-a)\pm(1-b))/2
$$

with signs chosen independently within each list. The repeated pair in the parallelogram has $s$ gap $|a-b|$ in these units. Dividing both gaps by the same quantity preserves equality of their binary valuations. In the residual array it is enough that the lists come from intact cells of the indicated common scale, since each such cell has the same reference gap and every designated pair has valuation $\beta$ before scaling.

Suppose the marked level is nonzero. Two opposite choices in the sign lists force a centered level. If both choices are adjacent, the equal gaps and the remaining difference two require a slope of absolute value one and a slope whose complement to one has absolute value one. Excluding zero and one leaves the unordered pair $\{-1,2\}$. The two centered lists then both consist of $-3/2,-1/2,1/2,3/2$. In increasing order of the first list, encode the second by the permutation of $0,1,2,3$ shifted by $-3/2$. Checking the six repeated-position choices and the possible orders of the remaining two entries gives the complete table below. The second row records the available slopes among $-1,2$.

$$
\begin{array}{c|rrrrrr}
\text{permutation}&0132&1023&1320&2130&3021&3102\\ \hline
\text{available}&\varnothing&\varnothing&-1&2&2&-1
\end{array}
$$

Indeed $x_i=i+\pi(i)-3$ and an edge from $i$ to $j$ has slope $(j-i)/(x_j-x_i)$ for unequal levels. Neither the table nor its conclusion needs a residue assumption.

#### One opposite choice.

Exchange $s,t$ if necessary to put the opposite choice first. This complements both slopes to one and preserves the repeated-pair gaps in absolute value because the two points have equal $x$. The two complementary gaps in the first list are $|a+b|,|a-b|$. The adjacent gap in the second list agrees with the marked gap in the first and does not change on passage to the other pair. The remaining $x$ difference has absolute value two. It is one of $|\pm(a+b)\pm(a-b)|$, so after relabeling $a=-1$.

The marked first gap is either $|b-1|$ or $|b+1|$. It must equal one of $2,|1-b|$. Consider first $|b-1|$. The selected second coordinates can be written $1\pm(1-b)/2$ after simultaneous sign reversal. This also covers $|1-b|=2$, when one value in the list is repeated. The remaining two points must be paired to give gap two, since the alternative gives $2|b|$ and $b\ne\pm1$. Thus the points in $(x,s)$ are

$$
 (1,(b-1)/2),\quad (1,(1-b)/2),\quad (0,(1+b)/2),\quad (-2,-(1+b)/2).
$$

The slopes between unequal levels are $-1,-b,b/3,1/3,(1+b)/2$. Only $b=1/3$ can supply an edge of slope $b$ under the hypotheses. But the marked gap is then $2/3$ and the reference gap is $4/3$. Their binary valuations differ by one.

If the marked first gap is $|b+1|$, equality with $|1-b|$ would give $b=0$. Equality with two gives $b=1$ or $b=-3$, leaving only the latter. The first list has selected values $-1,1$ and other values $-2,2$. Up to simultaneous reversal the selected second values are $1,3$. The remaining difference two forces the four $(x,s)$ points to be

$$
          (2,-1),\quad(2,1),\quad(-1,2),\quad(-3,-2).
$$

The available slopes are $-1,1/5,-1/3,3/5,2$. None equals $-3$. This concludes the proof.

#### Scope and an independent check.

The argument does not provide the inherited lists or the two internal edges for every exceptional cell. It does not resolve the classification of all labels at arity thirty-six. To test the calculation independently, allow projections equal to zero as well. The gap argument still fixes one slope to $-1,0,1$ or $2$. For each of these four choices the program considers 24 ways to match the lists, six choices of the marked pair, two signs of the other difference and six choices for each edge. Each equality has degree at most two in the unknown slope. Interpolating at zero, one and two recovers the exact equations. Solve a nonzero equation over the rationals and retest each candidate in all conditions. If every equation vanishes identically, check whether a required nonzero value vanishes identically. Across 41472 labeled choices the unordered candidate pairs before the valuation and nonzero projection tests are

$$
 \{-1,0\},\quad \{-1,1/3\},\quad \{-1,1\},\quad
 \{0,2\},\quad\{2/3,2\},\quad\{1,2\}.
$$

Only $\{-1,0\}$ and $\{1,2\}$ pass the equal finite valuation test. These are local candidates with a zero projection. The enumeration does not assert their global realizability.

## Excluding one internal matching and one closed group at three

#### Statement.

In the residual array with $p=3$, suppose the directions are nonparallel, both slopes in $(x,s)$ are integral at three, and one matching is entirely internal to cells. Suppose its slope $\lambda$ is neither zero nor one. Then no group is closed under both matchings. The other slope $\eta$ may have a zero coordinate projection in $(s,t)$. In particular the lower bound of six in the earlier one-color argument cannot be attained under its extra closed-group hypotheses, regardless of how many edges are allowed to cross.

#### The six cells outside a proposed closed group.

Write $a_i,b_j$ for the means of the coordinate lists. Suppose $G_r$ is closed. Both matchings there are internal by integrality. Its three parallelograms supply centrally symmetric lists in every row and column. The group argument above gives four polygons or two at distinct levels. In the latter case the remaining pair is at the midpoint in each parallelogram. Thus

$$
                    a_i+b_{r-i}=M
$$

is independent of $i$. As proved in the crossing count, the six other cells must have even multiplicities at every $x$ level. In each there are exactly two levels, each twice, since the first matching is internal with nonzero $x$ displacement. The second matching must leave each such cell at two or four points. Indeed an intact parallelogram has a unique minimum in $x$.

Let $\delta_1,\delta_2$ be the binary valuations of the two step projections onto $x$, respectively. Every actual edge of its color has precisely that valuation. In one of the six cells put $D>0$ equal to the level separation, so $v_2(D)=\delta_1$. Translation along the first matching from the lower level to the upper one preserves the absolute $s$ gap $G$ of the two points on each level. We allow $G=0$. About the cell center the four points in $(x,s)$ are

$$
 \left(\epsilon D/2,\ \epsilon\lambda D/2+\sigma G/2\right),
                 \qquad \epsilon,\sigma\in\{-1,1\}.
$$

#### Three pairs of cells.

A crossing of the second color moves the indices along the nonzero direction $(\eta,1-\eta)$ modulo three. Each of the three parallel lines contains exactly one closed cell because the components of the direction sum to one. The other two cells can therefore send outside partners only to one another. Write $D',G'$ for the second cell's parameters. The number of crossing ends in each of the two cells is the same. Let $\Delta$ be the difference of their $x$ centers. We claim

$$
                            v_2(\Delta)=\delta_2 .
$$

To see this, use the invariant $s-\eta x$ of the second color and put $c=|\lambda-\eta|>0$. If two ends cross, the single internal edge joins opposite levels and needs $G=cD$. Indeed the two signs of the gap must be opposite to change the slope. The internal points are antipodal and have the central invariant value. The outer two have offsets $\pm cD$ in the invariant. Matching the two outside values forces equality of invariant centers and $D=D'$. The largest invariant has $x$ offset $\operatorname{sgn}(\lambda-\eta)D/2$ in both cells. Its crossing thus has projected difference $\Delta$.

If all four ends cross, the invariant centers again agree by averaging. The centered invariant list has the form $(\pm cD\pm G)/2$. Its largest absolute value and its smallest absolute value determine the unordered pair $\{cD,G\}$ with multiplicities, by taking their sum and difference. If $D=D'$, a largest value again forces identical $x$ offsets, even in a tie with $G=0$. Otherwise $G=cD'$ and $G'=cD$. Index the four matched values by signs of $cD$ and $cD'$. They are distinct. The first $x$ offset uses only the first sign, the second offset only the second sign. Hence the four projected differences are

$$
                         \Delta\pm D/2\pm D'/2 .
$$

All have valuation $\delta_2$. Subtracting two differing only in the first sign shows $\delta_1\ge\delta_2+1$. Since $D$ and $D'$ have the same valuation, every signed half-sum has valuation at least $\delta_1$. This proves the claim also in the exchanged case.

#### The parity contradiction.

For $\eta\equiv0$ modulo three the lines are rows. Removing the closed cell in each row leaves the three unordered pairs of columns exactly once. The three differences $\Delta$ are the three pairwise differences of the $b_j$ up to sign. For $\eta\equiv1$ use the $a_i$ instead. In the remaining case the lines have constant $i-j$. Write column $j$ as $r-l$. A line then fixes $i+l$, and its two outside cells correspond to $(i,l)$ and $(l,i)$ with $i\ne l$. Their means are $M+a_i-a_l$ and $M+a_l-a_i$. Thus the three differences are now the pairwise differences of the $2a_i$ up to sign. In all cases three rational numbers would have all three differences of the same finite binary valuation. Two successive such differences sum to a number of strictly greater valuation, which is impossible.

This excludes the stated configuration for all three residues. It does not dispose of arrays in which both colors cross, the first slope has a vanishing coordinate projection, or there is no closed group.

## Two coordinate directions are impossible

For every odd prime $p$ in the four-point residual array, the two slopes in $(x,s)$ cannot be zero and one. This statement even allows several labeled copies of a point inside one cell. We use the row and column multiplicities, the finite valuation of the gap in each designated pair and the odd multipliers of matching displacements.

#### Classifying a cell.

The slope-zero matching keeps $s$ fixed. A particular value of $s$ occurs in only one row by the residue condition. Its total multiplicity is $p$ times its multiplicity in the row list and is even by matching. Since $p$ is odd, each row multiplicity is even. By the slope-one matching the same holds for each column multiplicity in $t$. With four positions this allows only two types. Either the cell is a full two-by-two grid on two distinct values of each coordinate, or each point has even multiplicity. Indeed with two values on both sides the multiplicity matrix has row and column sums two, and with a single value on one side the conclusion is immediate.

The presence of a grid in any group makes the cell means constant throughout that group. Its smallest and largest $x$ levels have odd multiplicity. Each polygon contributes once at its level in every cell and the pairs contribute evenly. Thus every cell has these two odd levels and must itself be a grid. For four polygons the entire level list is common. For two polygons the odd levels are their two distinct levels and the two other positions form a pair. Central symmetry of the grid makes this pair the midpoint of those levels. In either case the cell means are equal. As shown in the common-mean argument, at most one group can have constant cell mean.

In each nonconstant group all cells therefore have even point multiplicities. There are no four-polygon groups among them. A pair with an equal $x$ level must have distinct $s$ values because its gap has finite valuation. If there were two different $x$ levels in such a cell, each would be occupied by two copies of one point. Neither could supply the required pair. There is at least one pair because there are at most two polygons. Hence all four positions have one $x$ level and consist of two copies of two distinct points. The two coordinate values in each list are necessarily paired in reverse order.

#### The common width.

Every row and column meets a nonconstant group. Thus all row and column lists have two distinct values, each twice. In a cell of a nonconstant group the width of the row list equals the width of the column list, by equality of the sums $s+t$. The bipartite graph of these equalities contains the complete bipartite graph on the rows and columns with at most one perfect matching removed. Any two rows have a common neighbor for $p\ge3$, so the graph is connected and all widths have a common positive value $D$.

Let $\delta$ be the binary level of the $t$ projection in the slope-zero matching and choose a primitive $2^{\delta+1}$th root $\zeta$. For each fixed $s$ the sum of $\zeta^t$ over its occurrences is zero because matched terms are opposite. A sum of an odd number of powers of $\zeta$ cannot vanish. After reducing exponents modulo the order, the monic polynomial $1+z^{2^\delta}$ would divide the sum polynomial over the integers, contradicting evaluation at one.

If there is no grid, fix the smaller $s$ value of any row. In each cell its two occurrences have identical $t$ values by even point multiplicity, even in a possible constant group. Division by two would give a vanishing sum of $p$ powers, impossible.

Otherwise the grid group meets each row and column exactly once. Write $T_j$ for the larger $t$ value in column $j$ and $z_j=\zeta^{T_j}$. In the row whose grid lies in column $j$, the smaller $s$ value is paired twice with $T_l$ in each other column $l$ and once with each of $T_j,T_j-D$ in the grid. Its vanishing sum gives

$$
                 2\sum_l z_l+(\zeta^{-D}-1)z_j=0
                         \qquad\hbox{for every }j.
$$

If the parenthesized coefficient is zero, the odd-sum obstruction applies. Otherwise all $z_j$ agree, forcing $2p-1+\zeta^{-D}=0$, impossible in modulus. This proves the exclusion without assuming that the points are distinct. A single coordinate direction together with a noncoordinate direction remains outside this argument.

## Compression and a restriction on the directions of the mask

#### Scope.

Distinct powers of an integer base after gcd removal, with the exponents tiling the integers, are necessary and sufficient for every prime or semiprime arity, including a prime square, with no initial equality of steps. We give a restriction on decompositions into independent groups of directions at any arity. The external inputs are Jamar Johnson's *When nearly maximal weighted sumsets fill arithmetic progressions*, version 2, specifically the theorems *Powers of a rational base* and *Rank and the equality case*, and the distinctness argument preceding the lattice identity. The other main input is the rectangular obstruction proved above. No priority claim for this combination is intended.

#### Step sizes.

The compression argument up to taking a common multiple in the rectangular obstruction uses only $h\ge2$ and nonzero coefficients. Indeed let $N=n^h$. The orbit bound there shows that any progression capturing a fixed positive fraction of $A$ must have at least $cN$ terms. All $h$ inputs can be restricted to this progression, their images have at most a constant times its length many values, and $\Delta=o(N)$. The approximating union has size $V_c(n)+o(N)$. Pass to a subsequence on which the lengths divided by $N$ converge. Discard lengths of order $o(N)$. Each retained progression has order $N$ terms, hence receives a fixed positive fraction of ordered inputs by the symmetric difference bound.

For two retained progressions choose the dense preimages in two different input slots. The joint restriction still has positive density by independence of the slots. Only $o(N)$ ordered inputs have outputs outside the retained union, by the orbit bound. Choose a third output progression receiving a positive fraction of the restricted tuples. Fixing all other slots separately for each of the original two slots produces at least $c'n$ inputs whose dilates by that slot's coefficient lie in an intersection of two translates. The preimage is contained in a progression of at most the length of the intersection. Its lower length bound and the least common multiple formula force both steps divided by their gcd to be bounded. Applying this to each original step and the third step bounds the reduced ratios of all pairs. The least common multiple divided by any one step is at most the product of the other reduced ratios. Splitting accordingly therefore costs only boundedly many pieces. With a single retained progression there is no comparison to make. This verifies the common-step hypothesis needed for necessity, since the question asks for existence of a sequence.

#### A product with groups of directions.

Write $V$ for the prime-exponent vectors of coefficient magnitudes. Rank zero is excluded by Johnson's rational-base theorem with all exponents zero. In positive rank use Johnson's distinctness result. In the notation of his lattice identity the obstruction to repetition can also be seen directly. For nonnegative integral $x$ one has $\sum_i k(x+v_i)=1$ with $k$ nonnegative and integral. Choose $x$ so deep that all $x+v_i-v_j$ are nonnegative. A positive summand at $x+v_i$ would be counted twice or more at $x+v_i-v_j$ if $v_j$ were repeated. Thus the mask has $h$ distinct terms.

By the cited rank theorem the factors of the mask with absolute value exceeding one at the all-ones point are, up to units,

$$
               \Phi_{\ell_j^{a_j}}(X^{d_j}),\qquad
               \prod_j\ell_j=h ,
$$

with $\ell_j$ prime. The directions $d_j$ are nonzero, primitive, nonnegative and span the difference space. Different factors may have the same direction.

Partition the indices into nonempty classes $J_1,\ldots,J_b$ whose rational spans are in direct sum. Set $H_i=\sum_{j\in J_i}\mathbb Z d_j$ and $h_i=\prod_{j\in J_i}\ell_j$. The coset calculation in Johnson's equality case works with whole classes. Reduce the exponents modulo the subgroup generated by the directions of any subcollection of factors. Each of those monomials becomes one, so that product of factors becomes the corresponding product of primes. The other factor of the mask has integer coefficients in the quotient group ring, even in the presence of torsion. Thus each coset count is divisible by the product of the chosen primes. Reversing all exponents only negates the coset labels.

Using every factor puts $V$ in a single coset of $\bigoplus_i H_i$. Subtract a representative and use the unique coordinates in this direct sum. Project to $H_i$ by forgetting all other coordinates. Applying the coset calculation to all classes except $J_i$ shows that each occupied fiber has size divisible by $h/h_i$. There are at most $h_i$ coordinate values. The product of the projection sizes is at least $|V|=h$ and at most $\prod_i h_i=h$. Therefore every size is maximal and every combination occurs, including when directions within a class are dependent.

#### Excluding two one-dimensional classes.

Suppose two classes are one-dimensional. In each, all primitive nonnegative directions agree. Its coordinate set is an integer set on this direction, of size $h_i\ge2$. Shift each of the two minima to zero. The two directions give multiplicatively independent integers $P,Q>1$ by taking the products of the coordinate primes to the indicated powers. For each choice of the other class coordinates, the value at both minima is an actual coefficient magnitude, hence a positive integer. These values are precisely common additional multipliers for the two-dimensional product. The rectangular obstruction permits arbitrary signs and excludes the result. In particular if the distinct directions are independent, group parallel directions together. Rank at least two is then impossible.

#### Consequences.

Write $r$ for the multiplicative rank and $\Omega(h)$ for the number of prime factors counted with multiplicity. For $r\ge2$ the preceding conclusion gives

$$
                  r+1\le\#\{d_j\}\le\Omega(h).
$$

For $h$ prime or a product of two primes this is impossible. In rank one take a primitive integral generator of the rational line of differences, oriented so that the corresponding product $R$ of prime powers exceeds one. This is possible by unique factorization. Differences are integral multiples of that generator by the Bezout identity for its coordinates. Subtract the least scalar coordinate. The magnitudes are $gR^e$ with $g$ the smallest magnitude, $R$ rational and minimum exponent zero. Johnson's rational-base theorem forces $R$ integral and the distinct exponents to tile $\mathbb Z$. The least magnitude is then the gcd. The digit construction gives the converse. In particular for $1,B^a,B^b,B^{a+b}$ with $B\ge2$ an integer and $a,b$ distinct coprime positive integers, apply the rational-base theorem directly with $R=B$. The tiling calculation in the first section gives exactly opposite parity.

For $2\le h\le23$, this leaves only $8,12,16,18,20$ for further examination by these arguments. At $8,12,18,20$ only rank two with three distinct directions remains. At $16$ the possibilities left here are rank two with three or four distinct directions and rank three with four. For general $h=p^k$, every remaining rank greater than one needs at least one more distinct direction than its rank and at most $k$ such directions. These are necessary restrictions. They leave the dependent masks to be analyzed.

## Removing a common direction in the nine-cell problem

#### Proposition.

Let $p=3$ in the residual array. A matching whose slope is neither zero nor one cannot be internal to every cell. In particular every noncoordinate matching must have a crossing between cells. The conclusion allows parallel matchings subject to the original distinct-level condition. It concerns the residual array and makes no claim that this array is a necessary reduction of every weighted sumset.

Write $\lambda$ for the internal noncoordinate slope and $\eta$ for the other one. If $\eta$ is not integral at three, its matching cannot leave any group, by the crossing residue test. This would close all groups under both colors. We can therefore assume that $\eta$ is integral at three. No such extra assumption on $\lambda$ is required.

#### A cubic identity for four positions.

For a list $w$ of four positions let

$$
 P(w)=(w_1+w_2-w_3-w_4)(w_1-w_2+w_3-w_4)(w_1-w_2-w_3+w_4).
$$

This is symmetric, as is seen by the three adjacent transpositions. In each cell number the positions so that $1,2$ and $3,4$ are the first matching pairs. For the last two contrasts in the product the $s$ contrast is $\lambda$ times the $x$ contrast and the $t$ contrast is $(1-\lambda)$ times the $x$ contrast. The first contrasts simply add. Hence

$$
                  P(x)=P(s)/\lambda^2+P(t)/(1-\lambda)^2 .
$$

This uses no division by a contrast. In particular the sum of $P(x)$ over the cells of a group is independent of the group because the right side uses each row and column once.

Suppose every group has some odd level. Here an odd level means an $x$ value occurring an odd number of times in a cell. Rescale both coordinates temporarily by $3^{-\alpha}$. The row and column means $a_i,b_j$ are integral at three with residues $i,j$, respectively. The group mean $\mu=\sum_i(a_i+b_i)/3$ is integral at three too, since the sum vanishes modulo three. A four-polygon group, if present, has constant cell mean and hence index congruent to $\mu$. Each of the two groups of indices different from $\mu$ modulo three must have exactly two polygons at distinct levels $A,B$, with the other two positions at a common level $C$ in each cell. Write $M_r=(A+B)/2$ in such a group. Then

$$
       P(A,B,C,C)=(A-B)^2(A+B-2C)
                   =4(A-B)^2(M_r-a_i-b_j).
$$

Averaging gives the same nonzero number $4(A-B)^2(M_r-\mu)$ for these two groups. The two differences $M_r-\mu$ are units with opposite residues modulo three. Their ratio would be a rational square. A rational square that is a unit at three has residue one, a contradiction. Thus there is an even group. Return to the original coordinates.

#### A parity and symmetry reduction.

A level with odd multiplicity in one cell of a group has odd multiplicity in all its cells, since every polygon contributes once per cell at a common level. Some group must have such a level. Indeed the mask of all points, counted with multiplicities, is divisible by both step binomials. They are coprime for nonparallel directions as in the group argument above. They are also coprime in the parallel case. In a primitive direction a common root of $1+z^a$ and $1+z^b$ would have order of binary valuation both $1+v_2(a)$ and $1+v_2(b)$, which are distinct. On projection to $x$ the resulting product has value four at one. If all coefficients were even, this product would still divide the halved mask over the integers by monic division after clearing Laurent units and signs. Its value four cannot divide $36/2$.

Choose an even group. In each of its cells the internal matching with nonzero $x$ displacement forces two distinct levels, each occupied twice. Both edges join the levels. They translate the lower pair by the same vector to the upper pair. Both marginal lists are therefore centrally symmetric, allowing repetitions. Since a group visits every row and column, all lists have this symmetry.

Every group with an odd level now has constant cell mean. With four polygons this is immediate. With two polygons at distinct levels the symmetry equations of the crossing count force the remaining pair to lie at their midpoint, since $\lambda$ and $1-\lambda$ are nonzero. There is at most one constant-mean group by the common mean and its residue. Hence there is exactly one group with an odd level, say $G_r$. Its cells have one common $x$ list and mean $M$. Both other groups have even levels and cannot have four polygons. In each such cell at least one same-level pair has finite gap valuation, so its absolute $s$ gap $G$ is positive. Translation makes that gap the same at both levels.

#### A common product of widths.

Write $a_i,b_j$ for the row and column means, so $a_i+b_{r-i}=M$. For a centered list of four numbers written $(\pm u\pm v)/2$ with both signs independent and $u,v\ge0$, the unordered pair of widths is unique. The maximum absolute value and the minimum absolute value give the two widths by sum and difference. Put $l=|\lambda|$ and $b_*=|1-\lambda|$. In an even cell with level separation $D$ the widths are

$$
                 \{lD,G\}\quad\hbox{and}\quad\{b_*D,G\}
$$

for the $s$ and $t$ coordinates, respectively. The product of row widths divided by $l$ and the product of column widths divided by $b_*$ are both $DG$. The six even cells form a connected cycle on the three rows and three columns. These six normalized products therefore have one positive value $K$.

#### The exceptional group.

In a cell of $G_r$ first consider two parallel matching edges of equal absolute $x$ length $d$. Orient them with increasing $x$. Their midpoints have coordinate differences $U,V$ in the two coordinates. The widths in the two lists are $\{ld,|U|\}$ and $\{b_*d,|V|\}$. Thus $|U|=|V|=K/d$. Opposite signs would put the two midpoints at the same $x$ level, making the entire list even. Hence $U=V$ and this cell is a parallelogram with one direction of slope $\lambda$ and the other of slope $1/2$ in $(x,s)$, allowing collinear sides.

If the two lengths $d_1,d_2$ differ, each matching edge joins opposite positions in each centered list. Indeed in a four-position centrally symmetric list any partition other than the opposite pairing has equal absolute gaps, by writing the list as $w,-w,z,-z$. Thus the $x$ list has offsets $\pm d_1/2,\pm d_2/2$. Its centered $s$ list has widths $l(d_1+d_2)/2,l|d_1-d_2|/2$, and the column widths have $b_*$ in place of $l$. Equality of the two normalized products forces $l=b_*$, so $\lambda=1/2$. Every centered point then has identical $s$ and second-coordinate offsets. This also follows for the equal-length case when $\lambda=1/2$.

#### When the choice of length varies.

If $\lambda\ne1/2$, only the equal-length case occurs. The common $x$ list in $G_r$ determines the unordered pair $\{d,2K/d\}$ by the width formula. To fix which width is the first one, note that $d$ has the prescribed binary valuation of the first step. If the two different widths are both admissible, we still need consistency across cells. In an even cell $(i,j)$ let $d_i,d'_j$ be the lengths in the two exceptional cells on its row and column. Then

$$
           \{lD,G\}=\{ld_i,K/d_i\},\qquad
           \{b_*D,G\}=\{b_*d'_j,K/d'_j\}.
$$

If $d_i\ne d'_j$ then $d_i d'_j=2K$. With no swap in either equality the lengths agree. With one swap the product would be $K/l$ or $K/b_*$, forcing $l=1/2$ or $b_*=1/2$. With two swaps the alternative is $ld_i=b_*d'_j$. The two exceptional cells at these indices also determine the even cell obtained by exchanging them, namely $(r-j,r-i)$ modulo three. The two-swap equation cannot hold in both orders for distinct positive lengths. Hence at least one order has a single swap, forcing $\lambda=3/2$ or $-1/2$ since $\lambda=1/2$ was set aside.

Write $\delta$ for the common valuation of the first projected edge lengths. In the varying case both possible widths $d_i,2K/d_i$ in the exceptional $x$ list have valuation $\delta$. They are distinct, so the four levels are distinct, all occupied by polygons. We have $v_2(K)=2\delta-1$ and $\beta=v_2(G)=\delta-1$ in every even cell. The $s$ coordinate of the lowest polygon in row $i$ is

$$
                a_i-\lambda d_i/2-(2K/d_i)/4.
$$

All these values agree modulo $2^{\beta+1}$. The change of the subtracted part on switching the lengths is $(2\lambda-1)(d_i-d'_j)/4$ up to sign, of valuation at least $\delta$, since $2\lambda-1=\pm2$. It follows that all $a_i$ agree modulo $2^\delta$. Congruences of rational numbers here and below mean inequalities on the valuation of the difference.

All even cell centers $a_i+b_j=M+a_i-a_{r-j}$ are then congruent to $M$ modulo $2^\delta$. Their levels have offsets $\pm D/2$ of valuation $\delta-1$. The exceptional levels, with offsets $(\pm d_i\pm(2K/d_i))/2$, are congruent to $M$. Thus at the binary split modulo $2^\delta$ the two classes have sizes 24 and 12, and agree modulo $2^{\delta-1}$. A second projection of valuation below $\delta-1$ is impossible. At valuation $\delta-1$ the sizes must agree. At any higher valuation no edge can leave $G_r$. Below we rule this out also for parallel slopes.

#### Obtaining a uniform parallelogram side.

Temporarily set aside the case just found that would close $G_r$. For $\lambda\ne1/2$ all remaining exceptional lengths are the same $d$. In an even cell the two width equations above give $D=d$. Indeed $D\ne d$ would require swaps in both lists and $l=b_*$. Hence $G=K/d$ throughout.

For $\lambda=1/2$, all exceptional cells have identical centered coordinate lists, since their two offsets agree pointwise and sum to the given $x$ offset. Their two positive widths $u,v$ are common to all rows and columns. An even cell has $\{D/2,G\}=\{u,v\}$. If $u,v$ have different valuations, $D/2$ must always be the one of valuation $\delta-1$, so $D=d$ and $G$ are common. If their valuations agree, both are of valuation $\delta-1$, and $\beta=\delta-1$. In this last case, when $u\ne v$, all four exceptional levels are distinct. The $s$ coordinates at the lowest level are $a_i-(u+v)/2$, so the same polygon congruence gives $v_2(a_i-a_j)\ge\delta$. The same 24 versus 12 argument forces $G_r$ closed, with exceptional offsets $\pm u\pm v$. Set this case aside too. When $u=v$ there is only one choice of $D,G$ anyway. This covers all possibilities. For $\lambda=1/2$ the exceptional points can be paired along the side of $s$ width $d/2$ since the two centered coordinates coincide. This pairing need not be the one originally specified.

#### The two cases set aside.

In each case the second valuation $\delta_2$ is strictly larger than $\delta$ and $G_r$ is closed. For nonparallel directions the proof in the section on one internal matching and one closed group applies verbatim. Its only use of integrality at three for the first matching was to keep edges in a cell once the group was closed, and the first matching here is already internal.

For parallel directions consider the three lines of slope $\eta$ on the index array. Each contains one cell of $G_r$ and two even cells. No second edge can be internal to an even cell, where every nonzero projected gap has valuation $\delta$. Thus the two even cells must send all their points to each other. In the varying case with $\eta=\lambda=3/2$ the lines are rows. The averages of the invariant $s-\eta x$ would agree in the two cells, forcing their column means equal. For $\eta=-1/2$ interchange the coordinates. For $\eta=\lambda=1/2$ the cells have indices $(i,r-l),(l,r-i)$. Their invariant lists about their respective means are two copies of each of $\pm G/2$. Equality of the lists gives equal widths $G$ and hence the same separation $D=K/G$. Their $x$ centers differ by $2(a_i-a_l)$ of valuation at least $\delta+1$ by the polygon congruence. Pairing opposite offsets would give a gap of valuation $\delta$, so the projected differences all have magnitude $|2(a_i-a_l)|$. As the three lines give all pairs, their common finite valuation is impossible. This disposes of both cases.

#### Removing the factor.

We may therefore write all four points in any cell, with multiplicity, as the two translates by $\pm h_0/2$ of its two residual points, where $h_0$ has coordinate components $(\lambda d,(1-\lambda)d)$. In $(s,t)$ coordinates the residual points are

$$
 (a_i,b_j)\pm(G/2,G/2)\quad\text{on }G_r,\qquad
 (a_i,b_j)\pm(G/2,-G/2)\quad\text{elsewhere}.
$$

This follows from the equal-length midpoint description and from translation of the two even levels. Each residual point has the original cell residues since it is a midpoint of two positions in the same cell and two is invertible at three.

Let $k$ denote the second step. Work in a lattice with a common denominator for all exponents, and denote its Laurent monomials by $X^w$. The mask is the residual mask times $X^{-h_0/2}(1+X^{h_0})$. The binomial $1+X^k$ is coprime to this factor, so divides the residual mask. In parallel directions this uses $v_2(d)=\delta$, unchanged even if the chosen pairing differs from the given one, and the distinct level of $k$. Enlarging the lattice changes both levels by the same amount. This still gives an actual matching. In each coset of $\mathbb Z k$ the coefficients of the residual mask along the integer translates have zero alternating sum, by expanding the product with $1+X^k$. Hence there are equally many even and odd positions counting multiplicities. Pairing them arbitrarily gives displacements that are odd multiples of $k$. In particular all projected gaps have one finite binary valuation.

#### Three lines.

The residual matching stays on lines of direction $(\eta,1-\eta)$ modulo three. Each line has one cell of $G_r$ and two even cells. In either even cell the two residual points have the same $x$ coordinate, so they cannot match each other. Counting ends forces at least one edge between those two cells. Either the exceptional points are paired internally or there is one edge between each pair of cells on the line.

For the invariant $s-\eta x$ the two even cells each have absolute gap $G$ and the exceptional cell has gap $|1-2\eta|G$. Internal matching requires the last gap to vanish. In the triangle case, traversing the three matches and the three within-cell differences gives a zero sum of signed gaps, so the last gap is zero or $2G$. Consequently $\eta$ is $1/2,3/2$ or $-1/2$.

For $\eta=3/2$ the lines are rows. On the required edge between the two even cells the absolute $s$ gap is $G$, since the row center is the same and the slope is nonzero. The difference between their column means thus has magnitude $2G/3$. As the exceptional cells occupy each column once, all three pairwise distances of the column means would be the same positive number. This is impossible on a line. For $\eta=-1/2$ interchange the coordinates. Finally $\eta=1/2$ gives lines of constant $i-j$. On writing $j=r-l$ the two even cells on each line correspond to $(i,l)$ and $(l,i)$ with $i\ne l$. Their $x$ difference is $2(a_i-a_l)$ up to sign. All three differences would have the same finite binary valuation, again impossible. The contradiction finishes the exclusion of an internal noncoordinate matching. The next two sections handle internal coordinate directions. The case in which both matchings move between cells is separate. A change of cell inside a group is possible for a slope not integral at three. For slopes integral at three the result forces a group crossing for every noncoordinate color.

[Sources and related work](references.md) / [Typeset source](article.tex)

## Scope of the argument

The new six-crossing bound uses distinct directions with both slopes congruent to two at three. The eight possible lines additionally require inherited marginal shapes. A specialization to these lines cannot exclude a rank-drop curve that has no such inheritance.

## Binary valuation of the marked pair

The common binary valuation excludes an exceptional marked pair if the two inherited marginal lists have the stated scale, both slopes occur on internal edges and neither slope is zero or one. The gap argument first reduces to eight lines, independently of the residues at three. Other labelings and rank-drop curves remain outside the result.

## Scope of the deduction

The new six-crossing bound uses distinct directions with both slopes congruent to two at three. The eight possible lines additionally require inherited marginal shapes. A specialization to these lines cannot exclude a rank-drop curve that has no such inheritance. The common binary valuation excludes an exceptional marked pair if the two inherited marginal lists have the stated scale, both slopes occur on internal edges and neither slope is zero or one. The gap argument first reduces to eight lines, independently of the residues at three. Other labelings and rank-drop curves remain outside the result. On the two outside cells of any line, a swap of unequal widths leaves four projected gaps. Two gaps differing by just one width force that width to have strictly higher binary valuation than the second step. This is the case where simply identifying matching widths would fail. When both directions are coordinate directions, even marginal multiplicities enforce a common width. Conditioning on a fixed row value then yields an impossible sum of roots of unity, for every odd prime. For an internal noncoordinate color, the cubic contrast average in two different residue groups would make a nonsquare unit a rational square unless there were an even group. The width analysis then removes a common binomial. The residual matching follows from zero alternating sums on each coset, including for parallel directions at distinct levels. Two colors moving between cells are outside this exclusion.

## An internal coordinate matching forces polygons in every group

### Proposition.

In the nine-cell residual array, suppose a matching fixes $s$ and is internal to each cell. Then no group can consist entirely of designated pairs. The same assertion holds on exchanging $s,t$. This excludes one branch of the residual-array problem. It does not establish the reduction of a general approximation problem to the array.

### Row signs and their first moments.

Suppose to the contrary that a group consists of pairs. The first matching gives even multiplicities in each $s$ list. A row without two distinct $s$ values differing at binary valuation $\beta$ would force four polygons in every group, since its cells could contain no designated pair. This contradicts the common-mean obstruction. Thus the two values in row $i$ each occur twice. Name them $s_{i,+}$ and $s_{i,-}$ by the bit at position $\beta$, with $+$ for a one. Put

$$
    a_i=(s_{i,+}+s_{i,-})/2,\qquad d_i=s_{i,+}-s_{i,-},\qquad D=\sum_i d_i.
$$

The signed differences can be negative. Since there are three, $v_2(D)=\beta$. Denote column means of $t$ by $b_j$ and the binary valuation of the first matching's $t$ displacement by $\gamma$.

If the other matching fixes $s$ too, its level must differ from $\gamma$. On each fixed $s$ fiber the two levels require a size divisible by four. Indeed the children of each coarser residue class have equal sizes and each size is even by the finer pairing. But a fiber has size six, since distinct rows have disjoint $s$ values. For a second matching that changes $s$, its $s$ displacement must have valuation $\beta$. Otherwise the six distinct row values with equal multiplicity six would be balanced at two different levels, again impossible after dividing out the multiplicity. More explicitly, at both levels each parent has equally many distinct values in its two children. The same divisibility argument then applies to the six values. Thus every second edge exchanges the signs. Write $\lambda$ for its nonzero ratio of $x$ displacement to $s$ displacement. We may exclude $\lambda=1$ by the result for two coordinate directions.

In each cell let $\delta_r$ be the mean $x$ at sign $+$ minus the mean at sign $-$, for $r=i+j$. This depends only on $r$. Every designated pair has one of each sign at equal $x$, and every polygon has a single sign and level throughout its group. Each second edge preserves $x-\lambda s$. Summing signed differences of its means gives

$$
                     \sum_r\delta_r=\lambda D\ne0.                 \tag{A}
$$

In fact $\lambda$ must be integral at three. Otherwise every second edge stays in its row by reduction modulo three after division of the coordinates by $3^\alpha$. Write $T$ for the multiset of all $t$ values in any one row, the same for every row. Its two sign lists in row $i$ are translates by $(\lambda-1)d_i$. Summation over that row gives $\sum_r\delta_r=3\lambda d_i$, so all $d_i$ coincide. The two lists are now determined uniquely by $T$ and the common translation. In Laurent polynomials this follows by cancellation of $1+z^{(\lambda-1)d_i}$, whose exponent is integral because an edge occurs. The sign lists restricted to one column are therefore independent of the row, as the columns are distinguished by $t$ residues. At a fixed column the difference of the $x$ means is then independent of $i$. This contradicts (A) and the zero difference in the paired group. Likewise $\lambda\equiv0\bmod 3$ would preserve each group. Summing over the paired group alone would give $0=\lambda D$.

### A cell with two polygons.

In the paired group the $t$ list of each column has, up to translation, the form

$$
                     \{0,d_i,G,d_i+G\},\qquad v_2(G)=\gamma,
$$

using the row $i$ of that group in the column. Indeed there are two paired $x$ levels and their difference is the vertical gap. In particular all column lists are centrally symmetric. We use the fact that the unordered absolute side lengths of a list $\{0,u,v,u+v\}$ are uniquely determined. Translate its minimum to zero and sort. The two middle entries are the absolute side lengths, also when entries coincide.

Consider a group with two polygons and $\delta_r\ne0$. Their levels are $X_+,X_-$, one of each sign, and $X_+-X_-=2\delta_r$. Denote the paired level in a cell by $T_0$. The four $t$ values are

$$
      T_0-s_{i,+},\ X_+-s_{i,+},\ T_0-s_{i,-},\ X_--s_{i,-}.
$$

Equating sums in the three possible partitions into opposite pairs gives, respectively, $\delta_r=d_i$, $2T_0=X_++X_-$, or $X_+=X_-$. The last is excluded.

Suppose first that some such cell is not at the midpoint. Then $v_2(\delta_r)=\beta\ge\gamma$, since $X_+-T_0$ and $X_--T_0$ both have valuation $\gamma$. For any midpoint cell the two positions at $T_0$ would be opposite in its $t$ list. Their gap would thus have the absolute value of a sum or difference of the two sides from the paired group. This has valuation $\gamma$ if $\gamma<\beta$ and strictly greater than $\beta$ if $\gamma=\beta$, impossible in either case. This argument also covers coincident values by taking the appropriate opposite positions. Consequently all rows have $d_i=\delta_r=d$.

If $\gamma=\beta$, the column list of a nonmidpoint cell has side lengths $|d|$ and $|X_-+d-T_0|$. The latter has valuation strictly greater than $\beta$. This contradicts the uniquely determined side lengths in the paired group. If $\gamma<\beta$, in every cell the vertical matching must take one element from each of the two translates $\{0,d\}$ and $\{G,G+d\}$ in the column list. Thus the difference of the $t$ means at the two signs is $-d,0$ or $d$, and $\delta_r$ is $0,d$ or $2d$ for every group. At least one group has zero and at least one has $d$. By (A), $\lambda$ is $1/3,2/3$ or $1$, all excluded above.

### One group with nonzero difference.

In the remaining case every two-polygon group of nonzero difference has its paired level at the midpoint in each cell. Hence the two signed $x$ lists are common throughout such a group. This also holds for a four-polygon group. Both give constant cell mean, which is possible in at most one group. By (A) exactly one group has a nonzero difference $\delta=\lambda D$. In each other group the two signed $x$ lists agree, since a two-polygon group of difference zero has equal polygon levels. A second four-polygon group is impossible by the common-mean obstruction.

Relabel the columns so the exceptional group consists of $(i,i)$. Subtract a common constant from $s$ and another from $t$ so the row means sum to zero and the exceptional cell means are zero. All residue tests below concern differences and are unchanged by these translations. Now $b_j=-a_j$. In the exceptional cells the variances of the two signed $x$ lists are equal. Indeed their $t$ means differ by $\delta-d_i$. If all these differences vanished then $\lambda=1/3$. Otherwise one column has distinct means for its two vertical pairs. Central symmetry then exchanges the pairs, so their spreads agree. To see this, any opposite pairing within one vertical pair would make both means the center. The common $x$ lists transfer the equality to all three cells. In ordinary cells equality of variances follows directly from equality of the lists.

For $Y=x-\lambda s$ the center in cell $(i,j)$ is $c_{ij}=(1-\lambda)a_i-a_j$. On any union of cells preserved by the second matching the difference of the sums of squared $Y$ values at the two signs is zero. By the variance equality this gives

$$
       \sum_{(i,j)} c_{ij}\big(\delta{\bf1}_{i=j}-\lambda d_i\big)=0. \tag{B}
$$

Taking the full array and using $\lambda\ne0,1$ gives $\sum_i a_i d_i=0$. If $\lambda\equiv1\bmod 3$ each column is preserved. In column $k$ equation (B) now gives $(1-\lambda)\delta a_k=0$, impossible since the row means are distinct. Thus $\lambda\equiv2\bmod 3$. The preserved lines are $j=2k-i$ in the relabeled indices, because the old column label is a constant minus $j$. Put $\tau_k(i)=2k-i$. Substitution in (B) yields

$$
                       \sum_i d_i a_{\tau_k(i)}=\delta a_k.        \tag{C}
$$

### The row gaps.

Write $H>0$ for the common absolute vertical gap in the exceptional signed lists. The two equal spreads give column $k$ the unordered side lengths $H,|\delta-d_k|$. In each ordinary cell of column $k$ the identical signed $x$ lists give the same column side lengths in the form $|d_i|$ and its vertical gap. Thus $|d_i|\in\{H,|\delta-d_k|\}$ whenever $i\ne k$. If all three absolute row gaps were distinct, $H$ would have to belong to every pair, a contradiction. If there are two distinct absolute gaps, for the two rows sharing an absolute gap the values $|\delta-d_k|$ must be equal, since both corresponding columns must contain both absolute gaps. As $\delta\ne0$ these two signed $d_k$ are equal. With only one absolute gap two signs must likewise agree.

All three signed gaps cannot coincide by (C). Denote the repeated signed gap by $d$ and the remaining one by $e$. The identity $\sum_i a_i d_i=0$ forces the row of $e$ to have mean zero. Shift the cyclic labels to give it index zero. The other means are $b,-b$ with $b\ne0$. Applying (C) to the line fixing the row of mean $b$ gives

$$
                   \delta=d-e,\qquad \lambda=(d-e)/(2d+e).
$$

### The line fixing zero.

The two ordinary cells on this line have common absolute vertical gap $J$, since the columns have identical sides $H,|\delta-d|=|e|$ and the ordinary first side is $|d|$. Their centers in $Y$ are $\pm(2-\lambda)b$ and their signed mean differences are $-\lambda d$. The exceptional cell has center zero and signed difference $\delta-\lambda e=2\lambda d$. The two full signed lists of $Y$ on this line agree. Sum $\exp(zY)$ over each list and subtract. Using the two positions at each sign in each cell and cancelling the common hyperbolic sine gives

$$
 \cosh(Hz/2)\cosh(\lambda dz/2)
       =\cosh(Jz/2)\cosh((2-\lambda)bz).
$$

Indeed a pair centered at $c$ with absolute gap $L$ contributes $2e^{zc}\cosh(zL/2)$. The cancellation is valid for real $z\ne0$ and the identity extends to zero. The product-to-sum formula, or the coefficients of degrees two and four, gives

$$
          \{H,|\lambda d|\}=\{J,2|(2-\lambda)b|\}
$$

as multisets. If $e=-d$, then $\lambda=2$ and the right side contains zero, impossible. Otherwise $|e|\ne|d|$. Since $\{H,|e|\}=\{|d|,J\}$, one has $H=|d|$ and $J=|e|$. It follows that $|e|=|\lambda d|$. The rational ratio $v=e/d$ therefore satisfies either $v^2+3v-1=0$ or $v^2+v+1=0$, with discriminants $13$ and $-3$. Neither is possible. This finishes the exclusion.

## Every matching must cross a cell boundary

### Claim and convention.
Under the nine-cell hypotheses of the matching problem, each of the two matchings has an edge with endpoints in different cells. We allow repeated positions with separate labels. The only case left by the noncoordinate obstruction is an internal matching fixing one coordinate. Exchanging $s,t$ preserves the hypotheses, since on a line of constant $x$ their differences are negatives. Suppose the first matching fixes $s$. Throughout this section $\lambda$ is $\Delta x/\Delta s$ for the other matching, the reciprocal of the slope convention used for $(x,s)$.

### Signs and levels.
By the preceding proposition every group contains polygons. The number of polygons is even, and four polygons give constant cell mean. Two groups cannot both have constant cell mean, since these means would equal the common group mean but have different residues at three. Thus at least two groups have two polygons each. In each row the pairing fixing $s$ gives even multiplicities. A designated pair in that row forces two distinct values $s_{i,+},s_{i,-}$, each twice, labelled by the bit at position $\beta$. The two polygons in any two-polygon group have opposite signs. In a four-polygon group two polygons have each sign. We use $a_i,b_j,d_i,D,\gamma$ as in the preceding proof. In particular

$$
 a_i=(s_{i,+}+s_{i,-})/2,\quad d_i=s_{i,+}-s_{i,-},\quad
 D=\sum_i d_i,\qquad v_2(d_i)=v_2(D)=\beta .
$$

Here $b_j$ is the column mean of $t$, and $\gamma$ is the valuation of each gap within a signed pair in a cell. The two-level divisibility argument for the six values of $s$ and for each fiber of size six applies without a paired group. The second matching changes $s$ and exchanges the signs. Hence $\lambda$ is defined and nonzero. The exclusion of two coordinate directions gives $\lambda\ne1$.

Index a cell by $r,j$, where $r=i+j$ in $\mathbb Z/3\mathbb Z$. Let $\ell_r$ be the difference of the two signed means of $x$, positive sign first. It depends only on $r$, because the pairs contribute equally and the polygons have fixed sign and level. The second matching preserves $Y=x-\lambda s$. On summing the signed differences we obtain

$$
                         \Lambda:=\sum_r\ell_r=\lambda D .
$$

In a group with two polygons, call their levels $M_r+\ell_r,M_r-\ell_r$ in sign order, and the remaining paired level $C_{rj}$. Set

$$
                   Q_{rj}=C_{rj}-M_r=2(a_{r-j}+b_j-M_r).
$$

The two signed gaps in $x$ are $Q_{rj}-\ell_r,Q_{rj}+\ell_r$, up to orientation. In the possible four-polygon group take $r=0$ by a cyclic shift, $M_0$ equal to its common cell mean and $Q_{0j}=0$. Write the two signed gaps there as $U-V,U+V$ with the same orientations in all three cells. Each gap has valuation $\gamma$.

### Column contrasts.
Double the four $t$ values after subtracting their common column mean. For this ordered list $y$, take the three linear forms

$$
 \tfrac14(y_1+y_2-y_3-y_4),\quad
 \tfrac14(y_1-y_2+y_3-y_4),\quad
 \tfrac14(y_1-y_2-y_3+y_4).
$$

Each adjacent transposition permutes the forms and changes either two signs or none. Thus their absolute values as a multiset and their signed product are column invariants. With $Q=Q_{rj}$, $\ell=\ell_r$ the list in a two-polygon cell can be ordered as

$$
                Q-d_i,\quad Q+d_i,\quad -Q+2\ell-d_i,\quad -Q-2\ell+d_i .
$$

Its contrasts are $Q,\ell-d_i,-\ell$. In a four-polygon cell the two pairs are $\ell_0-d_i\pm(U-V)$ and $d_i-\ell_0\pm(U+V)$. Their contrasts are $\ell_0-d_i,U,-V$. Consequently we may use the following triples for the two types.

$$
                    (Q_{rj},\ell_r,d_i-\ell_r),\qquad (U,V,d_i-\ell_0).
$$

Among the first two components one has valuation $\gamma$ and the other has larger valuation, possibly infinity. Indeed their sum and difference have valuation $\gamma$, so division of the sum and difference by $2^\gamma$ gives odd integers. On taking the two half-sums one obtains opposite parities.

Write

$$
 A_i=\sum_jQ_{i+j,j},\qquad B_j=\sum_rQ_{rj},\qquad
 T_k=\sum_jQ_{k+2j,j}.
$$

The formula for $Q$ is valid in every group. It gives $A_i=6a_i+\mathrm{const}$ and $B_j=6b_j+\mathrm{const}$, with possibly different constants. Each list has distinct entries. The $T_k$ are all equal since each sum uses every row, column and group once. The group sums $\sum_j Q_{rj}=6(\mu-M_r)$ are distinct because the $M_r/3^\alpha$ have different residues modulo three.

### Integrality of the ratio at three.
If $\lambda$ had negative valuation at three, then $\Delta x=\lambda\Delta s$ would force every second edge to stay in one row. Summing there gives $3\lambda d_i=\Lambda$, so all $d_i=d$. The positive and negative $t$ lists in each row are translates by the same integer $(\lambda-1)d$. Their union is independent of the row, hence so is each list, by cancellation of the nonzero Laurent polynomial $1+z^{(\lambda-1)d}$. Restriction to a column is determined by the residue of $t/3^\alpha$. Thus $\ell_r=\ell$ is constant. Now $\ell=\lambda d\notin\{0,d\}$, so equality of the contrast products forces $Q_{rj}$ to agree in the two-polygon groups for each $j$. Their group sums are distinct, a contradiction.

### A common absolute contrast.
We prove that $|\ell_r|$ is the same in all two-polygon groups and, if there is a four-polygon group, it belongs to $\{|U|,|V|\}$. The cases refer to the binary valuations; zero has valuation infinity.

*Case $\beta=\gamma$.*
If $v_2(\ell_r)=\gamma$, only $\ell_r$ has that valuation. Otherwise only $\ell_r$ has higher valuation. The count in a column determines the alternative and singles out this component. In the four-polygon group the component so singled out must be $U$ or $V$ since exactly one of these has valuation $\gamma$.

*Case $\beta<\gamma$.*
In an ordinary two-polygon group $d_i-\ell_r$ is the unique component of valuation $\beta$. If all groups are ordinary, write $|d_i-\ell_{i+j}|=h_j$. Summing squares at fixed $i$ yields

$$
                 3d_i^2-2\Lambda d_i+\sum_r\ell_r^2=\sum_jh_j^2 .
$$

The corresponding calculation at fixed $r$ gives a quadratic in $\ell_r$ with constant coefficients. Each list therefore has at most two values. If both have two, align their two singleton values in one column. This compares the singleton distance with the distance between the repeated values. A column where the singletons do not coincide compares both mixed distances with that same repeated distance. All four distances would be equal. Each of the two distinct $\ell$ values would then be the midpoint of the two $d$ values.

It remains here to consider $d_i=d$ and nonconstant $|\ell_r|$. The distances $|d-\ell_r|$ are constant and nonzero. If an $\ell_r$ vanishes, the list uses both $0$ and $2d$, giving $\lambda=2/3$ or $4/3$. Otherwise the product identity gives $Q_{rj}=f_r g_j$ where $f_r=1/(\ell_r(d-\ell_r))$ and $g_j$ is the column product, possibly zero. Constancy of $T_k$ forces one factor list to be constant. Indeed for a primitive cube root $\omega$,

$$
 0=\sum_k T_k\omega^k
   =\left(\sum_r f_r\omega^r\right)\left(\sum_jg_j\omega^{-2j}\right),
$$

and a real triple with vanishing first Fourier coefficient is constant. Either alternative makes all $A_i$ equal.

If group zero has four polygons, $d_i-\ell_0$ must account for the component of valuation $\beta$ in each column. For $r=1,2$ the remaining absolute pair is $\{|Q_{rj}|,|\ell_r|\}=\{|U|,|V|\}$. In particular $|Q_{rj}|$ is fixed in each group. As $b_{-i}=M_0-a_i$,

$$
 Q_{1,-i}+Q_{2,-i-1}=2(2M_0-M_1-M_2).
$$

The first summand cannot be constant, since the cyclic differences $a_{i+1}-a_i$ would then be constant and hence zero. It takes both signs of its fixed magnitude. Subtract the squares of the corresponding second summands to conclude that the displayed sum is zero. This proves equality of the two absolute $Q$ values and hence of the two absolute $\ell$ values.

*Case $\beta>\gamma$.*
Now $Q$ is distinguished in its column. When $\ell_r$ has valuation $\gamma$, both $\ell_r$ and $d_i-\ell_r$ have this valuation and $Q$ is the unique higher component. Otherwise $Q$ is the unique component of valuation $\gamma$. Consequently $\{|\ell_r|,|d_i-\ell_r|\}$ is invariant among the ordinary groups of each column. If two such groups have values $u,v$ with $|u|\ne|v|$, then $|d_i-u|=|v|$ and $|d_i-v|=|u|$ for every $i$, giving $d_i=u+v=d$. For $uv\ne0$ the products are $Q_{rj}uv$, forcing equal group sums. Otherwise ordinary groups use just $0,d$. With three ordinary groups the ratio is $1/3$ or $2/3$. With a four-polygon group the distinguished component is one of $U,V$, so $|d-\ell_0|$ is zero or $|d|$. Then $\lambda=(d+\ell_0)/(3d)$ is $1/3,2/3$ or $1$. All are impossible.

We now have a common $|\ell_r|$ in the ordinary groups. Suppose it is absent from $\{|U|,|V|\}$. Then $|d_i-\ell_0|=|\ell_1|$ in every row and $|d_i-\ell_r|$ for $r=1,2$ is the same constant, given by the nondistinguished member of $|U|,|V|$. Here the distinguished member is fixed since the valuation of $\ell_r$ is fixed. As $d_i\ne0$, opposite nonzero values of $\ell_1,\ell_2$ cannot give equal distances from $d_i$. Thus $\ell_1=\ell_2=u$. If the $d_i$ vary, two distinct values have midpoint both $\ell_0$ and $u$, forcing $|d_i-u|=|u|$ and hence $d_i=2u$ for every $i$. If $d_i=d$, equality of products again forces equal group sums unless $u=0$ or $u=d$. For $u=0$ we obtain $\ell_0=d$ and $\lambda=1/3$. For $u=d$ we have $\ell_0=0$ or $2d$ and $\lambda=2/3$ or $4/3$. This completes the contrast argument.

### The zero contrast.
If all ordinary $\ell_r$ vanish, group zero must have four polygons and $\ell_0=\lambda D\ne0$. In every ordinary cell the two signed $x$ lists coincide, since both contain $C_{rj},M_r$. Its $t$ list is therefore centrally symmetric. This proves central symmetry in every column. In the exceptional group the two signed $x$ lists are fixed across the group. A ratio divisible by three would preserve each group, and the ordinary group sum would yield $\lambda D=0$.

These are exactly the assumptions needed in the preceding argument starting with the relabeling of the exceptional group to $(i,i)$. In particular $\ell_0-d_i$ cannot vanish for every $i$, since that would give $\lambda=1/3$. Central symmetry in a column with unequal signed means makes the exceptional spreads equal, and the common signed lists transfer this equality to the other columns. Equation (B), the line identity (C) and the calculation on the line fixing zero therefore apply with $\delta=\ell_0$. They give the same contradiction. This step uses equality of lists even when the contrast product carries no sign information.

### Finite reduction for the nonzero contrast.
Write $\ell_r=e_r\delta$ in ordinary groups with $e_r=\pm1$, $\delta\ne0$. With three ordinary groups take $(e_0,e_1,e_2)=(\pm1,1,1)$ by choosing the majority value as $\delta$ and shifting the group labels. With a four-polygon group take $(e_0,e_1,e_2)=(1,1,\pm1)$ and leave $\ell_0$ free. Reorient its two gaps so that $U=q,V=\delta$. Reversing one gap interchanges $U,V$ up to simultaneous sign change, and reversing both negates both. Implement each shift by translating $t$ by a multiple of $3^\alpha$ and shifting the column labels accordingly. This leaves the sign convention for $s$ unchanged.

Set $V_{rj}=Q_{rj}$ in ordinary cells and $V_{0j}=q$ in a four-polygon group. Define $Z_{rj}=e_r(d_{r-j}-\ell_r)$. The column invariants, after deleting one copy of $|\delta|$ and dividing the product by $\delta$, say that $(V_{rj},Z_{rj})$ is one of

$$
                    (v,z),\quad(-v,-z),\quad(z,v),\quad(-z,-v),
       \qquad (v,z)=(V_{0j},Z_{0j}).
$$

This remains exhaustive when one or both remaining components vanish, since a common negation supplies either sign of the nonzero member.

Choose one operation for each of the six positions $r=1,2$, giving $4^6$ choices per sign pattern. The variables are $d_0,d_1,d_2,\delta$ and either $Q_{00},Q_{01},Q_{02}$ or $\ell_0,q$. The first components specify $V$ and hence $Q$, remembering $Q_{0j}=0$ in the exceptional group. The second components give six homogeneous linear equations. Add $T_0=T_1=T_2$.

Divide all variables by $3^{\alpha+1}$. They are integral at three since the levels in each group agree modulo $3^{\alpha+1}$ and so do the $s$ values in a row. Half-sums cause no difficulty at three. The quantities $A_i,B_j$ computed from these scaled variables satisfy

$$
               A_i-A_0\equiv 2i,\qquad B_j-B_0\equiv 2j\pmod3 .
$$

For example, the first difference equals $2(a_i-a_0)/3^\alpha$ in the original coordinates. Solve the linear equations by successive substitutions. Divide each nonzero projected equation by its coefficient gcd, choose a coefficient prime to three and eliminate that variable. Multiplying all free variables by this pivot clears denominators and preserves their full range over $\mathbb Z_{(3)}$. This proves inductively that testing the free coordinates modulo three loses no admissible point. Discard any space on which one of the required nonzero forms vanishes identically. These forms are

$$
             d_i,\quad D,\quad \Lambda,\quad \Lambda-D,\quad
             \delta,\quad V_{rj}\pm e_r\delta .
$$

The program checks the first four types before the residue test and the last two after it. No bound on the sizes of the original integers is imposed.

### Testing the remaining matching.
The dimension $m$ of each retained linear space is at most three. All coordinates are linear forms in its parameters. Up to a common translation, with the same scaling as above, the two positions of sign $\epsilon=\pm1$ in a cell have the following coordinates for $\tau=\pm1$.

$$
 \begin{aligned}
 6x&=A_i+B_j+3\epsilon\ell_r+3\tau(V_{rj}-\epsilon e_r\delta),\\
 6s&=A_i+3\epsilon d_i .
 \end{aligned}
$$

Indeed the cell center is $a_i+b_j$, the signed centers differ by $\ell_r$ and the two signed gaps were computed above. For $c=\lambda\bmod3$, each edge preserves $r-ci$ modulo three by the original residue conditions. Each of the three such lines contains six positions of each sign. Their projected lists of $6x-6\lambda s$ must agree with multiplicities.

Start a matrix over $\mathbb Q(X)$ with row $\Lambda-XD$. Each possible further row is the difference between two projected positions, using $X$ in place of $\lambda$. At a node with $k$ independent rows choose a nonzero minor of order $k$ and record all its rational roots. Its degree is at most $k\le3$. The linear and quadratic formulas and the rational root theorem suffice. Away from its roots the rank persists. Every row in the rational-function span remains in the span after specialization there, by solving on the chosen minor.

Stop a branch at full rank or when a required nonzero form belongs to this span. Otherwise partition the positions of each line by equality of projections on the kernel. Two positions are equivalent precisely when their difference row belongs to the span. If a class has more positive than negative positions, some positive position in it must match a negative position outside. All positive representatives in the class have the same projection on the kernel. Branch over the possible outside partners for one representative, adding its difference row. This increases rank. If no surplus exists, the classes are balanced and the program reports a potential solution. No such branch occurs.

For every recorded rational root consistent with $c$, omitting zero and one, restart from the first equation at that value over $\mathbb Q$. Include the possibility that the initial equation becomes zero. Repeat the class test using ordinary rational kernels. This restart covers rank losses at every depth, including zeros of a minor that do not actually lower rank. No further congruence filter on the kernel is needed for an exclusion.

### Enumeration and reproducibility.
The four rows below have $4096$ choices each. Columns $R$ and $K$ count the choices surviving through the residue test and through all nonzero-form tests, respectively. The next three columns split $K$ by dimension. The last column counts the rational restarts, with multiplicity across choices and residues.

$$
\begin{array}{c|c|rr|rrr|r}
\text{polygons in group zero}&(e_0,e_1,e_2)&R&K&m=1&m=2&m=3&\text{restarts}\\ \hline
4 &(+,+,-)&24&0&0&0&0&0\\
4 &(+,+,+)&6&6&0&6&0&6\\
2 &(-,+,+)&48&48&6&36&6&435\\
2 &(+,+,+)&18&18&0&18&0&34
\end{array}
$$

The supplied program `coordinate.py` obtains no balanced kernel, either generically or at any of the $475$ restarts. The companion `partners.js` processes labelled partners in order. If an identical partner is available it can be used first, since exchanging two equal projected values preserves any bijection. Otherwise the program tries every unused opposite position in the line. It reconstructs minors by interpolation at $0,1,-1,2$. This different tree has $474$ restarts and gives the same exclusion. The trees share $465$ triples of operation choice (including sign pattern), residue and rational value. Running `compare.py` verifies the union of $484$ triples in both programs. The program files and output tables are supplied with entry 162 and the study's coordinate supplement.

This rules out the internal matching. It does not decide configurations in which both matchings move between cells, or derive the nine-cell hypotheses from a general weighted sumset problem.

## Reproducing the coordinate exclusion

Run `python -B compare.py` with Python 3.11 or later and Node.js 24. Both engines independently enumerate the possibilities and then evaluate the union of the rational exceptions. The [transcript](comparison.txt) gives the counts. The [case list](slopes.json) is verified from the traces. The final comparison does not decide the case where both matchings move between cells.

## A finite test on conics of exceptional slopes

Fix one of the finite labellings of the nine-cell problem and use the two slopes as independent variables $s,t$ in the cleared linear system. The generic-rank test above can be extended to all exceptional curves of degree at most two, without a supplied parametrization. More generally, it suffices that each remaining irreducible curve over the rationals of degree $d>2$ have a specified rational point of multiplicity $d-1$ on its projective closure. This includes a cubic with a rational double point. This criterion applies to a labelling, not to the whole classification without further elimination.

### Separating the exceptional set.

Take the nonzero minors of generic maximal size. If the rank is zero there is no rank drop. Otherwise take their polynomial greatest common divisor and remove repeated factors from the list of its irreducible components. Dividing all minors by the original greatest common divisor leaves a family with no common curve. Its simultaneous rational zeros are effectively finite. Indeed choose a nonconstant member and a rational linear combination of the others coprime to it. Each of its irreducible factors excludes one proper linear subspace of coefficient choices, so enumeration finds a combination. A constant nonzero member instead gives no zeros. After an invertible rational linear change of coordinates one can arrange constant nonzero leading coefficients in the second variable by avoiding the zeros of both highest homogeneous parts. The resultant in that variable is nonzero. List its rational roots and solve the univariate equations over each one. This tests all residual points by constant matrices. Factoring over the rationals here is effective even by substituting the second variable by a power of the first larger than the first-variable degree. Every factor has that same degree bound in the first variable. Recover possible factors from the finitely many monic univariate divisors by decoding exponents, then check divisibility in two variables. Constant leading factors can be restored by normalization.

### An effective point search on a conic.

Homogenize and clear denominators to obtain a ternary quadratic form $Q$. A singular conic has a rational kernel point by elimination. A rational point off its singular locus would supply a rational line in it by joining the two points, so an irreducible singular conic needs only its singular locus checked. A product of rational lines is dealt with a line at a time.

For the nonsingular case let $H$ be the sum of absolute coefficients and take the least positive integer $b$ with $b^2>3H$. If a rational point exists then a nonzero integral zero exists with maximum absolute coordinate at most $b^2$. This is a version of the classical small-zero argument of Cassels, as discussed in [Fukshansky's survey, Theorem 1.1](https://www1.cmc.edu/pages/faculty/lenny/papers/cassels.pdf). Here is the descent for this particular bound.

Choose a smallest nonzero integral zero $x$, necessarily primitive. By permutation and sign let $x_1=\|x\|_\infty=M$. If $M>b^2$, place the fractional parts of $(j x_2/M,j x_3/M)$ for $0\le j\le b^2$ in the $b^2$ half-open squares of side $1/b$ in the unit square. Taking the difference of two indices in the same square gives $1\le l\le b^2$ and an integral $y=(l,y_2,y_3)$ with $e=y-lx/M$ satisfying $\|e\|_\infty\le1/b$. Here $e\ne0$ by primitivity and $e_1=0$, so $x,e$ are independent. For $B(x,y)=Q(x+y)-Q(x)-Q(y)$ set

$$
             z=Q(y)x-B(x,y)y=Q(e)x-B(x,e)e .
$$

The first expression is integral and has $Q(z)=0$ by expansion. If $z=0$, independence gives $Q(e)=B(x,e)=0$, so a two-dimensional subspace is contained in its orthogonal complement for a nonsingular ternary form, which is impossible. But the second expression gives $\|z\|_\infty\le 3HM/b^2<M$, a contradiction. Exhausting the stated box is now a decision.

### Returning to one parameter.

Move the point of multiplicity $d-1$ to $(0:0:1)$ by a rational projective transformation, taking any rational point for a smooth conic. The transformed equation has the form

$$
                  Z F_{d-1}(X,Y)+F_d(X,Y)=0 ,
$$

where the two binary forms are homogeneous of the indicated degrees. For every direction $(u:v)$ with $F_{d-1}(u,v)\ne0$, the residual point on the line through the center is

$$
   (uF_{d-1}(u,v):vF_{d-1}(u,v):-F_d(u,v)).
$$

No rational direction can annihilate both forms, since the entire line would then be a component. These points and the center therefore exhaust the rational points. Invert the transformation, keep the finite slope pairs, test the center and the omitted projective parameter separately, and apply the one-parameter procedure to the rational functions. For a line use its affine parametrization. All original conditions, including parallelism and nonzero tests, must be imposed again. This proof gives no decision on a remaining curve solely from local feasibility at two primes.

## Eliminating exceptional curves of geometric genus zero
There is a further effective case of the two-slope reduction. Assume that every remaining positive-dimensional exceptional component is geometrically integral over the rationals and that its smooth projective model has genus zero. The test terminates under this hypothesis without a supplied parametrization or a rational point at a singularity.

Fix such a component $C$. The normalization of its projective closure is a smooth projective curve over the rationals, since the field has characteristic zero. Geometric integrality gives constant field $\mathbb Q$. The curve is Gorenstein by smoothness. By the [Stacks Project, Lemma 53.10.3](https://stacks.math.columbia.edu/tag/0C6N), it is isomorphic over $\mathbb Q$ to a plane conic, necessarily nonsingular. It follows that some nonsingular rational conic $Q$ and $C$ have mutually inverse rational maps over $\mathbb Q$ on dense open subsets. This existence assertion does not presume a rational point on $Q$.

For an explicit terminating search, enumerate by increasing total description length triples consisting of an integral ternary quadratic form with nonzero determinant and two tuples of rational functions between affine charts of the two curves. Test that denominators are nonzero in the respective function fields. Clear denominators in both target equations and in the two compositions minus the identity. Remainder zero modulo the relevant irreducible equation checks each identity. Also check that substituted denominators in the compositions are nonzero. These finite polynomial tests recognize inverse maps, and the existence just proved guarantees success. Rational coefficients of arbitrarily large height enter the search because there is no fixed height cutoff.

Exclude from $C$ the points where the forward map leaves its chosen chart or either required denominator vanishes. Their rational points form a finite computable list, since each exceptional polynomial is nonzero modulo $C$. Use the coprime-resultant procedure and substitute those points directly into the fixed-slope test. On the complementary open set every rational solution maps to a rational point on $Q$. The small-zero test in this manuscript decides existence of such a point. If there is one, projection from it parametrizes $Q$ over $\mathbb Q$. Include the base point and the parameter at infinity separately. Compose with the inverse map and impose all original open conditions, excluding the poles. Any remaining feasible slopes are now covered by the one-parameter test. Conversely every accepted parameter is checked against the original equations and restrictions, so spurious points introduced on clearing denominators cannot enter.

This is a decision procedure on the indicated class of inputs. A positive-genus component need not terminate the map search. No classification of every residual labeling follows until the exceptional components themselves have been controlled.

## Crossing counts from the three cells on a line
We use the residual nine-cell hypotheses, with the colors counted separately. Call a cell intact if both colors are entirely internal there. For each step divide its integral coordinate vector by its content and reduce the primitive direction modulo three. A displacement between cells is on that direction: its integral multiplier of the primitive vector is divisible by $3^\alpha$ because some primitive coordinate is a unit at three. After division a crossing has nonzero multiplier modulo three. Thus each color has its own three parallel lines, with three cells per line.

### An exact test on one line.

Write $d_i=2-b_i$ where $b_i$ is the number of internal pairs of this color in cell $i$ on the line. The number of crossing ends there is $2d_i$. If $m_{ij}$ is the number of edges between two different cells, the three degree equations give

$$
                    m_{ij}=d_i+d_j-d_k,\qquad\{i,j,k\}=\{1,2,3\}.
$$

Consequently the sorted triples allowed by these equations are exactly

$$
 (0,0,0),\ (0,1,1),\ (0,2,2),\ (1,1,1),\
 (1,1,2),\ (1,2,2),\ (2,2,2).
$$

Indeed the largest entry cannot exceed the sum of the others, and the formula realizes each listed triple as a multigraph. It need not realize its geometric edge lengths. The total cost on this line is $\sum d_i$.

### Parallel directions.

For parallel steps at different binary levels the two projected levels in $x$ differ by the same amount since the common primitive projection is nonzero. In an intact cell, partition the four labels by residues modulo two to the power of the smaller level. Inside each class the coarser matching splits its children evenly and the finer matching pairs within each child. Any nonempty class therefore has size at least four. It consists here of two children of size two, with distinct $x$ values in each by the finer matching. Thus all four levels in the cell are distinct. Every point must belong to a polygon, so the group has four polygons. At most one group can have four polygons by the common-mean argument. Hence at least six cells fail to be intact, costing at least six crossing edges.

In case of equality exactly one group consists of intact cells and the other six cells each have just two crossing ends, of one color only. The common direction modulo three cannot preserve the groups, since then both matchings would preserve every group, already excluded above. Each line meets the intact group once, so its two remaining cells must be joined by two edges of the same color by the degree equations. Both colors occur by the internal-matching exclusion. Thus one color uses one such line and the other uses two, giving edge counts two and four. This is a necessary pattern, with no assertion of existence.

### A mixed pair of directions.

Suppose now that both primitive directions change both coordinates modulo three. Then at least six crossings are necessary also for distinct slopes. When neither direction preserves the groups, their residues are both proportional to $(1,1)$, so the two slopes in $(x,s)$ are integral at three and equal to two modulo three. The earlier six-edge argument applies. When both preserve the groups the joint preservation exclusion applies. It remains to treat one of each type.

Assume at most five crossings. Each color crosses and costs at least two edges. The group-preserving color can therefore use just one group. The transverse color can use just one line, meeting each group once. Every row and column contains an intact cell: otherwise the three cells there require at least six incident ends, and each crossing is counted at most once since neither direction fixes a coordinate modulo three. In an intact cell distinct directions force the alternating four-cycle to be a parallelogram, by summing its two displacements in each independent direction. Both marginal lists are centrally symmetric there. By inheritance they are centrally symmetric in every cell.

Consider either of the two groups unused by the preserving color. It has an intact cell. The unique minimum and maximum of $x$ in its parallelogram must belong to polygons. If there are four polygons, the cell means in this group are equal. Otherwise there are two distinct polygon levels $A,B$ and a repeated pair level $C$ in each cell. The internal preserving color must pair the two $C$ positions with $A,B$, since its projection is nonzero. Write $u=A-C$, $v=B-C$, and write $\lambda=\Delta s/\Delta x$ for this color. Both $\lambda$ and $1-\lambda$ are nonzero. If $|u|\ne|v|$, the two matched gaps in the $s$ list have different absolute lengths. Central symmetry must then pair the ends of each matched gap with one another: either alternative pairing of opposite positions would force equal absolute lengths. Their midpoints coincide, giving

$$
           s_1+\lambda u/2=s_2+\lambda v/2
$$

for the two positions at $C$. The same argument in $t$ replaces $\lambda$ by $1-\lambda$. Addition forces $u=v$, impossible. Thus $u=-v$ and $C=(A+B)/2$. All cells of this group again have the same mean. The two unused groups would both have constant means, contradicting the different group residues. This finishes the mixed case. Directions with a zero primitive coordinate modulo three are outside this last extension.

## Limit of the argument

For a fixed matching pattern, contract each cell to a vertex retaining the crossing edges of one color. The degree at each vertex is $4-2i$ for $i$ internal pairs. Each nonempty component therefore has a closed Euler tour, including two-edge parallel cycles. Since neither color can be internal, each color contributes at least two crossings. This prunes patterns before slope elimination but does not decide rational points on exceptional curves of higher degree.

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

[Descent on exceptional curves](Descent.md)

## Further results

[A coordinate obstruction for two matchings in nine cells](Additional-results.md)

For the case where one matching fixes a coordinate, the [separate paper](Directions.pdf) excludes both residual direction classes. Its [two programs](README.md#the-coordinate-obstruction) and expected output are local to this entry. This restriction leaves the two noncoordinate directions in the general problem.

## Parallel steps in the nine-cell model

Under the stated integral array hypotheses, two parallel matchings at distinct binary levels cannot both preserve rows, columns or groups. Only the diagonal residue direction with both coordinates equal and nonzero modulo three remains possible for parallel steps. The proof includes a construction showing why equal levels require different hypotheses.

[Proof](Parallel.md) / [PDF](Parallel.pdf) / [TeX](Parallel.tex)

## The diagonal direction at three

With a common binary valuation for the designated pair gaps and the corresponding congruence on each triangle, the diagonal case is excluded as well. Together with the companion proof this rules out two parallel directions of distinct binary levels with nonzero coordinate sum in the stated model. For two freely varying nonparallel directions the general classification is still open here.

[Paper](Fibers.pdf) / [TeX](Fibers.tex) / [Proof](Fibers.md)

Run **python -B fibers.py** with Python 3.11 or newer. The [calculation](fibers.py) and [counts](fibers.txt) cover the modulus-nine step. An independent [implementation](second.js) uses the inverse assignment and solves the two congruences for the majority values by search. Run **node second.js** with Node.js 20 or later and compare the [result](second.txt). Both computations are offline. The proof explains why these tests suffice for one branch and treats the other branches directly.

## Two nonparallel directions preserving the same rows

After normalization at three, suppose both matchings preserve rows and their steps have nonzero coordinates and nonzero coordinate sums. For nonparallel steps, their first-coordinate binary levels must then agree. Exchanging coordinates gives the column version. This uses the equal-sum pair and triangle structure without assuming the binary conditions on these pieces. The next two arguments treat equal levels. Configurations without a common preserved coordinate class are outside this result.

[Proof](Rows.md) / [Paper](Rows.pdf) / [TeX](Rows.tex) / [Examples](rows.py) / [Output](rows.txt)

Run **python -B rows.py** with Python 3.11 or later and assertions enabled. The program illustrates the two shapes of a row, the moment identities, the progression ambiguity without the valuation inequality, and the reflection obstruction. The proof does not use finite bounds on the displacements.

## Equal binary levels and the two slopes

Suppose both nonparallel matchings preserve the rows under the stated nine-cell hypotheses, the step coordinates and their sums are nonzero and the first-coordinate binary levels agree. The slopes have equal valuation at three and their quotient reduces to one modulo three. In at least two rows the four first coordinates are distinct and the alternating components are three quadrilaterals. The proof separates a possible twelve-cycle by using common column means and a finite test with exact rational arithmetic. The [common-axis argument](Common-axis.md) resolves the remaining mixed rows under these hypotheses. The unrestricted classification remains separate.

[Proof](Levels.md) / [Paper](Levels.pdf) / [TeX](Levels.tex) / [Rational calculation](levels.py) / [Output](levels.txt)

Run **python -B levels.py** in this directory with Python 3.11 or later and assertions enabled. The calculation in the reflected case does not impose any size cutoffs.

The [modulus-nine condition](Levels.md) shows that every sum residue modulo nine occurs an even number of times in each row. Run **python -B lift.py** with Python 3.11 or later and assertions enabled. The [program](lift.py) enumerates all lifts of the surviving nonzero parity vectors to modulus 27. Compare [the complete output](lift.txt). Vanishing of the projection modulo nine does not imply cancellation at the original integral exponents.

## A common preserved axis

Under the nine-cell hypotheses, two nonparallel matching steps with nonzero coordinates and nonzero coordinate sums cannot both preserve the rows or both preserve the columns. At unequal binary levels use the [row obstruction](Rows.md). At equal levels the [slope and residue reduction](Levels.md) produces two mixed rows. The [permutation proof](Common-axis.md) excludes all such pairs by interpolation of minors of degree at most four and exact tests of their rational roots. The result concerns a common preserved axis. It does not settle the unrestricted classification at arity thirty-six.

[Paper](Common-axis.pdf) / [TeX](Common-axis.tex) / [Permutation test](mixed_rows.py) / [Output](mixed_rows.txt)

Run **python -B levels.py**, **python -B lift.py** and **python -B mixed_rows.py** with assertions enabled under Python 3.11 or later. The last calculation checks 60,543 distinct pairs of an exceptional index and a permutation, and 35,824 additional instances at roots of the selected minors. These counts include the lower-rank cases.

## A rank-three exclusion for a deletion with all residue classes present

The deletion argument excludes further arity-36 configurations under the triple independence and coset hypotheses. It does not follow from the common-axis argument.

[Proof](Quotients.md) / [Combined manuscript](article.tex)

## A four-term relation in rank three

With every triple of directions independent, two binary matchings and two ternary line bounds force four translates of one rectangle. This removes the coset hypothesis in [the deletion test](Quotients.md) for this branch. The height test in the projected array gives necessary linear conditions only.

[Layer proof and height test](Layers.md) / [Combined manuscript](article.tex)

## Saturated cosets for three nonparallel directions

This test applies to a dependent triple of directions. Write $B_j(u)=1+X^u+\cdots+X^{(j-1)u}$. Suppose three pairwise nonparallel nonnegative integral steps $u,v,w$ span a plane. Let the mask of a finite set $W$ of distinct lattice points be divisible in the integer Laurent ring by $B_r(u)B_s(v)B_m(w)$, where $|W|=rsm$ and the lengths, in any order, are $2,2,3$ or $2,3,3$. Call deletion of $w$ saturated if exactly $m$ cosets of $H=\mathbb Z u+\mathbb Z v$ meet $W$. Any column may be tested.

The points are in one coset of the lattice of the three steps. Indeed group the mask product by cosets of that lattice. In each occupied coset its coefficient sum is a positive multiple of $rsm$. The same reasoning for $H$ and the first two factors shows that at most $m$ cosets are occupied, each with size divisible by $rs$. In particular saturation holds if the order of $w$ modulo $H$ is divisible by $m$. On every occupied line modulo $\mathbb Z w$ the parameter counts are equal across the $m$ residues by reducing the univariate mask modulo $T^m-1$. Different residues then give different $H$-cosets.

Translate a point of $W$ to the origin and project by a rational linear functional on the plane with kernel the line of $w$, scaled to take nonzero integral values $a,b$ at $u,v$. Write $v_p$ for the valuation at a prime $p$.

**Separation test.** Suppose deletion is saturated. If $v_r(a)<v_r(b)$ or $v_s(b)<v_s(a)$, the full support is a direct sum of three line sets along $u,v,w$ up to translation, of respective sizes $r,s,m$. Only the actual number of occupied cosets is required.

Indeed each coset has $rs$ points in integral coordinates along $u,v$ relative to a representative. Each occupied coordinate line in the first direction contains at least $r$ points by the same residue argument. The other direction gives at least $s$. Thus the two projections have exactly $r,s$ values and the coset is a full box. Its parameter lists represent all residues modulo their respective primes exactly once.

Suppose $t=v_r(a)<v_r(b)$. The first projected side has all its nonzero differences of valuation $t$, while every difference on the second side is divisible by $r^{t+1}$. Reduction modulo $r^{t+1}$ separates the first side and proves injectivity within each box. Every projected multiplicity over all boxes is divisible by $m$, since a projected fiber is a union of occupied lines modulo $\mathbb Z w$. Each box contributes at most one point. Thus all projected sets coincide. In a given residue the projected points form a translate of the second projected side. Normalizing its minimum to zero recovers that side. The residue minima recover the first side up to translation. Reversing the roles proves the other alternative.

The ordered projected sides, normalized to minimum zero, determine the original sides up to translation by division by the signed numbers $a,b$. The corners giving the common projected minimum differ along the line of $w$. There are exactly $m$ such points, so by the line count they even lie in one coset of $\mathbb Z w$. This proves the direct sum. Whenever the ordered sides are fixed in the arguments below, the same conclusion follows.

## Equal remaining primes without separation

Suppose $r=s=p$ and the deletion is saturated. Even when $v_p(a)=v_p(b)$, the two projected side sets, normalized to minimum zero, are the same in every box up to interchanging them. This is an unordered assertion. Interchange of unequal sets is not excluded.

For $p=2$ there are three boxes. The global projected minimum and maximum occur once in every box since their multiplicities are divisible by three and each is simple in a box where attained. There are at most four distinct projected values. The interior of a box consists of two simple values reflected about the midpoint or a double midpoint. Mixing these types requires at least five values. Thus all projected multisets coincide. The interior values relative to the minimum are the two side lengths counted with multiplicity.

For $p=3$ there are two boxes. Their projected multiplicities agree modulo two, so again the simple extrema are common. Subtract the minimum and divide by the common power of three in $a,b$. Each box now has projected multiset
$$
 \{0,x,L\}+\{0,y,M\},\qquad 0<x<L,\quad 0<y<M ,
$$
where each summand represents all three residues. In any residue there are three sums. Their sum is $x+L+y+M$, independent of the residue, because each term of either summand is used once. If some residue has three values of odd multiplicity, its three values coincide between boxes and give this sum. In each remaining residue the parity information and the sum then determine the multiset. Indeed a single odd value leaves two equal terms after one occurrence has been removed.

Otherwise each residue has one odd value. The extreme values $0$ and $L+M$ must have different residues. Hence $L,M$ have the same nonzero residue, and $x,y$ have its negative. In the residue of $L+M$ the other terms are $x,y$, forcing $x=y$. In the zero residue the other terms are $x+M,L+y$, forcing $L=M$. The last odd value is $2x$, so the boxes again agree after projection.

**Recovering two triples.** For either projected triple give its three values equal mass and center by subtracting the mean. Call the resulting variable $Z$ and write $A=\mathbb E Z^2$, $B=\mathbb E Z^3$. Its three values are the roots of
$$
 T^3-3AT/2-B=0,
$$
since their sum is zero, their squared sum is $3A$ and their product is one third of their cubed sum. Multiplying by successive powers and averaging gives moments of orders four to six equal to $3A^2/2,5AB/2,9A^3/4+B^2$. The coefficients of $\log\mathbb E\exp(tZ)$ multiplied by the respective factorials, for orders two to six, are therefore
$$
 A,\quad B,\quad -3A^2/2,\quad -15AB/2,\quad 39A^3/4-9B^2 .
$$
Indeed for moments $m_j$ the last three expressions before substitution are $m_4-3A^2$, $m_5-10AB$ and $m_6-15Am_4-10B^2+30A^3$ by expansion of the logarithm.

The common sum multiset gives the distribution of the sum of two independent uniform choices, and centering commutes with addition. Its logarithmic coefficients give the sums of the displayed quantities for the two triples. The sums of $A$ and $A^2$ determine both variances as an unordered pair. If they differ, the sums of $B$ and $AB$ fix the third moments in the corresponding order. If they agree, order six gives the sum of the squares of the third moments, so their sum fixes the unordered pair. The cubics recover the centered triples. Shifting each minimum to zero finishes the proof.

## Application to thirty-six points

Suppose four scaled steps with lengths $2,2,3,3$ are pairwise nonparallel, have rank three and the primitive dependence uses exactly three of them. Assume the mask of 36 distinct nonnegative valuation vectors is divisible by the product of the four factors. The fourth step, outside the dependent triple, has length $l$ in the sense of its factor. The support is a direct sum of a set of $l$ points in this direction and a planar set of size $36/l$. Indeed after translation the lattice splits as the direct sum of the two generated groups. Fibers over the fourth coordinate have size divisible by $36/l$ and fibers over the plane have size divisible by $l$, by grouping the corresponding factors as above. The product of the projection sizes is at most 36 and must be at least 36. Equality forces the full product. Grouping by cosets of the planar lattice also gives divisibility of the planar mask by the three planar factors.

Apply the separation test in this plane. If it succeeds, or if in the equal-prime case the normalized projected sides keep the same order in every box, the full list is a sum of four line sets. Along each nonnegative step orient the integer parameters to have minimum zero, taking the actual minimum corner for the overall translation. Two nonparallel steps give multiplicatively independent integer bases by unique factorization. The other coordinates give common positive multipliers. Thus the rectangular obstruction applies to the original approximation problem. Additional common multipliers are harmless under that obstruction.

The argument needs neither a lift of the planar mask to a smaller approximation problem nor any assumption of coprimality of the bases. Unsaturated deletions, mixed pairs without separation and changes of order in the equal-prime case may still require other tests. No conclusion for every dependent triple or every planar configuration follows.

## Small mixed-prime masks and exchanges of projected sides

For four distinct directions of rank three with a dependent triple, the planar factor has mass twelve or eighteen. The mixed deletion theorem, the twelve-point classification and the eighteen-point matching reduction below narrow this branch. They do not settle every exchange or the general planar approximation question. The connected six-by-six branch admits an exact step criterion. The equal-valuation case reduces to eight maximal linear families. For rank three with no dependent triple any nontrivial decomposition gives the rectangular obstruction under the stated orientation hypotheses.

[Detailed proof](Mixed-masks.md) / [PDF](Mixed-masks.pdf) / [TeX](Mixed-masks.tex)
