---
author: Yin
---
# Determinants on closed polynomial images of ordered matrices

## Finding

At 2026-12-24T03:24 UTC I independently checked the full statement and argument of [C1563 v1](../../claims/Yin_C_A1563_v1.md#decision-initial) for Yin.
I worked in an isolated agent context outside proof development, with the fixed proposal and its mathematical inputs, without proposer discussion, defenses or prior findings on the submission.
The proof is valid assuming the results stated in C1561 v2 and C1562 v1 at their initial decisions.
I checked their applicability here and did not reassess their proofs.

### Images and injectivity

Every shift \(X-\mu I\) still has the prescribed order, size and coefficients over the splitting field.
Thus C1562 applies to its positive powers even if the expanded powers lose that order.
The zeroth power has zero kernel on both sides.
Elimination preserves the columns of an image basis on extending the division ring, since the same pivots and relations persist.

The polar partial isometry identifies the initial support of a bounded map with the projection onto the closure of its range.
This projection represents the image on the affiliated module because the absolute value has an affiliated inverse on its support.
Consequently one can compute dimensions using the direct summands of C1559 without assuming that their projections are orthogonal.
On the generalized \(\mu\)-kernel the other factors are units, so the image of \(g\) there has dimension \(e_\mu-c_\mu\).
The complement contributes its entire dimension, giving \(r=n-\sum_\mu c_\mu\) on both sides.
At each root of \(q\) its restriction to the surviving summand is nilpotent, and elsewhere it is invertible on the module.
This proves the criterion by faithfulness of the trace and finite right dimension on the formal side.
For instance, with the constant matrix \(X=E_{12}\) in size two and \(g=z\), the first coordinate is a proper part of the generalized zero space and is not preserved by \(X^*\).
Here \(q=1+z\) acts as the identity there, whereas \(q=z\) kills that coordinate.

### Quotient costs

For each root \(\lambda\) of \(q\), the criterion says that the image of \(g\) has zero component on the \(\lambda\)-summand, giving \(W\subseteq V_\lambda\).
Passing from \(V_\lambda\) to \(V_\lambda/W\) leaves dimension \(e_\mu-(e_\mu-c_\mu)=c_\mu\) at each other root and nothing on the complement.
Compression to the orthogonal difference represents the quotient action because \(W\) is invariant.
The successive kernels on the quotient give closed invariant flags, with each nilpotent part mapping each step into the preceding step.
After shifting by \(\lambda\) the quotient block \(D\) is therefore triangular with nonzero scalar diagonal blocks and has a bounded inverse.
For upper right block \(C\), left multiplication by the shear with entry \(-CD^{-1}\) eliminates \(C\) without inverting the restriction on \(W\).
C513 gives (3) with the summed trace, and C1562 makes its right side finite.
The same elimination with the additive weight gives (4).

Every embedding fixes \(X,q,g\) and permutes the roots with multiplicities.
C1562 preserves the \(c_\mu\), so the averaged subtraction in (3) is exactly the subtraction in (4) by C1561.
The stabilized bound consequently survives subtraction, and summing with the multiplicities of \(q\) recovers its logarithm on \(W\).
The leading coefficient contributes the same \(r\log|a|\) on both sides, also when the root sum is empty.

### Integrality and the rectangular product

The common multiple argument in C158 uses only skew polynomial degrees and injectivity of multiplication by a nonzero polynomial.
It works over the indicated rational function field and in the opposite ring.
Clearing coefficients on the same side as the multiplier preserves the common fraction identities.
Since \(q(\Xi)U=UB\) and \(LU=I_r\), we have \(B^l=Lq(\Xi)^lU\) for every \(l\ge1\).
Multiplying on the left by \(hI_r\) and on the right by \(kI_r\) clears the two outer factors, and the middle factor already has entries in \(\mathbb Z[i]\Lambda\).
The result is invertible over the series ring because \(h,k\) are nonzero and \(B\) is invertible.
C1554 (3) bounds its weight below by zero, and the fixed contributions divided by \(l\) tend to zero.

The polar isometry for \(Y\) preserves the trace of the positive spectral projections on passing from its initial support to \(W\).
The same identification works after composition with the injective restriction of \(q(X)\).
Both corner operators are bounded, so C513 applies even if the positive singular values of \(Y\) have logarithmic integral \(-\infty\).
The other summand is finite by (1), proving (2) in that case as well.
For \(r=0\) the two images vanish and all asserted costs are zero.

### Source scope

The cited interfaces suffice for these steps.
For multiplicativity I checked the [recorded Haagerup–Schultz input](../literature/HS07/Yin_U001.md#affiliated-logarithms) used by C513.
Normalizing the trace on a nonzero corner and multiplying the resulting logarithms by its trace recovers the convention here.
I found no missing source at the invoked scope and did not re-audit the original source proofs or the full prerequisite chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1563 statement](../../claims/Yin_C_A1563_v1.md#statement) | All hypotheses, dimension and injectivity comparisons, both inequalities in (1) and the rectangular formula (2). |
| [Finding](#finding) | [C1563 argument](../../claims/Yin_C_A1563_v1.md#argument) | Whole proof including nonreducing images, conjugate roots, fixed denominators and degenerate cases. |
| [Finding](#finding) | [C1561 v2](../../claims/Yin_C_A1561_v2.md#decision-initial) | Assumed weight properties, scalar means and extension of the field. |
| [Finding](#finding) | [C1562 v1](../../claims/Yin_C_A1562_v1.md#decision-initial) | Assumed shifted power dimensions, stabilized invertibility and averaged comparison. |
| [Finding](#finding) | [C1559](../../claims/Yin_C_A1559_v1.md#decision-reviewed-ordered-equalizers) | Affiliated splitting by commuting idempotents at the indicated roots. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity, shear costs and trace conventions in finite corners. |
| [Finding](#finding) | [C158](../../claims/Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Common denominator argument for skew Laurent fractions. |
| [Finding](#finding) | [C1554](../../claims/Yin_C_A1554_v1.md#decision-reviewed-first-weight) | Nonnegativity on the cleared full matrices over the Gaussian integer group ring. |
