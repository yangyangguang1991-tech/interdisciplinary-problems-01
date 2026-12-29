# Extended computations

Use `python run.py` to list the available jobs. Run an individual job with `python run.py test-01` or all with `python run.py all`. Each job is copied to a temporary directory. Use Python 3.12 with NumPy for array computations and Node.js 24 for JavaScript. Keep assertions enabled. Some enumerations require considerable time. Observed output is supplied for comparison when available. A completed job refers to the local calculation with the supplied inputs. The short local check is separate.

The scope of every calculation is limited to the specified finite inputs.

See [real-reflections](real-reflections/README.md) for a separate computation.

See [Dimension 243](ternary-search/README.md) for the dedicated replay.

See [four-site](four-site/README.md) for the additional calculation.

See [phase-rank](phase-rank/README.md) for the additional calculation.

## Reproduction

[Inputs, arguments and expected file digests](Replay.csv) describe each numbered job. Use Python with assertions enabled. The first command validates the input files and reference output. The second also executes each job in a fresh directory without reference outputs. The comparison ignores a UTF-8 byte order mark, surrounding whitespace and CRLF versus LF line endings. Long searches may take substantial time.

~~~sh
python -B replay.py --records-only
python -B replay.py
~~~

## The nine-dimensional converse

Run `python -B ternary9.py` here with Python 3.10 or later, without optimization. Compare the [expected output](ternary9.txt). This test lists the centered supports and checks every surviving phase in all nine quadratic bases. It also verifies the orbit arithmetic in the next three dimensions.
