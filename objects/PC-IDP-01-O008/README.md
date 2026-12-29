# Weighted integer sumsets

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-O008 · First edition · v1.0.0

**Subject** · Additive combinatorics

When can near-maximal sums be approximated by a bounded number of progressions? The construction is elementary. The converse involves an analytic reduction and arithmetic of masks.

## Definition and normalization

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
There is one more constraint on these necessary equations. In fact \emph{at most one} group can be closed under both matchings. Let $\mu_r$ be the mean of $x$ in $G_r$. Since each cell has size four, its row and column lists give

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

[Research article](../../articles/PC-IDP-01-A008/README.md) · [Problem family](../../families/PC-IDP-01-F008/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-135](../../entries/PC-IDP-01-135/README.md) | A rectangular obstruction for independent bases | Partially Resolved |
| [PC-IDP-01-136](../../entries/PC-IDP-01-136/README.md) | Cartesian products of exponent sets | Partially Resolved |
| [PC-IDP-01-137](../../entries/PC-IDP-01-137/README.md) | A parity test for four powers | Partially Resolved |
| [PC-IDP-01-138](../../entries/PC-IDP-01-138/README.md) | Small arities through twenty-three | Partially Resolved |
| [PC-IDP-01-139](../../entries/PC-IDP-01-139/README.md) | Positive windows in several directions | Partially Resolved |
| [PC-IDP-01-140](../../entries/PC-IDP-01-140/README.md) | Limits of progressions with different steps | Partially Resolved |
| [PC-IDP-01-141](../../entries/PC-IDP-01-141/README.md) | Multiplicity under cyclotomic reduction | Partially Resolved |
| [PC-IDP-01-142](../../entries/PC-IDP-01-142/README.md) | A candidate at arity sixty | Partially Resolved |
| [PC-IDP-01-143](../../entries/PC-IDP-01-143/README.md) | Four heights at arity twenty-four | Partially Resolved |
| [PC-IDP-01-144](../../entries/PC-IDP-01-144/README.md) | An exact check of residual pairings | Partially Resolved |
| [PC-IDP-01-145](../../entries/PC-IDP-01-145/README.md) | Low multiplicative rank at prime-power arity | Partially Resolved |
| [PC-IDP-01-146](../../entries/PC-IDP-01-146/README.md) | High multiplicative rank at prime-power arity | Partially Resolved |
| [PC-IDP-01-147](../../entries/PC-IDP-01-147/README.md) | Reducing arity thirty | Partially Resolved |
| [PC-IDP-01-148](../../entries/PC-IDP-01-148/README.md) | Six heights in two projections | Partially Resolved |
| [PC-IDP-01-149](../../entries/PC-IDP-01-149/README.md) | Why a single projection is insufficient | Partially Resolved |
| [PC-IDP-01-150](../../entries/PC-IDP-01-150/README.md) | Arbitrary prime-power arities | Partially Resolved |
| [PC-IDP-01-151](../../entries/PC-IDP-01-151/README.md) | From projected layers to a direct sum | Partially Resolved |
| [PC-IDP-01-152](../../entries/PC-IDP-01-152/README.md) | Eight points defeating a coordinate test | Partially Resolved |
| [PC-IDP-01-153](../../entries/PC-IDP-01-153/README.md) | The high-rank case at arity 36 | Partially Resolved |
| [PC-IDP-01-154](../../entries/PC-IDP-01-154/README.md) | A limitation of bounded carry corrections | Partially Resolved |
| [PC-IDP-01-155](../../entries/PC-IDP-01-155/README.md) | The planar pattern with masses six, three and two | Partially Resolved |
| [PC-IDP-01-156](../../entries/PC-IDP-01-156/README.md) | Two residual planar patterns | Partially Resolved |
| [PC-IDP-01-157](../../entries/PC-IDP-01-157/README.md) | A two-term window at four times a prime square | Partially Resolved |
| [PC-IDP-01-158](../../entries/PC-IDP-01-158/README.md) | Loss of a binary factor | Partially Resolved |
| [PC-IDP-01-159](../../entries/PC-IDP-01-159/README.md) | Excluding paired cells | Partially Resolved |
| [PC-IDP-01-160](../../entries/PC-IDP-01-160/README.md) | A nine-cell reduction | Partially Resolved |
| [PC-IDP-01-161](../../entries/PC-IDP-01-161/README.md) | A common mean excludes two closed matching groups | Partially Resolved |
| [PC-IDP-01-162](../../entries/PC-IDP-01-162/README.md) | Decision tests for families of crossing matchings | Open |
