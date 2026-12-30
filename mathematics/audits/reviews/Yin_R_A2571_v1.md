---
author: Yin
---
# Uniform approximation and separation of rational columns in locally indicable groups

## Finding

At 2026-12-30T18:56 UTC an isolated agent who had no part in developing the proof independently checked the entire statement and argument of C2592 v1 for Yin.
The agent read the fixed mathematics and the A0006 v2 contract, then checked the cited mathematical inputs at the uses specified below.
No prior review, development discussion or defense was supplied or consulted.
The argument establishes the claim for both stated coefficient fields.

### Approximation and marked convergence

For the trivial normal subgroup the coefficient field has rank denominator one and its only minimal projection is the identity.
Thus C1436 (1) and (3) identify the actual regular and division closures with a division ring, giving the index bound one required in C1596 and C1597.
In C1597 take the single positive form with multiplier \(X^*\) and input \(I\).
Its negative logarithmic integral equals twice that of \(|X|\), omitting zero in both integrals.
The same calculation for \(X^\dagger\) controls the upper tail of \(|X|\) by reciprocation.
Fixed Gaussian rational coefficients require only fixed Gaussian integers and inverses of nonzero integers.
These bounds are uniform over all substitutions, including evaluations with nontrivial kernels.

In the product estimate the extra restriction on the lower spectral space of \(B\) costs at most the trace of the upper spectral projection of \(|A|\), by applying that projection to the bounded restriction of \(B\).
This gives the required error control for products even when the intermediate factors have no common norm bound.
For relative inversion the regularization vanishes exactly at zero, and away from \((-\eta,\eta)\) the error is bounded by \(\lambda^2/\eta^3\).
After choosing \(\eta\) and then \(\lambda\), the two resolvents cost at most \(\lambda^{-2}\) in the comparison with the polynomial input.
The polynomial input has a common spectral interval once its coefficients are fixed.
On that interval the scalar approximating polynomials can have rational real coefficients by approximating each coefficient separately.
For bounded final values, keeping \(\alpha\) fixed during the trace square comparison allows continuous clipping by polynomial approximation on a common compact interval.
Clipping leaves the regularized target unchanged, and the final polynomial bound \(M+1\) is independent of accuracy.

In a mixed moment, Fourier truncation can be made separately at each occurrence of a fixed subgroup operator.
All earlier replacements then have finite fixed norms and all later factors retain their original bounds.
Right cosets preserve the errors, and only finite word tests remain.
Applying this to \(X^\dagger X\) gives rank convergence without boundedness of \(X\).
The diagonal limit preserves every relation and inequality needed to embed the named subgroup.
A nontrivial finitely generated subgroup with finite abelianization would be witnessed by finitely many commutator identities for positive powers of its generators and a nonidentity test, so local indicability persists.

### Rationality and the uniform gap

A left inverse to the basis matrix \(X\) forces the kernel projection of \(X^*X\) to vanish.
Elimination over the division ring therefore gives the inverse used in \(e\), and polar decomposition gives the asserted summed trace, including zero for the empty basis.
Taking adjoints reverses the tensor factors of C1596 (3) and respects balancing.
Extend the chosen left basis of the finite span to a basis of the larger division ring over the smaller one.
Tensoring gives a direct sum of copies of \(U_\Delta\), so the injection preserves independence with coefficients from \(U_\Delta\) on the left.
Applying this row by row to \(Dx+y=0\) gives (1), with the reverse inclusion following from \(De\).

The normalizing inverse is a unit in the division ring, so it preserves the nonvanishing of \((I-e)x\) on right multiplication.
The stacked normalized column has norm at most \(1/2\).
Every nonzero residual column \((I-e)x'\) has initial trace one by a left inverse from a nonzero entry.
Since \(e\) uses only finitely many fixed subgroup marks, this trace survives passage to the limit along a single formula pair.
Vanishing of the limiting squared norm of \(Dx'+y'\) would contradict (1).
If \(e=I\) the implication is vacuous.
Otherwise, for \(Z=Dx'+y'\) the estimate
\[
       \|Z\|_2^2\le s^2+(\|D\|+1)^2 n_Z(s)
\]
gives the claimed common positive threshold and mass whenever the antecedent holds.

For a scalar \(D\) outside \(\mathcal D_\Delta\), \(e=0\) by division, and the normalizing contractions preserve convergence in measure of the proposed errors.
Uniform boundedness then forces the forbidden convergence in trace square norm.
On the torus the null zero sets of nonzero Laurent polynomials identify the division closure with the fraction field.
Agreement on the positive cosine arc fixes the rational function identically, precluding agreement on the negative arc for positive odd powers.
This tests the cyclic coefficient in C2571 without extending the overgroup result to arbitrary torsion-free groups.
C2579 supplies a comparison only.
This review covers the direct uses below and leaves the general determinant questions of A0006 v2 open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2592 statement](../../claims/Yin_C_A2592_v1.md#statement) | All quantifiers, both fields, the two approximation assertions, limits, (1), (2), mass and scalar consequences. |
| [Finding](#finding) | [C2592 argument](../../claims/Yin_C_A2592_v1.md#argument) | Whole proof, including closures, uniformity, compactness, subgroup coefficients and the torus examples. |
| [Finding](#finding) | [C1436](../../claims/Yin_C_A1436_v1.md#statement) | Trivial kernel specialization of (1) and (3) for the actual division ring. |
| [Finding](#finding) | [C1596](../../claims/Yin_C_A1596_v1.md#statement) | Hypotheses and adjoint of the multiplication injection in (3). |
| [Finding](#finding) | [C1597](../../claims/Yin_C_A1597_v1.md#statement) | Positive form construction and (2) for the expression and its relative inverse. |
| [Finding](#finding) | [Product estimate](../../claims/Yin_C_A1597_v1.md#sums-of-positive-forms) | Trace dimension comparison for affiliated products. |
| [Finding](#finding) | [C2579](../../claims/Yin_C_A2579_v1.md#measurements) | Scope of the rank comparison only. |
| [Finding](#finding) | [C2571](../../claims/Yin_C_A2571_v1.md#statement) | Identification of the cyclic coefficient and distinction of group hypotheses only. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison with the original lower-bound questions only. |
