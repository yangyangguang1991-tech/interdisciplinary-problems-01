# Phase rank

Exact evaluation kernels and phase ranks for the trace family in dimensions 3, 9, 27 and 81. The script checks all 58 eligible parameters and every nonzero inverse in each field. Python 3.12 standard library.

Run in this folder with assertions enabled.

~~~sh
python -B check.py
~~~

Compare standard output with [observed.txt](observed.txt). The check is finite and does not verify hypotheses outside the stated model.
