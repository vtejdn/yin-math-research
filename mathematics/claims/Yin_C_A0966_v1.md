---
author: Yin
---

# Continuity of the uniform spectral comparison detects the full free field

For a fixed tracial tuple the ranks may jump under small perturbations.
The size of the possible rank increase of an affine pencil has a simple algebraic answer.
When no such increase is possible, even the spectral comparisons at unbounded coefficients become continuous.
For bounded tuples this characterizes maximal \(\Delta\) in terms of the topology of one spectral measurement.

## Statement

### Rank defects and uniformity

Use the affiliated and trace conventions of [C964](Yin_C_A0964_v1.md#pointwise-tests-and-graphs).
Write \(Y_j\to X\) if
\[
          r(L(Y_j))\to r(L(X)),\qquad r(B)={\rm t}((I+B^*B)^{-1})
\]
for each fixed square affine \(L\) of each size in the \(g\ge1\) listed variables.
No additional adjoint letters are adjoined.
For an \(a\)-by-\(b\) complex affine pencil \(L\) write \(\operatorname{rk}_{\mathbb F} L\) for its rank over the complex free field, and set
\[
   \theta_{a,b}(X)=\sup_L
         \big(\operatorname{rk}_{\mathbb F} L-\operatorname{rk}L(X)\big),
   \qquad
   \omega_{a,b}(X)=\sup_{Y_j\to X}\limsup_j
          \sup_L |r(L(Y_j))-r(L(X))| .                            \tag{1}
\]
The sequences may range over arbitrary finite tracial realizations and coefficients are unrestricted.
All ranks at tuples use the summed trace.

For every fixed \(L\) there is a sequence \(Y_j\to X\) in one finite matrix amplification of the original algebra with its normalized trace, such that
\[
                        \operatorname{rk} L(Y_j)
                              =\operatorname{rk}_{\mathbb F}L       \tag{2}
\]
at every index.
There is no larger rank in any finite tracial realization.
The sequence may depend on \(L\).
For bounded \(X\) the sequence can converge in norm to the constant amplification of \(X\).
If the coordinates of \(X\) are selfadjoint, one may require selfadjoint coordinates, even for affiliated variables.
Separately, if they are unitary, one may require unitaries.
These restrictions are tested individually.

The following conditions are equivalent.

1. Every full square affine matrix evaluates to an invertible affiliated matrix at \(X\).
2. Under every \(Y_j\to X\) the rank of every **fixed** affine pencil converges to its rank at \(X\).
3. \(\omega_{a,b}(X)=0\) for all finite shapes.
4. For bounded \(X\), \(\Delta(X)=g\) in the [finite-rank-cycle convention](../audits/literature/MSY23/Yin_U002.md#delta-finite-rank-cycles).

Use the first three conditions alone for unbounded \(X\).
In conditions 2 and 3 it suffices to test sequences converging in measure to the constant tuple in each fixed finite amplification.
For bounded tuples norm convergence there suffices.
One may impose the indicated selfadjoint or unitary restrictions on those sequences as well.
Equivalently, on uniformly bounded tuples condition 3 tests continuity of the uniform comparison under joint star moment convergence.

### A sharp bound for one row or column

For all positive \(a,b\),
\[
       0\le \theta_{a,b}(X)\le \omega_{a,b}(X)\le\min(a,b).
\]
For \(\min(a,b)=1\) there is equality
\[
       \omega_{a,b}(X)=\theta_{a,b}(X)=
           \sup_{\ell\ne0}\tau(\pi_{\ker\ell(X)}) ,               \tag{3}
\]
using all nonzero formal scalar affine \(\ell\).
The same lower bounds and equality hold with the sequence restrictions above.
For a commuting normal tuple the right side is the largest possible mass on a complex affine hyperplane, using the joint law and allowing value zero.

## Argument

### Recovering the algebraic rank close to the tuple

Let \(h=\operatorname{rk}_{\mathbb F} L\).
The [inner rank upper bound of C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions) applies after substitution into the affiliated ring since products factor through the same intermediate columns.
For \(h=0\) use the constant sequence.
Otherwise choose an \(h\)-square submatrix \(M\) full over the free field by elimination over a division ring.
Take a finite tuple \(A\) of size \(k\) with \(M(A)\) invertible by the same affine substitution criterion.

If desired \(A\) can be taken to be selfadjoint or to consist of unitaries.
Indeed the determinant of \(M(A)\) is a nonzero polynomial in the matrix entries.
The Hermitian matrices span a real form, so vanishing on all Hermitian tuples would force polynomial vanishing.
For the unitary case substitute \((I+iT)(I-iT)^{-1}\) in each variable and clear the denominators.
Vanishing for all Hermitian \(T\) gives vanishing on the complex rational domain, which parametrizes all tuples with \(-1\) off the spectra by the inverse transform.
This is dense, again impossible.

Work in the size \(k\) amplification, writing \(X\) also for the constant amplification and \(A\) for the numerical tuple tensored with the identity.
First use
\[
                            Y(t)=(1-t)X+t A,\qquad 0\le t\le1 .
\]
This respects selfadjointness when requested.
The matrix \(M(Y(t))\) is affine in the scalar \(t\), and is invertible at \(t=1\).
It is invertible in the affiliated ring except for countably many \(t\).
In fact the [one-parameter consequence of C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) gives this for polynomial matrices with bounded coefficients, since the rank sublevels strictly below the full size are finite for each fixed threshold and one can use countably many thresholds.
For affiliated coefficient matrices \(Q_l\), first multiply on the left by
\[
                             (I+\sum_l Q_l Q_l^*)^{-1/2}.
\]
It is invertible in the affiliated ring, and each transformed coefficient is bounded by one in norm, by conjugating the sum by this weight.
The ranks are unchanged.

If all \(X_i\) are unitary and unitarity is required, use unitary \(A_i\).
Let \(C_i\) be a unitary square root of \(X_i^* A_i\) with spectrum in the closed right semicircle, by Borel functional calculus.
Set
\[
               B_i=(C_i-I)(C_i+I)^{-1},\qquad
               Y_i(t)=X_i\big((I+tB_i)(I-tB_i)^{-1}\big)^2 .
\]
These \(B_i\) are bounded skew-adjoint.
The curve consists of unitaries, is norm continuous for real \(t\), and has the same two endpoints.
The pencil \(M(Y(t))\) is a Schur complement of a polynomial matrix in \(t\) with bounded coefficients and a pivot invertible for every real \(t\).
Indeed write each squared factor as \((I+tB_i)^2(I-tB_i)^{-2}\) and use direct sums of pivots \((I-tB_i)^2\) for the columns in the terms of the pencil.
Explicitly a term with constant matrix coefficient \(D_i\) is
\((D_i\otimes X_i(I+t B_i)^2)(I_h\otimes (I-tB_i)^2)^{-1}\).
Stack the corresponding identity matrices as input and the negatives of the first factors as the output row for the Schur complement of the constant term.
The polynomial border is invertible at \(1\), so C128 again proves the countable exceptional set.

Choose positive \(t_j\downarrow0\) avoiding it.
Then \(M(Y(t_j))\) is invertible, giving (2) by the upper bound.
Both curves converge to \(X\) in measure, and in norm for bounded inputs.
In a fixed amplification, convergence in measure implies convergence of the affine tests.
Indeed for each fixed pencil its difference is a sum of a small norm and a small rank term by the definition of convergence in measure, so use [the two graph estimates](Yin_C_A0964_v1.md#perturbations-of-graphs).
Constant amplification with the normalized trace preserves the values at \(X\).

### Continuity points

For fixed \(L\) of width \(b\),
\[
             \lim_{s\to\infty} r(sL(X))=b-\operatorname{rk}L(X)
\]
by spectral calculus, and likewise at each \(Y_j\).
Taking the supremum in (1) before this scalar limit bounds the absolute rank difference by the inner supremum.
It follows that condition 3 implies condition 2.
Applying (2) to each full square matrix gives condition 1 from condition 2.
The construction used only the restricted sequences, so these implications remain valid with those restrictions.
It also proves \(\theta_{a,b}\le\omega_{a,b}\).
The outer bounds follow from the algebraic upper bound and the fact that \(r\) lies between \(b-\min(a,b)\) and \(b\).

Conversely condition 1 gives condition 3 by [C965](Yin_C_A0965_v1.md#uniformity-at-a-full-tuple), even without restrictions.
On uniformly bounded inputs use [C964](Yin_C_A0964_v1.md#decision-reviewed-pointwise-graphs) for the asserted moment characterization.
For bounded \(X\) apply [MSY23, Theorem 3.1](../audits/literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed) to this finite tracial algebra and the listed letters, with no selfadjointness or generation required.
Its maximality condition is exactly injectivity of all full square affine matrices.
This equals affiliated invertibility by equality of the two support traces, faithfulness and the inverse between supports.
This proves the equivalences.

### One row or column

For \(\min(a,b)=1\) every nonzero formal pencil has free rank one.
Its tracial rank is at least the rank of each entry.
Conversely a scalar pencil can be padded with zeros, so \(\theta_{a,b}\) is the right side of (3).
For commuting normal tuples joint spectral calculus identifies these kernels with the zero sets of the scalar affine forms.
Nonzero constant forms give zero mass and the others give the hyperplanes.

Take any convergent sequence \(Y_j\to X\) and pencils \(L_j\) of this fixed shape.
To bound the upper limit of the absolute differences, pass to a subsequence realizing it.
Bounded coefficients on a further subsequence permit passage to a coefficient limit and give zero difference in the limit by C964 on the two sequences.
Otherwise write \(L_j=s_j Q_j\) with \(s_j\to\infty\) the Euclidean norm of the coefficients.
Pass to a further subsequence with \(Q_j\to Q\ne0\).
For any fixed \(s>0\), eventually
\[
        b-1\le r(s_j Q_j(Y_j))\le r(s Q_j(Y_j))\to r(s Q(X)).
\]
The same bounds hold at the constant sequence \(X\).
Let \(s\to\infty\).
The two values thus have all their limit points in
\[
                       [\,b-1,\ b-\operatorname{rk}Q(X)\,],
\]
of length at most \(\theta_{a,b}(X)\).
This proves the remaining bound in (3).

## Current assessment

[Selected decision](#decision-reviewed-continuity-points)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:37 |
| status | open |
| reason | Characterize the points where comparison on fixed affine measurements already controls arbitrary moving coefficients. Include the rank jump at a single pencil and the row and column modulus. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank recovery along one finite amplification for each pencil, the separate selfadjoint and unitary paths, uniformity at full tuples, the bounded maximal Delta test and the exact one-row and one-column formula. |
| argument | [Argument](#argument) | Full submatrices, choice of finite witnesses, polynomial rank strata and two paths, the iterated slope bound, the uniform theorem, the finite-rank-cycle characterization and the compact scalar direction estimate. |
| dependency | [C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions) | Inner-rank upper bound and finite matrix substitution for an invertible free submatrix. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Rank sublevels on the scalar parameter line for the bounded polynomial matrix after weighting or Schur complementation. |
| dependency | [C964](Yin_C_A0964_v1.md#decision-reviewed-pointwise-graphs) | Graph estimates, coefficient convergence and joint moment characterization for bounded tuples. |
| dependency | [C965](Yin_C_A0965_v1.md#uniformity-at-a-full-tuple) | Pointwise convergence implies uniform comparison at any affiliated tuple satisfying the full affine test. |
| dependency | [MSY23](../audits/literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed) | Theorem 3.1 for maximal [Delta](../audits/literature/MSY23/Yin_U002.md#delta-finite-rank-cycles) and injectivity of full affine matrices at bounded tuples. |

### Decision reviewed-continuity-points

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:41 |
| status | proved |
| reason | Every affine rank can be increased to its free value arbitrarily nearby in one amplification chosen for that pencil. Combined with uniformity at full tuples this gives the equivalence, including maximal Delta for bounded inputs. The two paths enforce selfadjointness or unitarity separately. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank recovery along one finite amplification for each pencil, the separate selfadjoint and unitary paths, uniformity at full tuples, the bounded maximal Delta test and the exact one-row and one-column formula. |
| argument | [Argument](#argument) | Full submatrices, choice of finite witnesses, polynomial rank strata and two paths, the iterated slope bound, the uniform theorem, the finite-rank-cycle characterization and the compact scalar direction estimate. |
| dependency | [C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions) | Inner-rank upper bound and finite matrix substitution for an invertible free submatrix. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Rank sublevels on the scalar parameter line for the bounded polynomial matrix after weighting or Schur complementation. |
| dependency | [C964](Yin_C_A0964_v1.md#decision-reviewed-pointwise-graphs) | Graph estimates, coefficient convergence and joint moment characterization for bounded tuples. |
| dependency | [C965](Yin_C_A0965_v1.md#uniformity-at-a-full-tuple) | Pointwise convergence implies uniform comparison at any affiliated tuple satisfying the full affine test. |
| dependency | [MSY23](../audits/literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed) | Theorem 3.1 for maximal [Delta](../audits/literature/MSY23/Yin_U002.md#delta-finite-rank-cycles) and injectivity of full affine matrices at bounded tuples. |
| review | [R924](../audits/reviews/Yin_R_A0924_v1.md#finding) | Both perturbation paths, convergence and rank comparison, maximal Delta and the exact formula in the one-row or one-column case. |
