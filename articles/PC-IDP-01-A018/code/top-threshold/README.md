# Trial budgets near the largest threshold

Use Python 3.12 with assertions enabled. This extension tests the first threshold and all eligible thresholds at least m minus five for the fixed graph samples. It also retains the original comparisons and checks on the exploration trees. A finite test does not justify the classification of arbitrary graphs.

~~~sh
python -B comparisons.py
~~~

Compare the three output lines with [the recorded results](comparisons.txt). The script uses a fixed seed. It examines directed graphs on four vertices, undirected graphs on five vertices and networks built by adding edges to paths. All edge probabilities have denominator seven.
