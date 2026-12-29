# Exact classification of the complementary full crossings

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-162](README.md) / [Paper](Rigidity.pdf) / [TeX](Rigidity.tex) / [Sources](references.md)

## Statement

Take the array of [the first two ternary digits](Profiles.md). In each cell $(i,j)$ there are four labeled integer points $(s,t)$ with $s\equiv i$ and $t\equiv j$ modulo three. The multiset of first coordinates depends only on $i$ and the multiset of second coordinates only on $j$. In each group $i+j=g$ modulo three the points are partitioned into constant-sum pieces, where the sum is $s+t$. A piece is a pair within a cell or a triple meeting all three cells of the group. Assume there are two perfect matchings. Every edge of the first changes column within a row and satisfies $\Delta s=\rho\Delta t$. Every edge of the second changes row within a column and satisfies $\Delta t=\sigma\Delta s$. The rational slopes are nonzero. No binary assumptions are made.

**Theorem.** Necessarily $\rho=\sigma=3$. Up to relabeling points in their cells, all arrays are obtained as follows. Put
$$
 b_L=-3,\qquad b_U=0,\qquad b_V=-9,\qquad b_F=-6 .
$$
Choose integers $A,B,H$ with $H\equiv1\bmod3$. For $i,j=0,1,2$ use the cell of residues $(A+i,B+j)$ modulo three. For every letter $k$ of $L,U,V,F$, include the point
$$
 (A+H(i+b_k),\ B+H(j+b_{W_{ij}(k)})).
$$
Here $W_{ij}(k)$ is the letter in position $k$ of the indicated word in the order $L,U,V,F$.

| $i$ | $j=0$ | $j=1$ | $j=2$ |
| --- | --- | --- | --- |
| 0 | VULF | UVFL | LUVF |
| 1 | FLUV | LUVF | UVFL |
| 2 | LUVF | FLUV | LFVU |

The theorem classifies the coordinate arrays. An array may admit several matchings and partitions. The implicit choices of these structures are immaterial to the characterization.

## Determining the words

Use [the line analysis](Profiles.md) and the reduction through the small surviving array in [the full-crossing argument](Full-crossings.md). These steps use the row and column marginals, crossing equations and the parity of the sum multiplicities alone. In particular they precede every argument involving binary valuations. They give, after translations and a common integer scaling by a unit modulo three, the offsets $b_k$ modulo 27, the word table above with an additional option LVUF in cells $(0,2),(1,1),(2,0)$, and slopes $\rho,\sigma$ congruent to three modulo nine. All common multipliers in the normalization are one modulo three, so the reindexing of rows and columns is by translations. The offsets are distinct modulo 27. Thus the same slot letter in a fixed row denotes the same actual first coordinate in its three cells. The analogous fact holds in every column.

Orient edges toward the next column or next row cyclically. Every line has type S. In a row the two edges to the next cell go from $L$ to an incoming middle slot and from the outgoing middle slot to $F$. The middle slots are $U,V$. For the move from $(0,0)$ to $(0,1)$ the edge out of $L$ has differences $(3,1)$ or $(-6,4)$ modulo 27, giving $\rho=3$ or $12$ modulo 27. For the move from $(0,1)$ to $(0,2)$ that edge has second difference one modulo nine for either word. It gives $\rho=3$ or $-6$ modulo 27. As a result $\rho\equiv3\bmod27$ and both edges go from $L$ to $U$. Their first differences are identical as integers, so their second differences are identical too. On the first move the second coordinate changes by one modulo 27. On the next move the change would be $-8$ modulo 27 for LVUF. This excludes LVUF at $(0,2)$.

In group two the word LUVF gives the four sum residues $-4,2,-16,-10$ modulo 27, all distinct. LVUF gives $-4,-7,-7,-10$. The residues of odd multiplicity must agree across this group. Hence all three words are LUVF. The resulting table is symmetric under interchanging the coordinates, since $W_{ji}=W_{ij}^{-1}$. Applying the two slope comparisons after transposition gives $\sigma\equiv3\bmod27$.

## Forced edges and sum constraints

The following row edges are compulsory. The differences listed in the last column are those of the integer array with $A=B=0,H=1$. Each displayed edge has those residues modulo 27 in the normalized array.

| Row | Column move | Slot pairs | $(\Delta s,\Delta t)$ |
| --- | --- | --- | --- |
| 0 | $1\to2$ | $L\to U,\ V\to F$ | $(3,1)$ |
| 1 | $0\to1$ | $L\to V,\ U\to F$ | $(-6,-2)$ |
| 2 | $0\to1$ | $L\to U,\ V\to F$ | $(3,1)$ |

Indeed for each of the three moves test the alternative destination for the edge leaving $L$ and the alternative source for the edge entering $F$. The rejected differences in the first row are $(-6,-8),(-6,4)$, in the second $(3,7),(3,-5)$, and in the third $(-6,4),(-6,-8)$. Each fails $\Delta s\equiv3\Delta t\bmod27$. The transposed moves are compulsory in the column matching.

The sums, in first-coordinate slot order, are as follows. Each listed integer is the exact sum in the unit array and represents the normalized residue modulo 27.

| Group | Cell | $L$ | $U$ | $V$ | $F$ |
| --- | --- | ---: | ---: | ---: | ---: |
| 0 | $(0,0)$ | $-12$ | $0$ | $-12$ | $-12$ |
| 0 | $(1,2)$ | $0$ | $-6$ | $-12$ | $-6$ |
| 0 | $(2,1)$ | $-6$ | $0$ | $-6$ | $-12$ |
| 1 | $(0,1)$ | $-2$ | $-8$ | $-14$ | $-8$ |
| 1 | $(1,0)$ | $-8$ | $-2$ | $-8$ | $-14$ |
| 1 | $(2,2)$ | $-2$ | $-2$ | $-14$ | $-2$ |
| 2 | each | $-4$ | $2$ | $-16$ | $-10$ |

Within group two, each of the four letters gives a forced triple. Group zero has a forced triple of residue zero and group one a forced triple of residue $-14$. Each of the two occurrences of $-6$ in cell $(1,2)$ must be paired with the other, because $(0,0)$ lacks that residue. The same holds for the two in $(2,1)$. Of the three occurrences of $-12$ in $(0,0)$, at least two must form a pair, because each of the other cells has just one such occurrence. These are necessary equalities of actual sums.

## Every higher digit is forced

Keep the normalized coordinates and write $s_{i,k},t_{j,k}$ for the slot values. Put
$$
 A_0=s_{0,U},\qquad B_0=t_{0,U},\qquad H_0=s_{1,U}-s_{0,U}.
$$
Here $A_0,B_0$ vanish modulo 27 and $H_0\equiv1\bmod27$. Compare the given values with
$$
 s^*_{i,k}=A_0+H_0(i+b_k),\qquad
 t^*_{j,k}=B_0+H_0(j+b_k),\qquad \rho^*=\sigma^*=3 .
$$
The comparison array satisfies every forced equality just listed over the integers, whichever pair of residue $-12$ occurs. Let $m\ge3$ and assume all coordinates and both slopes agree with the comparison values modulo $3^m$. We will prove agreement modulo $3^{m+1}$. For a rational number integral at three, reduction means division by a denominator prime to three.

Let $S_{ik},T_{jk},r,q$ be the respective differences between given and comparison values divided by $3^m$ and reduced modulo three. Thus
$$
 S_{0U}=S_{1U}=T_{0U}=0 .
$$
On a compulsory row edge the difference of the new first-coordinate digits equals $r$. Indeed subtract the comparison equation, divide by $3^m$ and reduce. The contribution of the second-coordinate digits is multiplied by three, and the comparison second difference is $H_0$ or $-2H_0$, both one modulo three. Similarly the second-coordinate digit increment is $q$ on each compulsory column edge. We therefore have
$$
\begin{array}{ll}
 S_{iU}-S_{iL}=S_{iF}-S_{iV}=r & (i=0,2),\\
 S_{1V}-S_{1L}=S_{1F}-S_{1U}=r,\\
 T_{iU}-T_{iL}=T_{iF}-T_{iV}=q & (i=0,2),\\
 T_{1V}-T_{1L}=T_{1F}-T_{1U}=q .
\end{array}
$$

For a sum equality take the sum of the two digits at each point. The group-two triple at $U$ implies $T_{2U}=T_{1U}=S_{2U}=a$ for some $a$. The group-zero triple at zero then gives $S_{1L}=T_{1L}=-a$. Thus in the group-two triple at $L$ the first two sums of digits are $-r+a-q$ and $-2a$. Their equality gives $q=-r$.

Write $S_{0V}=b$, $T_{0V}=c$, $S_{2V}=d$, $T_{2V}=e$. The group-two triple at $V$ gives
$$
 b+e=d+c=(r-a)+(q-a)=a.
$$
The pairs at $-6$ in $(1,2)$ and $(2,1)$ yield respectively
$$
 e=r+a-q=a-r,\qquad d+a=(a-r)+(a+q)=2a+r .
$$
Consequently $d=a+r$, $b=r$, $c=-r$. In the group-one triple of residue $-14$ the digit sums in $(0,1)$ and $(1,0)$ are $b+a+q=a$ and $r+c=0$. Thus $a=0$.

Finally at the three occurrences of $-12$ in $(0,0)$ the sums of digits are
$$
 S_{0L}+T_{0V}=-2r,\qquad
 S_{0V}+T_{0L}=2r,\qquad
 S_{0F}+T_{0F}=0.
$$
If $r\ne0$ these are all different in $\mathbb F_3$, contrary to the required pair. Hence $r=q=0$ and every coordinate digit is zero. This proves the induction. No nonzero rational number has arbitrarily high three-adic valuation. The comparison coordinates and slopes are therefore exact.

Undoing the normalization gives the stated parameters. In the original coordinates the two offsets are values of the corresponding $U$ slots, and the common multiplier is the difference of the two first-coordinate $U$ slots used to define $H_0$. In particular these three parameters are integers. The common multiplier is one modulo three because the normalizing multiplier was one modulo three.

## Existence and consequences

For $A=B=0,H=1$ use the row edge types in the compulsory table at **every** column move of the indicated row. In rows zero and two the increments are $(3,1)$ on both edges at each move. In row one they are $(-6,-2)$. In each cell the source and target slots are complementary, giving a perfect matching. Transpose to obtain the other matching. For partitioning, the sum table has identical odd-multiplicity sets in every cell of a given group. Take one triple at each such value and pair the remaining equal sums inside each cell. All equalities are exact. Translating and scaling by the stated parameters preserves all requirements, proving existence.

Two separate binary exclusions follow.

1. Every first matching uses first-coordinate gaps $3|H|$ and $6|H|$. Every second matching uses both as second-coordinate gaps. Thus a constant binary valuation in either matching alone excludes the configuration.
2. Suppose every pair has first-coordinate gap of binary valuation $\beta$ and each triple has first coordinates equal modulo $2^{\beta+1}$. The two occurrences of $-8$ in cell $(1,0)$ are a forced pair at $L,V$, with gap $6|H|$. The group-two triple at $L$ and the group-zero triple at zero force $s_{0,L}$ and $s_{0,U}$ each to agree with $s_{1,L}$ modulo $2^{\beta+1}$, in the translated indexing. Their gap is $3|H|$, of valuation $\beta-1$. This is impossible, without any binary assumption on the matchings.

These conclusions concern only the two complementary directions with every edge changing cells. The argument for the final array above is algebraic after the earlier finite reductions. An optional independent check is [rigidity.py](rigidity.py), with [output](rigidity.txt). It enumerates all eight initial word choices, all compatible matchings and all partitions modulo 27. It uses 24 coordinate digits and two slope digits, fixing the two translations and common scale as in the induction. For each complete choice it computes the ranks of the coefficient and augmented matrices over $\mathbb F_3$. The all-LUVF choice at the three variable cells gives 144 systems of ranks $(26,26)$ with zero integer residuals. The all-LVUF choice gives 720 systems of ranks $(26,27)$. The remaining choices have no valid partition. Run **python -B rigidity.py** with Python 3.11 or later and assertions enabled. The script uses only the standard library.
