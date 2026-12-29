# A smaller cone when two terminals lie on a completion edge

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-249](README.md) / [Paper](Arms.pdf) / [TeX](Arms.tex) / [Sources](references.md)

## Setting

Use the hypotheses and notation of Theorem 1 of the [partial 2-tree manuscript](Width-two.md). A three-site piece has one mark and a boundary pair on a common edge of a 2-tree completion. Label the mark 1, the two boundary sites 2 and 3. Use the reduced masses in order $A,B_1,B_2,B_3,C$. In a symmetric table write a product for the corresponding slot counted once. Let $b=1/q=1+t>1$ and put
$$
 w_i=B_jB_k,\qquad l_i=AB_i+bB_iC,\qquad D=AC-w_1-w_2-w_3
$$
for distinct $i,j,k$. In addition to the fourteen generators at $D=0$ it suffices to use **twenty-four** generators. Here is an explicit list.


**Zero defect.** For each slot other than $AC$ take one unit in that slot. For a slot $w_i$ also include one unit in $AC$. These are the fourteen zero-defect generators.

**Unit defect.** For $D=1$ choose $i=1,2,3$ and let $j,k$ be the two other indices. Set $l_i=b$ and $w_i=0$. Give $l_j+w_k,l_k+w_j$ the values $t,b$ or $b,t$. Each of those two values goes entirely into either of its two slots. If $i=1$, place every retained $l_r$ in $bB_rC$. For $i=2,3$ place every retained $l_r$ in $AB_r$. Set $AC=1+\sum_r w_r$ and all unused slots to zero. This gives $3\cdot2\cdot2^2=24$ further tables.

## Proof

Follow the marked arm toward the prescribed boundary edge as in the arm construction of the manuscript. After the initial copy link, whose coefficient tables have zero defect, we only link the two boundary sites or extend one of them. A substituted two-terminal network on a step preserves any cone containing each of the three coefficient tables of the elementary step, by homogeneous substitution. It therefore suffices to prove closure for elementary steps on the coefficient tables of actual arms. The numerical inequalities $D,F_i,P_{ij}\ge0$ on every such table follow from Theorem 1. No assumption that a single table factors is needed.

At a link the degree-zero table is unchanged and the degree-two table has only the states $B_1,C$, hence zero defect. At an extension with activity variable scaled by $b$, the degree-two table is unchanged and the degree-zero table has only the states $A,B_i$, again with zero defect. In either mixed coefficient the table is $W'=MW+WM^{\mathsf T}$, where $W$ is the previous table and $M$ is the nonidentity matrix of the step. The following identities use unprimed slots of $W$ on the right.

For a link, $i=1$ and the only nonzero rows of $M$ give $A+B_i$ in row $B_i$ and $C+B_j+B_k$ in row $C$. Hence
$$
 w'_i=0,\quad (AB_j)'=(AB_k)'=0,\quad
 D'=D+w_i,\quad
 (B_i C)'=AC+2B_iC+B_iB_j+B_iB_k\ge D'.
$$
For an extension, $i=2$ or $3$ and the only nonzero rows give $A+b(B_j+B_k)$ in row $A$ and $B_i+bC$ in row $B_i$. Hence
$$
 w'_i=0,\quad (B_jC)'=(B_kC)'=0,\quad
 D'=D+w_i,\quad
 (AB_i)'=bAC+2AB_i+b(B_iB_j+B_iB_k)\ge bD'.
$$
For example, in the extension $(AC)'=AC+b(B_j C+B_k C)$ and $(B_i B_j)'=B_iB_j+bB_j C$, so the terms involving $b$ cancel from $D'$. These formulas prove the extra one-slot lower bound for the indicated choice of $i$.

If $D'=0$, the fourteen zero-defect rays suffice by direct expansion. Otherwise normalize $D'=1$ and suppress primes. Retain just the specified amount in the slot supplying $l_i=b$, discarding its excess and its unused partner on zero-defect rays. The remaining inequalities $F_j,F_k,P_{jk}\ge0$ give
$$
 a=l_j+w_k\ge t,\qquad c=l_k+w_j\ge t,\qquad a+c\ge 1+2t.
$$
Choose $r\in[0,1]$ with $r\le a-t$ and $1-r\le c-t$, possible by the last inequality. Retain the fractions giving total $t+r$ in the first pair and $t+1-r$ in the second, with the original splits within each pair. This is the convex combination of the two assignments $(b,t)$ and $(t,b)$ with weights $r,1-r$, each split independently between the two slots by the original fractions. Every discarded $w_l$ is accompanied by the same amount of $AC$ on a zero-defect ray. This gives exactly the listed generators. The result persists when the copy link is forced open by extracting its top coefficient.

The smaller cone concerns the existence of a completion with the specified boundary pair as an edge. It is not asserted for arbitrary triples in a partial 2-tree.
