# Extended computations

Use `python run.py` to list the available jobs. Run an individual job with `python run.py test-01` or all with `python run.py all`. Each job is copied to a temporary directory. Use Python 3.12 with NumPy for array computations and Node.js 24 for JavaScript. Keep assertions enabled. Some enumerations require considerable time. Observed output is supplied for comparison when available. A completed job refers to the local calculation with the supplied inputs. The short local check is separate.

The scope of every calculation is limited to the specified finite inputs.

See [window-survey](window-survey/README.md) for a separate computation.

See [matching-check](matching-check/README.md) for the additional calculation.

- [exceptional-cells](exceptional-cells/README.md) Tests the last two slopes for the six-crossing bound, using all 24 permutations.

## Reproduction

[Inputs, arguments and expected file digests](Replay.csv) describe each numbered job. Use Python with assertions enabled. The first command validates the input files and reference output. The second also executes each job in a fresh directory without reference outputs. The comparison ignores a UTF-8 byte order mark, surrounding whitespace and CRLF versus LF line endings. Long searches may take substantial time.

~~~sh
python -B replay.py --records-only
python -B replay.py
~~~

## Parity of crossing displacements

See the [method and reproducible check](crossing-parity/README.md). This supplement is outside the numbered job count.

[Signed moments for an internal coordinate matching](row-moments/README.md) gives additional tests for entry 162.

## Entry 162 and internal coordinate matchings

The [finite reduction and two implementations](coordinate/README.md) use exact arithmetic. Run the comparison from the coordinate folder. This calculation is separate from the numbered jobs.

The [two-layer example](layers/README.md) tests the finite geometry in the obstruction at arity sixty.

## Additional crossing cases

[Crossing bounds in the nine-cell array](Mixed-directions.md) gives the third-moment and signed-row arguments, including the precise assumptions on the arithmetic data. See also the [signed-row checks](signed_rows.py) and [transcript](signed_rows.txt). Run `python -B skewcheck.py` without optimization using Python 3.10 or later and compare the [reference transcript](skewcheck.txt).
