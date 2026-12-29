# The dyadic stabilization maximum

Count all increasing tuples of prescribed excess up to four by a recursive integer mask of subset sums in dimensions three through six. For the four small prefix tests, enumerate all increasing choices below the cap and form the sum of two copies of the subset sum set. The script checks that no surviving prefix with positive first missing offset can meet the suffix bound. It also visits the least absolute unit residues in dimensions six through eighteen and checks twelve strict excess witnesses in dimensions three through eleven, including the exclusion of every possible stable cut. Only the small dimensional tests are needed for the proof. The general classification of signs and continuations is proved in the text.

Run with Python 3.10 or newer in this directory. The script uses only the standard library. Compare the printed lines with [the recorded output](observed.txt).

~~~sh
python -B check.py
~~~

Author and license information is supplied with the enclosing study or independent entry. Original software is distributed under the MIT license.
