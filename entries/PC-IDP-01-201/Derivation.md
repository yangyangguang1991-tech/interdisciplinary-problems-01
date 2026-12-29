# Sharpness of the lower coefficient

**PC-IDP-01-201** / Yang-Guang Yang

## A sharp lower multiplier with four different marks

Take the path with successive vertices $2,0,1,3$, weights $q^{k(F)}\prod_{e\in F}v_e$ and any $0<q\le1$. For an edge set on this tree, $k(F)=4-|F|$. Normalizing therefore gives independent indicators with success probabilities $v_e/(q+v_e)$. For any $a,s,b$ in $(0,1)$ choose the three activities as $qt/(1-t)$ at $t=a,s,b$, respectively.

Let $X$ test $0,1$ and $Y$ test $2,3$. Then $x=\Pr(X)=s$, $y=\Pr(Y)=asb$ and $XY=Y$. Thus $c=\mathrm{Cov}(X,Y)=asb(1-s)$. To realize an exact crossing of the two pairs, both exterior edges must be open and the middle edge must be closed. The other possible matching would require crossing the closed middle edge. Consequently $p=ab(1-s)>0$ and $c=xp=p\max(x,y)$. Multiplying the proposed lower bound by any larger constant fails already at this interior point. Nonnegativity of a polynomial's coefficients would imply nonnegativity at this point, so an increased coefficientwise multiplier is impossible as well.
