# Support recovery with finite samples

For an exact equality state, $s$ independent shots per basis recover all supports with failure probability at most $(q+1)m e^{-s/m}$.

A given supported label is missed with probability $(1-1/m)^s$. Sum this over the $(q+1)m$ supported labels. No independence across bases is needed for the union bound.

## Setting

Which states attain the measurement bounds, and what information determines their rays? All measurements refer to a specified complete family. Support rigidity is stronger than existence.

## Equality in complete measurements

In $\mathbb F_q$, $q=p^n$ odd, use the coordinate basis and vectors $q^{-1/2}(\chi(ax^2+bx))_x$ for each fixed $a$, with $b$ varying and $\chi$ the additive character of the field trace. These are the standard Wootters--Fields bases. Orthogonality and the quadratic Gauss sum give squared cross overlaps $1/q$. Put $m=(q+1)/2$. For rank-one measurement projectors $E_{ji}$ the traceless diagonal spaces in the bases are orthogonal of total dimension $q^2-1$. Projection onto them gives, with $p_{ji}=\operatorname{tr}(\rho E_{ji})$,

$$
\rho=\sum_{ji}p_{ji}E_{ji}-I,\qquad
 \sum_{ji}p_{ji}^2=1+\operatorname{tr}(\rho^2)\le2 .
$$

Cauchy--Schwarz gives total support at least $(q+1)m$. Jensen for $-\log$ with weights $p_{ji}/(q+1)$ gives total entropy at least $(q+1)\log m$. In both cases equality means purity and equal nonzero probabilities $1/m$.

Suppose $p\ge5$ and equality holds. For $x\ne y$ the inversion formula expresses $qm\rho_{xy}$ as a sum of $\chi((x-y)(a(x+y)+b))$ over supported labels. Raising the primitive root to $r\in\mathbb F_p^*$ sends this entry to the one with the same midpoint and difference multiplied by $r$. A nonzero entry stays nonzero. By purity any two supported coordinates therefore force their entire prime-field line except possibly its midpoint. Using a second pair with a different midpoint fills the line. Translate the support to contain zero. Closure under lines implies closure under scalars and addition by taking midpoints and doubling. Its size $m>1$ is prime to $p$, a contradiction. Compactness gives a positive gap. It gives no effective rate.

[Sources and related work](references.md) / [Typeset source](article.tex)

## Scope of the argument

A specified support point is missed with probability $(1-1/m)^s\le e^{-s/m}$. A union bound over $(q+1)m$ points needs independence only within each sequence of shots. For error at most $\delta$, take $s\ge m\log((q+1)m/\delta)$.

## What independence the sampling bound uses
A fixed supported outcome is missed in $s$ independent trials of its row with probability $(1-1/m)^s$. Taking the union over the $m$ labels and then the $q+1$ rows needs no independence between rows. The exact one-row success probability by inclusion and exclusion is $\sum_{k=0}^m(-1)^k\binom mk(1-k/m)^s$ for $s\ge1$. If rows are independent the joint success probability is its $(q+1)$st power. Once all labels have appeared the measurement probabilities are known exactly by uniformity, and projector inversion recovers the density matrix.

## Application

For $0<\delta<1$ take $s=\lceil m\log((q+1)m/\delta)\rceil$. The missed-label probability in its row is at most $e^{-s/m}\le\delta/((q+1)m)$. Unsupported labels never occur in exact sampling. Union over the supported labels therefore bounds any support error by $\delta$.

## Mathematical supplements

[Entry-specific derivation](Derivation.md)
