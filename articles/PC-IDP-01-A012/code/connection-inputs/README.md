# Two finite checks on five vertices

Enumerate all 1,024 labeled simple graphs on five vertices. The complementary-split calculation uses one query of each overlap type, checks the influence product, the crossing lower bound and cancellation by rank. It does not sample arbitrary edge activities. The second test uses all unit activities at five rational cluster parameters. The degree and interval checks use exact rational arithmetic. The two-sample derivative formula is checked as a polynomial identity on all simple graphs on four labeled vertices and three query patterns, by comparing the six coefficients after clearing denominators. For disjoint probes on the five-vertex graphs a separate test identifies all crossing-forced edges. It checks the exterior interpolation and corner inequalities at q equal to one half and one specified activity vector, using rational arithmetic. The negative rank excess is checked on the connected graphs, and 796 evaluations meet the asymmetric attachment test. The unit-activity samples cover 5,120 parameter and graph choices.

Run with Python 3.10 or newer in this directory. The script uses only the standard library. Compare the printed lines with [the recorded output](observed.txt).

~~~sh
python -B check.py
~~~

Author and license information is supplied with the enclosing study or independent entry. Original software is distributed under the MIT license.
