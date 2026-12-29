# Ratios of fixed core contributions

The proof in the study and the individual papers contains the local coefficient estimate, the rationality argument and the exact degree test. Use Python 3.11 or later with assertions enabled. The standard library suffices.

~~~sh
python -B profiles.py
python -B profiles.py 3,3 3
python -B profiles.py 1,3 -
~~~

The first command checks 16 words and 256 ordered pairs against reciprocity and the binary reference criterion. See [the transcript](profiles.txt). The next two examples give 1/3 and no limit. Lists start at binary valuation zero. A missing tail consists of ones. A hyphen represents the unmodified word. The degree bound in the program may use unreduced gap polynomials, which can increase the number of coefficients computed.

## Positive density of failed insertions

The [directed interval calculation](density.py) for entry 023 bounds the growth integral, logarithmic increment, failure probability and limiting density. Run `python -B density.py` in the program directory and compare the [intervals](density.txt). The proof gives the series and the tail bounds.
