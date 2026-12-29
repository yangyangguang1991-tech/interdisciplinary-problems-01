# Induction hypotheses for essential operations

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-274](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-274)

An exterior designation records which deletion or contraction destroys every common cycle. A virtual edge need not have the same numerical bounds as the individual edges it replaces. Carry this designation separately from its activity. The induction uses at most fifteen interior edges, or at most nine vertices incident to those edges, together with the corresponding finite comparisons. With no designations every ordinary edge counts as interior.

In a split with a probe on each side the new probe joining the separator vertices is formal, so no interior edge is added. If both probes lie in the host, a necessary remote deletion forces every crossing to join the two remote terminals. A necessary contraction must identify these terminals and forbids every crossing with that join. Indeed otherwise the relevant path, or the crossing already joining the terminals, would survive the contraction. The virtual edge thus inherits at most one designation. If it inherits neither, the remote network was interior and contained an interface path. The new interior edge replaces at least one interior edge and each of its endpoints was already incident to one. This verifies both alternative budgets without imposing an activity cutoff on the virtual edge.

For saturation along a sequence with $q\le1-\eta$ and $\eta>0$, the bound $1-|R|\ge(1-q)\max(x,u)$ forces both marginals to vanish. In the reachable case the product bound of the essential induction prevents this saturation at fixed edge count and a uniform positive lower bound on all nonweak activities and on $q$. If a probe is unreachable no strict margin is claimed.

## Companion calculations

The standalone package keeps the programs under `replication/`. In the complete collection the same directory is `articles/PC-IDP-01-A012/code/`, next to the study manuscript `article.pdf`. Take that code directory as the starting point for paths below. Use Python 3.12 with assertions enabled. In `ten-vertices/` run `python -B replay45.py`. In `eleven-vertices/` run `python -B replay46.py`. These high-cost enumerations each require 64-bit little-endian Python, PowerShell 7 with .NET 8 or later and permission for Add-Type. Compare with `observed.txt` in each directory. The smaller core base uses `python -B run.py --full` in `interfaces/` with NumPy, the same PowerShell requirements and temporary space for binary tables.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)

## Scope of the finite comparison

The [two signed tests](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-261) cover ordinary cycle rank at most six or at most sixteen ordinary edges. The companion study contains the proof. Its rank-checks appendix contains the programs. At a simple three-connected augmented block all remaining ordinary edges are interior. If the budget counts at most fifteen such edges, the edge cutoff now provides the finite comparison. The alternative budget of nine interior endpoints allows many more edges and still needs its separate input.

## Counts after a two-terminal substitution

For a network inserted in place of an ordinary edge let $A_s$ sum the separated states with powers $q^{k-2}$ and $A_j$ the joined states with powers $q^{k-1}$, in each case including their activity monomials. These powers count components missing the two ends. A separated state leaves the host unchanged. A joined state identifies the two endpoint components if distinct. With no query sites inside the replacement, a cleared quadratic margin $f_0+zf_1+z^2 f_2$ in the host activity therefore becomes $A_s^2 f_0+A_s A_j f_1+A_j^2 f_2$. Thus a coefficient bound on the host survives an arbitrarily large replacement. This argument requires the stated interface and does not turn a general bound on the number of vertices into an edge bound. See also [PC-IDP-01-261](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-261).
