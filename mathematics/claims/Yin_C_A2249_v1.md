---
author: Yin
---

# One interval guard suffices and each feedback stage costs at most one power

I obtained these estimates on 29 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[C2243](Yin_C_A2243_v1.md#additional-equations-and-the-interval-test) uses two unshifted guard expressions in [C2179 (5)](Yin_C_A2179_v1.md#an-input-at-one-distance).
Keeping only the guard on the first input leaves a feedback equation on the second.
The special way the first input enters the equation saves a power even for contractions that do not commute with the marker.

## Statement

### Feedback equations

Use a von Neumann algebra with a faithful normal tracial state, summed over matrix diagonals.
Use \(b_J(t)=\mathrm t\mathbf1_{[0,t]}(|J|)\), and let \(\ell(J)\) be the integral of the logarithm of the singular values with zero included.
At each stage use diagonal matrices \(g,h\) of Haar unitaries of the same size, with arbitrary dependence within and across stages.
Set
\[
   X=I-g,\qquad Y=I-h,\qquad A=X^*X+Y^*Y,\qquad
           F=X A^{-1}X^*,\qquad d=\ell(A).
\]
Use the affiliated inverse.
In particular \(F\) is a positive contraction.
Take \(K=I-R\) with \(R=\alpha(I-V)\), \(\alpha>0,\ \|V\|\le1\), in the full matrix algebra of that stage.
This includes any contraction \(K\) and allows mixing the coordinates.
For a supplied column \(b\), use either of the equations
\[
                  z=F Kz+(I-F)b,\qquad
                  z=(I-F)Kz+F b .                                    \tag{1}
\]
Realize it by one call on \(Kz-b\), thus using variables \(z,q\) and taking as outputs \(r,e\) given by
\[
 \begin{array}{c|l|l}
        &r &e\\ \hline
   \mathrm{I}& z-b-Xq & A q-X^*(Kz-b)\\
   \mathrm{II}&Rz+Xq & A q-X^*(Kz-b).
 \end{array}                                                        \tag{2}
\]
Write \(D\) for the matrix on \(z,q\) when \(b=0\).
Both types satisfy
\[
  \ell(D)\ge0,\qquad  b_D(t)\le C\sqrt t\qquad(0<t\le1).               \tag{3}
\]
Solve in the affiliated algebra for prescribed \(r,e,b\).
The map \(H:b\mapsto (z,q)\) when \(r=e=0\) satisfies
\[
   \mathrm t\mathbf1_{(s,\infty)}(|H|)\le C/s\quad(s\ge1).
                                                                         \tag{4}
\]
As maps of \(b\), \(Rz\) and \(Yq\) are even bounded uniformly.
Constants may depend on the dimension and \(\alpha\), with no dependence on the unitaries or contraction.
In particular for \(J_0=F\) or \(I-F\) one has
\[
             \ell(I-J_0K)\ge-d,\qquad b_{I-J_0K}(t)\le C\sqrt t .
                                                                         \tag{5}
\]

### Successive equations and one guard

Begin with one or more of the square systems of [C2243](Yin_C_A2243_v1.md#square-systems), with maximum inverse pole order bounded by \(k\ge1\) and no interior determinant roots.
Use their realized matrices with all call residuals.
Their logarithms are denoted by \(\ell_i\).
Append \(a\ge0\) stages of (2), allowing \(b\) to be any bounded linear combination of the preceding variables.
Use all the outputs of the initial systems and of (2) to form a square matrix \(J\).
Then
\[
                \ell(J)\ge\sum_i\ell_i,\qquad
                b_J(t)\le C t^{1/(2k+a)}\quad (0<t\le1).               \tag{6}
\]
Arbitrary extra bounded rows without new variables preserve these bounds.
If further outputs use finitely many new calls with their residuals, as in [C2243 (4)](Yin_C_A2243_v1.md#additional-equations-and-the-interval-test), the logarithmic lower bound still holds and the exponent becomes \(1/(2k+a+1)\).
The calls can take all the previous systems' variables as inputs and in this last circuit use earlier computed outputs, without using the new raw auxiliary variables.
The constants can also depend on the fixed circuits, stage count and coefficient bounds.
Both exponents are best possible for every \(k,a\), even with integral matrices over the infinite cyclic group if matrix-valued Haar unitaries are allowed.

In particular use the interval equations in the form of [C2214](Yin_C_A2214_v1.md#two-systems-and-a-group-with-finite-abelianization), with marks \(w,v,b'\) unitary, including
\[
                  f(w-v)\zeta+(1-f)(w\zeta-b'w\xi).                 \tag{7}
\]
The only guard needed is
\[
                              f(1-f)\xi                              \tag{8}
\]
on the first column, coordinate by coordinate.
Use ordinary single-site scalar circuits for (8) and the call on \(v\zeta-b'w\xi\) for (7).
One may also compute the two terms in (7) by separate calls.
Take arbitrary infinite-order group elements for the pair producing \(f\).
There is no height, independence or commutation requirement.
Then even with all other guards removed, the realized interval matrix, including the first interval equation, and its Gram matrix are injective with nonnegative full logarithm.
Their small spectrum bounds are respectively \(O(t^{1/4})\) and \(O(t^{1/8})\).
The constants are uniform with fixed circuits and coefficient bounds.

There is also a consequence for the [marker equations of C1396 (3)](Yin_C_A1396_v1.md#a-marker-from-positive-contractions).
For arbitrary unitary \(V_0\) and \(l\ge1\), the realized system
\[
         (1-f)\xi,\qquad y-(1-f)V_0 y-f\xi,\qquad fV_0y-V_0^l f\xi       \tag{9}
\]
has nonnegative full logarithm and small spectrum \(O(t^{1/3})\) using just the calls on \(\xi,V_0 y\), for the same infinite-order replacements.
If \(V_0^l\) commutes with \(x=1-g\) in \(f=x A^{-1}x^*\), the bound improves to \(O(t^{1/2})\) provided either \(V_0\) is Haar or \(V_0^l\) also commutes with \(A\).
These estimates leave open removal of (8) without further assumptions and do not apply to the endpoint atoms used for the constructions in C2179 and C1396.

## Argument

### Logarithms and inverse tails

We use the [affiliated logarithmic ring](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) and the [identities of C2243](Yin_C_A2243_v1.md#factoring-the-determinant).
They give \(0\le F\le I\), \(\ell(F)=\ell(I-F)=-d\), \(0\le d\le(\mathrm t I)\log4\), and \(\ell(X)=\ell(Y)=0\).
The inverse of \(A\) lies in the ring.
Elimination of \(q\) shows
\[
           \ell(D)=d+\ell(I-J_0K),
\]
with \(J_0=F\) or \(I-F\) in the two cases.
Indeed the shears with identity diagonal have logarithm zero by scaling and conjugation as in [C2214 (5)](Yin_C_A2214_v1.md#cancellation-in-the-integral-equations).
Write \(I-J_0 K=J_0^{1/2} L J_0^{-1/2}\) with
\[
          L=I-J_0^{1/2}KJ_0^{1/2},\qquad \operatorname{Re} L\ge I-J_0 .
\]
This similarity preserves the logarithm since both powers belong to the ring.
For a vector in the small singular subspace \(|L|\le t\), its quadratic form under \(I-J_0\) is at most \(t\) times the squared norm.
Thus \(b_L(t)\le b_{I-J_0}(t)\) by [spectral dimension comparison](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold), and \(\ell(L)\ge-d\) by integrating.
This proves both logarithmic bounds, also giving an affiliated inverse of \(D\).

Use [C2243 (6)](Yin_C_A2243_v1.md#inverting-with-a-power-estimate), saying an operator has exponent at most \(j\) when the trace of its singular projection above \(C s^{-j}\) is at most \(Cs\) for \(0<s<1\).
Exponents add as upper bounds for products and take their maximum for sums or block assembly.
In particular \(X^{-1},Y^{-1},(X^*)^{-1},A^{-1/2}\) have exponent at most one by the circle laws.
To see that \(D^{-1}\) has exponent at most two and \(H\) at most one we give energy bounds.
We use
\[
       \|Ru\|^2,\ \|R^*u\|^2
               \le 2\alpha\operatorname{Re}\langle Ru,u\rangle          \tag{10}
\]
by expanding the squared norms and using contractivity.
For the calculations with prescribed rows we can work on the common domain of the affiliated solution maps.
An estimate there for a bounded expression on a dense domain gives the same bound on its closure.

### The two energies

In case I eliminate \(z=b+Xq+r\).
This gives
\[
     Pq=e+X^*K r-X^*R b,\qquad P=Y^*Y+X^*R X.
\]
For \(b=0\) the real part of \(P\) dominates \(Y^*Y\), hence \(b_P(t)\le b_Y(\sqrt t)\) just as for \(L\).
The solution uses \(P^{-1}\) with exponent at most two, and all other coefficients are bounded.
For \(r=e=0\) write \(E=\operatorname{Re}\langle R Xq,Xq\rangle\ge0\).
Then
\[
       \|Yq\|^2+E\le\|b\|\|R^*Xq\|\le (2\alpha E)^{1/2}\|b\|.
\]
Consequently \(Yq,RXq\) and \(Rz\) are bounded maps of \(b\).
Applying \(Y^{-1}\) and recovering \(z\) proves (4).

In case II use the equations in the form
\[
         Rz+Xq=r,\qquad Y^*Y q-X^*z=e-X^*r-X^*b .
\]
Taking real parts after pairing with \(z,q\) respectively cancels the mixed terms.
For \(b=0\),
\[
   \|Yq\|^2+\operatorname{Re}\langle Rz,z\rangle
                        \le C\|(r,e)\|\|(z,q)\| .
\]
On the spectral subspace \(|D|\le t\), \(0<t\le1\), this bounds \(\|Yq\|\) and, by the second equation, \(\|X^*z\|\) by \(C\sqrt t\|(z,q)\|\).
Dimension comparison with \(X^*\oplus Y\) proves (3).
For \(r=e=0\) the right side of the energy identity is instead
\[
                 -\operatorname{Re}\langle b,Xq\rangle
                         =\operatorname{Re}\langle b,Rz\rangle .
\]
Now (10) again bounds the maps \(Rz,Yq\).
The second equation also bounds \(X^*z\), proving (4) by the same inverse estimates.
In either case with \(b=0,e=0\) the map \(r\mapsto z\) is \((I-J_0K)^{-1}\), an entry block of \(D^{-1}\).
This proves the remaining bound in (5).

### Assembly

The initial systems have inverse exponent at most \(2k\) by [C2243 (1)](Yin_C_A2243_v1.md#square-systems).
At each new stage the solution is
\[
                            D^{-1}(r,e)+H b .
\]
All old variables enter \(b\) through bounded coefficients.
The maximum exponent therefore rises by at most one by (3) and (4), proving (6) by passing from inverse upper tails to singular lower tails.
The square matrix is block triangular with the indicated diagonal blocks, giving its logarithmic bound by elimination.
For extra calls each residual \(e'=Aq'-X^*u\) gives
\[
                 q'=A^{-1}X^*u+A^{-1}e',\qquad
                  Xq'=Fu+X A^{-1}e' .
\]
Both \(A^{-1}X^*,X A^{-1}\) have exponent at most one since \(X A^{-1/2}\) is a contraction.
The computed outputs retain the old exponent bound and the new variables need at most one more.
The extra pivots add nonnegative logarithms, and all additional rows can only increase the Gram form.

In (7) take \(z=w\zeta,\ K=vw^{-1},\ b=b'w\xi\).
The row is exactly case I after elimination.
The change by \(w\) has no effect on singular values or logarithms.
The guard (8) gives the initial system with \(k=1\) and nonnegative logarithm by [C2243 (2)](Yin_C_A2243_v1.md#square-systems).
Thus the two rows with their call residuals give exponent three for the inverse.
If the two calls in (7) are on \(w\zeta-v\zeta\) and \(w\zeta-b'w\xi\), replace the second auxiliary and its residual by their differences from the first.
This gives the call on \(v\zeta-b'w\xi\).
The remaining call now uses \(Rz\) with \(R=I-K\).
This auxiliary still has exponent at most three, since \(Rz\) already has exponent at most two by (3) and the bounded map in (4).
The changes are bounded invertible shears of zero logarithm.
Calls used for the first interval equation or further outputs need at most one more, giving the stated powers, with the exponent halved for the Gram matrix.

For (9) start with the guard and denote the auxiliaries for \(\xi,V_0 y\) by \(q_1,q_2\).
Use \(z=y,\ K=V_0,\ b=\xi\) in case II, with the auxiliary and residual differences in place of \(q,e\).
These are again bounded shears with zero logarithm in the square system before the final row.
Thus (6) applies with \(k=a=1\).
For the improved bound let the last two output rows be
\[
             r_1=(1-V_0)y+x(q_2-q_1),\qquad
             r_2=x q_2-V_0^l x q_1 .
\]
When \(V_0^l\) commutes with \(x\), we have \(q_2=V_0^l q_1+x^{-1}r_2\).
All guard variables have exponent at most two as maps of the rows by C2243.
If \(V_0\) is Haar then
\[
                 y=\sum_{i=0}^{l-1}V_0^i x q_1
                                  +(1-V_0)^{-1}(r_1-r_2)
\]
has exponent at most two as well.
If instead \(V_0^l\) commutes with \(A\), the two call residuals \(e_j\) give
\[
     x^*(V_0 y-V_0^l\xi)=A x^{-1} r_2+V_0^l e_1-e_2 .
\]
Here \(V_0^l\) also commutes with \(x^*\) since it is unitary.
Thus \(y\) has the same exponent bound.
In both cases the displayed recovery formulas give a left inverse in the affiliated algebra with exponent at most two.
Indeed on a subspace where this inverse is bounded by \(C s^{-2}\) the original operator, restricted to inputs with outputs in that subspace, is bounded below by \(s^2/C\).
The trace cost of that restriction is \(O(s)\), giving the asserted power by dimension comparison.

### Sharpness

Use the circle variable \(t=e^{i\theta}\) and the two by two matrix algebra over its Haar probability space with normalized matrix trace.
Take
\[
    g=-t I,\qquad
    h=t\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
    K=\begin{pmatrix}0&t\\ t^{-1}&0\end{pmatrix},\qquad
    B=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\]
Both \(g,h\) are Haar by their scalar powers of \(t\), and \(K\) is unitary.
Use these data at each stage, with \(b=Bz_{\rm prev}\) and case I, starting from the initial variable \(z_0\) of the scalar circuit \(P(u)=(1-u)^k\) on this same pair.
All realized entries in the original basis are integral Laurent polynomials.

In the basis \(v_\pm=(1,\pm1)^{\mathsf T}/\sqrt2\), \(B\) interchanges the coordinates,
\[
       F=\operatorname{diag}\big((1+\cos\theta)/2,1/2\big),\qquad
       K=\begin{pmatrix}\cos\theta&-i\sin\theta\\
                          i\sin\theta&-\cos\theta\end{pmatrix}
\]
near \(\theta=0\).
With \(c=\cos\theta,\ u=(1+c)/2\),
\[
         \det(I-FK)=1+c/2-u c-u/2
                       =(1-c)(3+2c)/4 .
\]
Consequently
\[
      \theta (I-FK)^{-1}(I-F)B
               \longrightarrow
             \begin{pmatrix} -4i/5&0\\0&0\end{pmatrix}.
\]
Indeed the first column before division by the determinant has entries \(-i u\sin\theta/2,(1-u c)/2\), and the second column contains the factor \(1-u\).

Take \(z_0=v_+\) and solve all call residuals and stage rows exactly at each small \(\theta\ne0\).
After \(a\) stages the norm of \(z_a\) is bounded below by a positive constant times \(|\theta|^{-a}\), by the nonzero power of the displayed limit.
The only remaining output has norm \((1-u)^k=O(|\theta|^{2k})\).
Hence the smallest singular value is at most \(C|\theta|^{2k+a}\).
For the last assertion append a call on \(z_a\) with \(g=h=t I\), using output \(2Xq'-z_a\).
With zero residual this vanishes, and \(\|q'\|=\|z_a\|/(2|1-t|)\), gaining another inverse power.
Integrating on a short arc gives the matching lower bounds on the small spectral masses for both matrices, proving sharpness.

## Current assessment

[Selected decision](#decision-reviewed-one-guard)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:55 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both feedback equations, successive systems, sharp powers, a single interval guard and two endpoint tests for the periodic marker. |
| argument | [Argument](#argument) | Energy and logarithmic bounds, inverse estimates, application to the interval and periodic equations, and sharp integral example. |
| dependency | [C2243](Yin_C_A2243_v1.md#decision-reviewed-realized-tests) | Initial systems, pair identities and rules for exponents. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inversion and multiplicativity. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral subspace comparison. |
| dependency | [C2214](Yin_C_A2214_v1.md#decision-reviewed-marker-cost) | Elimination and the group form of the two interval equations. |
| support | [C2179](Yin_C_A2179_v1.md#an-input-at-one-distance) | Original interval and call pattern. |
| support | [C1396](Yin_C_A1396_v1.md#a-marker-from-positive-contractions) | Original periodic marker. |

### Decision reviewed-one-guard

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:59 |
| status | proved |
| reason | The coercive real parts give inverse exponent two, with one power saved on the specified forcing. R2215 verifies the composition, the single guard, both periodic estimates and the sharpness examples for integer pole bounds. The extremal Haar inputs can be matrix-valued. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both feedback equations, successive systems, sharp powers, a single interval guard and two endpoint tests for the periodic marker. |
| argument | [Argument](#argument) | Energy and logarithmic bounds, inverse estimates, application to the interval and periodic equations, and sharp integral example. |
| dependency | [C2243](Yin_C_A2243_v1.md#decision-reviewed-realized-tests) | Initial systems, pair identities and rules for exponents. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inversion and multiplicativity. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral subspace comparison. |
| dependency | [C2214](Yin_C_A2214_v1.md#decision-reviewed-marker-cost) | Elimination and the group form of the two interval equations. |
| support | [C2179](Yin_C_A2179_v1.md#an-input-at-one-distance) | Original interval and call pattern. |
| support | [C1396](Yin_C_A1396_v1.md#a-marker-from-positive-contractions) | Original periodic marker. |
| review | [R2215](../audits/reviews/Yin_R_A2215_v1.md#finding) | Isolated inspection of both feedback equations, all estimates, applications, sharpness and uses of the cited results. |
