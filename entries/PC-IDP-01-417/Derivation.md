# Counting paths that may share vertices

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-417](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-417)

In independent bond percolation put $f(k)=\Pr(K\ge k)$, where $K$ is the maximum number of edge-disjoint open paths between two distinct vertices. The question is whether $f(k)^2\ge f(k-1)f(k+1)$ for every $k\ge1$.

## Edge witnesses and paths

For a finite graph, an open witness for connection between distinct terminals contains a simple open path. To see this, close every edge outside the witness. Connection persists, so a walk exists and deleting its cycles gives a simple path using only the witness. From any collection of disjoint witnesses select one such path from each. Conversely each path is itself a witness since opening additional edges cannot destroy it. This proves equality of disjoint occurrence and edge-disjoint path packing events. The distinction from vertex disjointness is real. Take the union of the paths $s,a,u,b,t$ and $s,c,u,d,t$ with all intermediate labels distinct except $u$. Both can be used, although deleting $u$ disconnects the terminals. The equivalence fixes the observable. It does not establish the conjectured sign in arbitrary graphs.

[Manuscript](proof.md) / [References](references.md)

## General flow theorem

[Xu Cao and Wenxuan Xiao](https://doi.org/10.5281/zenodo.25332540) prove maximum-flow tail log-concavity for independent nonnegative integer capacities with log-concave tails on general networks. Their [further paper](https://doi.org/10.5281/zenodo.25720964) covers edge-disjoint open paths on locally finite graphs. The planar argument here recovers the cofacial case. This log-concavity result alone does not give the fitted Poisson comparison.
