# Normal forms at prime shift

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-048 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Additive number theory |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Statement and scope

For fixed odd prime $p$ the classification uses a short odd perturbation followed by consecutive powers of two.

## Argument and limitations

The finite test below verifies a proposed template for every sufficiently large dimension. The direct prefix argument gives exhaustion. Compare Johnson's odd-shift theorem.

Read the argument as a proposed derivation. Any step marked as necessary or pending remains a proof obligation.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Orbits modulo 39 8
Prime templates 3 1
Prime templates 5 3
Prime templates 7 7
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A002/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *Normal forms at prime shift*, [PC-IDP-01-048](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-048), v1.0.0. Associated study [ PC-IDP-01-A002 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A002).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Keep the modulus, the shift and the equivalence on lifts fixed. An identity for an odd projection can discard binary labels. Finite residue searches certify only the displayed dimensions.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Additional calculation

Run `python -B normal_forms.py` with Python 3.10 or later for modular subset sums, sign orbits and finite prefix tests. Compare the output with [normal_forms.txt](normal_forms.txt). The program uses only the standard library. Its finite tests do not assert an unbounded classification.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)

## The prime prefix and its length

For fixed odd prime shift $p$ and sufficiently large dimension, a long run of unit weights gives a unique reduced prefix. If the prefix length $h$ is at least two, then $2^{h+1}\le(p-1)(p-3)$. The proof uses the conductor for the two translations obtained after the first digit. See [Johnson on odd shifts](https://zenodo.org/records/24755355) for prior classification work.

[Derivation](Prefix.md) · [Combined manuscript](article.tex)
