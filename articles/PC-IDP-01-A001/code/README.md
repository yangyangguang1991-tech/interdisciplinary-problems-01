# Extended computations

Use `python run.py` to list the available jobs. Run an individual job with `python run.py test-01` or all with `python run.py all`. Each job is copied to a temporary directory. Use Python 3.12 with NumPy for array computations and Node.js 24 for JavaScript. Keep assertions enabled. Some enumerations require considerable time. Observed output is supplied for comparison when available. A completed job refers to the local calculation with the supplied inputs. The short local check is separate.

The scope of every calculation is limited to the specified finite inputs.

## Reproduction

[Inputs, arguments and expected file digests](Replay.csv) describe each numbered job. Use Python with assertions enabled. The first command validates the input files and reference output. The second also executes each job in a fresh directory without reference outputs. The comparison ignores a UTF-8 byte order mark, surrounding whitespace and CRLF versus LF line endings. Long searches may take substantial time.

~~~sh
python -B replay.py --records-only
python -B replay.py
~~~

## The dyadic stabilization maximum

See the [method and reproducible check](stabilization/README.md). This supplement is outside the numbered job count.

[First stabilization dimension](pointwise/README.md) gives the small table and witness computation.

[Fixed core ratios](profiles/README.md) gives an exact decision procedure for entries 012 and 019.

## Positive density of failed insertions

The [directed interval calculation](profiles/density.py) for entry 023 bounds the growth integral, logarithmic increment, failure probability and limiting density. Run `python -B density.py` in the program directory and compare the [intervals](profiles/density.txt). The proof gives the series and the tail bounds.

See the [additional calculation](applications/README.md) for rational root enclosures and the first nine stable counts.
