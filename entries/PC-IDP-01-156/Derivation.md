# The ternary split at a binary direction

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-156](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-156)

## Conditional partition argument

Divide positive projected line multiplicities by two. Assume the resulting integer weights have total eighteen, gcd one and minimum at least two. Assume also a common ternary level at which every parent has three children of equal total weight. The positive common totals, one per parent, sum to six. For multiple parents the possibilities are $4+2$, $3+3$, $2+2+2$. Each child of weight four is either a single four or two twos. Children of weights two or three are singletons. Thus every multiple-parent case has a common divisor of all weights, impossible.

With a single parent, every child has weight six. The partitions are $6$, $4+2$, $3+3$, $2+2+2$. The gcd forces an odd weight and hence a $3+3$ split. Suppose further that after translation and scaling the children occupy distinct residues modulo three and the projected mask has a double zero at a primitive cube root $\xi$. Applying $z\,d/dz$ at $\xi$ gives equality of the three weighted first moments because the minimal polynomial of $\xi$ is $1+z+z^2$. Their means are identical as the total weights agree. A $3+3$ child has mean the half-sum of two positions, hence integral at three with its own residue. A singleton six also has its own residue as mean. Therefore neither of the other children can have either shape. Multiplying weights back by two gives $6+6$ once, and $8+4$ or $4+4+4$ in each remaining child. This constrains the binary direction under the stated layer hypotheses.

## Independent choices in the other two classes

Before doubling, take weights $3,3$ at $0,6$ in residue zero. In residue one take $4,2$ at $1,7$ or $2,2,2$ at $-2,1,10$. In residue two take $4,2$ at $-1,11$ or $2,2,2$ at $-4,2,11$. The choices are independent. Each class has mass six and first moment eighteen, so the mask and its Euler derivative vanish at a primitive cube root. The gcd is one and the total is eighteen. Translation makes the exponents nonnegative if needed. Thus these hypotheses permit a mixed choice and do not justify any restriction requiring the two other classes to have the same shape. A conclusion about global mass patterns needs further constraints.
