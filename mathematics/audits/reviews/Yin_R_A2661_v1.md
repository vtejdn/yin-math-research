---
author: Yin
---
# Noncommuting interchanges and the scalar exponent

## Finding

At 2026-12-31T05:19 UTC an isolated agent for Yin independently checked the entire statement and argument of C2678 v1.
The reviewer had no part in developing the proof and received the fixed mathematical texts and applicable rules without prior findings, development discussion or author defenses.
The proof is valid, including the final assertion about injective matrices under the paragraph's hypothesis \(|\lambda|\ne1\).
That restriction is essential, since \(P=Q=I\) would give zero logarithms at \(\lambda=1\).

Both edge generators have \(y\)-exponent one, and \(cb=a^{-1}ba\) verifies the retraction.
Cyclic reduction and taking powers first put each torsion element up to conjugacy in \(K\), then in \(\Gamma\), where the retraction is injective.
Thus the kernel is torsion-free even for \(\Gamma\) with torsion.
Each left coset has exactly one kernel representative, so the two labels act by left translation and \(\Gamma\) acts by conjugation.
For nonidentity \(\gamma\), the conjugate \(y\gamma y^{-1}\) lies outside \(\Gamma\), and \(xb\gamma b^{-1}x^{-1}\) lies outside \(K\) by the positive stable-letter pinch test.
This verifies both trivial stabilizers and faithfulness.

For \(h\notin K\) the middle conjugate of \(\gamma\) in \(h\gamma h^{-1}\) is nontrivial of exponent zero, excluding both orientations of a pinch.
Hence the nonbase orbits have free \(K\)-coordinates.
In either coordinate system the initial exponent shifts by one under \(y\).
At an exception \(j\notin\{0,-1\}\), the surviving \(y^{j+1}\) protects the initial \(c\ne1\) in positive \(z\)-iterates, and \(c^{-1}y^j\) protects the initial \(y^{-1}\) in negative iterates.
Deleting a terminal \(\Gamma\)-syllable on the base orbit preserves these conclusions.
This proves both counts in (3).

Shifting the two finite sums of nonzero terms gives increments \(-e\) and \(1-e\).
Thus the exponent of \(X\) at \(t\) is \(g(xt)-f(t)\in[-1,2]\), and \(XYX^{-1}\) has the same permutation as \(U_cY\) with exponent larger by one.
Substitution gives (1) using \(cb=a^{-1}ba\), with no commutation of \(a,b\).
The finite exponent ranges give bounded invertibility for every nonzero complex scalar and persist under identical diagonal copies.

Suppose now that \(|\lambda|\ne1\).
After the permitted positive rescalings the absolute logarithms of the basis-vector norm ratios, divided by \(\big|\log|\lambda|\big|\), are bounded by \(3/2\) and \(1/2\).
Inversion and taking adjoints only reverse signs or change the evaluation point for these absolute bounds.
Implementing permutations cost zero.
Comparing both words on a basis vector therefore gives (2) with the combined occurrence counts, while the \(m\)-th powers of (1) give \(r=m\) with \(2m\) occurrences of each type.

For nonunit modulus, \(Q^*Q\) recovers \(E\), and the recovered unitary \(U_{b^{-1}y}\) acts by inner conjugation.
Together with \(\Gamma\)-invariance this gives invariance under \(U_y,U_z\).
Products of the commuting projections and their complements decompose the two positive differences into nonnegative linear combinations of projections in the algebra.
The incompatible bounds \(1/2\) and \(3/4\) thus exclude even an algebraic invariant tracial state.

For injective convolution matrices the normalized regular matrix trace preserves the individual singular laws under the two automorphisms.
Scale each named matrix to a contraction on both sides, absorb the phase, and exchange sides if \(|\lambda|>1\) to obtain C1327 (4) with \(d=\big|\log|\lambda|\big|>0\).
The scalar shift of the product logarithms gives a loss difference tending to \(d\) by bounded convergence.
The common marginal laws bound this difference above by \(H_T\), whereas integrability of either tail would force \(H_T\to0\) by dominated convergence.
Both logarithms therefore diverge negatively.
Injectivity removes any kernel contribution, and restoring the scales and summed trace preserves divergence.

The source identification and applicability suffice for these uses.
I relied on the normal-form source check recorded in C377 v3 for DW13, pp. 22–25, and checked the stated discrepancy implication in C1327 without reauditing the original sources or the general quantile inequalities.
[C776](../../claims/Yin_C_A0776_v1.md#statement), [C2295](../../claims/Yin_C_A2295_v1.md#interchanging-two-strings-of-letters) and [C2222](../../claims/Yin_C_A2222_v1.md#balanced-products) serve only to compare point-dependent weights, commuting interchanges and the finite tracial setting.
The obstruction concerns universal word identities and supplies no convolution witness or resolution of the [A0006 v2 lower bounds](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2678 v1 statement](../../claims/Yin_C_A2678_v1.md#statement) | Construction for every noncommuting generating pair and nonzero scalar, with the word bound, linear growth and both trace consequences for nonunit modulus. |
| [Finding](#finding) | [C2678 v1 argument](../../claims/Yin_C_A2678_v1.md#argument) | Whole proof including both stabilizers, orbit counts, weights, rescaling, tracial obstruction and application to injective matrices. |
| [Finding](#finding) | [C377 v3 normal forms](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Free-product and HNN reduced words for the indicated cyclic edge isomorphism. |
| [Finding](#finding) | [C1327 v1 discrepancy](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) | Hypotheses of (4) and divergence of both truncated losses in the application of (5). |
| [Finding](#finding) | [C1327 v1 argument](../../claims/Yin_C_A1327_v1.md#a-discrepancy-and-its-size) | Loss difference and integrable-tail contradiction using the stated defect bounds. |
