# Local maximum

Exact verification for the interior maximum on the relative box with fifteen free activities. The graph has eight vertices. The check uses all 32768 edge subsets, rational derivative bounds and positive leading principal minors. Python 3.12 standard library.

Run in this folder with assertions enabled.

~~~sh
python -B check.py
~~~

Compare standard output with [observed.txt](observed.txt). The check is finite and does not verify hypotheses outside the stated model.
