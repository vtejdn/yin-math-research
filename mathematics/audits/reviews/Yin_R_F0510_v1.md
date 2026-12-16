---
author: Yin
---

# Independent review of exponential area bounds for algebraic norms

## Finding

At 2026-12-16T02:07 UTC I checked the complete new argument in [Yin_C_F0506_v1](../../claims/Yin_C_F0506_v1.md#statement) as an isolated agent outside proof development.
I formed my findings from the candidate, its mathematical inputs and the relevant Task scope without prior review conclusions, development discussion or author defenses.
I then rechecked the source references and the clarification that the sequence in the last section has a common positive exponent.
The two estimates and the stated convergence implications hold.

### Uniformity in the coefficients and across sheets

Nonvanishing is in the field with vector coefficients, so the largest power-basis coefficient norm after clearing denominators is positive.
For a coefficient attaining this norm, extend the norming functional on its complex line without increasing its norm.
This gives one nonzero scalar expression with normalization exactly one in the degree allowance of the scalar estimate.
The separate choice of functional for the upper bound can depend on the point since the bound on the multiplication matrix is simultaneous for all dual unit vectors.
Neither operation needs a comparison of norms depending on dimension.

On the fixed regular disk the scalar estimate applies to each of the finitely many measurable root labels, with the same normalization.
Averaging the sum of the absolute logarithms yields one point good for every label at once.
There the product of the evaluations of \(SQ^l f\) is bounded below by \(\exp(-C(l+1))\) in modulus since \(S,Q\) are bounded away from zero.
This product is the field norm by the evaluation matrix, and it is polynomial of degree \(O(l+1)\) by the fixed matrix size.
Bounding the other factors from above proves (3) on each sheet without inverting a Vandermonde matrix near a branch point.

For \(z\in D\) and \(z_0\) in the fixed disk, \(|z_0-\zeta|\le |z-\zeta|+B_D\) with \(B_D\) independent of the roots.
Consequently \(\log^-|P(z)|\) is bounded by a constant times \(l+1\) plus the sum of \(\log^-|z-\zeta|\) over the roots.
For the denominator \(SQ^l\) its upper bound handles the lower estimate for the vector norm, and its fixed leading factors and roots handle the upper estimate.
The total number of roots with multiplicity has a disk-independent linear bound, also for \(l=0\) and constant polynomials.
After padding and averaging, each exponential uses an inverse distance power at most one.
The integral of the inverse distance over the unit disk about its pole is \(2\pi\), and elsewhere the integrand is at most one.
This proves the required uniform bound on the sheet maximum, including disks containing exceptional values up to a null set.

### The matrix and convergence statements

For rows \(I\) and columns \(J\) of the inverse minor the complementary block of the original matrix has rows \(J^c\) and columns \(I^c\).
The two permutations give the sign \((-1)^{\sum I+\sum J}\).
The Schur calculation extends by density since an arbitrarily small scalar shift of the complementary block makes it invertible while preserving full invertibility.
For \(M^{-1}\) itself the empty and full orders give the determinant and one, respectively, after multiplication by \(\det M\).
Thus exterior multiplication by the two constant maps leaves all entries of degree at most \(m\) times the entry degree bound.
The order zero summand ensures field nonvanishing even for zero multipliers.
In singular bases the order \(j\) norm is the product of the first \(j\) singular values.
The maximum through order \(h\), including one at order zero before multiplication by \(|\det M|\), drops all factors below one.
Missing orders above either dimension or \(m\) cannot increase this maximum.
For \(m\ge1\) the degree plus one is \(O(n)\) since \(1\le m\le Cn\), so (1) supplies a common exponent after division by \(n\).
An empty matrix with \(n>0\) gives identically zero logarithmic quantities.
The difference of the two centered quantities is bounded in absolute value by the sum of their absolute errors even under the sheet maximum, giving the last required estimate by Cauchy–Schwarz.
In the example the surviving diagonal block of \(M^{-1}\) is \(L^{-1}\), and both subspace maps are constant in the level.
The possibly varying image \(X\) requires no change of coordinates.

On a disk of positive area the centered error has uniformly small tails by the fixed exponential bound.
Convergence in measure makes the uncentered functions bounded in measure, so there are points where both bounds hold, bounding the constants.
For positive parts the same intersection only bounds the constants from above, which suffices to dominate the positive parts by a constant plus the absolute centered errors.
On every disk the resulting moment bounds of order \(2p\) give uniform integrability of the \(p\)-th powers.
Fatou along an almost everywhere convergent subsequence and truncation therefore yield the asserted convergence, also for maximum errors over the fixed finite sheets.
Fixed finite linear combinations preserve a positive exponent by Hölder after shrinking it according to the coefficients.
The normalization by \(l+1\) in the sequence use of (1) is essential to this reasoning.
No convergence in measure, random expectation bound or Task completion is inferred here.

### Source scope

I checked the normalization, common scalar estimate and evaluation argument in the indicated sections of F0423, and the fixed projections in F0505.
The other conclusions of those Claims are outside this review.
For the norming functional I checked [Hor89, Theorem 2.3.4, p. 29](../../literature/pdf/Hor89.pdf#page=37) with the norm as dominating seminorm.
For the rectangular singular bases I checked [Mec19, Theorem 2.1, p. 7](../../literature/pdf/Mec19.pdf#page=7).
I accept these statements at those uses without a review of their source proofs.
The complementary-minor calculation agrees with Jacobi's identity as recorded in [Ayy15, arXiv v2, Theorem 3.8, p. 8](https://arxiv.org/pdf/1311.5965v2#page=8), taking the retained lists there to be \(J^c,I^c\) for \(j<m\).
The full inverse determinant is immediate.
This last source supplies attribution only, since the Claim proves the identity locally.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0506_v1.md#statement) | Uniformity in coefficients, norm, sheet, disk exponent, inverse multipliers and cutoff orders in (1) and (2). |
| [Finding](#finding) | [Polynomial product](../../claims/Yin_C_F0506_v1.md#product) | Coefficient normalization, simultaneous product lower bound and integrable root majorant on arbitrary bounded disks. |
| [Finding](#finding) | [Inverse minors](../../claims/Yin_C_F0506_v1.md#inverse) | Complementary indices, degree, exterior norms, determinant term and centered subtraction. |
| [Finding](#finding) | [Passage to moments](../../claims/Yin_C_F0506_v1.md#limit) | Common positive exponent, measurable choices and sheet maxima, fixed linear combinations and the one-sided implication. |
| [Finding](#finding) | [Scalar estimate](../../claims/Yin_C_F0423_v1.md#statement) | One normalized nonzero scalar on a fixed compact regular disk. |
| [Finding](#finding) | [Power basis](../../claims/Yin_C_F0423_v1.md#basis) | Common denominator and precise scalar coefficient normalization. |
| [Finding](#finding) | [Sheet evaluations](../../claims/Yin_C_F0423_v1.md#curve) | Finite measurable labeling and the product formula for the multiplication determinant. |
| [Finding](#finding) | [Integral on the sheets](../../claims/Yin_C_F0423_v1.md#propagation) | The scalar logarithmic integral counted over all sheets on the regular disk. |
| [Finding](#finding) | [Two projections](../../claims/Yin_C_F0505_v1.md#statement) | Example realized by fixed maps on the original inverse. |
| [Finding](#finding) | [Local potential comparison](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Scope of the conditional deterministic norm implication only. |
| [Finding](#finding) | [Hor89](../../literature/pdf/Hor89.pdf#page=37) | Theorem 2.3.4 for extension from a complex line. |
| [Finding](#finding) | [Mec19](../../literature/pdf/Mec19.pdf#page=7) | Theorem 2.1 for the singular values of a rectangular matrix. |
| [Finding](#finding) | [Ayy15](../../literature/pdf/Ayy15.pdf#page=8) | Theorem 3.8 of arXiv v2 for attribution of the complementary-minor identity. |
