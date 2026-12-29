# Internal coordinate matchings in the nine-cell array

The argument in the section *Every matching must cross a cell boundary* of study A008 reduces the question to four finite families. The programs cover the nonzero common contrast only. The manuscript treats the vanishing contrast separately. They use the necessary matching equations over the rationals, so a surviving linear space would require further investigation.

Use Python 3.11 or later with assertions enabled and Node.js 24. No downloads, dependencies or random seeds are needed. From this directory run

~~~sh
python -B coordinate.py
node partners.js
python -B compare.py
~~~

The first calculation tests projection classes on the current kernel. The second uses a separate elimination and a depth-first assignment of labelled partners. It evaluates minors by interpolation and tests rational roots by integer substitution. The transcripts are [coordinate.txt](coordinate.txt), [partners.txt](partners.txt) and [comparison.txt](comparison.txt).

Each key in [slopes.json](slopes.json) specifies four integers. The first is one for a four-polygon group and zero otherwise. The second is the variable sign in the table. The third encodes the operations in column order, group 1 followed by group 2, with the first operation in the two lowest bits. Its low bit reverses both signs and the next bit swaps the components. The fourth integer is the slope residue modulo three. The values encode reduced numerator and positive denominator separated by a comma. The program verifies this list by taking a union of the two traces. The list supplies no hypotheses to the derivation of the traces.

Each tree covers 16,384 operation choices, 72 retained linear spaces and three slope residues for each retained space. Choosing a different nonzero minor or partner may add redundant rational restarts. The counts are 475 and 474. There are 465 common restarts, and both programs also restart from the initial equation at all 484 members of the union. No admissible kernel remains. This result concerns the residual array only.
