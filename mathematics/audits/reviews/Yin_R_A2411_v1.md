---
author: Yin
---

# Independent review of ranks and inverses over polynomial preimages of intervals

## Finding

At 2026-12-29T20:13 UTC I found the full statement and argument of [C2440 v1, initial decision](../../claims/Yin_C_A2440_v1.md#decision-initial) valid at the stated scope.
I reviewed the proposal as a separate agent outside proof development, with the fixed text, its necessary mathematical inputs and the governing instructions.
I formed the finding without prior reviews, development discussions or author defenses.
I also checked that the corrected subscript \(F_l\) in the numerical evaluation agrees with the statement.

**Scalar projections.**
The \(A_i\) commute with all the \(X_j\), so the simultaneous reduction in C2434 includes the very matrices to be evaluated.
Taking a common power kills the finite torsion of the abelian subgroup while retaining the signs and the Chebyshev equations.
For a trivial direction selfadjointness allows removal of repeated roots.
For a nontrivial direction a derivative root is constant and cannot map to the nonconstant Laurent value.
The selection in (5) respects both the splitting field symmetries and the extensions of the conjugation action.
The discriminants clear the interpolation denominators, and integrality in the Laurent fraction field puts the cleared coefficients in the Laurent ring.
Reduction by the separate monic equations preserves invariant coefficients, so the identities use only central fractions on substitution, even if the whole field is noncentral.
Nonzero denominators are affiliated units by the nullity of Laurent zero sets.
In the joint spectral calculus \(fe=0\) forces \(e=0\) off the zero set and \(fa=1-e\) forces \(e=1\) on it.
This proves the entry assertion in (4), including the cases of empty and full selection.

Compression after right translation isolates each bounded coset coefficient of the projection.
If the numerator lacked any multiplicity of a unit-circle factor of the discriminant, then in a lattice basis beginning with its primitive direction almost every complementary slice would have a pole.
Each such slice violates the common essential bound on a set of positive circle measure.
The argument includes a single circle and accounts for coincident factors from different directions.
Taking adjoints gives a right denominator with nonzero augmentation after cancellation.
For torsion-free \(G\) the block subgroup is torsion-free, and the finite sign action on the whole lattice meets the one-step filtration of C457.
Its central case covers the zero lattice.
Coset inclusion, unitary relabeling and block addition preserve the summed traces and the division closure inclusions.

**Free letters and inverses.**
The free ranks and polynomial tests of C833 and C1746 apply at each numerical tuple with all scalar slots as parameters.
For \(r=\operatorname{rk}B>0\), an invertible submatrix of size \(r\) selects columns spanning the image over the division ring and rows determining the coefficients in this basis.
The two Gram matrices are units by the respective full ranks.
Multiplication of the displayed inverse by \(B\) on the two sides gives \(V(V^*V)^{-1}V^*\) and \(W^*(WW^*)^{-1}W\), the two supports.
Rank zero uses the zero inverse and \(l=0\) requires only ordinary scalar elimination.
There are finitely many choices at each operation.

The commuting algebra carries spectral mass \(k\), with a separate free factor of trace one.
Truncation and the count inequalities of C2423 justify passing sums and products to measurable fields.
The regularized reciprocal converges on each positive singular value and stays zero at zero, yielding the asserted generalized inverse in measure.
Faithfulness of the integrated trace identifies invertibility in the affiliated algebra with invertibility on almost every fiber.
Intersections of zero tests use sums of absolute squares, so inclusion and exclusion give integral masses for all branch projections in the torsion-free group-ring case.
This suffices for the integrated rank.
For entries, each corner extension is invertible on its piece and the identity elsewhere.
The scalar Gram argument of C132 uses only finiteness of the trace and scalar inverse closure here, with no countability restriction on \(J\).
Compression and summation therefore give entries in \(D_J\).
In particular \(1-B^\dagger B\) gives the kernel projections, and \(cL^\dagger b=yLL^\dagger Lx=u\) requires no uniqueness of either solution.
The interpretation through C2031 concerns a compatible group-ring system with the indicated restriction on \(L\).

**Uniformity.**
The finite branch list permits a common exponent and union of tests in C1745 since enlarging the list can only lower the weight.
The quadratic term stays bounded below on the allowed real tuples.
The characteristic polynomial in (6) counts multiplicities even at critical values by continuity from simple fibers.
Its first nonzero coefficient in ascending order is the signed product of the nonzero values, so one small nonzero value suffices regardless of how many other roots give zero.
The other factors are uniformly bounded by the monic root bound.

The lift in C2426 pushes forward to \(2^s\) times the law of \(X\), so division by \(2^s\) gives precisely mass \(k\), including endpoints.
Extending a basis of each saturated lattice gives monomials with phases of order dividing the uniform conductor.
Thus arbitrary monomial collisions leave only finitely many possible coefficient sums for fixed data.
The term count before merging depends only on degrees and expression format.
C1746 (3) bounds the nonzero small values uniformly, including constant sums on point tori.
Identically zero sums give no event.
This controls the exceptional set using only the image law and therefore allows arbitrary conditional choices of the real roots for (3).
Balancing \(\epsilon^{1/N}\) and \(t^\alpha/\epsilon\) gives \(t^{\alpha/(N+1)}\).
The list, degree bounds and exponent are effective, and for algebraic data one can bound the nonzero finite sums away from zero effectively.
Integration in \(dt/t\) counts precisely the absolute logarithm on the positive spectrum.

**Sources and limits.**
I checked the cited project passages at their uses and found no missing substantive source input in this proof.
I treated those project results as established and did not re-audit their proofs or underlying external sources.
This review covers the Claim only and gives no Task completion verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2440_v1.md#statement) | All hypotheses and conclusions, including compatible outputs and the larger class for (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2440_v1.md#argument) | Whole proof, including all nine direct interfaces below. |
| [Finding](#finding) | [C2434](../../claims/Yin_C_A2434_v1.md#decision-reviewed-cosine-coordinates) | Simultaneous block reduction (3) for the integral values and their commuting family. |
| [Finding](#finding) | [C457](../../claims/Yin_C_A0457_v1.md#decision-reviewed-abelian-denominators) | Central case and augmentation criterion following (15) for finite action. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free division closure and rank comparison for polynomial and rational matrices. |
| [Finding](#finding) | [C1746](../../claims/Yin_C_A1746_v1.md#decision-reviewed-central-markings) | Polynomial zero tests, fiber operations and sparse character estimate (3). |
| [Finding](#finding) | [C2423](../../claims/Yin_C_A2423_v1.md#decision-reviewed-fourier-restriction) | Affiliated singular count inequalities (5) and convergence in measure. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#decision-maximal-fiber) | Scalar Gram elimination for matrices over the division closure invertible in the affiliated algebra. |
| [Finding](#finding) | [C2031](../../claims/Yin_C_A2031_v1.md#decision-reviewed-adjoint-lines) | Compatible systems (3) for the unrestricted equation under the stated group hypotheses. |
| [Finding](#finding) | [C1745](../../claims/Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | First bound of (1) with zero test values omitted. |
| [Finding](#finding) | [C2426](../../claims/Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Joint spectral law, lifting multiplicity and conductor in (1)–(2). |
