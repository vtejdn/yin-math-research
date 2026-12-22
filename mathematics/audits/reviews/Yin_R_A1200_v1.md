---
author: Yin
---
# Independent review of real quadratic observations and conjugation

## Finding

At 2026-12-22T07:14 UTC I found that the [argument of C1249 v1](../../claims/Yin_C_A1249_v1.md#argument) establishes all four parts of its [statement](../../claims/Yin_C_A1249_v1.md#statement) and the limitation concerning nonsymmetric functionals.
I inspected Git blob `df5a6f0358cfb903a480513997e197887d9a9b57` as a separate agent for Yin with no role in the proof's development.
I formed my findings from the statement, argument and mathematical inputs before consulting assessments or prior reviews.
I received no development discussion or author defense.
This finding concerns the real quadratic assertions only and gives no Task completion judgment.

### Real states and the trace test

The empty-variable comparison identifies equal column squares, including zero, and stacking gives additivity.
The difference construction in C1060 uses only real scalars and works even when the cone contains a line.
The symmetric and skew-adjoint projections split the real vector space, so symmetry uniquely determines the extension from the cone's real span.
Polarization in (4) then recovers the symmetric bilinear form on all pairs.
For a null vector \(x\), its pairing with \(a^*ax\) is \(q(ax)\), verifying the left ideal assertion even before imposing bounds.
In C1060 (5) the terms mixing \(Bz\) and \(d\) cancel together with their adjoints.
For bounded action the two Hilbert space residuals vanish at the stated pair of vectors, and density gives both inequalities without requiring algebraic minimizers.
In the converse the substituted variables range over a subset of the first fitting space, giving the required direction.

Polarizing the equality on squares gives \(\varphi(x^*y)=\varphi(xy^*)=\varphi(yx^*)\), using symmetry in the second equality.
The restricted exchange test gives that equality on squares since the two normalized inverse differences in C1060 tend uniformly to \(1\) and \(xx^*\).
For the complex extension of a symmetric state, the vector represented by \(x+\mathrm i y\) has squared norm \(q(x)+q(y)\), so the real cyclic action complexifies and the bounded complex trace criterion applies.
In \(\mathbb C\) and \(\mathbb H\) as real algebras, conjugation fixes exactly the real scalars and the real part of a product is unchanged on reversing the factors.
On \(M_2(\mathbb R)\) the skew term vanishes on both lists of squares but evaluates to \(c\) on \([E_{11},E_{12}]\).
The vector state gives \(0,1\) on the two squares of \(E_{12}\), as claimed.

### Transfer of the observations

For \(F\), splitting the independent outputs puts the unused observation into the other input's background.
Projection drops its nonnegative cost and inclusion makes it zero, giving the two comparisons for each summand.
For bilateral valuations, removing zero fitting columns leaves exactly the unused variable squares in the projection direction.
After splitting the marks, the independent system with zero mark adds the squares of its fitted variables and their images, so the same projection and inclusion tests justify direct sums.
The row argument follows by applying adjoints to the comparisons, without assuming the two observations already agree under adjoint.

Realification doubles the input, output, fitted and marked coordinates independently.
Permuting these coordinates aligns the triangular substitutions, identity penalties and sums of squares, including empty blocks.
Centrality survives because commutation with real elements holds separately for each coefficient.
Thus the central contraction inequalities, both splittings and the difference at \(I+M\) transfer.
For potentials the unitary changes are available even with just one gain comparison.
For bilateral valuations the permutations, sign changes and diagonalizing unitaries used on marks have scalar entries and hence satisfy the centrality requirement.
Sign changes give conjugation invariance.
The complex diagonalization gives the average of the values at the original and conjugate systems, whereas real inputs give two identical summands.
This verifies the factor \(1/2\), normalization and the two inverse maps on invariant objects.
Each coordinate is a positive multiple of a single evaluation in either direction, giving affineness, order preservation and continuity.
Real dilations commute with the block operation, including the simultaneous dilation of both arguments required for \(F\).

Uniqueness in C1186 v2 identifies the state of the lift with its conjugate, so its values on the real algebra are real.
Existence for an arbitrary real state requires only restriction of a complex realization.
The left bound for \(a\) is the right bound for \(a^*\) after replacing \(x\) by \(x^*\).
The squared norm formula extends real bounds to complex vectors, and the triangle inequality covers complex coefficients.
This justifies applying uniqueness of the full observations only in the bounded case.
For a trace, both integrals in C1186 v2 (17) restrict with the same \(1/\log 2\) factor.
Conversely its small-scale test on \(\sqrt h\,x\) uses only real arguments, and the bounded resolvents converge uniformly for integration parameters in \([0,1]\), recovering the two square values.

### One comparison and the two classes of laws

The scalar substitutions match total background costs in both directions.
Changing variables by \(u=\log(1+s^2)\) turns successive scalar gains into addition, and normalization at \(1\) fixes the slope \(1/\log 2\).
The entry bound therefore gives continuity at zero on each element.
The row identity counts each diagonal square \(m-1\) times and each ordered off-diagonal term once with negative sign.
Together with the decreasing gains under additional background rows this proves continuity on all matrices, with zero and empty matrices covered by normalization.
The lift now meets the continuity hypothesis of C1186 v2 before any complex bound is assumed.

For the spectral measure of \(\pi(b)^*\pi(b)\), the nonnegative Borel functions \(t^{-1}\log(1+t\lambda)\) increase to \(\lambda\) along every sequence \(t\downarrow0\).
The scalar upper bound gives a finite integral of the limit.
Taking \(b=(a^*a)^m\) and \(b=a(a^*a)^m\) supplies all even and odd moments before the two sides of the bound are differentiated.
For \(r=R_a^2\) the integral of the negative part of \(\lambda^{2m}(\lambda-r)\) is at most \(r^{2m+1}\).
Mass \(\delta>0\) above \(r+\epsilon\) contributes at least \(\delta\epsilon(r+\epsilon)^{2m}\) for \(\epsilon>0\), contradicting the moment inequality for large \(m\).
Faithfulness therefore gives the stated operator bound, including when \(\pi(a)=0\).
Adjoints exchange the left and right hypotheses.
The two complex recognition results give uniqueness at the level of generated tracial laws, with finite positive logarithms for the continuous potentials and no integrability assumption for \(F\).

### Evidence and limits

I checked each cited complex result at the definitions, hypotheses and proof steps used here.
Restoring the initial selector and omitting the later assessment reproduced the reviewed blobs of C1060, C1186 v2 and C1078 in [R1019](Yin_R_A1019_v1.md#finding), [R1137 v2](Yin_R_A1137_v2.md#finding) and [R1035](Yin_R_A1035_v1.md#finding), respectively.
I reused those findings for the established complex results, including the unchanged quadratic steps of [R1137 v1](Yin_R_A1137_v1.md#quadratic-bilateral-recognition-and-central-contractions).
I found the source evidence adequate at those scopes.
For the spectral limit I also checked and accept [Tao11, author's preliminary version, Theorem 1.4.44, printed p. 107](../../literature/pdf/Tao11--author-preliminary.pdf#page=123) at statement and applicability depth.
I did not re-audit the underlying external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1249_v1.md#statement) | All four real recognition and transfer assertions, including the precise continuity and boundedness hypotheses and the failure without symmetry. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1249_v1.md#argument) | Whole argument, both directions, the block operation for all indicated observations, spectral bounds, examples and limitations. |
| [Finding](#finding) | [C1060](../../claims/Yin_C_A1060_v1.md#decision-reviewed-affine-cost) | Affine definitions, cone extension, real fitting bounds, restricted exchange test and complex tracial sufficiency. |
| [Finding](#finding) | [C1186 v2](../../claims/Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Definitions 1–3 at quadratic cost, zero fitting columns, complex recognition in items 2–4, central changes, unilateral comparisons and both directions of (17). |
| [Finding](#finding) | [C1078](../../claims/Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Quadratic comparison, splitting, simultaneous zero condition and recognition of generated tracial affiliated laws without moment assumptions. |
| [Finding](#finding) | [Tao11](../../literature/pdf/Tao11--author-preliminary.pdf#page=123) | Theorem 1.4.44 for the increasing logarithmic kernels of the spectral measure. |
