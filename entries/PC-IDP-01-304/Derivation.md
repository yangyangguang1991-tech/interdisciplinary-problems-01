# A multiplicative identity for joining two networks

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-304](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-304)

## What survives the identification

Let independent finite networks with random-cluster weights at $0<q<1$ share only an interface of two vertices after gluing. Each has another disjoint pair of marked outer vertices. Put $h=1-q$. Write $U,V$ for connection of the interface within the respective networks, $X,Y$ for their outer connections, and $I_1,I_2$ for the respective events that the four marks form two distinct components pairing interface to outer marks. Let $u,v,x,y,p_1,p_2$ denote their means. Put $c_1=\operatorname{Cov}(X,U)$, $c_2=\operatorname{Cov}(Y,V)$ and $D_i=p_i-hc_i$.

Gluing removes two components except when both interface pairs communicate, when it removes one. The normalized density relative to the product law is $(1-hUV)/K$ where $K=1-huv\ge q$. In the glued graph the outer connections are $X'=X+I_1V$, $Y'=Y+I_2U$. This follows since a missing connection becomes possible only through distinct interface components joined on the other side. A crossing between the two outer pairs requires and suffices for both original crossings. In particular $I_1U=I_2V=0$, giving $p'=p_1p_2/K$.

Expansion gives $\mathbb E'X'=x+vD_1/K$ and $\mathbb E'Y'=y+uD_2/K$. Also
$$
 K\mathbb E'(X'Y')=xy-h(xu+c_1)(yv+c_2)+p_1(yv+c_2)+p_2(xu+c_1).
$$
Subtracting the product of the two means yields
$$
 K^2\operatorname{Cov}'(X',Y')=K(p_1c_2+p_2c_1-hc_1c_2)-uvD_1D_2.
$$
Therefore $K^2(p'-h\operatorname{Cov}'(X',Y'))=(K+huv)D_1D_2=D_1D_2$. When the first network is obtained by deleting two independent probe indicators' edges at an interior root, the insertion determinant gives $D_1=0$. This transfers the equality to the outer tests for any second network with the stated interface.

[Sources and related work](references.md)

## Recovering the deleted comparison

Let $Z_0$ be the deleted partition function, $T$ the full partition function and $a,b>0$ the two probe activities. The individual multipliers with activities removed are $(1-hX)/q$ and $(1-hU)/q$. On inserting both, subtract $hI_1/q^2$ from their product since just on the crossing event the second merger is redundant. The determinant of the two-by-two probability table is consequently $-abZ_0^2 h D_1/(q^2T^2)$, where $D_1=\mathbb E I_1-h\operatorname{Cov}(X,U)$. For $0<q<1$ its vanishing forces $D_1=0$.
