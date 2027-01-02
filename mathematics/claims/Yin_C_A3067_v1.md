---
author: Yin
---

# Real coefficients force an entire torus of flat minors at odd coset rank

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), I investigated on 2 January 2027 UTC a case left out of the volume criterion of C3065.
A constant rank in the coset representation need not immediately give an integer after dividing by the index.
For an infinite cyclic action by inversion, reality of the coefficients makes the rank even over a field of formal series at one central character.
This gives a sharp moment criterion for integrality.

## Statement

### Real coefficients and group rank

Fix \(h\ge1\) and
\[
             K_h=\mathbb Z^h\rtimes\langle s\rangle,
             \qquad s v s^{-1}=v^{-1}\quad(v\in\mathbb Z^h),
             \qquad u=s^2,
             \qquad L=\langle u\rangle\times\mathbb Z^h .
\]
Thus \(s\) has infinite order, \(L\) has index two, and \(K_1\) is the Klein bottle group.
Take a [weight sequence](../audits/literature/Rai22/Yin_U001.md#weight-classes) \(M\), \(a_j=M_{j-1}/M_j\).
Use the coordinates \((\theta,\phi)\in\mathbb T\times\mathbb T^h\) dual to \(u\) and the standard generators of \(\mathbb Z^h\), with \(u=e^{i\theta}\).
Consider finite rectangular matrices \(X=F+sG\), where the two matrices over \(L\) have smooth entries satisfying C3065 (1) with \(M\).
Their **Fourier coefficients are real**.
They need not be real-valued as functions of the angles.
Use left convolution, regular trace summed on matrix diagonals, trace rank \(r(X)\), positive singular count \(b_X\) and negative logarithmic moment \(J_q\) omitting zero as in C3065.

If \(r(X)\notin\mathbb Z\), then \(\sum a_j<\infty\).
Writing \(l>0\) for the maximum rank of its coset matrix over \(L\), one has for some \(c>0\)
\[
                     b_X(e^{-t})\ge c W_M(lt)
                          \qquad(t\text{ sufficiently large}),         \tag{1}
\]
using C3064 (1).
Consequently for any \(q>0\),
\[
  \boxed{\quad
     \text{every such }X\text{ with }J_q(X)<\infty
                 \text{ has integer rank}
     \quad\Longleftrightarrow\quad
                    \sum_{j\ge1} j^q a_j=\infty .
         \quad}                                                       \tag{2}
\]
At \(q=1\) the moment condition is exactly finiteness of the omitted-zero logarithmic determinant integral since \(X\) is bounded.

### Sharpness with dyadic coefficients

For any \(M\) with \(\sum a_j<\infty\), there is a positive scalar \(X\) in this class with
\[
     r(X)=1/2,\qquad
     b_X(e^{-t})\asymp W_M(t),\qquad
     J_q(X)<\infty\ \Longleftrightarrow\ \sum_{j\ge1}j^q a_j<\infty
                          \quad(q>0).                                 \tag{3}
\]
The coset matrix has constant rank one almost everywhere.
This example can be supported on \(\langle s\rangle\), with real dyadic coefficients of denominator dividing \(2^{C(1+|k|)}\) at \(s^k\) for a fixed positive integer \(C\).
The support is infinite.

## Argument

### A calculation in a field of formal series

By C399 v4 in the two-coset convention of C1382, the matrix with representatives \(1,s\) is
\[
               B(\theta,\phi)=
               \begin{pmatrix}F&u G^\sigma\\G& F^\sigma\end{pmatrix},
               \qquad H^\sigma(\theta,\phi)=H(\theta,-\phi).
                                                                        \tag{4}
\]
The trace of each spectral projection of the absolute value doubles on passing to \(B\).
Its entries satisfy C3065 (1) if the entries of \(F,G\) do, by the product rule and the bounded derivatives of \(u\), using \(M_n\ge1\).
Thus \(r(X)\) is half the mean rank of \(B\).

Fix any \(\phi\) and expand at \(\theta=\pi\) in \(z=i(\theta-\pi)\), formally, without assuming convergence.
The entrywise involution on \(\mathbb C((z))\) conjugates constants and fixes \(z\).
For a function \(H\) with real Fourier coefficients,
\[
                 H(\pi+t,-\phi)=\overline{H(\pi-t,\phi)} .
\]
Hence the expansion of \(H^\sigma\) is the conjugate of the expansion of \(H\), since conjugating \(i^{-j}\) contributes \((-1)^j\).
The expansion of \(u\) is \(U=-e^z\), fixed by this involution.

On a pair of blocks of the same size put
\[
                     J(v,w)=(U\overline w,\overline v).
\]
It is semilinear and \(J^2=U I\).
By (4) the formal matrix intertwines this operation on the input and output.
Indeed the two block entries in its value on \(J(v,w)\) are
\[
            U F\overline w+U\overline G\overline v,\qquad
            U G\overline w+\overline F\overline v ,
\]
using the same symbols for expansions.
They give \(J\) of the original output.
The image is therefore invariant.
In a basis of that image over the Laurent field the induced operation is \(y\mapsto Q\overline y\).
At its dimension \(j\),
\[
                        \det Q\,\overline{\det Q}=U^j .
\]
The first nonzero coefficient on the left is positive, while on the right it is \((-1)^j\).
This forces even formal rank, including when the rank at the point itself is lower.

### From even formal rank to the moment condition

If the rank of \(B\) varies on sets of positive measure, C3065 excludes \(\sum a_j=\infty\) and gives (1) by its estimate (3) and the linear lower bound for exterior volumes, dividing the count by two.
If the rank is constant almost everywhere it equals \(l\), since a nonzero minor remains nonzero on an open set.
Nonintegrality of \(r(X)\) then forces \(l\) odd.
All minors larger than \(l\) vanish identically, hence also as formal series.
The even formal rank at each \(\phi\) is therefore at most \(l-1\).
Every \(l\)-minor has all \(\theta\) derivatives zero at \(\theta=\pi\) for every \(\phi\).
Differentiating these equalities in \(\phi\) proves flatness in all variables along that whole torus.

This is impossible if \(\sum a_j=\infty\), by the proof of C3065, since some \(l\)-minor is nonzero.
Otherwise the common flat set \(E\) of C3065 is null in this case and contains the torus \(\theta=\pi\).
Its exterior \(w\)-neighborhood thus has measure at least \(w/\pi\) for \(0<w<\pi\).
C3065 (3) gives (1) again.
Finally the moment integral in C3065 (6) and the change of variable \(t\mapsto l t\) show that (1) forces \(J_q(X)=\infty\) whenever the series in (2) diverges.

### Local corrections of half-integer moments

We record also the version needed for complex Fourier coefficients.
Suppose \(\sum a_j<\infty\) and take a real integrable function \(f\) on an interval \(I\) of length \(2\pi\).
For \(p=1\) or \(p=2\), prescribe the frequency set \(p^{-1}\mathbb Z\).
In any chosen nonempty open subinterval we can support a smooth real correction \(\Delta\), as small in supremum norm as desired, satisfying C3065 (1), so that
\[
           2^{C(1+|k|)}\frac1{2\pi}\int_I(f+\Delta)(t)e^{-ikt/p}\,dt
                           \in\mathbb Z[i]\qquad(k\in\mathbb Z) .       \tag{5}
\]
Here \(C\) is a positive integer.
For even \(f\) on \([-\pi,\pi]\) and a symmetric interval of correction about zero we can keep \(\Delta\) even and obtain real dyadic moments.

To prove this choose a smooth nonnegative cutoff \(\chi\) supported inside the given interval, equal to one on a smaller closed interval of positive length, and even in the even case.
Take two translated and rescaled copies of C3064 (3), one in a reflected argument, with transitions inside the prescribed interval.
Multiply them to give the cutoff, which satisfies the derivative estimates by log-convexity and the product rule.
For \(n\ge1\) use the real list
\[
      1,\quad \cos(k t/p),\ \sin(k t/p)\quad(1\le k\le n),
\]
omitting the sines for the even case.
The Gram matrix with weight \(\chi\,dt/(2\pi)\) has least eigenvalue at least \(e^{-C_1 n}\).
Indeed a polynomial in the list of coefficient norm one has squared integral over an entire period \(2\pi p\) at least half the period length, with bounds \(e^{C_2 n}\) on a fixed strip and on its real first derivative.
If its weighted norm is \(a\le1\), the derivative bound on the region where \(\chi=1\) gives a supremum bound \(e^{C_3 n} a^{2/3}\) on an inner interval.
A value of modulus \(v\) persists to within a factor two on a segment of length at least \(c v e^{-C_2 n}\) there after adjusting constants.
Propagation by the disk estimate in C2621 (5) along the whole real period bounds the global supremum by \(e^{C_4 n}a^\gamma\) for some \(\gamma>0\), proving the claim.

At step \(n\), keep the earlier moments and round the new real list moments to the nearest multiples of \(2^{-C n}\), including the constant at step one.
Adding \(\chi\) times a polynomial in the current list with coefficient vector given by the inverse Gram matrix applied to the desired changes accomplishes this exactly.
The polynomial on the whole fixed strip has norm at most \(e^{C_5 n}2^{-C n}\) by the Gram estimate and the list size.
Choosing \(C\) sufficiently large gives an arbitrarily small sum of these bounds.
Thus the correction is \(\chi\) times a bounded holomorphic sum on that strip, restricted to \(I\).
It satisfies the derivative bounds since summability gives \(j a_j\to0\) and thus \(n!\le C_6^n M_n\) by comparison with the last half of the first \(j\) terms, followed by multiplication of the ratio bounds.
All the rounded moments persist in the limit, giving (5), including the zero imaginary parts by symmetry in the even case.
No periodic boundary condition on the original function was needed.

### Constant pointwise rank one

On the circle of the generator \(s\) take the even function from C3065 (8) with the closed half-circle \(\{\cos t\le0\}\) as zero set and \(U=W_M\).
Arrange a positive constant on a neighborhood of zero.
Apply (5) with \(p=1\) in the even case on an interval inside that constant region, keeping the correction below half the positive constant.
The resulting periodic function \(f\) stays nonnegative and has exactly that zero set.
Its positive count near zero is unchanged and is comparable to \(W_M(t)\) at level \(e^{-t}\), by the exterior length calculation of C3065.
It has infinite support in Fourier coordinates because a nonzero trigonometric polynomial cannot vanish on an interval.
Set \(X=f(s)\).
Restriction to the cyclic subgroup gives its trace rank \(1/2\) and the count in (3).

For membership in the stated class and the fiber ranks, set \(t=\theta/2\) and write
\[
     F(\theta)=\tfrac12(f(t)+f(t+\pi)),\qquad
     G(\theta)=\tfrac12 e^{-it}(f(t)-f(t+\pi)).
\]
These are periodic in \(\theta\) and are exactly the even and odd coefficient lists after \(X=F+sG\), by Fourier expansion.
Thus both have real Fourier coefficients.
Affine substitution and the product rule give C3065 (1).
The two eigenvalues in (4) are \(f(t)\) and \(f(t+\pi)\) by the two roots of \(s^2=u\) in each fiber.
Precisely one is positive except at the endpoints of the half-circles.
This proves the constant rank assertion.
The moment calculation of C3065 gives the last equivalence in (3), hence also the converse in (2).

The calculation uses the real coefficient constraint on an entire formal series.
Even rank of the matrix at individual characters alone would not give the flatness conclusion used in (1).

## Current assessment

[Selected decision](#decision-reviewed-real-minors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T10:14 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp criterion for integrality under a negative logarithmic moment on inversion extensions with real coefficients, a localized moment construction on the half grid and a dyadic example of rank one half. |
| argument | [Argument](#argument) | Parity of the image over a Laurent field, a full torus of flatness, the volume criterion and linear corrections on one fixed arc. |
| dependency | [C3065](Yin_C_A3065_v1.md#decision-reviewed-variable-rank) | Lower bound using the set of flat maximal minors, the neighborhood comparison, moment calculation and scalar construction. |
| dependency | [C3064](Yin_C_A3064_v1.md#decision-reviewed-levels) | Definition of the width and the smooth cutoff (3). |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Coset representation, with the summed trace multiplying by the index. |
| dependency | [C1382](Yin_C_A1382_v1.md#decision-reviewed-directional-norm) | Order two matrix in the right module basis, now with simultaneous inversion in several variables. |
| dependency | [C2621](Yin_C_A2621_v1.md#decision-reviewed-simultaneous-rounding) | The disk estimate in the proof of (5), used to bound the moment derivative from below. |
| support | [C3063](Yin_C_A3063_v1.md#decision-reviewed-constant-arc) | Imposing dyadic moments using variations on a fixed arc. |

### Decision reviewed-real-minors

| Field | Value |
| --- | --- |
| date | 2027-01-02T10:19 |
| status | proved |
| reason | Even rank of the formal image forces a full torus of flatness in the odd constant case. The volume estimate and the dyadic example on one cyclic subgroup then give both directions at every moment order. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp criterion for integrality under a negative logarithmic moment on inversion extensions with real coefficients, a localized moment construction on the half grid and a dyadic example of rank one half. |
| argument | [Argument](#argument) | Parity of the image over a Laurent field, a full torus of flatness, the volume criterion and linear corrections on one fixed arc. |
| dependency | [C3065](Yin_C_A3065_v1.md#decision-reviewed-variable-rank) | Lower bound using the set of flat maximal minors, the neighborhood comparison, moment calculation and scalar construction. |
| dependency | [C3064](Yin_C_A3064_v1.md#decision-reviewed-levels) | Definition of the width and the smooth cutoff (3). |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Coset representation, with the summed trace multiplying by the index. |
| dependency | [C1382](Yin_C_A1382_v1.md#decision-reviewed-directional-norm) | Order two matrix in the right module basis, now with simultaneous inversion in several variables. |
| dependency | [C2621](Yin_C_A2621_v1.md#decision-reviewed-simultaneous-rounding) | The disk estimate in the proof of (5), used to bound the moment derivative from below. |
| support | [C3063](Yin_C_A3063_v1.md#decision-reviewed-constant-arc) | Imposing dyadic moments using variations on a fixed arc. |
| review | [R3062](../audits/reviews/Yin_R_A3062_v1.md#finding) | Independent check of parity, exterior volumes, the half-integer and integer grids, and simultaneous sharpness. |
