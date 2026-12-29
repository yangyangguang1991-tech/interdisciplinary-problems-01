# An exact counting test for matching endpoints in nine cells

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-160](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-160)

## Crossing graph on each affine line

Assume an array of nine cells in the plane over the field with three elements, four distinct labels per cell. Every color is a perfect matching of all labels, and crossing displacements for that color are multiples of a single nonzero vector modulo three. This occurs for integral points after common scaling when matching displacements have one primitive direction. Each occupied crossing joins cells on the same affine line of that direction. Each such line consists of three cells $a,b,c$.

Write $i_a$ for the number of internal edges and $d_a=4-2i_a$ for the crossing degree, and likewise at $b,c$. The three edge multiplicities are uniquely determined, for example $e_{ab}=(d_a+d_b-d_c)/2$. The equations follow by adding degrees at $a,b$ and subtracting that at $c$. Sorting $d_a,d_b,d_c$, the complete possible triples are
$$
 (0,0,0),\ (0,2,2),\ (0,4,4),\ (2,2,2),\ (2,2,4),\ (2,4,4),\ (4,4,4).
$$
Indeed these are exactly the even triples between zero and four satisfying the triangle inequalities. Each can be realized at the level of abstract labels by reserving disjoint subsets of sizes $e_{ab},e_{ac}$ in cell $a$ and analogously elsewhere, pairing across by bijections, then pairing leftover labels internally. For three labeled cells there are $1+3+3+1+3+3+1=15$ ordered triples. Thus one color has at most $15^3$ degree arrays before any slope exclusions. This test is exact for unrestricted pairings along the lines only. It supplies neither the assumed equal occupancy nor integral displacements of fixed odd multiplicity.

[Sources and related work](references.md)
