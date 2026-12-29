# Testing only deterministic partitions

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-180](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-180)

An obstruction can occur for a mixture even though each deterministic partition passes a separate test.

In the four-terminal linear strategy of [Purbhoo, version 1](https://arxiv.org/html/2612.21051v1#S8), use the Rayleigh form $Q(d,b,c,a)=bc-da$ on the coefficients of $1,x,y,xy$. For an independent left-right input the target is $(1,b,c,bc)$, where $b,c$ are the respective probabilities of separating the two designated vertices. Its negative directional derivative at displacement $V$ is
$$
 (bc,-c,-b,1)\cdot V.
$$
A two-by-two minor is an available linear functional of the vector of all minors. Set all four displacement coordinates equal to that functional of the derivative of the minor vector. Their multiplier becomes $bc-c-b+1=(1-b)(1-c)$.

## A specific row missed by deterministic states
Take two triples of labels $0,1,*$ and $2,3,*$, glued only at $*$. Write $S$ for the same-block matrix on the four numbered labels. The off-diagonal block has rank at most one, so $h(S)=\det S[01,23]$ vanishes on every deterministic gluing. In the four output coordinates take the same functional $h$. For one deterministic state the linearized row under $S\mapsto(I+sE_{ij})S(I+sE_{ij})^{\mathsf T}$ is its derivative times $(1-b)(1-c)$, where $b,c$ indicate separation within the left and right pair. If both pairs coincide the cross block has identical rows and columns, so every first-order row or column replacement vanishes. Otherwise the multiplier vanishes.

Instead independently choose on each side either its first numbered point alone attached to $*$ or both numbered points attached to $*$, each with probability one half. The two separation probabilities are $b=c=1/2$. In direction $E_{13}$ the derivative of $h$ is one when the second right point is separate and zero otherwise, by replacing row one of the cross block by the entries of row three. Its expectation is $1/2$, and multiplication by $(1-b)(1-c)$ gives $1/8$. This exhibits a row of the mixed system outside the deterministic test.

More explicitly the cross block has first row $(1,\xi)$, where $\xi$ indicates that vertex 3 is attached to the shared center. The added row from vertex 3 is $(\xi,1)$. Its determinant with the unchanged row is $1-\xi^2$. Since $\xi$ is a fair bit its mean is $1/2$. There is no column correction in that block because the changed column has index 1. The witness is annihilated by every deterministic row but has value $1/8$ on the stated mixed row, proving failure of the deterministic row implication. This tests a linearized condition only.

[Source notes and prior work](references.md)
