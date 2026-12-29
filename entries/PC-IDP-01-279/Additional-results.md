# Companion calculations

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-279](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-279)

The standalone package keeps the programs under `replication/`. In the complete collection the same directory is `articles/PC-IDP-01-A012/code/`, next to the study manuscript `article.pdf`. Take that code directory as the starting point for paths below. Use Python 3.12 with assertions enabled. In `ten-vertices/` run `python -B replay45.py`. In `eleven-vertices/` run `python -B replay46.py`. These high-cost enumerations each require 64-bit little-endian Python, PowerShell 7 with .NET 8 or later and permission for Add-Type. Compare with `observed.txt` in each directory. The smaller core base uses `python -B run.py --full` in `interfaces/` with NumPy, the same PowerShell requirements and temporary space for binary tables.

The threshold applies after the interior edges are counted. The two last simple three-connected core orders are ten and eleven. Both are needed for this fifteen-edge assertion.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)

## Scope of the finite comparison

The [two signed tests](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-261) cover ordinary cycle rank at most six or at most sixteen ordinary edges. The companion study contains the proof. Its rank-checks appendix contains the programs. For the finite comparison alone the ordinary edge allowance extends to sixteen. Preserving that allowance through the mixed boundary induction and proving the quantitative threshold are separate steps.

## Counts after a two-terminal substitution

For a network inserted in place of an ordinary edge let $A_s$ sum the separated states with powers $q^{k-2}$ and $A_j$ the joined states with powers $q^{k-1}$, in each case including their activity monomials. These powers count components missing the two ends. A separated state leaves the host unchanged. A joined state identifies the two endpoint components if distinct. With no query sites inside the replacement, a cleared quadratic margin $f_0+zf_1+z^2 f_2$ in the host activity therefore becomes $A_s^2 f_0+A_s A_j f_1+A_j^2 f_2$. Thus a coefficient bound on the host survives an arbitrarily large replacement. This argument requires the stated interface and does not turn a general bound on the number of vertices into an edge bound. See also [PC-IDP-01-261](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-261).
