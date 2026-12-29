---
author: Yin
---

# Uniform spectral cuts at an amenable marking

## Finding

At 2026-12-29T06:43 UTC an isolated Codex reviewer for Yin checked the entire statement and argument of [A2273 v1](../../claims/Yin_C_A2273_v1.md#statement), working-tree Git blob `3b5168a4910950354c43fe09c9357ddb20b540db` over `e0e168d79ab55c39f77fd503430e82da24558c1d`.
The reviewer had no part in development and formed the finding from the fixed proposal without proposer discussion or prior conclusions.
The proof establishes all stated conclusions under the two hypotheses on \(G\).
This review covers neither Task completion nor a logarithmic bound for \(H\).

Grouping words before normalization handles cancellations and transfers Hermitian symmetry by finite equality tests.
For normalized coefficients the finite convolution matrices have a common positive lower bound by compactness and the domain hypothesis.
Deleting \(b\) rows leaves at most \(b\) singular directions below that bound, since any larger subspace meets the kernel of the deleted rows.
On the other directions the restriction of the small spectral projection has norm at most \(\delta/\sigma\).
The constant diagonal then gives (3) on both groups.
After rescaling, the two ramp errors and the two polynomial errors can all be made small independently of the coefficients.
The compact box test terminates by continuity and positivity on the normalized constraint set, and the binomial variance bound makes the polynomial degree effective.

In (4) the preimage of the positive subspace has trace at least \(i_+(A)\) by the range bound for the complementary projection composed with \(Q\).
It contains \(\ker Q\), so removing this kernel costs exactly its trace.
Strict positivity suffices for both projection injections, and polar decomposition compares their traces even for nonclosed ranges.
Polarization detects a pivot, and \(2|F|>|SF|\) gives each common multiple with \(r_j\ne0\) by injectivity of multiplication by the pivot in \(G\).
Dropping the first coordinate is injective on \(\ker Q\), so the sum of the scalar defects controls the loss in \(H\).
All transferred equations and the smaller block use fixed word lists regardless of the solutions chosen.
Both shifts by the cut parameter need at most one additional word, the identity.

Using both signs with zero loss in \(G\) makes nullity additive down to scalar blocks, including the zero case.
Gram matrices preserve the kernel and convert both singular value cuts by squaring nonnegative thresholds.
For contractions the layer sets on the Gram spectrum are initial intervals of total layer weight one, so the half-tolerance survives the supremum over powers.
For integral compressions, boundary errors vanish at each fixed moment with normalization by the set size.
The product of nonzero eigenvalues is a positive integer even for the empty product.
Upper semicontinuity at zero gives the required upper bound on the limsup of the truncated integrals.
Subtracting the truncations from a common upper bound permits monotone convergence, and the Gram logarithm doubles the singular value logarithm.
Cut control alone allows arbitrarily small positive mass arbitrarily close to zero.

The proof uses standard Hilbert space, trace and measure theory and leaves no unresolved mathematical premise.
After reaching this conclusion the reviewer checked existing source records for attribution.
[Elek, Theorem 1](../literature/Ele03/Yin_U001.md#ele03-u001) covers scalar kernel extraction, [Linnell, Theorem 2.6](../literature/Lin06/Yin_U001.md#amenable-domain-localization) gives the amenable domain localization argument, and [Elek and Szabó, Theorem 5](../literature/ES05/Yin_U001.md#es05-u001) gives the integral determinant bound for sofic groups.
The reviewed proposal derives the needed special cases locally without citing those precedents.
No original source proof was re-audited or used as a premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2273_v1.md#statement) | All quantifiers, both cuts, singular values, powers, effectivity, integral nullities and the logarithmic assertion for the reference group. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2273_v1.md#argument) | Entire proof including the uniform finite restriction, possibly singular congruence, induction, effective choices and logarithmic limit. |
