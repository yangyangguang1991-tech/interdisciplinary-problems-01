# The integral face-potential representation

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-433](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-433)

An integral circulation on a connected plane graph is a difference of integral face heights, unique up to translation.

## Integrality of the face representation

Orient each edge. The map sending a face vector to the left-minus-right differences has image in the circulation space by telescoping around vertices. The dual is connected, so the kernel consists of constants, including when a primal bridge gives a dual loop. Euler's formula gives image dimension $F-1=E-V+1$, equal to the real circulation dimension from the incidence rank $V-1$. For an integral circulation start any real preimage at height zero in a chosen face. The heights along a dual spanning tree then differ by signed integers, proving that this preimage is integral. Uniqueness up to translation follows from the kernel computation.

## Boundary demands and the planar reduction

In a finite connected plane graph join a new hub in one face to distinct terminals $v_1,\ldots,v_s$ by disjoint spokes in clockwise order. Give the original edges independent integer capacities with log-concave tails. A directed edge carries between zero and capacity, an undirected one between the two signed capacities. Require net outflow $b_i=x_{i-1}-x_i$ at terminal $i$ with cyclic indices and zero elsewhere. We claim that feasibility of an integral flow has probability satisfying both comparisons above in $x$.

Orient spokes outward from the hub and make their flows $b_i$, allowing signed values. The augmented flow is a circulation. All circulations are differences of face heights, left minus right. Such differences telescope at vertices, the map has only constants in its kernel and Euler's formula gives the dimension of the circulation space. Integer flows yield integer heights by integration from one face. The sector between spokes $i$ and $i+1$ has prescribed height $x_i$ up to a common translation. These sectors are distinct faces since a simple path connecting the ends of any two spokes closes a separating cycle with those spokes.

Omit duals of the spokes. A directed primal edge with faces $L,R$ gives an arc $R\to L$ of length its capacity and the reverse arc of length zero. An undirected edge gives one undirected length. Consequently a height extension is feasible exactly when $x_j-x_i\le d(F_i,F_j)$ for the sector faces. Necessity follows along paths. Sufficiency follows by taking

$$
\phi(F)=\min_i\{x_i+d(F_i,F)\}
$$

on components with prescribed values and constants elsewhere. The underlying dual components are traversable both ways. Apply the arrival theorem with the same faces in both lists and both time vectors equal to $x$.

With two terminals the demand $k,-k$ is feasible exactly when the corresponding dual distance is at least $k$. Under binary capacities integral flow decomposes into edge-disjoint open paths and removable cycles. This proves the facial case of Gladkov's Conjecture 1.4, including its root comparison. [Xu Cao and Wenxuan Xiao](https://doi.org/10.5281/zenodo.25332540) prove maximum-flow tail log-concavity for independent nonnegative integer capacities with log-concave tails on general networks. Their [further paper](https://doi.org/10.5281/zenodo.25720964) covers edge-disjoint open paths on locally finite graphs. The planar argument here recovers the cofacial case. This log-concavity result alone does not give the fitted Poisson comparison. Under increasing finite exhaustion preserving cofaciality, every finite packing has a finite witness, so the weak inequalities pass to the limit. No identification with one ordinary dual distance has been made for terminals on different faces.

[Manuscript](proof.md) / [References](references.md)
