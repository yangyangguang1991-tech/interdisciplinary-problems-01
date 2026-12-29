# Reproducing calculations

[Volume](README.md) · [Reading guide](GUIDE.md) · [Programs by entry](Derivations.md) · [Numbered jobs](indexes/Replay.csv)

For the full set of computations, use Python 3.12 with assertions enabled, NumPy for array programs and Node.js 24 for JavaScript. Python 3.11 or later suffices for exporting individual entries and running their short local checks. The short entry programs use the Python standard library. Some supplementary computations use 64-bit PowerShell 7 and .NET 8 or newer. Consult the study's program guide before starting a large search.

## Repository checks

Run these commands in the volume root. They verify the file digests, resolve record identifiers, run the short study examples and check the reference files for the numbered calculations.

~~~sh
python -B verify.py --math
python -B replay.py --records-only
~~~

## Fresh computation

The [job list](indexes/Replay.csv) gives the exact inputs and expected digests of 120 numbered jobs. Each job runs in a temporary directory without the reference output. The first command runs a single job. The second runs the full set. Check runtime and available memory before starting concurrent searches.

~~~sh
python -B replay.py 001-01
python -B replay.py --workers 2
~~~

For an exported entry run `python -B verify.py` in the entry folder. Run the replay commands in its replication folder for only the associated study. Any additional example has its own instructions in the entry. The comparison ignores an optional UTF-8 byte order mark, outer whitespace and CRLF versus LF. A match establishes reproducibility for those inputs alone.

## Additional programs

[Study computations](indexes/Additional-checks.md) include experiments beyond the numbered jobs. For the matching comparison in [entry 466](entries/PC-IDP-01-466/README.md), see the [polynomial certificate](articles/PC-IDP-01-A018/code/terminal-arcs/six.py) and its [expected output](articles/PC-IDP-01-A018/code/terminal-arcs/six.txt). The [transfer calculation](articles/PC-IDP-01-A012/code/separation/README.md) tests a sufficient condition for entry 249.

## Entry 162 and internal coordinate matchings

The [finite reduction and two implementations](articles/PC-IDP-01-A008/code/coordinate/README.md) use exact arithmetic. Run the comparison from the coordinate folder. This calculation is separate from the numbered jobs.

## Connectivity estimates

The [disjoint crossing certificates and quadratic estimates](articles/PC-IDP-01-A012/code/crossings/README.md) accompany entries 199, 232, 249 and 297. They are separate from the numbered jobs.

## Fixed words and sampled matchings

See [core ratios](articles/PC-IDP-01-A001/code/profiles/README.md) for entries 012 and 019 and [matching comparisons through seven](articles/PC-IDP-01-A018/code/terminal-arcs/README.md) for entry 466. These proof calculations are separate from the numbered jobs.

## Positive density of failed insertions

The [directed interval calculation](articles/PC-IDP-01-A001/code/profiles/density.py) for entry 023 bounds the growth integral, logarithmic increment, failure probability and limiting density. Run `python -B density.py` in the program directory and compare the [intervals](articles/PC-IDP-01-A001/code/profiles/density.txt). The proof gives the series and the tail bounds.

## Calculations in more than one study

The [120 numbered jobs](indexes/Replay.csv) contain 102 distinct combinations of program digest, input manifest digest, arguments, standard input and reference digest. Jobs with the same combination are retained so that each study can be used alone. Agreement within such a group counts as one computational check. Different combinations may also share methods or data.

See the [equivalence classes](indexes/Shared-calculations.md).

## Terminal sets at fixed shifts

Ten finite examples test the exact terminal counts, including a direct signed check for moduli through 26 among the examples. Five two-block constructions test the folded multiplicity bound for composite shifts. See the [program and instructions](articles/PC-IDP-01-A002/code/standard/README.md).

## Omitted residues and cyclic boxes

The rational computations verify the moment comparisons and finite cases for four holes. The tests also enumerate sample cyclic boxes and rounded intervals. Exhaustion of small instances does not replace the asymptotic proof. See the [program and instructions](articles/PC-IDP-01-A002/code/boxes/README.md).

## Bounds from partitions of the edges

Every edge of a complete graph through five vertices is either absent or assigned to one of the two parts. The checks test the rank and nullity bounds, minor monotonicity and path certificates. They do not test covariance for all choices of real activities. See the [program and instructions](articles/PC-IDP-01-A012/code/crossings/README.md).

## Separated events and the highest matching gain

The [projection calculation](articles/PC-IDP-01-A018/code/terminal-arcs/separated.py) verifies the scalar step from two through eight independent coordinates with exact rational brackets. Run `python -B separated.py` in its directory using Python 3.12 with assertions enabled. Compare the [interval counts](articles/PC-IDP-01-A018/code/terminal-arcs/separated.txt). The proof appears in the section on separated events in entry 466 and study A018. In the matching application the deterministic baseline cannot improve by adding a single sampled edge.

## Individual packages and supplementary enumerations

Run these commands from the repository root. The first creates a source package with its study, computational appendix, bibliographies and licenses. The second also builds the entry PDF from its own TeX file and includes it. Use different empty destinations to avoid overwriting an earlier export.

~~~sh
python -B export.py 113 --out source
python -B export.py 466 --pdf --out paper
~~~

For all entries, replace the number with the word `all`. The PDF option requires pdfLaTeX and the packages listed in the [guide](GUIDE.md). The [entry 466 instructions](entries/PC-IDP-01-466/README.md) cover the two independent finite enumerations for six switches. These supplement the 120 numbered jobs. Neither enumeration uses network input.

The [three-terminal instructions](entries/PC-IDP-01-249/README.md) describe an additional exact calculation on four vertices, including both choices of interpolation.

## Further exact calculations

The [supplement index](Derivations.md) links to the programs for each entry. The commands in each entry guide use the local copies. Run them separately from the study replay suite. Each program checks its own assertions and reports the counts it obtains.

## Signed connectivity margins

The [separate exhaustive runs](articles/PC-IDP-01-A012/code/rank-checks/README.md) for [entry 261](entries/PC-IDP-01-261/README.md) use Python and PowerShell. They are additional to the indexed study programs.

## Entry-specific calculations

| Entry | Result | Reproduction |
| --- | --- | --- |
| [046](entries/PC-IDP-01-046/README.md) | Independent polynomial sieve | [Factorizations](entries/PC-IDP-01-046/Independent.md) |
| [086](entries/PC-IDP-01-086/README.md) | Equality census in dimension 27 | [Moment kernel and exact norms](entries/PC-IDP-01-086/Independent.md) |
| [087](entries/PC-IDP-01-087/README.md) | Equality census in dimension 81 | [Field model and exact norms](entries/PC-IDP-01-087/Independent.md) |
| [162](entries/PC-IDP-01-162/README.md) | Coordinate obstruction in nine cells | [Full paper](entries/PC-IDP-01-162/Directions.pdf) |
| [187](entries/PC-IDP-01-187/README.md) | Forest coefficients after network replacements | [Local lemma and code](entries/PC-IDP-01-187/Rank-lemma.md) |
| [199](entries/PC-IDP-01-199/README.md) | Attachment threshold | [Calculation](entries/PC-IDP-01-199/Attachments.md) |
| [225](entries/PC-IDP-01-225/README.md) | Output permutation | [Relabeled faces](entries/PC-IDP-01-225/Additional-results.md) |
| [232](entries/PC-IDP-01-232/README.md) | Two upper bounds | [Calculation](entries/PC-IDP-01-232/Attachments.md) |
| [249](entries/PC-IDP-01-249/Rank-four.md) | Coefficient four through cycle rank four | [Two exact calculations](entries/PC-IDP-01-249/Cone-calculation.md) |
| [261](entries/PC-IDP-01-261/README.md) | Signed margins and unrestricted two-terminal replacements | [Programs](entries/PC-IDP-01-261/Additional-results.md) |
| [297](entries/PC-IDP-01-297/README.md) | Least counterexample | [Reduction](entries/PC-IDP-01-297/Additional-results.md) |

## Three-terminal coefficients and flow tails

The [three-terminal calculation](entries/PC-IDP-01-249/cone/README.md) generates both graph streams, compares labeled counts and checks two forms of the coefficient inequalities. Its accompanying identity and obstruction tests use exact arithmetic. The [flow example](entries/PC-IDP-01-466/Forest-flow.md) uses direct cut enumeration. These calculations are separate from the indexed study examples.

## Further results by entry

- [162. Parallel steps](entries/PC-IDP-01-162/Fibers.md) uses two binary levels and the pair and triangle hypotheses. Its [first calculation](entries/PC-IDP-01-162/fibers.py) and [second calculation](entries/PC-IDP-01-162/second.js) check a finite residue case.
- [249. Repeated attachments](entries/PC-IDP-01-249/Extensions.md) proves a preservation rule for three sites. The [base theorem](entries/PC-IDP-01-249/Coefficient-cone.md) includes the finite enumeration and a counterexample to a prescribed deduction.
- [261. Glued networks](entries/PC-IDP-01-261/Extensions.md) applies the preservation rule to the four signed margins. The [coefficient identities](entries/PC-IDP-01-261/extensions.py) are checked by interpolation.
- [466. Cyclic components](entries/PC-IDP-01-466/Feedback.md) gives the first comparison under explicit structural hypotheses. Its [calculation](entries/PC-IDP-01-466/feedback.py) compares entire flow distributions by cutting the directed and undirected networks.

## Additional calculations by entry

Run the following programs with Python 3.11 or later in the named entry directory. Use `python -B` followed by the script name. Leave assertions enabled. Compare the output with the text file of the same stem. Keep the other Python files in that directory. The [file index](Derivations.md) lists the programs and transcripts for every entry.

| Entry | Programs | Scope |
| --- | --- | --- |
| [111](entries/PC-IDP-01-111/Midpoint.md) | [`midpoint.py`](entries/PC-IDP-01-111/midpoint.py) · [`deletion.py`](entries/PC-IDP-01-111/deletion.py) | Integer spin sums and the path estimate on graphs of order five |
| [162](entries/PC-IDP-01-162/Common-axis.md) | [`rows.py`](entries/PC-IDP-01-162/rows.py) · [`levels.py`](entries/PC-IDP-01-162/levels.py) · [`lift.py`](entries/PC-IDP-01-162/lift.py) · [`mixed_rows.py`](entries/PC-IDP-01-162/mixed_rows.py) | Shapes, rational obstructions, modular lifts and exact permutation tests |
| [249](entries/PC-IDP-01-249/Marked.md) | [`marked.py`](entries/PC-IDP-01-249/marked.py) · [`spectra.py`](entries/PC-IDP-01-249/spectra.py) · [`linear.py`](entries/PC-IDP-01-249/linear.py) | Product columns, refinement sums and the three-site bound |
| [261](entries/PC-IDP-01-261/Marked.md) | [`exterior.py`](entries/PC-IDP-01-261/exterior.py) · [`scorecheck.py`](entries/PC-IDP-01-261/scorecheck.py) | All exterior signs and an independent check of the local scores |
| [383](entries/PC-IDP-01-383/Flag.md) | [`flags_bound.py`](entries/PC-IDP-01-383/flags_bound.py) | Complementary samples and the centered determinant estimate |
| [466](entries/PC-IDP-01-466/Hubs.md) | [`bundles.py`](entries/PC-IDP-01-466/bundles.py) · [`core_trials.py`](entries/PC-IDP-01-466/core_trials.py) | Terminal bounds, minimum capacities and residual supports |

The [rank and endpoint traversal](articles/PC-IDP-01-A012/code/rank-checks/README.md) and the transfer on [four covering vertices](entries/PC-IDP-01-261/Marked.md) have different inputs. The first counts complementary colorings on bounded cores. The second uses a finite expansion to treat unbounded numbers of unmarked stars. A replay of the numbered jobs alone does not run these extensions.

## Diagonal matchings and four-arm expansions

The row and difference-diagonal matching calculation in [162](entries/PC-IDP-01-162/Diagonal.md) uses Node.js 24 and no external modules. Run `node diagonal.cjs` in its entry directory. The partial 2-tree calculations in [249](entries/PC-IDP-01-249/Width-two.md) include an independent implementation using NumPy. The [four-arm expansion](entries/PC-IDP-01-249/Crossing.md) uses only the Python standard library. Run the commands in each paper with assertions enabled and compare with the adjacent text outputs. The same files accompany each entry in which the argument is used.
