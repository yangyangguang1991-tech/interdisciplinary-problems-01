# Companion calculations

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-261](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-261)

In a standalone export use the directory named `replication/rank-checks/`. In the complete volume use the [rank-checks directory](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A012/code/rank-checks). The programs need Python 3.12, PowerShell 7.4 or later, .NET 8 or later and permission to compile the enclosed C# file. All graph inputs are generated locally.

~~~sh
python -B replay.py rank
python -B replay.py extra
~~~

The first command checks 226,410 cores and 2,782,836 request placements. The second checks another 94,594 cores and 8,917,941 placements. The two complete traversals are selected by default. Both commands compare their final results to the enclosed integer summaries. The separate labeled count described in the program guide checks all 131 nonempty cells by a recurrence on arbitrary simple graphs. The [main argument](proof.md) explains why the lists are exhaustive, how the coefficients are formed and why the test implies the four signs.

The separate fifteen-edge calculation for ten and eleven vertices concerns reduced graphs with different filters. Its figures are not subtotals of the rank-six traversal. Its scripts remain in the ten-vertices and eleven-vertices directories of the computational appendix.

[Entry](README.md) / [References](references.md)

## Two-terminal replacements

Run the following in this entry directory with Python 3.12 and assertions enabled.

~~~sh
python -B attachment.py
~~~

The [interpolation program](attachment.py) verifies five identities on a determining grid. Compare the [expected output](attachment.txt). This calculation is independent of the graph enumerations.
