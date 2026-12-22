---
author: Yin
---
# Sharp weights of nilpotent representations in logarithmic limits

How much of a finite module can occur in a logarithmic limit when the module itself cannot?
For the five-dimensional module in [C1221, (7)](Yin_C_A1221_v1.md#the-complete-test-through-dimension-five) the maximum is \(5/6\).
Adding one trivial summand realizes this fraction.
No other choice of a residual Sylvester rank permits a larger one.

I obtained the following two-parameter calculation for Yin on 22 December 2026 UTC in the study of spectral precision for [A0008](../tasks/Yin_T_A0008_v2.md#contract).
The proof uses the actions of scalars \(e^{-aL}\) on quotients of solution spaces.
The quotient by an arbitrary space of solutions can mix spectral subspaces of different sizes.
We compare their images with intersections of images and kernels of powers of a single scalar on the quotient.
The calculation concerns representations of a free group algebra and leaves the determinant bound for the regular representation open.

## Statement

Let \(A=\mathbb C F_d\) with free generators \(u_1,\ldots,u_d\), \(2\le d<\infty\), and involution \(u_j^*=u_j^{-1}\).
Use the [logarithmic limits of C1212](Yin_C_A1212_v1.md#a-necessary-inequality-for-logarithmic-limits).
Thus \(\mathcal L\) consists of all pointwise limits on rectangular matrices over \(A\) of
\[
             B_L(X(U))=\int (1-L^{-1}\log^- s)_+\,d\sigma_{|X(U)|}(s)
\]
along nets with \(L\rightarrow\infty\).
Here \(U\) is a unitary tuple in a finite von Neumann algebra with a faithful normal tracial state, the trace is summed over the input diagonal, \(\log^-s=(-\log s)_+\) and \(\log^-0=\infty\).
Write \(\mathcal C=\overline{\operatorname{conv}}\mathcal L\) with pointwise closure and \(\mathcal P(A)\) for all normalized Sylvester matrix ranks.
For a nonzero finite-dimensional left module \(M\), let \(r_M(X)\) be the complex rank on columns from \(M\) divided by \(\dim M\).

### The maximum weight

Fix integers \(k>2\ell\ge2\) and put
\[
              p=k-\ell,\qquad c=k-2\ell,\qquad
              m=\left\lceil kp/\ell\right\rceil .
\]
On a space \(M=M_{k,\ell}\) with basis \(a_0,\ldots,a_{k-1},b_0,\ldots,b_{\ell-1},b'_0,\ldots,b'_{\ell-1}\), define \(t,y\) by their only nonzero actions on the basis
\[
 \begin{aligned}
       t a_i&=a_{i+1}                     &&(0\le i<k-1),\\
       y a_i&=b'_i,\qquad y b_i=a_{p+i}   &&(0\le i<\ell).
 \end{aligned}                                                       \tag{1}
\]
Let \(u_1,u_2\) act by \(\exp(\mathrm i t),\exp(\mathrm i y)\) and the remaining generators by the identity.
Use the selfadjoint elements
\[
              h_j=(u_j-u_j^{-1})/(2\mathrm i).
\]
In particular \(M_{3,1}\) for \(d=2\) is the module of C1221.

The module \(M\) is indecomposable.
Write \(w_M\) for its [weight from C990](Yin_C_A0990_v1.md#a-weight-exposed-by-finitely-many-matrices).
For every \(0\le\lambda\le1\),
\[
 \max_{\substack{r\in\mathcal L\\ r(h_1^m)=\lambda}} w_M(r)
 =\max_{\substack{r\in\mathcal C\\ r(h_1^m)=\lambda}} w_M(r)
 =\frac{k+2\ell}{2k}(1-\lambda).                                      \tag{2}
\]
Equivalently this is the greatest coefficient \(\alpha\in[0,1]\) achievable in
\(r=\alpha r_M+(1-\alpha)s\) as \(s\) varies over \(\mathcal P(A)\) and \(r\) varies over the indicated class at that value of \(\lambda\).
At \(\lambda=0\) the module \(M\) together with \(c\) trivial summands gives the maximum, realized by unitaries of size two tending to the identity.
In particular the least number of trivial summands needed for one copy of \(M\) is \(c\).

### Six matrix tests

For \(T=T^*,Y\) in \(M_n(A)\) put
\[
 Z_B=\begin{pmatrix}Y&T^c\\T^k&0\end{pmatrix},\qquad
 Z_F=\begin{pmatrix}Y&T^p\\T^p&0\end{pmatrix},\qquad
 Z_E=\begin{pmatrix}Y&T^p&T^c\\T^p&0&0\\0&0&T^p\end{pmatrix}.
\]
Define
\[
        D_r=k r(Z_B)-p r(Z_F)-\ell r(Z_E)-k r(T^k)+(k+\ell)r(T^p).
\]
Then
\[
 \begin{aligned}
         D_r&\ge0                                  &&(r\in\mathcal P(A)),\\
         D_r&\le\ell\big(n-r(T^m)\big)               &&(r\in\mathcal C).
 \end{aligned}                                                      \tag{3}
\]
Consequently in any convex combination \(r=\sum_i\alpha_i s_i\in\mathcal C\) of arbitrary normalized Sylvester ranks, every subcollection satisfies
\[
                 \sum_{i\in I}\alpha_i D_{s_i}\le\ell\big(n-r(T^m)\big).
\]
This holds also for countable convex combinations.

For \(T=h_1,\ Y=h_2\) and \(\mathcal F=\{Z_B,Z_F,Z_E,T^k,T^p,T^m\}\), one has
\[
       \max_{X\in\mathcal F}|r(X)-r_M(X)|
          \ \ge\ \frac{\ell(k-2\ell)}{(k+2\ell)(4k+2\ell)}
                           \qquad(r\in\mathcal C).                  \tag{4}
\]
The same lower bound holds for the limit inferior as \(L\rightarrow\infty\) of the infimum over all \(U\) of the left side with \(B_L(X(U))\) in place of \(r(X)\).
For \(k=3,\ell=1\) this gives \(1/70\).

## Argument

### Three subgroups of solutions

Use the [dimension calculus of C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations).
For a left module \(N\) write \(V=N^n\).
All subgroups used below in \(V\) are given by finite homogeneous equations with witnesses.
Their dimensions \(d_r\) are evaluated by the rank, with \(d_r(V)=n\).
Write \(d_r(H/G)=d_r(H)-d_r(G)\) for \(G\subseteq H\).
We use images and kernels on such quotients by taking inverse images in \(H\).
Indeed if a matrix \(P\) carries \(H\) into \(H'\) and \(G\) into \(G'\), the image is \((PH+G')/G'\) and the kernel is \((H\cap P^{-1}G')/G\).
Their dimensions add to \(d_r(H/G)\) by the image formula of C982 and the dimension identity for sums and intersections, obtained by applying addition to a product of two subgroups.
All inclusions used for these rules are on every left module over the ring in use.

Set \(U_j=T^j V,\ K_j=\ker T^j\) and
\[
 \begin{split}
              B&=U_c+YK_k,\qquad F=U_p+YK_p,\\
              Q_0&=U_p+(U_c\cap K_\ell),\qquad E=F+Q_0 .
 \end{split}                                                        \tag{5}
\]
We have \(F\subseteq E\subseteq B\).
Since \(c+\ell=p\), the subgroup \(U_c\cap K_\ell\) equals \(T^c K_p\).
Project each of the three matrix images onto all block coordinates except the first.
The kernels identify with \(B,F,E\), respectively, giving
\[
 \begin{split}
      d_r(B)&=r(Z_B)-r(T^k),\qquad d_r(F)=r(Z_F)-r(T^p),\\
      d_r(E)&=r(Z_E)-2r(T^p).
 \end{split}
\]
In particular
\[
         D_r=k d_r(B/F)-\ell d_r(E/F)
             =p d_r(B/F)+\ell d_r(B/E).                            \tag{6}
\]
This proves the universal lower bound.
For the upper bound we first take \(r\in\mathcal L\).

### Scalars that depend on the observation scale

Fix a net giving \(r\), with parameters \(L_i\) and algebras \(\mathcal M_i\).
Take the algebra \(R\) of uniformly bounded families in the product of these algebras.
For \(a\ge0\) let \(z_a\) be the central family \(e^{-aL_i}I\).
After passing to a subnet the observations converge on every matrix over \(R\), by compactness of the product of the closed bounded intervals for their values.
By [C1212](Yin_C_A1212_v1.md#a-necessary-inequality-for-logarithmic-limits) the limit is a Sylvester rank, since each family has bounded norm.
It factors through \(R/z_1R\).
Indeed \(z_1\) has rank zero, so a change of entries by this ideal has rank zero and does not change any matrix rank by subadditivity.
The rank pulls back to \(r\) along the map from \(A\) given by the unitary families.
Thus we may work over this quotient ring and denote all dimensions by \(d_r\), using preservation under pullback in C982.

For a singular value \(s\) of the represented \(T\) use the variable \(x=L_i^{-1}\log^-s\) and the functions \(\phi_j=(1-jx)_+\).
At each coordinate the law of \(x\) has mass \(n\).
For a nonnegative bounded Borel function \(f\) of \(x\), let \(W_f\) be the image on \(V\) of the matrix given by \(e^{-L_i f(x)}\) in functional calculus of \(|T|\), taken in the quotient ring.
Then
\[
            d_r(W_f)=\lim_i\int (1-f(x))_+\,d\sigma_i(x),
                                                                      \tag{7}
\]
where \(\sigma_i\) is this law.
Increasing \(f\) decreases \(W_f\) by bounded factorization.
Consequently sums and intersections of two such images correspond respectively to the pointwise minimum and maximum of their functions, by splitting at the spectral projection where the functions are ordered one way.
The projection and its complement preserve the two images on every module.
Multiplication by \(z_a\) adds \(a\) to \(f\), and all values of \(f\) above one can be replaced by one since the difference of the multipliers belongs to the ideal.

In this notation \(U_j=W_{1-\phi_j}\).
In fact the sign of \(T\), extended by \(1\) on its kernel, and \(\max(1,|T|)\) are uniformly bounded invertible factors with bounded inverses.
The remaining factor for \(T^j\) is \(e^{-jL_i x}\), with the exponent \(jx\) truncated at one modulo the ideal.
Also \(W_{\phi_j}\subseteq K_j\), since the two exponents sum to one.
By (7) the dimension of \(W_{\phi_j}\) equals \(n-r(T^j)=d_r(K_j)\).
We may therefore replace every \(K_j\) in (5) with \(W_{\phi_j}\) for the upper bound.
Indeed replacing a subgroup by a smaller one of equal dimension preserves dimensions under images, sums and intersections by the dimension identities above.
Use \(B,F,Q_0,E\) henceforth for these replacements.

Let \(z=z_{\ell/k}\).
Since \(\phi_k+\ell/k\ge\phi_p\), we have \(z W_{\phi_k}\subseteq W_{\phi_p}\).
This scalar commutes with \(Y\), giving
\[
                z B\subseteq F+zU_c .
\]
Multiplication by \(z\) from \(V/F\) to \(V/(F+zU_c)\) thus kills \(B/F\).
Its image is \((zV+F)/(F+zU_c)\), whence
\[
 d_r(B/F)\le d_r\big(V/(zV+F)\big)+d_r\big((F+zU_c)/F\big).          \tag{8}
\]
The first term is at most \(d_r(V/(zV+U_p))\).
By (7) this is the limiting integral of
\[
           \min(\ell/k,1-\phi_p)
             =(\ell/k)\min(1,(kp/\ell)x)
             \le(\ell/k)(1-\phi_m).
\]
The last comparison uses \(m\ge kp/\ell\) and \(x\ge0\).
It gives the bound \((\ell/k)(n-r(T^m))\) for the first term.

### The part that survives the quotient

Put \(Q=Q_0/U_p\) and \(H=(U_p+zU_c)/U_p\).
We will show that their images \(\bar Q,\bar H\) in \(V/F\) satisfy
\[
                          k d_r(\bar H)\le\ell d_r(\bar Q).           \tag{9}
\]
In the spectral notation above,
\[
 \begin{split}
       Q&=W_{1-\phi_p-q}/U_p,\qquad
                q=\phi_c-2\phi_p+\phi_k,\\
       H&=W_{1-\phi_p-h}/U_p,\qquad
                h=(\phi_c-\phi_p-\ell/k)_+ .
 \end{split}                                                        \tag{10}
\]
Indeed the intersection in \(Q_0\) gives \(q=(\min(\phi_c,1-\phi_\ell)-\phi_p)_+\).
For \(0\le x\le1/k\) both \(q,h\) vanish.
For \(1/k\le x\le1/p\) they are \(kx-1\) and \((\ell/k)(kx-1)\).
For \(x\ge1/p\) they are \(\phi_c\) and \((\phi_c-\ell/k)_+\).
These formulas verify (10) and show \(0\le h\le(\ell/k)q\), since in the last range \(\phi_c\le\ell/p\).
In particular \(H\subseteq Q\).

The pointwise bound alone does not give (9), since the spectral projections need not preserve \(F\).
We use central scalars on the quotient because they preserve the subgroups given by our equations, transporting both solutions and witnesses.
Fix a positive integer \(a\) and put \(v=z_{1/(ka)}\).
Work directly in \(P=\bar Q\) with the subgroups
\[
          C_j=v^{pj}P\cap\ker(v^{\ell j}|_P),\qquad 0\le j<a .
\]
Write \(d_b=d_r(v^b P)\) for nonnegative integers \(b\).
The differences \(d_b-d_{b+1}\) decrease weakly because \(v\) maps each successive quotient onto the next.
Now \(C_0=0\).
For \(j\ge1\), the intersection of \(C_j\) with \(C_{j-1}\) equals \(v^{pj}P\cap\ker(v^{\ell(j-1)}|_P)\).
Consequently
\[
 \begin{split}
     d_r(C_j)-d_r(C_j\cap C_{j-1})
        &=(d_{pj}-d_{kj})-(d_{pj}-d_{kj-\ell})\\
        &=d_{kj-\ell}-d_{kj}
          \le(\ell/k)(d_{k(j-1)}-d_{kj}).
 \end{split}                                                        \tag{11}
\]
The last \(\ell\) differences in a block of \(k\) have average at most the whole block average.
Since each new subgroup adds at most the left side of (11) to the dimension of the sum, \(C=\sum_{j=0}^{a-1} C_j\) has dimension at most \((\ell/k)d_r(P)\).

Before passing to \(V/F\), let \(\pi_j\) be the spectral projection for \(j/a\le q<(j+1)/a\), including the right endpoint on the last interval.
These projections preserve the numerators in (10) and \(U_p\).
Put \(H_j=\pi_j H\) and denote its image in \(P\) by \(\bar H_j\).
From (10) we have
\[
            H_j\subseteq v^{pj}Q,\qquad
            d_r(v^{\ell j}H_j)\le\frac{\ell}{ka}d_r(\pi_j V).
\]
Indeed increasing the exponent in the numerator for \(Q\) by \(pj/(ka)\) leaves \(q-pj/(ka)\ge(\ell/k)q\ge h\) as the difference from the denominator exponent on this interval.
For \(H\) the corresponding difference after multiplication by \(v^{\ell j}\) is \((h-\ell j/(ka))_+\le\ell/(ka)\), giving the dimension bound by (7).
Hence \(\bar H_j\subseteq v^{pj}P\) and
\[
         d_r\big(\bar H_j/(\bar H_j\cap C_j)\big)
            =d_r(v^{\ell j}\bar H_j)\le d_r(v^{\ell j}H_j).
\]
Modulo \(C\), the sum \(\bar H=\sum_j\bar H_j\) thus contributes at most \(\ell n/(ka)\), since the projection dimensions sum to \(n\).
Letting \(a\rightarrow\infty\) proves (9).

We have \(\bar Q=E/F\) and \(\bar H=(F+zU_c)/F\).
Now (8), (9) and (6) prove the upper bound in (3) on \(\mathcal L\).
The bound persists on \(\mathcal C\) by continuity and affineness.
The subcollection assertion follows from nonnegativity on every rank and linearity, with absolute convergence in the countable case by the matrix size bounds.

### The module and equality

On \(M\) the operators \(t,y\) are recovered from the actions of \(u_1,u_2\) by the terminating logarithm series.
Put \(J M=tM+yM\), where \(J\) denotes the augmentation ideal.
This equality follows from the exponential formulas and the fact that \((u_j-I)M\) is the image of the corresponding nilpotent operator.
All products of length \(k\) in \(t,y\) vanish by (1), so \(J^k M=0\).

For a module endomorphism \(f\) write the \(a\)-component of \(f(a_0)\) as \(P(t)a_0\).
Since \(f(b_i)\in\ker t\), its only possible \(a\)-component is a multiple of \(a_{k-1}\).
The equations
\[
             y f(b_i)=t^{p+i} f(a_0)=P(t)a_{p+i}
\]
force its \(b\)-coefficients to be those of \(P(t)a_{p+i}\) on \(a_p,\ldots,a_{k-1}\).
Thus on \(M/JM\), in the basis given by \(a_0,b_0,\ldots,b_{\ell-1}\), the matrix is triangular with common diagonal \(P(0)\).
For an idempotent it is zero or the identity, since either it or its complement is nilpotent on that quotient.
An endomorphism zero there carries \(J^j M\) into \(J^{j+1}M\) for every \(j\), so an idempotent zero there vanishes.
The same reasoning applies to the complement, proving indecomposability.

Return to the original subgroups (5) with \(T=h_1,\ Y=h_2\).
On \(M\) these act by \(\sin t\) and \(y\).
The powers of \(\sin t\) have the images and kernels of the corresponding powers of \(t\), since \(\sin t\) is \(t\) times an invertible polynomial in \(t\).
Here \(F=E=\langle a_p,\ldots,a_{k-1}\rangle\).
Indeed \(K_p\) omits precisely the first \(\ell\) vectors of the \(a\)-chain and \(U_c\cap K_\ell=U_p\).
Also \(B\) is spanned by \(a_c,\ldots,a_{k-1}\) and all the \(b'_i\).
Thus
\[
              D_{r_M}=\frac{2k\ell}{k+2\ell},\qquad r_M(T^m)=0 .   \tag{12}
\]
For \(r=\alpha r_M+(1-\alpha)s\in\mathcal C\) with \(s\in\mathcal P(A)\), (3) gives
\(\alpha D_{r_M}\le\ell(1-r(T^m))\).
By [C990](Yin_C_A0990_v1.md#a-weight-exposed-by-finitely-many-matrices), applicable since \(A\) is finitely generated, \(w_M(r)\) is precisely the largest admissible coefficient at \(r\).
This gives the upper bound in (2).

To attain it at zero, use the matrices
\[
             t(s)=s E_{11},\qquad y(s)=s^p(E_{12}+E_{21})
\]
on \((\mathbb C[s]/(s^k))^2\).
The basis vectors \(s^i e_1\) give the \(a_i\), and \(s^i e_2,s^{p+i}e_2\) for \(0\le i<\ell\) give \(b_i,b'_i\).
The other \(c\) vectors \(s^i e_2\), \(\ell\le i<p\), give trivial summands.
Take the analytic unitary pair \(\exp(\mathrm i t(s)),\exp(\mathrm i y(s))\) at \(s=e^{-L/k}\), with the remaining generators fixed at the identity.
By the [analytic calculation following C1221, (15)](Yin_C_A1221_v1.md#realization-on-equal-layers), its logarithmic limit with normalized trace is the rank of this module.
Indeed both series are unitary for real \(s\) and equal the identity at zero, and their reductions modulo \(s^k\) give exactly the specified actions.
This yields weight \((k+2\ell)/(2k)\) and also proves minimality of \(c\) by the upper bound.
For arbitrary \(\lambda\), take the direct sum with the character sending \(u_1\) to \(\mathrm i\) and all other generators to \(1\), using trace weights \(1-\lambda,\lambda\) and omitting any zero weight.
This puts the resulting rank in \(\mathcal L\) and realizes (2), since the character has \(r(T^m)=1\).

Finally the functional \(D_r+\ell r(T^m)\) exceeds its upper bound \(\ell\) at \(r_M\) by \(\ell(k-2\ell)/(k+2\ell)\).
Its absolute coefficients sum to \(4k+2\ell\), proving (4).
If the limit inferior assertion failed, one could choose a sequence of observations with \(L\rightarrow\infty\) staying strictly below that bound by a fixed amount.
A pointwise convergent subnet on all matrices exists by the same product compactness as above and would violate (4) in \(\mathcal L\).

## Current assessment

[Selected decision](#decision-reviewed-sharp-weights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:36 |
| status | open |
| reason | I submit the quotient estimate, sharp weights and finite separation for proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The modules (1), the maxima (2), both rank inequalities (3), the subcollection bound and the six tests (4). |
| argument | [Argument](#argument) | Projected equations, powers of central scalars on quotients, spectral intervals, indecomposability and the two-dimensional realization. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimensions, projections, images and pullback of finite systems on all modules, used in (5)–(11). |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | The maximal coefficient and its recovery on finite modules over a finitely generated algebra. |
| dependency | [C1212](Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Sylvester ranks of pointwise limits for nets of uniformly bounded families, including the extension to the product algebra. |
| dependency | [C1221](Yin_C_A1221_v1.md#decision-reviewed-three-layers) | The five-dimensional example and the analytic realization calculation after (15) for arbitrary truncation lengths. |

### Decision reviewed-sharp-weights

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:43 |
| status | proved |
| reason | The proof estimates images on the quotient using central scalars. The spectral projections are only used before taking the quotient. The two-dimensional analytic family attains the upper bound, including the original five-dimensional case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The modules (1), the maxima (2), both rank inequalities (3), the subcollection bound and the six tests (4). |
| argument | [Argument](#argument) | Projected equations, powers of central scalars on quotients, spectral intervals, indecomposability and the two-dimensional realization. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimensions, projections, images and pullback of finite systems on all modules, used in (5)–(11). |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | The maximal coefficient and its recovery on finite modules over a finitely generated algebra. |
| dependency | [C1212](Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Sylvester ranks of pointwise limits for nets of uniformly bounded families, including the extension to the product algebra. |
| dependency | [C1221](Yin_C_A1221_v1.md#decision-reviewed-three-layers) | The five-dimensional example and the analytic realization calculation after (15) for arbitrary truncation lengths. |
| review | [R1177](../audits/reviews/Yin_R_A1177_v1.md#finding) | The exact maximum, indecomposability, six matrix tests, countable combinations, analytic realization and all four inputs. |
