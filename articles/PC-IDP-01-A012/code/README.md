# Extended computations

Use `python run.py` to list the available jobs. Run an individual job with `python run.py test-01` or all with `python run.py all`. Each job is copied to a temporary directory. Use Python 3.12 with NumPy for array computations and Node.js 24 for JavaScript. Keep assertions enabled. Some enumerations require considerable time. Observed output is supplied for comparison when available. A completed job refers to the local calculation with the supplied inputs. The short local check is separate.

The scope of every calculation is limited to the specified finite inputs.

See [interfaces](interfaces/README.md) for a separate computation.

See [transfer](transfer/README.md) for a separate computation.

See [Ten- and eleven-vertex core enumerations](core-checks.md) for the dedicated replay.

See [independent integer replay](coefficient-check/README.md) for the second implementation.

See [coefficient-band](coefficient-band/README.md) for the additional calculation.

- [block-routes](block-routes/README.md) Computes two-probe and common-route quantities as exact fractions. The finite checks include coincident labels and weighted graphs.

## Reproduction

[Inputs, arguments and expected file digests](Replay.csv) describe each numbered job. Use Python with assertions enabled. The first command validates the input files and reference output. The second also executes each job in a fresh directory without reference outputs. The comparison ignores a UTF-8 byte order mark, surrounding whitespace and CRLF versus LF line endings. Long searches may take substantial time.

~~~sh
python -B replay.py --records-only
python -B replay.py
~~~

## Two finite checks on five vertices

See the [method and reproducible check](connection-inputs/README.md). This supplement is outside the numbered job count.

## Three terminals

[Transfer from independent edges](separation/README.md) gives the computation for entry 249.

## Connectivity estimates

The [disjoint crossing certificates and quadratic estimates](crossings/README.md) accompany entries 199, 232, 249 and 297. They are separate from the numbered jobs.

## Bounds from partitions of the edges

Every edge of a complete graph through five vertices is either absent or assigned to one of the two parts. The checks test the rank and nullity bounds, minor monotonicity and path certificates. They do not test covariance for all choices of real activities. See the [program and instructions](crossings/README.md).

### Capacity check

Run `python -B capacity_check.py` from this directory. See the [expected output](capacity_check.txt). Rational elimination, the 943 capacity pairs and the 64 complementary star colorings. Add `--witnesses` to print the doubled integer coordinates of all witnesses. This checks the allocation stage independently of the larger host enumeration.

### Rank checks

Run `python -B rank_checks.py` from this directory. See the [expected output](rank_checks.txt). These checks cover the reset bound for complementary bit conventions, the signed margin and covariance calculation on small graphs, a grid of forest probabilities and the abstract repetition example. They do not constitute a proof beyond the tested inputs.

## Placement

All six formal transforms and their sign counts. This program also requires NumPy. Run `python -B placement.py` here with Python 3.10 or later, without optimization. Compare the [reference output](placement.txt).

## Bit checks

Finite checks for the complementary derivative and conditional attachment estimates. Run `python -B bit_checks.py` here with Python 3.10 or later, without optimization. Compare the [reference output](bit_checks.txt).

### Connectivity margins

The [rank and edge enumerations](rank-checks/README.md) have their own runner. They require no input from the other core calculations.
