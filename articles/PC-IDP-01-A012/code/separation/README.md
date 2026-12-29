# Transfer from independent edges

Run `python -B check.py` with Python 3.11 or newer and compare the result with [observed.txt](observed.txt). The test assigns each of the six possible edges on four labeled vertices an activity factor of 0, 1 or 7. A zero deletes the edge. The roots are vertices 0 and 1 and the mark is vertex 2. The test first uses the independent law and then the scaled activities at the stated upper limit for the odds and at half that limit, wherever the degree condition holds. It uses exact fractions. It does not test arbitrary sizes or arbitrary activities.
