# Reproducing the cycle rank four result

Run from this directory. Use Python 3.11 or later, PowerShell 7 and Node.js 24. Python uses only the standard library. PowerShell compiles [ConeTest.cs](ConeTest.cs) in memory. The programs make no network requests.

1. Run [the graph generator](forms.py) with `python -B forms.py`. It writes [graphs.txt](graphs.txt). Compare the console output with [forms.txt](forms.txt).
2. Run [the independent coverage check](coverage.py) with `python -B coverage.py`. Compare the connected counts and disjoint orbit sizes with [coverage.txt](coverage.txt).
3. Run [the integer test](cone.ps1) with `pwsh -NoProfile -File cone.ps1`. Set `-Workers 1` to reduce the memory requirement.
4. In a separate process run [the second implementation](separate.js) with `node separate.js`. The last two outputs should each equal [cone.txt](cone.txt), allowing for platform line endings.

The graph rows give the vertex count and orbit size followed by endpoint pairs, using zero-based labels. The roots are 0 and 1 and the mark is 2. For an independent check, the second graph program reconstructs each full orbit as adjacency masks. It computes the total number of labeled connected graphs by a component recurrence. For each size this number agrees with the sum of the orbit sizes.

In the coefficient report, Nonzero counts vectors for which at least one of the three polynomials is nonzero. NonzeroE counts vectors with nonzero third polynomial. SumA, SumB and SumE are the sums over vectors of the first, second and third polynomials at one. They help detect a disagreement between calculations. The signs are checked by the individual coefficient tests in the [paper](Rank-four.md).

[Entry](README.md) / [Bibliography](references.md)
