# Companion calculations

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-259](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-259)

The standalone package keeps the programs under `replication/`. In the complete collection the same directory is `articles/PC-IDP-01-A012/code/`, next to the study manuscript `article.pdf`. Take that code directory as the starting point for paths below. Use Python 3.12 with assertions enabled. In `interfaces/`, run `python -B run.py --full` to regenerate the tables and perform the signed traversal. This uses NumPy, PowerShell 7, 64-bit .NET 8 or later, permission for Add-Type and temporary disk space for the binary tables. The quick run omits the full traversal.

In `ten-vertices/` run `python -B replay45.py`. This full enumeration, including the C# comparison, requires 64-bit little-endian Python, PowerShell 7 with .NET 8 or later and permission for Add-Type. Use `observed.txt` in that directory for comparison.

Fourteen interior edges give at most ten vertices in the simple three-connected augmented core. The nine-vertex calculation and the ten-vertex list enter at different stages.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)
