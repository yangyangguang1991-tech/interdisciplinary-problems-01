# Companion calculations

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-267](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-267)

The standalone package keeps the programs under `replication/`. In the complete collection the same directory is `articles/PC-IDP-01-A012/code/`, next to the study manuscript `article.pdf`. Take that code directory as the starting point for paths below. Use Python 3.12 with assertions enabled. For the smaller fourteen-edge list change to `ten-vertices/` and use `python -B replay45.py`. This uses `corners45.py`, `gen45.py`, `core-counts.py` and `Colors45.cs` with their supplied reference outputs. Use 64-bit little-endian Python, PowerShell 7 with .NET 8 or later and permission for Add-Type. The six-link fifteen-edge list is a separate calculation with `eleven-vertices/replay46.py`.

When a terminal edge merges blocks of a given color, no unmarked component is affected. Hence the two projected partitions and the sum of the two unmarked component counts suffice to reconstitute the exponent.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)
