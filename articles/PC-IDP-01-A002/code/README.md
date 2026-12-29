# Extended computations

Use `python run.py` to list the available jobs. Run an individual job with `python run.py test-01` or all with `python run.py all`. Each job is copied to a temporary directory. Use Python 3.12 with NumPy for array computations and Node.js 24 for JavaScript. Keep assertions enabled. Some enumerations require considerable time. Observed output is supplied for comparison when available. A completed job refers to the local calculation with the supplied inputs. The short local check is separate.

The scope of every calculation is limited to the specified finite inputs.

See [difference-masks](difference-masks/README.md) for the additional calculation.

## Reproduction

[Inputs, arguments and expected file digests](Replay.csv) describe each numbered job. Use Python with assertions enabled. The first command validates the input files and reference output. The second also executes each job in a fresh directory without reference outputs. The comparison ignores a UTF-8 byte order mark, surrounding whitespace and CRLF versus LF line endings. Long searches may take substantial time.

~~~sh
python -B replay.py --records-only
python -B replay.py
~~~

## Counting simultaneous lifts

See the [method and reproducible check](simultaneous-lifts/README.md). This supplement is outside the numbered job count.

## Terminal sets at fixed shifts

Ten finite examples test the exact terminal counts, including a direct signed check for moduli through 26 among the examples. Five two-block constructions test the folded multiplicity bound for composite shifts. See the [program and instructions](standard/README.md).

## Omitted residues and cyclic boxes

The rational computations verify the moment comparisons and finite cases for four holes. The tests also enumerate sample cyclic boxes and rounded intervals. Exhaustion of small instances does not replace the asymptotic proof. See the [program and instructions](boxes/README.md).

See the [additional calculation](applications/README.md) for modular subset sums, sign orbits and finite prefix tests.

The [exceptional count](exceptional/README.md) includes the proof and an exact calculation of the coefficients by loss of marks.

## Fold39

Sorted sums and effective unit orbits at modulus 39. Run `python -B fold39.py` here with Python 3.10 or later, without optimization. Compare the [reference output](fold39.txt).
