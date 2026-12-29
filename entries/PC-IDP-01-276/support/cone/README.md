# Three-terminal coefficient calculation

Use a 64-bit computer with Python 3.12, PowerShell 7.4 or newer and .NET 8 or newer. Enable Python assertions and permit Add-Type to compile the included C# program. These files use the standard libraries and generate the graph lists locally. Run the commands in this directory with new names for the compressed streams. The generators overwrite the named files.

~~~sh
python -B generate.py rank.gz
python -B sixteen.py extra.gz
python -B labeled.py rank.gz extra.gz
pwsh -NoProfile -File boundary.ps1 -File rank.gz -Limit 6 -Workers 6
pwsh -NoProfile -File boundary.ps1 -File extra.gz -Limit 10 -Workers 6
~~~

Compare the last three commands' standard output with [labeled.txt](labeled.txt), [rank.txt](rank.txt) and [extra.txt](extra.txt), respectively. Timing and progress go to standard error. Changing the worker count does not change the integers. These full checks can take many minutes. For a small test run the following commands. Compare the four rank rows with the beginning of the longer report. The hash and aggregate statistics in a small test are different.

~~~sh
python -B generate.py small.gz --limit 4
pwsh -NoProfile -File boundary.ps1 -File small.gz -Limit 4 -Workers 2
~~~

## Interpretation

The two streams contain both three- and four-site sets. This test uses only the triples, including all sites of degree two. Each row records the rank, all cores on the stream at that rank, triples with a designated mark, triples without a designated mark and complementary splits up to exchange counted once for each unmarked triple. The last two site counts are listed in the opposite order in the paper. The hash is for the uncompressed stream. The four summaries in order correspond to the four transformed tests in the paper. Each reports the number of zero coefficients, the sum of the least nonnegative residues of the coefficients modulo 1000000007 and the largest coefficient. The program compares signed integers before any residue calculation. It stops on every disagreement between the two traversals or on a negative test coefficient.

## Files

- [generate.py](generate.py) generates the list through cycle rank six by insertion and canonical labeling.
- [sixteen.py](sixteen.py) adds the higher ranks subject to the edge budget.
- [labeled.py](labeled.py) compares a recurrence on labeled graphs with orbit-size sums. The output includes all stream classes, including those used only for four sites.
- [BoundaryCone.cs](BoundaryCone.cs) verifies the format, coverage of terminal sets on each core, complementary partition sums and signs. [boundary.ps1](boundary.ps1) compiles and runs it.
- [The paper](../Coefficient-cone.md) proves the reductions and explains the integer bounds.

The generator and labeled check are shared with Yang-Guang Yang, [PC-IDP-01-261](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-261). The present tests concern three-terminal coefficients. The four two-query margins have a separate evaluator and separate outputs. No external graph files are needed.

## Allocation and identities

The composition theorem for both marginals uses an additional finite calculation. After generating the same two streams, run the following commands.

~~~sh
pwsh -NoProfile -File division.ps1 -File rank.gz -Limit 6 -Workers 6
pwsh -NoProfile -File division.ps1 -File extra.gz -Limit 10 -Workers 6
python -B identity.py
python -B obstruction.py
~~~

[Division.cs](Division.cs) and [division.ps1](division.ps1) compute the coefficient of the sum of squares in addition to the three terminal polynomials. At each transformed degree they divide the total deduction between the two coordinates as in the paper. The resulting triple is doubled to avoid fractions. Compare the results with [division-rank.txt](division-rank.txt) and [division-extra.txt](division-extra.txt). These programs repeat the calculation with two connectivity algorithms on each triple. They share the input list and the deduction rule. Four tests are printed in the same order as for the original coordinates. The displayed extrema reflect the doubled coordinates.

[identity.py](identity.py) verifies five polynomial identities by exact rational interpolation on both sets of masses. Compare with [identity.txt](identity.txt). The independent [nine-vertex test](obstruction.py) uses component searches for every ordered complementary pair. It checks the obstruction to subtracting the square of the second attachment separately, including the sign at a strictly positive cluster weight. Compare with [obstruction.txt](obstruction.txt).
