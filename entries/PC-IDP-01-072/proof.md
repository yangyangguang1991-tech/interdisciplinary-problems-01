# A borrow criterion for digit differences

For base $b$ and nonempty digit set $D$, reduction of the difference set modulo $b^j$ has vanishing density precisely when some residue is missing modulo $b$ and the absolute differences miss a consecutive pair in $[0,b]$.

Determinize subtraction by tracking the subset of possible borrows. A missing pair gives a forbidden word of length two. The absorbing alternative gives a geometric sum.

## Setting

Which local constraints on addition or subtraction control a global extremum? We treat borrow states, convolution profiles and forbidden graph differences separately.

## Digits and convolution

Put $P=\{\lvert x-y\rvert:x,y\in D\}$, $q=\#((D-D)\bmod b)$ and $r=2\#P-1-q$. Read a target from the least significant digit. The transition at digit $d$ from borrow $c$ to $c'$ requires $d+c-bc'\in D-D$. Start at zero and accept either terminal borrow. From each singleton there are $q$ readable digits and $r$ transitions to the double state, by reflection of the target and interchange of borrows. If $q=b$ every word works. From the double state zero survives precisely if $P$ meets $\{d,d+1\}$. Reflection gives the test for one. If a pair is missed and $q<b$, a first digit reduces all starting sets to subsets of one singleton and some second digit kills that singleton. The density is at most $(1-b^{-2})^{\lfloor j/2\rfloor}$. Otherwise the double state is absorbing. Covering all pairs gives $2\#P-1\ge b$ so $r>0$ when $q<b$. Counting by the first double state gives

$$
t_j=(q-r)^j+\sum_{i=0}^{j-1}(q-r)^ir b^{j-1-i}.
$$

For the other problem let $c_j=\sum_i a_i a_{j-i}$ for a nonzero finitely supported sequence of nonnegative cell masses and $M=\max c_j$. Rescale cells to unit width. A profile taking heights $1+s,1-s$ on successive halves gives piecewise linear convolution with possible maxima

$$
(1-s^2)c_j,\qquad \tfrac12((1+s)^2c_j+(1-s)^2c_{j-1}).
$$

In the absence of adjacent maxima the second family is strictly below $M$ at zero, hence for all sufficiently small $s$. The first is strictly smaller for nonzero $s$. If $c_{j-1}=c_j=M$, on that cell the convolution equals $M$ times the periodization of $g*g$ for any common density $g$ on $[0,1]$. Its mean is $M$. If the essential supremum is at most $M$, equality holds almost everywhere and every nonzero integral frequency has $\widehat g(k)^2=0$. Fourier uniqueness on the circle proves the claim.

## Forbidden differences

Write $A\mathbin{\widehat+}A$ for the sums with distinct summands. A missing difference $d$ forces an independent set in each cycle of translation by $d$, hence size at most $\#G\lfloor o/2\rfloor/o$ with $o$ the order. For an odd cycle of length $2h+1$ equality forces $h-1$ gaps of two and one gap of three. In a cyclic group of odd order, size $(N-1)/2$ would therefore require a unit difference and a progression, whose sum and difference sets are equally large. At size $(N-3)/2$ the index is at most three. For a missing involution at half density the sum reflection on quotient pairs has $F_v(s)$ fixed points. Each two-cycle allows two of four assignments, independently. Each fixed point allows both choices for restricted sums. For ordinary sums with $s\in2G$ a root pair is forced to supply that sum. For $s\notin2G$ all fixed choices are safe. This proves the one-reflection count. Exact global counts require handling multiple missing differences and intersections.

## Extremal layers in additive groups

Count labeled sets. A set is sum-dominant when the number of ordinary sums exceeds the number of differences. For the restricted version require different summands. Compare the existence results and small cases of Penman and Wells and the all-size asymptotics of Zhao. The calculations here refer to fixed sizes.

**Odd cyclic groups.** 
For odd $N\ge15$ put $m=(N-3)/2$ and let $I(v)$ count positive triples $a<b<c$ with sum $v$. The maximum size for ordinary sums is $m$. At this size the number with a missing unit difference is

$$
N\varphi(N)(I(m)-{\bf1}_{3\mid m}).
$$

If $N=3q$, add $\varphi(q)V(q)/2$ for the remaining sets, with $V(q)=q(q-4)(q+1)$ if $3\nmid q$ and $V(q)=q^2(q-3)$ otherwise.

Indeed a missing difference has index one or three by the cycle bound. Normalize a unit to one. Gaps between occupied points are at least two, with total excess three. A single gap of five gives a progression. Gaps of four and three give $[0,m]$ with an interior point deleted after changing coordinates to step two and translating. The differences fill $[-m,m]$ because distances at most $m-2$ have three representations, distance $m-1$ has two with different interior endpoints, and distance $m$ uses the ends. Neither case works.

This leaves three gaps of three separating runs of step two. In step-two coordinates the occupied runs $A_i$ and complementary gaps $B_i$, in order, have lengths

$$
A_0(a),\ B_0(c+1),\ A_1(b),\ B_1(a+1),\ A_2(c),\ B_2(b+1).
$$

To check this, start $A_0$ at zero. In the original coordinates the next run starts at $2a+1$ and the last at $2(a+c+1)$. Division by two modulo $2m+3$ gives starts $m+a+2$ and $a+c+1$, respectively. Equal run lengths imply reflection symmetry in the original coordinates, so sums and differences have the same size. Take distinct lengths.

A reflected or translated copy avoiding the set must place its runs bijectively into the gaps. Two runs in one gap waste at least two cells between them and leave an entire gap of at least two unused, exceeding the surplus three. For a missing sum the order reverses. If $s-A_0$ goes into $B_1$, whose start is $m+1$, then $s=m+a+\eta$ for $\eta=0,1$. The reflected interval of $A_1$ starts at $a+\eta$ and ends at $m-c-1+\eta$. That of $A_2$ starts at $N-1-c+\eta$ and ends at $N-2+\eta$. Inclusion in $B_0,B_2$ gives exactly $-\eta\le b-c\le1-\eta$. Cycling the labels treats all three registrations. Thus for distinct lengths the missing sums count pairs of lengths differing by one.

For a missing difference the order is preserved. Matching each length to its own length plus one gives at most two translations, already supplied by the two missing unit differences. The other cyclic registrations are inverse permutations of the lengths. One fails because it puts the longest in the shortest gap. The other, if possible, must put some longer run into a shorter length plus one, filling the gap exactly, so it contributes at most one translation. Missing differences occur in opposite pairs. Hence exactly two are missing. Only consecutive triples among the distinct lengths fail. There is one such triple if $3\mid m$. Each unordered triple has two cyclic orders and $N$ translations, with no period because lengths are distinct. There are $\varphi(N)/2$ unoriented unit directions, and each successful set has only one. For $N\ge17$ the lengths $1,2,(N-9)/2$ work.

For index three normalize the difference to three. Each residue class modulo three carries a maximum independent set on a $q$-cycle, a step-six run of length $(q-1)/2$ beginning at $x_i=i+6t_i$, $t_i\in\mathbb Z/q\mathbb Z$. The two sum intervals in residue $2i$ each have length $q-2$. Their starting offset measured in steps of six is

$$
k_i=3t_i-\sum_{j=0}^2 t_j+(i-1)2^{-1}\pmod q .
$$

This follows by subtracting the start for the other two fibers from $2x_i$, dividing by three and then inverting two. Their two missing adjacent cells overlap in $\max(0,2-\operatorname{dist}_q(k_i,0))$ positions. Within residue zero the differences omit exactly $\pm3$. Any further missing difference would be a unit. The unit classification excludes such a set from being sum-dominant. Thus the test is exactly that the sum of the three overlap counts is at most one. This is sufficient even before excluding extra missing differences.

The offsets sum to zero. If three is invertible the map fills that plane with $q$ preimages per point. Otherwise the image also has successive differences $2^{-1}$ modulo three, with $3q$ preimages. Indeed in the kernel subtract $t_0$ from each component. The last two differences are killed by three and sum to zero, leaving three choices besides the free translation. The stated constraints have $q^2/3$ solutions, so they exhaust the image. In the full plane $3q-2$ points have a zero coordinate. After deleting them the only bad points are the six permutations of $(1,1,-2)$ and its negative. In the smaller image exactly $q$ points have a zero coordinate and no remaining point can have two entries equal to $\pm1$ since all residues are distinct modulo three. Multiplication by the fiber sizes gives $V(q)$ as stated. The direction count is $\varphi(q)/2$. At $N=15$ this supplies 60 sets, completing existence.

**Restricted sums and an exact counting rule.** 
In an odd cycle $N=2c+11\ge23$ take $\{0,3,5,7\}\cup\{10,12,\ldots,2c+8\}$. The three lengths are $1,3,c$, giving exactly two missing differences. The small restricted sums are $3,5,7,8,10,12$. The large ones fill the even progression from 22 to $4c+14$, and mixed sums cover even values from 10 to $2c+8$ and odd values from 13 to $2c+15$. Reducing modulo $N$ omits only six. For $N=2m\ge18$ take $[0,m-1]$ with three replaced by $m+3$. The difference $m$ is missing. For sums from one through $m-1$ use zero and the target, except $3=1+2$. Up to $2m-3$ then use $m-1+j$, replacing $j=3$ by the representation $(m-2)+4$. The last two residues and zero come from $m+3$ paired with $m-5,m-4,m-3$. Thus both constructions attain the corresponding size bound.

Here is a finite formula including smaller orders. For subsets $D,S$ of the group put an edge between $x,y$ whenever $x-y\in D$ or $y-x\in D$, or when $x\ne y$ and $x+y\in S$. Keep loops caused by $0\in D$. Let $I_k(D,S)$ count independent $k$-sets, forbidding looped vertices. For a loopless vertex $v$ the independence polynomial satisfies $P_G=P_{G-v}+zP_{G-N[v]}$ by conditioning on membership. Remove looped vertices first and use $P_\varnothing=1$. Thus $I_k=[z^k]P_G$ is computable without assumptions on periods. The polynomial

$$
\sum_{D,S} I_k(D,S)(u-1)^{|D|}(v-1)^{|S|}
$$

counts $k$-sets by their numbers of missing differences and restricted sums. A set with missing lists $D_0,S_0$ contributes the subset expansions of $u^{|D_0|}v^{|S_0|}$. Sum coefficients with first degree strictly larger than second, and take the largest size with positive count when it exists. This formula is exponential. Keeping the sum loops would answer the ordinary question instead.

**Odd noncyclic groups.** 
Let $L$ be the exponent and $t=|G|/L$. The cycle bound gives $t(L-1)/2$ as the only possible top size and forces every missing difference at that size to have order $L$. Such an element splits off as a direct factor. On each primary component at least one cyclic coordinate of maximum order is a unit for that element, so projection and multiplication by the inverse give a retraction. Combine these retractions. In $G=\mathbb Z_L\times K$ the sets avoiding that fixed difference at the bound consist of one step-two progression of length $(L-1)/2$ in each fiber.

For ordinary sums and $L\ge5$ use starting phases $f(0)=2$, $f(x)=0$ for $x\ne0$, in step-two coordinates. In any nonzero sum fiber, pairs of starting phases give both zero and two, as there is an element different from zero and the target in $K$. Each pair of runs yields a sum interval of length $L-2$. The two missing adjacent positions from one interval are covered by the other. In the zero fiber use starts zero and four, leaving at most one omission even for $L=5$. Since two differences are missing, the bound is attained. For $L=3$ the group is a vector space. In dimension at least three use the graph of $f(x)=x_1x_2$ over the quotient. With $x=u/2+y$ the sum of the two heights is a constant plus $2y_1y_2$, attaining every value even for $y\ne0$. In dimension two there is no sum-dominant set. Size is at most three, and a triple is either a line with equal sum and difference counts or a triangle with seven differences and at most six sums. Smaller sets give equality.

**Even order and periods.** 
At half density every missing difference translates the set to its complement. Hence if there is one, all form one coset of the translation stabilizer $H$, and the coset is an involution in $G/H$. Conversely choose $H$, a nonzero involution there and a transversal of its pairs having trivial translation stabilizer in the quotient. Lifting gives exactly the sets with that stabilizer and missing coset, without multiplicity. Ordinary sums lift in whole fibers. For restricted sums from a repeated quotient summand and target lift $s$, one needs $x\ne s-x$ in the chosen fiber. It suffices that at least one member fails $2x=s$. This also handles fibers of exponent two. Simply choosing an involution in the original group would miss a missing coset containing no involution.

**Two correction terms in exponent three.** 
Let $G=\mathbb F_3^r$, $t=3^{r-1}$ and $h=(t/3-1)/2$. As $r$ increases, the two counts of maximum sets, ordinary and restricted, are

$$
\frac{3^r-1}{2}\left[
 3^t-a\binom t2 66^h+b\,t(t-1)42^h+O(t^4 6^{t/3})\right]
$$

with $(a,b)=(54,6)$ and $(108,24)$ respectively. Fix a vertical unoriented missing direction. Every candidate is the graph of a function on $K=\mathbb F_3^{r-1}$. An extra missing difference $(v,w)$, $v\ne0$, forces the three successive increments along each $v$-cycle to avoid $w$ and sum to zero. They must all agree, leaving two choices and three starting values per cycle. Thus at most $3t\,6^{t/3}$ graphs per direction have any extra omission. This controls both the criterion error and duplicate counting, since each extra copy occurs among these exceptions. Otherwise at most one missing sum is allowed.

A missing $(u,s)$ requires $f(x)+f(u-x)\ne s$, ignoring loops in the restricted case. At two distinct bases $u,v$ an affine change of heights normalizes both targets to zero, since adding $\ell(x)+c$ changes a sum by $\ell(u)+2c$. The reflections generate translation by $v-u$. Their graph has one central three-vertex path with end loops for ordinary sums and $h$ six-cycles on paired cosets. Negating colors on one bipartition converts the cycle constraints to proper three-coloring. The adjacency matrix of three different colors has eigenvalues $2,-1,-1$, giving 66 choices. On the path ordinary endpoints are nonzero, giving $4+1+1=6$ choices by the middle color. Without loops there are 12. Multiply by nine target choices to obtain $a$. Two heights at the same base fix the sum on every pair, giving at most $3^{(t+1)/2}$ possibilities.

For three distinct bases normalize them to $0,e_1,R$ in their affine span of dimension $j=1,2$ with $R=2e_1$ or $e_2$. Translate the domain by half the first base to align that span. Normalize the first two heights to zero and denote the third by $s$. On each noncentral pair of parallel cosets, summing over left labels $g$ gives the count

$$
\sum_{g:\mathbb F_3^j\to\mathbb F_3}
 \prod_{y\in\mathbb F_3^j}
 (3-|\{-g(-y),-g(e_1-y),s-g(R-y)\}|).
$$

This follows by choosing each right label independently avoiding the three forbidden colors. For $s=0,1,2$ the finite sums are $42,18,18$ when $j=1$ and $15306$ each when $j=2$. The supplied `reflection-counts` program evaluates all $3^3$ and $3^9$ functions. The central coset has at most nine points. For $j=1,s=0$ no distinct pair can have opposite labels, including two zeros. There are two ordinary choices with no zero, and eight restricted choices allowing one zero. This case means the heights are affine on their line, giving nine choices on each of $t(t-1)/6$ lines.

For $\ell$ missing sums the difference
$\mathbf1_{\ell\ge2}-\binom\ell2+2\binom\ell3$
lies between zero and $3\binom\ell4$ by expansion. Four distinct bases contain a noncollinear triple. For these triples there are $(t/9-1)/2$ noncentral blocks, and $15306<6^6$. For the other discarded terms use $18<36$ and $\sqrt3<6^{1/3}$. Allowing at most $O(t^4)$ choices bounds the whole remainder by the displayed error. The leading triple correction has multiplier twice the line count times nine and the central count, giving $b$ as asserted.

[Sources and related work](references.md) / [Typeset source](article.tex)

## Scope of the argument

The residue test concerns the least significant digit, whereas the consecutive-pair test controls a borrow into the next digit. An exclusion at one position gives density decay only after iterating a loss at separated digit blocks for every possible incoming borrow.

## Counting readable words
Assume $b\ge2$ and $D\subseteq\{0,\ldots,b-1\}$. Each output borrow at a given digit determines the signed difference uniquely. From zero there are $2|P|-1$ labeled transitions before merging repeated digit labels. Each readable label occurs once or twice, giving $r$ double labels. The involution $(d,c,c')\mapsto(b-1-d,1-c,1-c')$ negates the required difference, proving the identical count from one. Unreadability is independent of the final borrow because we work modulo $b^j$. If all neighboring pairs are hit, then $0\in P$ and the disjoint pairs $(1,2),(3,4),\ldots$ through $b$ force $|P|\ge1+\lfloor b/2\rfloor$. Thus when $q<b$ at least one letter reaches the absorbing double state. Summing by first entrance and dividing by $b^j$ gives the positive limit below. If $q=b$ every prefix extends by any letter. These exhaust the alternatives to extinction.

## Application

The fraction of words that remain in singleton states through all $j$ digits is $((q-r)/b)^j$. If the double state is absorbing and $q<b$, the count divided by $b^j$ tends to $r/(b-q+r)>0$. If $q<b$ and a consecutive pair is missed, the first forbidden digit removes one possible output borrow from either start. A digit forbidden from the remaining singleton then excludes this block at every aligned position. The density is at most $(1-b^{-2})^{\lfloor j/2\rfloor}$, including for a one-digit alphabet.

## Further results

[The transition matrix when the double state can be lost](Additional-results.md)
