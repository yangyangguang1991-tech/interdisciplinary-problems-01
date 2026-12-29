# Extended computations

Use `python run.py` to list the available jobs. Run an individual job with `python run.py test-01` or all with `python run.py all`. Each job is copied to a temporary directory. Use Python 3.12 with NumPy for array computations and Node.js 24 for JavaScript. Keep assertions enabled. Some enumerations require considerable time. Observed output is supplied for comparison when available. A completed job refers to the local calculation with the supplied inputs. The short local check is separate.

The scope of every calculation is limited to the specified finite inputs.

See [top-threshold](top-threshold/README.md) for a separate computation.

See [all-thresholds](all-thresholds/README.md) for the additional calculation.

See [two-columns](two-columns/README.md) for the additional calculation.

See [three-hubs](three-hubs/README.md) for the additional calculation.

See [two-edge-cut](two-edge-cut/README.md) for the additional calculation.

- [trial-closure](trial-closure/README.md) Checks every pair from 125 ordered parameter profiles with trial budgets one through four and parameters in quarters. Each interior bound is witnessed by dyadic bracketing with integer arithmetic.

## Reproduction

[Inputs, arguments and expected file digests](Replay.csv) describe each numbered job. Use Python with assertions enabled. The first command validates the input files and reference output. The second also executes each job in a fresh directory without reference outputs. The comparison ignores a UTF-8 byte order mark, surrounding whitespace and CRLF versus LF line endings. Long searches may take substantial time.

~~~sh
python -B replay.py --records-only
python -B replay.py
~~~

## A random source cut

See the [method and reproducible check](terminal-arcs/README.md). This supplement is outside the numbered job count.

See [separated events in finite products](separation/README.md) for the dimension-independent argument and its exact examples.

## Flow five

All five-bit families in the complementary-set count for network flows. Run `python -B flow_five.py` here with Python 3.10 or later, without optimization. Compare the [reference output](flow_five.txt).

## Cut checks

Minimum cuts and disjoint gain witnesses on four vertices. Run `python -B cut_checks.py` here with Python 3.10 or later, without optimization. Compare the [reference output](cut_checks.txt).

[Direct proof of the five-bit counting inequality](Five-bit-count.md)
