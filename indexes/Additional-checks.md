# Additional calculations

These computations are separate from the [numbered checks](Replay.csv). Every directory guide gives its own scope and dependencies. The standalone distributions include the entire computational appendix of the associated study.

| Study | Local instructions | Evidence |
| --- | --- | --- |
| PC-IDP-01-A002 | [difference-masks](../articles/PC-IDP-01-A002/code/difference-masks/README.md) | Independent modular subset enumeration using cyclic difference sets. The columns give dimension, excess, number found and visited internal nodes. Six- and seven-dimensional projection counts follow. Use Node.js 24. |
| PC-IDP-01-A003 | [reflection-counts](../articles/PC-IDP-01-A003/code/reflection-counts/README.md) | The two paired-coset sums, the full extremal layers at odd orders 15 to 21 and the two constructions with distinct summands through order 101. Python 3.12 standard library. |
| PC-IDP-01-A004 | [four-site](../articles/PC-IDP-01-A004/code/four-site/README.md) | Rational enclosures for the four-coordinate states at primes 7, 11, 13, 17 and 19, with harmonic and logarithmic checks for the large-prime comparison. Python 3.12 standard library. |
| PC-IDP-01-A004 | [phase-rank](../articles/PC-IDP-01-A004/code/phase-rank/README.md) | Exact evaluation kernels and phase ranks for the trace family in dimensions 3, 9, 27 and 81. The script checks all 58 eligible parameters and every nonzero inverse in each field. Python 3.12 standard library. |
| PC-IDP-01-A004 | [real-reflections](../articles/PC-IDP-01-A004/code/real-reflections/README.md) | The 729-dimensional search matched the reference after excluding the elapsed-time field. |
| PC-IDP-01-A004 | [ternary-search](../articles/PC-IDP-01-A004/code/ternary-search/README.md) | The full generator, both supplied tables and the independent Walsh test were replayed. There are 121 passing representatives. |
| PC-IDP-01-A008 | [matching-check](../articles/PC-IDP-01-A008/code/matching-check/README.md) | A second integer elimination for the eight multiplicity patterns of the six-by-three configuration. See the matching derivation for the scope of this finite exclusion. Use Node.js 24. |
| PC-IDP-01-A008 | [window-survey](../articles/PC-IDP-01-A008/code/window-survey/README.md) | The two credited survey snapshots are factual inputs. A local calculation compares them. |
| PC-IDP-01-A009 | [strip-bound](../articles/PC-IDP-01-A009/code/strip-bound/README.md) | Integer and rational checks for the strip ending at 65/32, the rank recurrence, boundary forests and exponent 295. Python 3.12 standard library. The short check concerns a weaker comparison. |
| PC-IDP-01-A010 | [high-noise](../articles/PC-IDP-01-A010/code/high-noise/README.md) | Rational comparisons and exhaustive small-cube checks for the high-noise transition at the stated test parameters. Python 3.12 standard library. |
| PC-IDP-01-A011 | [cover](../articles/PC-IDP-01-A011/code/cover/README.md) | Both checked-integer cover sizes and both port sizes matched their logs. |
| PC-IDP-01-A012 | [coefficient-band](../articles/PC-IDP-01-A012/code/coefficient-band/README.md) | Ordered two-copy enumeration for the complete graph on five vertices. The test covers all 59049 monomials in 1048576 assignments. Python 3.12 standard library. |
| PC-IDP-01-A012 | [coefficient-check](../articles/PC-IDP-01-A012/code/coefficient-check/README.md) | A second exact calculation of the four-bag coefficient tests and the triangular transfer. The transfer reproduces the 41 reference rows. It tests 138307558 entries and covers 11424416900 combinations. |
| PC-IDP-01-A012 | [core-checks.md](../articles/PC-IDP-01-A012/code/core-checks.md) | Both complete core replay programs passed, including the ten-vertex run over 209553408 states and the eleven-vertex run over 245 core classes. |
| PC-IDP-01-A012 | [interfaces](../articles/PC-IDP-01-A012/code/interfaces/README.md) | All seven logs and the final traversal matched. |
| PC-IDP-01-A012 | [transfer](../articles/PC-IDP-01-A012/code/transfer/README.md) | The independent integer implementation reproduces every transfer row. See the coefficient check for its counts. The single-worker Python run also completed. |
| PC-IDP-01-A013 | [activity-box](../articles/PC-IDP-01-A013/code/activity-box/README.md) | All 32768 base subsets and an interval certificate for fifteen independent fixed activities, with relative radii of ten to the powers minus ten and minus twenty-five. Python 3.12 standard library. |
| PC-IDP-01-A013 | [local-maximum](../articles/PC-IDP-01-A013/code/local-maximum/README.md) | Exact verification for the interior maximum on the relative box with fifteen free activities. The graph has eight vertices. The check uses all 32768 edge subsets, rational derivative bounds and positive leading principal minors. Python 3.12 standard library. |
| PC-IDP-01-A014 | [cycle-identity](../articles/PC-IDP-01-A014/code/cycle-identity/README.md) | Exact unconditioned enumeration of the reduced cycle with two probes at distances one through four. Each of 40 probe tables is tested against the determinant identity for unequal additional cycle activities. The terminal return link has no parallel path edge. Python 3.12 standard library. |
| PC-IDP-01-A014 | [grouped-witness](../articles/PC-IDP-01-A014/code/grouped-witness/README.md) | The independent regular-host archives include the sign calculations and their input files from the eight-vertex study. The same computations appear there. |
| PC-IDP-01-A017 | [three-hubs](../articles/PC-IDP-01-A017/code/three-hubs/README.md) | Minimum cuts for 320 residual matching configurations, 300 exact mixtures of the five partitions and 72 tests in the complete bipartite graph on three and four vertices. Each independent-edge test uses 4096 configurations. The first-index tests use integer powers for the three-trial comparison and a bounded logarithm series for the opposite-terminal Poisson comparison. Python 3.12 standard library. |
| PC-IDP-01-A017 | [two-columns](../articles/PC-IDP-01-A017/code/two-columns/README.md) | A two-column flow check covering 4680 star configurations, 29260 triples of row laws, 600 seeded random arrays and 2700 adjacent binomial comparisons. Python 3.12 standard library. |
| PC-IDP-01-A018 | [all-thresholds](../articles/PC-IDP-01-A018/code/all-thresholds/README.md) | At the exact edge budget this verifies 1897 nontrivial comparisons over 631418 states for the specified graphs and probabilities. Python 3.12 standard library. |
| PC-IDP-01-A018 | [three-hubs](../articles/PC-IDP-01-A018/code/three-hubs/README.md) | Minimum cuts for 320 residual matching configurations, 300 exact mixtures of the five partitions and 72 tests in the complete bipartite graph on three and four vertices. Each independent-edge test uses 4096 configurations. The first-index tests use integer powers for the three-trial comparison and a bounded logarithm series for the opposite-terminal Poisson comparison. Python 3.12 standard library. |
| PC-IDP-01-A018 | [top-threshold](../articles/PC-IDP-01-A018/code/top-threshold/README.md) | The selected threshold experiment was completed. Its cases overlap with the all-threshold experiment. |
| PC-IDP-01-A018 | [two-columns](../articles/PC-IDP-01-A018/code/two-columns/README.md) | A two-column flow check covering 4680 star configurations, 29260 triples of row laws, 600 seeded random arrays and 2700 adjacent binomial comparisons. Python 3.12 standard library. |
| PC-IDP-01-A018 | [two-edge-cut](../articles/PC-IDP-01-A018/code/two-edge-cut/README.md) | Rational interval proof of the scalar composition inequality in the study of disjoint paths. Python 3.12 standard library. The program proves the rectangle and strip comparisons using exact fractions. The corner and the reductions to those comparisons are derived in the manuscript. The interior test uses the first coordinate to break ties between equal side lengths. |

## Additional exact calculations

- [exceptional-cells](../articles/PC-IDP-01-A008/code/exceptional-cells/README.md) Tests the last two slopes for the six-crossing bound, using all 24 permutations.
- [block-routes](../articles/PC-IDP-01-A012/code/block-routes/README.md) Computes two-probe and common-route quantities as exact fractions. The finite checks include coincident labels and weighted graphs.
- [trial-closure](../articles/PC-IDP-01-A018/code/trial-closure/README.md) Checks every pair from 125 ordered parameter profiles with trial budgets one through four and parameters in quarters. Each interior bound is witnessed by dyadic bracketing with integer arithmetic.

- [Monotone systems](../articles/PC-IDP-01-A018/code/trial-closure/README.md) checks 103,750 pairs of a rule and an input profile assignment.

- [Opposite and adjacent pairs](../articles/PC-IDP-01-A008/code/exceptional-cells/README.md) checks 10,368 labeled choices, including identically zero polynomial systems.

- [Common binary valuation](../articles/PC-IDP-01-A008/code/exceptional-cells/README.md) checks 41,472 labeled choices with a rational slope left free.

## Entry 162 and internal coordinate matchings

The [finite reduction and two implementations](../articles/PC-IDP-01-A008/code/coordinate/README.md) use exact arithmetic. Run the comparison from the coordinate folder. This calculation is separate from the numbered jobs.

## Connectivity estimates

The [disjoint crossing certificates and quadratic estimates](../articles/PC-IDP-01-A012/code/crossings/README.md) accompany entries 199, 232, 249 and 297. They are separate from the numbered jobs.

## Fixed words and sampled matchings

See [core ratios](../articles/PC-IDP-01-A001/code/profiles/README.md) for entries 012 and 019 and [matching comparisons through seven](../articles/PC-IDP-01-A018/code/terminal-arcs/README.md) for entry 466. These proof calculations are separate from the numbered jobs.

## Positive density of failed insertions

The [directed interval calculation](../articles/PC-IDP-01-A001/code/profiles/density.py) for entry 023 bounds the growth integral, logarithmic increment, failure probability and limiting density. Run `python -B density.py` in the program directory and compare the [intervals](../articles/PC-IDP-01-A001/code/profiles/density.txt). The proof gives the series and the tail bounds.

## Terminal sets at fixed shifts

Ten finite examples test the exact terminal counts, including a direct signed check for moduli through 26 among the examples. Five two-block constructions test the folded multiplicity bound for composite shifts. See the [program and instructions](../articles/PC-IDP-01-A002/code/standard/README.md).

## Omitted residues and cyclic boxes

The rational computations verify the moment comparisons and finite cases for four holes. The tests also enumerate sample cyclic boxes and rounded intervals. Exhaustion of small instances does not replace the asymptotic proof. See the [program and instructions](../articles/PC-IDP-01-A002/code/boxes/README.md).

## Bounds from partitions of the edges

Every edge of a complete graph through five vertices is either absent or assigned to one of the two parts. The checks test the rank and nullity bounds, minor monotonicity and path certificates. They do not test covariance for all choices of real activities. See the [program and instructions](../articles/PC-IDP-01-A012/code/crossings/README.md).

## Separated events and the highest matching gain

The [projection calculation](../articles/PC-IDP-01-A018/code/terminal-arcs/separated.py) verifies the scalar step from two through eight independent coordinates with exact rational brackets. Run `python -B separated.py` in its directory using Python 3.12 with assertions enabled. Compare the [interval counts](../articles/PC-IDP-01-A018/code/terminal-arcs/separated.txt). The proof appears in the section on separated events in entry 466 and study A018. In the matching application the deterministic baseline cannot improve by adding a single sampled edge.

## Calculations tied to individual applications

- [Stable counts and growth estimates](../articles/PC-IDP-01-A001/code/applications/README.md)
- [Modular orbits](../articles/PC-IDP-01-A002/code/applications/README.md)
- [Separated events](../articles/PC-IDP-01-A018/code/separation/README.md)

- [Exceptional sets at fixed even shifts](../articles/PC-IDP-01-A002/code/exceptional/README.md)

- [A two-layer obstruction at arity sixty](../articles/PC-IDP-01-A008/code/layers/README.md)
