# Eventual constancy of the unordered count

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-002 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Additive combinatorics |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

[Two exact enumerations](stable_check.py)

Run `python -B stable_check.py` with Python 3.11 or newer and assertions enabled.

## Further calculations

[Expected output of stable check](stable_check.txt)

## Statement and scope

The number $F(n,h)$ of unordered sets stabilizes to $C(h)$. For $0\le h\le8$ the values are $1,1,3,2,7,5,11,7,21$.

## Argument and limitations

Recover the ordered low block and the first positive displacement from a sorted realization. Only the length of the intervening power run depends on dimension. For $h=2$ the final displacement is two, the last two displacements are both one, or the low pair is $\{2,3\}$.

Read the argument as a proposed derivation. Any step marked as necessary or pending remains a proof obligation.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Zero-excess counts, dimensions 1 to 5 [1, 1, 1, 1, 1]
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A001/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *Eventual constancy of the unordered count*, [PC-IDP-01-002](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-002), v1.0.0. Associated study [ PC-IDP-01-A001 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A001).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Check the threshold at which the largest summand is forced. A recurrence for a fixed core, an asymptotic estimate and the classification of all cores have different quantifiers.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## First stabilization dimension

Run `python -B pointwise.py` with Python 3.11 or newer and assertions enabled. Compare the result with [pointwise.txt](pointwise.txt). The [program](pointwise.py) counts every excess from zero through 32 in dimensions one through ten, lists the two absolute unit orbits modulo 33, and checks 98 witnesses by a subset-sum mask in the first two larger dyadic blocks. Its test of each witness rejects every cut using necessary valuation and displacement conditions.

The enumeration uses the coordinate bound at dimensions eight and above. The passage from dimension ten to the eventual count uses the maximum theorem. The argument for arbitrary larger excesses is given separately in the manuscript.

Run `python -B injection.py` in the same directory and compare with [injection.txt](injection.txt). The [second program](injection.py) generates all cores and admissible tails through excess 128. It uses the double subset-sum mask for the core and tests both shortened realizations in the ranges claimed for the blocks ending at 64 and 128. A second mask checks subset sums of each realization. A set of fixed-width encodings detects identical lists, including lists produced by different cuts. The program checks that each block has exactly one oversized realization. The only input from the first program is its dimension-ten row, used at the end to compare 33 low coefficients. These computations test the injection and the example counts. The proof of surjectivity in the specified ranges uses the coverage and one-hole arguments.

For a separate calculation run `python -B coefficients.py` and compare with [coefficients.txt](coefficients.txt). This [program](coefficients.py) constructs the low subset sums with sets, tests the translation definition directly and multiplies truncated series. It compares all 129 coefficients with the results in `pointwise.txt` and `injection.txt` only after completing the calculation.

## Additional calculation

Run `python -B exponents.py` with Python 3.10 or later for rational root enclosures and the first nine stable counts. Compare the output with [exponents.txt](exponents.txt). The program uses only the standard library. Its finite tests do not assert an unbounded classification.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Related results

See [the source comparison](references.md#earlier-dyadic-classification) for Johnson's classification, counting formula and table of small defects. These overlaps are credited to Johnson.
