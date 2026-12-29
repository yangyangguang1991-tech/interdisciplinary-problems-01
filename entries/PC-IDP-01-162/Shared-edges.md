# When the two row matchings have the same direction

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-162](README.md) / [Paper](Shared-edges.pdf) / [TeX](Shared-edges.tex) / [Sources](references.md)

## Setting

In a three by three array put four labeled integer points $(s,t)$ per cell $(i,j)$, with coordinates reducing to $i,j$ modulo three. Each first-coordinate multiset depends only on the row and each second-coordinate multiset only on the column. In every group $i+j$ modulo three partition the labels into pairs within cells and triples meeting each cell once. Every piece has constant $s+t$. Require the two first coordinates in a pair to be distinct.

Suppose two perfect matchings preserve rows and change columns at every edge, with a common finite nonzero slope $\lambda=\Delta t/\Delta s$. We show that **the matchings must share an edge**, even without binary assumptions on their differences. In particular the two binary levels cannot differ. If only different matchings are required and common edges are allowed, an example below shows why the distinct-slope hypothesis in [the direct row obstruction](Along-rows.md) matters.

## Fibers

Assume there is no common edge. In each row group points by the value of $t-\lambda s$. Each fiber is closed under the two matchings and has at least four labels, since a two-label fiber forces a common edge. Each first coordinate occurs in all three columns and hence on at least three fibers. Thus a row has exactly three fibers of four labels.

At any given first coordinate its occurrences on the three fibers lie in three distinct columns, since all three columns must occur and each fiber gives a single $t$ at that $s$. Its multiplicity in each fiber is therefore exactly its multiplicity in one cell. In particular all fibers in the row have the same first-coordinate multiset, including any repetitions.

For each row $i$ fix one such first coordinate $s_i$. Write $b_{il}$ for the second coordinate there on fiber $l$, and $a_{ik}=\lambda(s_{ik}-s_i)$ for the four first-coordinate slots $s_{ik}$ expressed as second-coordinate offsets. The second-coordinate list in fiber $l$ consists of $b_{il}+a_{ik}$. These offsets are integers by the fiber description. The $b_{il}$ have distinct residues modulo three. Since all edges cross, $v_3(\lambda)<0$.

## If an odd multiplicity occurs

Use the Laurent polynomials $A_i(z)=\sum_k z^{a_{ik}}$ and $B_i(z)=\sum_l z^{b_{il}}$ in characteristic two. The $B_i$ are nonzero. The products $A_iB_i$ are common across rows by the column lists. Thus either every $A_i$ is nonzero or every $A_i$ vanishes.

In the nonzero case the following comparison follows the [parallel-direction argument](Parallel.md). Write $\lambda=V/U$ in lowest terms with $V>0$. Then $3\mid U$ and $3\nmid V$. Cancellation of the pairs and equality of the triple levels give the same polynomial of $s+t$ modulo two in every row. Substituting $z^V$ in that common polynomial gives
$$
 z^{Vs_i}A_i(z^{U+V})B_i(z^V).
$$
Comparing rows $i,j$ and dividing by the equal second-coordinate polynomials at $z^V$ gives
$$
 z^{V(s_i-s_j)}F(z^{U+V})=F(z^V),\qquad F=A_i/A_j .
$$
The number of zeros and poles of $F$ away from zero and infinity, counted with multiplicities over an algebraic closure, is multiplied by $|n|$ under substitution of $z^n$. This follows by counting roots of $z^{|n|}-a$ for nonzero $a$, with inversion for negative $n$. Since $U$ is neither zero nor $-2V$, the two different multipliers force that number to be zero. Hence $F=z^q$ for an integer $q$. Taking least surviving exponents $p_i,p_j$ of $A_i,A_j$ yields $q=p_i-p_j$. The last equation forces $s_i+(U/V)p_i=s_j+(U/V)p_j$, impossible for actual first coordinates in different rows.

## If every multiplicity is even

In this case there must be two first coordinates per row, each of multiplicity two. A single value would preclude every nonzero first-coordinate displacement. Fix a row and name the two values $s_0,s_1$ in the order that gives $v=\lambda(s_1-s_0)>0$. The three second coordinates at $s_0$ are $b_j\equiv j\bmod3$ for $j=0,1,2$. The corresponding coordinates at $s_1$ are $b_j+v$. A matching can only go between the two values of $s$, so $v$ is a unit at three. In cell $j$ there are two copies of each point
$$
               (s_0,b_j),\qquad(s_1,b_{j-v}+v).
$$
Their sums are equal precisely when
$$
                    b_j-b_{j-v}=W,\qquad W=(1+1/\lambda)v\ne0. \tag{1}
$$
Where the sums differ no pair is allowed, since the repeated copies have identical first coordinates. That cell must use four triples, forcing its entire group to consist of triples.

At most one group can consist entirely of triples. Indeed its three cells have equal sum lists. Their common mean is the average of the three first-coordinate means plus the average of the three second-coordinate means, independent of the group. But each individual cell mean reduces to its group index modulo three, since four is invertible. Thus two such groups would have distinct means.

Therefore (1) holds in at least two columns of each row. It cannot hold in all three by summation around the cycle. Since $v$ is a unit at three, the two equations give a three-term progression with signed step $W$. The range of the common list of twelve second coordinates is now
$$
                      2|W|+v=(2|1+1/\lambda|+1)v .
$$
This fixes $v$ across the rows. The minimum of the common second-coordinate list is also the minimum of the progression because $v>0$. Hence the progression is fixed, including the residue assignment of the $b_j$. The exceptional column where (1) fails must be the same in every row. This produces an all-triple cell in each of the three groups, a contradiction.

## The role of shared edges

If the matchings may share edges, even prescribed binary levels for every pair and every matching need not prevent two different matchings of the same slope. Put $(b_0,b_1,b_2)=(0,4,2)$. For $i,j=0,1,2$ and $u,r=0,1$ put a label in cell $(i,j+u)$ with coordinates
$$
                 s=i+3u+3r,\qquad t=b_j+u-3r .
$$
The column index is cyclic. At fixed actual cell all four choices of $u,r$ occur, with the index $j$ determined by $u$. Thus both marginal requirements hold. Pair the two choices of $r$ for each $i,j,u$. Their sums agree and their first-coordinate gaps have binary valuation zero.

The first matching flips $u$ at fixed $i,j,r$. Every edge has displacement $(3,1)$ up to sign. For the second matching keep these edges except on the two index pairs $(j,r)=(0,0),(1,1)$ in each row. There match the two index pairs to each other at fixed $u$. The displacement is again $(3,1)$ since $b_1-b_0=4$. Both matchings therefore have full crossings and constant binary levels in both coordinates. They are different and share edges, as required by the obstruction. This example concerns the relaxed equal-level case. The original [residual question](proof.md) requires different levels for parallel steps.
