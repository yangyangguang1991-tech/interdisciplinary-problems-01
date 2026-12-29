# Extended computations

Use `python run.py` to list the available jobs. Run an individual job with `python run.py test-01` or all with `python run.py all`. Each job is copied to a temporary directory. Use Python 3.12 with NumPy for array computations and Node.js 24 for JavaScript. Keep assertions enabled. Some enumerations require considerable time. Observed output is supplied for comparison when available. A completed job refers to the local calculation with the supplied inputs. The short local check is separate.

The scope of every calculation is limited to the specified finite inputs.

See [Cover and port enumerations](cover/README.md) for the dedicated replay.

## Reproduction

[Inputs, arguments and expected file digests](Replay.csv) describe each numbered job. Use Python with assertions enabled. The first command validates the input files and reference output. The second also executes each job in a fresh directory without reference outputs. The comparison ignores a UTF-8 byte order mark, surrounding whitespace and CRLF versus LF line endings. Long searches may take substantial time.

~~~sh
python -B replay.py --records-only
python -B replay.py
~~~

## Forest32

All complementary subsets of the five-edge forest obstruction. Run `python -B forest32.py` here with Python 3.10 or later, without optimization. Compare the [reference output](forest32.txt).
