---
author: Yin
---
# Independent review of Gram identities near augmentation in a free group algebra

## Finding

At 2026-12-22T03:33 UTC I found that the [argument of C1213 v1](../../claims/Yin_C_A1213_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1213_v1.md#statement) at Git blob `af3b14a482571a09397d998001dcf0e95e53a97a`.
I reviewed the claim for Yin as a separate agent in an isolated context, with no role in developing or repairing the proof.
I received the fixed claim, access to the mathematical inputs, the applicable rules and the human scope.
I formed my initial findings before reading assessments or prior proof reviews and received no proposer discussion or defense.
This review gives no Task completion verdict.

### Gram identities and truncation

The exponential and logarithm substitutions preserve the filtrations and are inverse at each finite order by composition in each single letter.
Conjugating the scalar \(-\mathrm i\) and replacing \(\log u_j\) by \(-\log u_j\) makes the inverse substitution selfadjoint.
Only the forward map into the full series ring is needed to transport an exact Gram identity.

The common constant column change preserves equality of the Gram matrices, and separate constant unitaries align the two orthonormal frames.
The inverse square root commutes with the first Gram block by its series definition.
The projected complementary columns have constant Gram matrix \(I\), so their normalization exists.
The completed matrix has constant term \(I\) and hence a two-sided inverse by the geometric series, which makes the adjoint its inverse.
The upper blocks of the transformed matrices agree by the two common Gram blocks involving the first columns.
Subtracting their contribution leaves exact equality for the residual blocks.

Every residual word has positive length.
In the Gram product its two outside letters determine the ordered pair of final letters of the factors, including when the intervening word is empty.
Thus the concatenations have equal Gram matrices in the full ring, and one unitary at order \(n-1\) works for all letters simultaneously.
Restoring the last letter gains one order.
The constant isometry gives the base case, and the argument allows zero constant rank and empty residual blocks.
Taking adjoints gives right multiplication for equal row Gram matrices.
Zero padding and invertible multiplication preserve the rank pulled back along the unital quotient.
These comparisons concern identities in \(A\), with no assumption that a Gram equality in the quotient lifts.

### The limit for modules killed by \(J^2\)

The lower block from \(E\) to \(W\) contributes only on the kernel of the first diagonal block and modulo the range of the second.
This gives precisely (3), with the diagonal ranks summing to \(m\operatorname{rank}P\) before division by \(m\).
For \(D^*\) the two coordinate kernels exchange roles and the compressed coefficients become \(Q_j^*\).
Taking the ordinary adjoint of the resulting compressed map gives the second off-diagonal rank for the selfadjoint \(H_j\).
The images of the two off-diagonal blocks lie in complementary summands.

The same tuple of unitary exponentials works for every fixed rectangular \(D\).
The positive singular values of the constant pivot block stay bounded away from zero, so both elimination matrices and their inverses remain bounded.
Both off-diagonal blocks are \(O(\delta)\), giving a Schur correction of order \(O(\delta^2)\).
I checked the rectangular min-max formula in [Meckes, 27 April 2019, Corollary 3.5, p. 22](../../literature/pdf/Mec19.pdf#page=22) and its deduction from Theorem 3.3 on pp. 20–22.
An invertible right multiplier permutes the trial subspaces, and left multiplication increases output norms by at most the operator norm factor.
Applying the same bounds to the inverses gives the reverse comparisons.
On unit vectors an additive perturbation changes the tested norm by at most the perturbation norm.
These bounds justify the multiplicative comparisons and the count of singular values comparable to \(\delta\), including when the compressed map has rank zero.

Since \(\delta=e^{-L/2}\), each such value contributes \(1/(2m)\) in the limit with the summed input trace.
Values bounded by \(C e^{-L}\) contribute at most \(m^{-1}L^{-1}\log^+ C\) each for \(C>0\), including zeros.
This also covers \(P=0\) or \(W=0\).
The resulting average of the two module ranks equals \(r_M(D)\) under adjoint symmetry, with convergence over the full range of \(L\).

### The two examples and the dependencies

The two substitutions generate the respective maximal ideals and send the augmentation powers in question to zero.
In the second graded quotient the two independent quadratic relations leave one degree-two basis element \(w\), and all degree-three monomials vanish.
The sine expansion sends \(z,z^*\) to \(t,0\) and \(x,y\), respectively.
The involution interchanging \(x,y\) fixes \(x+y\) and \(-\mathrm i(x-y)\).
The pairing has an invertible permutation matrix in the displayed basis, so passing to the adjoint on any rectangle preserves rank by invertible changes of coordinates.
The images of multiplication by \(w\) and \(t\) are one-dimensional in the respective examples.
In the abelianization commutativity yields both indicated Gram equalities, contradicted there by the computed module ranks.

I checked [C1212](../../claims/Yin_C_A1212_v1.md#argument) and the coverage in [R1163](Yin_R_A1163_v1.md#finding).
Removing the later decision and restoring the initial selector in memory reproduced its reviewed blob.
Stacking the square witness gives the equality test, and the exact increment comparisons yield both zero-cost valuations without assuming adjoint symmetry.
Every fixed free group algebra matrix is uniformly bounded in the unitary representations, so (3) of C1212 holds.
Polar decomposition gives adjoint symmetry, and the two normalized columns give the factor two in (4) by [bounded determinant multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) with summed trace.
These relations persist under closed convex combinations by pointwise continuity and linearity.
Thus the first example fails symmetry and the second would require \(1/2\le 0\) with \(X=Y=z\).

Both regular modules have local endomorphism rings by surjectivity, hence are indecomposable.
The two free generators and their inverses generate \(A\) as an algebra, supplying the two finite presentations required by [C990](../../claims/Yin_C_A0990_v1.md#argument).
I checked its exposure argument and the corresponding finding in [R948](Yin_R_A0948_v1.md#finding).
The [projected equation dimensions](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) apply on all modules, so the composition series estimate gives a nonnegative residual rank on the entire rank space.
Weight one forces residual mass zero and hence zero on every rectangle, giving the unique maximizer for each exposing functional.
I used the existing source evidence for the [rank axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures) and bounded determinant without re-auditing those original papers.
I found no unresolved input at the stated uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1213_v1.md#statement) | Both finite-order identifications, all pulled-back ranks, the three equivalent module conditions and the two exposed examples including abelianization. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1213_v1.md#argument) | Whole proof from the formal induction through the singular value calculation and the local algebra examples. |
| [Finding](#finding) | [C1212](../../claims/Yin_C_A1212_v1.md#statement) | Equal Gram tests for both spectra, the logarithmic scale, adjoint symmetry and product inequality on limits and their closed convex hull. |
| [Finding](#finding) | [C990](../../claims/Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Item 2 for the two nonzero indecomposable regular modules, including finite presentations and exposure in the full space of normalized ranks. |
| [Finding](#finding) | [Meckes](../../literature/pdf/Mec19.pdf#page=22) | Corollary 3.5 in the 27 April 2019 notes for rectangular singular values under bounded invertible changes and norm perturbations. |
