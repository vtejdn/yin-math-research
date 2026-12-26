---
author: Yin
---

# Inverse columns on the same member of a bordered trial

For the [odd alternating example](Yin_D_F0062.md#example) the original sample itself can be used for every column in the [determinant and second exterior tests](Yin_D_F0063.md#direct).
The conditional polynomials in a bounded number of stars have bounded degree, so one comparison with their coefficients controls all replacements of those stars.
Taking the difference of two derivatives on this same sample keeps the denominator fixed.
It gives the alternating part of the resolvent, from which the shifted equation recovers the full resolvent.
This tentative argument was developed for Yin on 2026-12-26 and has no independent review.

<a id="model"></a>
## The two characteristic polynomials

Use the [rational Brown measure question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) with two independent colors, any coupling across sizes and
\[
   W_{j,ab}=\mathrm i\sqrt{3/n}\,t_{j,ab}\quad(a<b),\qquad
   W_{j,ba}=-W_{j,ab},\qquad W_{j,aa}=0,
\]
where all \(t_{j,ab}\) are independent uniform on \([-1,1]\) within size \(n\).
These Hermitian inputs have centered strict uppers of second absolute moment \(1/n\) and meet (L-off) and (D-trunc).
Put
\[
     Q=W_1+W_2,\qquad D=W_1+\mathrm i W_2,\qquad R=D-Q^\dagger,\qquad
     M_z=\begin{pmatrix}D-z&I\\ I&Q\end{pmatrix}.
\]
The target \(\mu\) is the Brown probability of \(s_1+\mathrm i s_2-(s_1+s_2)^{-1}\) for free standard semicirculars in a finite von Neumann algebra with faithful normal tracial state.
The free denominator is semicircular of variance two, hence injective with affiliated inverse.

Work at odd \(n\ge3\).
With probability one \(Q'\), obtained from \(Q\) by deleting the first site, is invertible.
Indeed the determinant polynomial is nonzero by pairing the remaining sites, and the entries have a joint density in the real parameters.
Alternation gives nullity one, with a real unit kernel vector \(u\) satisfying \(u_1\ne0\).
Write \(O\) for a real orthonormal basis matrix of \(u^\perp\), \(Q_\perp=O^{\mathsf T}QO\) and \(T=O^{\mathsf T}DO-Q_\perp^{-1}\).
Thus \(Q^\dagger=OQ_\perp^{-1}O^{\mathsf T}\), and \(R,T\) are alternating under the transpose, even though their entries can be complex.
As in [the compressed characteristic identity](Yin_D_F0062.md#scope),
\[
         \det M_z=\det\big(Q(D-z)-I\big)=-\det Q_\perp\det(T-z).         \tag{1}
\]
For the first equality exchange the two block columns and eliminate the top left identity, so the exchange sign \((-1)^{n^2}\) cancels the sign \((-1)^n\) from negating the remaining block.
For the second use the basis \([u,O]\) in which the first row of \(Q(D-z)-I\) is \((-1,0)\).

Use the [affine border](Yin_D_F0063.md#border) on the same sample,
\[
       H(z)=\begin{pmatrix}
          Q&0&0&E\\
          0&D-z&I&0\\
          -I&I&Q&0\\
          0&0&-I&Q
       \end{pmatrix},\qquad E=UV^* .
\]
Take \(U=V=e_1\), or independent Gaussian columns independent of the two arrays, so \(u^*U,V^*u\ne0\) almost surely.
The choice is kept fixed under changes of the two colors.
Write \(G_z\) for the inverse block on the two middle channels.
With \(L=(R-z)^{-1}\) the identities are
\[
  \det H(z)=c(Q,E)\det(R-z),\qquad
  G_z=\begin{pmatrix}
       L&-LQ^\dagger\\ -Q^\dagger L&Q^\dagger+Q^\dagger L Q^\dagger
      \end{pmatrix},\qquad c(Q,E)\ne0 .                              \tag{2}
\]
Indeed, for a source \((0,a,b,0)\) and unknown \((r,x,y,v)\), the first row implies \(V^*v=0,\ r\in\ker Q\).
The last row gives \(y=Qv\in u^\perp\).
The third row now gives \(y=Q^\dagger(b-x)\) and determines \(r\), so the second row is \((R-z)x=a-Q^\dagger b\).
For this elimination the block on \(r,y,v\) in the first, third and fourth rows is invertible, since for \(x=b=0\) one gets \(y=r=0\), then \(Qv=0,\ V^*v=0\) force \(v=0\).
Its determinant up to a fixed sign is \(c(Q,E)\), independent of \(D,z\).

<a id="stars"></a>
## Simultaneous ratios at the original sample

Fix a positive integer \(r_0\).
Use any set \(J\) of one to \(r_0\) sites and expose the scalars off the stars meeting \(J\), together with the border.
Take \(f\) from the list consisting of \(\det H(z)\), \(\det M_z\), \(\det Q'\) and every signed complementary minor of \(H(z)\) deleting at most two rows and equally many columns in the middle channels.

For fixed \(z\), each is a complex polynomial in at most \(2r_0n\) independent uniforms, of total degree at most \(8r_0\).
Indeed a determinant term uses varying entries only in the four rows and four columns per site in \(J\), and each entry is affine.
For the smaller matrices the same upper bound works.

Let \(M_f\) be the maximum modulus of the monomial coefficients after exposure.
For nonzero polynomials the [product sublevel bound](../claims/Yin_C_F0186_v31.md#product-polynomial-sublevel) applies conditionally with fixed degree and concentration function at most \(\min(1,r)\) at radius \(r\).
Taking its parameter to be \(B\log n\), the failure probability of \(M_f\le n^B|f(t)|\) is at most \(C(1+n)n^{-c B}\) for sufficiently large \(B\).
The inequality holds identically for the zero polynomial.
The number of monomials is polynomial in \(n\) at this degree.
On the entire cube every monomial is bounded by one and every partial derivative by \(8r_0\).
Hence after increasing the exponent, except with probability at most \(n^{-10}\) at each fixed \(z\), simultaneously for all these \(f,J\),
\[
       \sup_{\widetilde t}|f(\widetilde t)|
          +\max_\alpha|\partial_\alpha f(t)|
                      \le n^A |f(t)| .                               \tag{3}
\]
The supremum varies all the star coordinates in their original intervals and \(\alpha\) runs through those coordinates.
The union costs \(O_{r_0}(n^{r_0+4})\), absorbed by the choice of \(B\).
Only the original law within one size was used.

On the disk \(|z|\le n\) the expected area of failure is at most \(\pi n^{-8}\).
Markov's inequality and Borel–Cantelli give failure area at most \(n^{-2}\) almost surely eventually.
Adjoin \(|z|<1/n\) and the finite zero sets of the two determinants in (1) and (2) to this exceptional set.
The total areas are still summable.
Thus the estimates below hold on one event outside vanishing area on every fixed disk, and also eventually at almost every level on that event.

In particular (3) bounds the first ratio of [D63 (13)](Yin_D_F0063.md#direct) by \(n^A\) for every primary site and every cube of admissible changes, keeping the realized member as corner zero.
For the second test, the product of \(\det H\) and any entry \(g\) of \(G_z\) is a signed complementary minor by the inverse formula.
Thus
\[
     \frac{\sup_{\widetilde t}|(\det H\,g)(\widetilde t)|}
          {|\det H(t)|}\le n^A |g(t)|,                               \tag{4}
\]
with polynomial continuation at singular corners.
The same holds for any order-two minor of \(G_z\) by [Jacobi's identity](../claims/Yin_C_F0506_v1.md#inverse).
All selections, including the sites and the changes, may therefore use the sample.

<a id="derivative"></a>
## Recovering every middle column from the two colors

To bound the original entries in (4), use the derivatives in (3) as in the [single-edge determinant estimate](../claims/Yin_C_F0392_v2.md#proof).
For a nonsingular matrix \(A\), differentiation gives \((\det A)'/\det A=\operatorname{Tr}(A^{-1} A')\) by expanding \(\det(I+tA^{-1}A')\) to first order.
Write \(F_{ab}=e_a e_b^{\mathsf T}-e_b e_a^{\mathsf T}\).
For \(2\le a<b\le n\), differentiation of \(\det Q'\) in \(t_{1,ab}\) gives the ratio
\[
        \mathrm i\sqrt{3/n}\operatorname{Tr}\big((Q')^{-1}F_{ab}\big)
           =2\mathrm i\sqrt{3/n}\big((Q')^{-1}\big)_{ba},
\]
using the retained indices and alternation.
Thus \(\|(Q')^{-1}\|\le n^{C}\) by (3), with \(C\) allowed to increase below.
The same bound holds for \(Q^\dagger\).
Indeed if \(S=\operatorname{diag}(0,(Q')^{-1})\) then \(QSQ=Q\), since the first diagonal Schur complement vanishes by rank.
Compressing to \(u^\perp\) gives \(Q^\dagger=(I-uu^*)S(I-uu^*)\).
In particular \(\|R\|,\|T\|\le n^C\), since the entries of \(D\) are \(O(n^{-1/2})\).

For each \(a<b\) now use \(\partial=\partial_{t_{1,ab}}-\partial_{t_{2,ab}}\).
Along this real line \(Q\) stays exactly fixed and
\[
                          \partial D=(1+\mathrm i)\sqrt{3/n}\,F_{ab}.
\]
Consequently (2) and (1) give respectively
\[
       \frac{\partial\det H}{\det H}
          =(1+\mathrm i)\sqrt{3/n}\,(L_{ba}-L_{ab}),\qquad
       \frac{\partial\det M_z}{\det M_z}
          =(1+\mathrm i)\sqrt{3/n}\,(\widetilde L_{ba}-\widetilde L_{ab}),
       \quad \widetilde L=O(T-z)^{-1}O^{\mathsf T}.                  \tag{5}
\]
In the second formula the basis \(O\) stays fixed and the trace pairs \((T-z)^{-1}\) with \(O^{\mathsf T}F_{ab}O\).
Both derivatives on the original coordinates were bounded before taking the difference.
There is no independence assumption after fixing \(Q\).
Equations (3) and (5) bound the norms of \(L-L^{\mathsf T}\) and \(\widetilde L-\widetilde L^{\mathsf T}\) by \(n^C\).
Compressing the latter to the real basis of \(u^\perp\) gives the corresponding bound for \((T-z)^{-1}\) minus its transpose.

For any alternating \(A\) and \(Z=(A-z)^{-1}\), adding the equations \((A-z)Z=I\) and \((-A-z)Z^{\mathsf T}=I\) gives
\[
                z(Z+Z^{\mathsf T})=A(Z-Z^{\mathsf T})-2I .           \tag{6}
\]
Since \(|z|\ge1/n\), use (6) with \(R,T\), then (2), to obtain on the same member
\[
                    \|L\|+\|(T-z)^{-1}\|+\|G_z\|\le n^C .             \tag{7}
\]
This controls every middle column and all the second exterior tests in (4) simultaneously.
In particular no nonvanishing lower bound for a chosen exterior coordinate is needed.

The numerator \(M_z\) is strictly expanding, since the two noise coefficients \(I_2,\operatorname{diag}(\mathrm i,1)\) have only the coordinate lines as common invariant lines and the drift preserves neither.
Take the strict cutoff \(d_n=1+\lceil1600\log n\rceil\) of [D63 (3)](Yin_D_F0063.md#criterion).
For any orthogonal projections \(P_1,P_2\) and decreasing singular values the estimate on the retained levels gives
\[
        \frac1n\sum_{j=1}^{d_n}\log^+s_j^\downarrow(P_1G_zP_2)
                    \le C d_n\log n/n ,
\]
with zero padding and \(\log^+0=0\).
It therefore tends to zero in area measure.
For any level-independent choices of compressions it tends to zero in every finite local \(L^v,\ v\ge1\), by the [exponential bound (2)](../claims/Yin_C_F0506_v1.md#statement) for the inverse of \(H\) with constant multipliers, and the [fixed exponent criterion](../claims/Yin_C_F0506_v1.md#limit).

<a id="limit"></a>
## Transfer from the compressed roots

For this model one can conclude independently of the proposed comparison in D63.
Write \(w=O^{\mathsf T}Du\).
In the basis \([u,O]\) the matrix \(R-z\) has diagonal blocks \(-z,T-z\) and off-diagonal blocks \(-w^{\mathsf T},w\).
The Schur complement and its inverse are
\[
       f_n(z)=\frac{\det(R-z)}{\det(T-z)}
                    =-z+w^{\mathsf T}(T-z)^{-1}w,\qquad
                      f_n(z)^{-1}=u^{\mathsf T}Lu .
\]
By (7), the bound on \(D\) and \(|z|\le n\), both moduli are at most \(n^C\) on the retained levels.
Thus \(n^{-1}\log|f_n|\to0\) in area measure on every disk.
The [exponential bounds](../claims/Yin_C_F0506_v1.md#statement) on the two normalized characteristic logarithms and the [norm criterion for their difference](../claims/Yin_C_F0506_v1.md#limit) give convergence to zero in every finite local \(L^v,\ v\ge1\).

By (1) and the [reviewed projective comparison](../claims/Yin_C_F0592_v1.md#statement), the \(n-1\) eigenvalues of \(T\) counted with algebraic multiplicity and one point at infinity, each with weight \(1/n\), converge weakly on the sphere to \(\mu\).
The distributional Laplacian of \(n^{-1}\log|f_n|\) divided by \(2\pi\) is the difference of the eigenvalue probability of \(R\) and the finite part of this projective measure.
The local norm limit thus gives vague convergence for \(R\) to \(\mu\), hence weak convergence on the plane since \(\mu\) has mass one, as in [the cutoff argument](../claims/Yin_C_F0510_v1.md#centering).
At even sizes \(Q\) is invertible almost surely by the same pairing test, so the exact comparison gives the same conclusion.
This yields the proposed one-event full-sequence weak limit for this model.
The scalar concentration in (3), the common-denominator variation in (5) and alternation in (6) are used specifically here.
