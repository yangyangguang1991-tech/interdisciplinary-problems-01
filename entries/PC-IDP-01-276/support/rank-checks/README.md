# Connectivity margins on finite cores

This appendix reconstructs the cycle-rank calculation attributed to Dash-bee in Left to Solve message 2701165. It also tests the simple cores with at most sixteen ordinary edges above rank six. The entry manuscript gives the reduction and the definitions of the four margins.

## Run

Use Python 3.12 and PowerShell 7.4 or later with .NET 8 or later, a 64-bit runtime, and permission for Add-Type to compile the included C# source. Neither third-party Python packages nor a graph library is used. Run these commands from this directory with assertions enabled. The two lines below cover the full calculation.

~~~sh
python -B replay.py rank --workers 8
python -B replay.py extra --workers 8
~~~

The first command builds the unrestricted list through cycle rank six. The second builds the additional list at ranks seven to ten subject to the edge cutoff. The default traversal compares every polynomial with a second exhaustive calculation. A full run can take many minutes or longer. Decrease the worker count on a small machine. Add the option --sample for a faster check. This still computes the primary result on all graphs but cross-checks a deterministic subsample by recomputing both partitions from scratch. It omits the full second traversal.

The scripts create the compressed graph streams in a temporary directory. All files needed to generate them are included. The runner compares standard output with [rank.txt](rank.txt) or [extra.txt](extra.txt). Timing messages use standard error. Each reference starts with the SHA-256 of the uncompressed stream. The columns are rank, cores, triple placements, quadruple placements, terminal sets and complementary colorings up to exchange for those sets. The generator additionally prints the kernel count after the rank. Margins 0 and 1 are the two lower margins. Margins 2 and 3 are the upper margins in the same order. Each record gives the number of zeros, sum and maximum after binomial transformation. A negative coefficient, a wrong multiplicity or a failed comparison stops the computation.

## Inspect a small run

~~~sh
python -B generate.py small.gz --limit 4
pwsh -NoProfile -File run.ps1 -File small.gz -Limit 4 -Workers 2 -Sample -1
~~~

This runs all three evaluators through rank four. The test graph file is produced locally. Use a new name if small.gz already exists. The low-level evaluator accepts a negative sample interval for the full rollback pass, zero for no sampling, and a positive interval for checking every indicated core by direct enumeration. Direct enumeration always runs through the rank selected by BruteThrough, initially four.

## Binary format

Each record starts with three bytes for the vertex count, edge count and number of degree-two vertices. Those vertices have the last labels. Each edge occupies a byte with ordered endpoints as high and low nibbles. Each terminal set follows as three bytes, a mask of seven selecting all three query choices and four ordered labels packed into two bytes. The last nibble of a triple is fifteen. A zero byte ends the list of sets for that graph. End of file terminates the stream. Vertex labels start at zero. A mask names all choices even when two queries are equivalent under automorphisms.

## Implementation

- [generate.py](generate.py) constructs kernels by insertion, canonicalizes them and generates all allowed subdivisions.
- [sixteen.py](sixteen.py) supplies the extra ranks with the minimum simple expansion cutoff.
- [RankCheck.cs](RankCheck.cs) checks graph validity and placement coverage, then runs partition aggregation and reversible unions.
- [run.ps1](run.ps1) compiles the evaluator in memory. [replay.py](replay.py) controls both stages and checks the resulting integers.

There is no dependency on the original board response or an external list of graph representatives. Both traversals use the same input list. The coverage proof is needed in addition to agreement of their outputs.

## Independent labeled count

Use new filenames in this directory for the two graph streams. The generators overwrite their output.

~~~sh
python -B generate.py rank.gz
python -B sixteen.py extra.gz
python -B labeled.py rank.gz extra.gz
~~~

The [labeled calculation](labeled.py) counts connected simple blocks by the number of vertices, edges and degree-two vertices using a recurrence on unrestricted graphs. It then computes orbit sizes in the generated lists. The [expected output](labeled.txt) gives the rank, nonempty cells and labeled graphs. Kernel symmetry calculations on the list side share the canonical labeling routine. The recurrence on the other side is independent. This check is separate from the polynomial comparison.
