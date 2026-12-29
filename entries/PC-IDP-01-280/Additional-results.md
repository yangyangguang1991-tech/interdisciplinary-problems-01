# Scope of the essential comparison

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-280](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-280)

Suppose $p>0$, $0<q<1$ and every designated weak deletion or strong contraction destroys all common cycles of the two probes. In the finite core argument in [the entry manuscript](proof.md), at most fifteen interior edges or at most nine vertices incident to interior edges are allowed. This condition is substantive. With no designated exterior edges, essentiality alone would impose no restriction on the graph. The argument also needs the numerical incident-edge and target comparisons and the signed finite core calculations.

When one probe pair is reachable by ordinary edges so is the other. The two disjoint paths obtained from a common cycle supply the links between the pairs. Under the essential comparison the corresponding margin is
$$
 1-|R|\ \ge\ (1-q)q^m
 \prod_{e\text{ nonweak}}\frac{z_e}{1+z_e}.
$$
In particular if each nonweak edge has $z_e\ge qa$ for $0<a\le1$, the margin is at least $(1-q)q^m(qa/2)^m$. If neither test is reachable, both marginals and the covariance are zero and $R=1$. A common cycle by itself therefore gives no strictly positive margin.

## Companion calculations

The standalone package keeps the programs under `replication/`. In the complete collection the same directory is `articles/PC-IDP-01-A012/code/`, next to the study manuscript `article.pdf`. Take that code directory as the starting point for paths below. Use Python 3.12 with assertions enabled. In `ten-vertices/` run `python -B replay45.py`. In `eleven-vertices/` run `python -B replay46.py`. These high-cost enumerations each require 64-bit little-endian Python, PowerShell 7 with .NET 8 or later and permission for Add-Type. Compare with `observed.txt` in each directory. The smaller core base uses `python -B run.py --full` in `interfaces/` with NumPy, the same PowerShell requirements and temporary space for binary tables.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)

## Scope of the finite comparison

The [two signed tests](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-261) cover ordinary cycle rank at most six or at most sixteen ordinary edges. The companion study contains the proof. Its rank-checks appendix contains the programs. The core comparison for at most fifteen interior edges follows whenever every surviving edge is interior. A bound on the number of distinct endpoints alone does not imply this edge bound.

## Counts after a two-terminal substitution

For a network inserted in place of an ordinary edge let $A_s$ sum the separated states with powers $q^{k-2}$ and $A_j$ the joined states with powers $q^{k-1}$, in each case including their activity monomials. These powers count components missing the two ends. A separated state leaves the host unchanged. A joined state identifies the two endpoint components if distinct. With no query sites inside the replacement, a cleared quadratic margin $f_0+zf_1+z^2 f_2$ in the host activity therefore becomes $A_s^2 f_0+A_s A_j f_1+A_j^2 f_2$. Thus a coefficient bound on the host survives an arbitrarily large replacement. This argument requires the stated interface and does not turn a general bound on the number of vertices into an edge bound. See also [PC-IDP-01-261](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-261).
