---
author: Yin
---
# Independent review of central Fourier ranks and ordered projections

## Finding

At 2026-12-21T22:12 UTC I checked the [statement](../../claims/Yin_C_A1168_v1.md#statement) and [argument](../../claims/Yin_C_A1168_v1.md#argument) of C1168 v1 in the working file with Git blob hash `cc8a37d8dc5b605f1e2aa87a1a82f8a680196c33`.
I was a separate agent outside proof development, working in isolation from the development discussion.
I formed my findings from the mathematical text and its cited inputs before consulting the assessment for its declared targets.
I used no earlier review verdict.
The argument establishes all five parts and the central Fourier application within the stated hypotheses.

### Mathematical checks

1. The two Parseval sums agree because inversion permutes the group indices and the adjoint phases have modulus one.
   Right multiplication on the quotient uses the opposite group and the reversed cocycle arguments.
   With the central identity vector becoming the constant function, the contractive support approximants justify integrating the unnormalized diagonal sum.
   The polar isometry identifies the input and output supports equivariantly.

   For the wandering space, orthogonality of shifts tests both signs of the Fourier indices of each basis inner product.
   Separability gives simultaneous isometry and pointwise dense range off one null set, the latter by approximation of constant functions through the outer factor.
   Testing against shifts past degree \(l\) gives the upper cutoff for \(Y\).
   Preservation by the two shifted translation multipliers bounds the exponents of \(U_g\) at both ends.
   Continuity extends the polynomial identities to all characters, while the embedding remains an almost everywhere assertion.
   In the positive case the support compression is injective almost everywhere and self-adjointness reflects the lower Fourier cutoff to the upper one.
   The zero wandering space yields zero rank almost everywhere.

2. The two cross coefficients of unitarity give the projection in (3).
   Differentiation at one compares \(P_h\) and \(P_{gh}\), covering every pair.
   The clopen premeasures extend to Borel measures, and convergence in the weighted basis measure gives strong convergence of the projections on a dense span and hence everywhere.
   Nonzero cylinder projections ensure that (8) defines the action on all of \(\Omega\).
   For \(x>y\), subtracting the bit \(p_g(x)-p_g(y)\) from every permuted coordinate difference preserves or reverses the order as claimed.

3. Each complex product measure in the comparison is absolutely continuous for \(\mu\times\mu\).
   Integrating first is justified by the bounded sums of absolute coordinate products.
   After integration the two Parseval estimates and Cauchy–Schwarz bound the absolute sums on the respective sides by \(\|f\|_\infty\|h\|_\infty\) times \(d_U(t)\) and \(d_U(s)\).
   With the first slot linear, polarization on the left pairs \(M_{\overline h_\nu}\eta_j\) with \(M_{\overline f_\nu}\eta_j\) in that order.
   The phase on the right changes \(U_g(s)\) to \(U_g(t)\), so the adjoint frame gives the other dimension.
   The separate diagonal hypothesis is used in both sums.
   Transport of the stabilizer measures is well defined, and pointwise validity of (4) permits singular measures in the partition construction.

4. In the diffuse case uniform distribution of the order parameter excludes ties almost everywhere for the product measure.
   Integration of the positive Fourier modes gives (10), contradicting absolute summability for any bounded factorization when \(q\ne1\).
   Ergodicity forces a competing kernel to be a constant multiple of this one almost everywhere.
   The zero multiple contradicts the diagonal condition by continuity on the square of the support of the joint vector distribution.

5. For ordinary representations the invariant span contains the shifted full Hardy space, giving an onto inner field almost everywhere.
   The bounded coboundary correction preserves a uniform degree bound and takes the regular system to a diagonal conjugate of the ordinary one.
   For the free groups each prefix in (11) has a distinct ancestor when it contributes.
   The two chain shifts contribute at most \(2p^{r+i+1}\) in (12), and the ratio term contributes at most \(p^{r+i+1}\), including \(r=0\).
   Telescoping the block differences and summing both off-diagonal directions gives (13) uniformly in the word.
   The change of multiplicity costs at most twice that bound, tending to zero with increasing free rank.
   The conjugates of \(b\) freely generate the required subgroup, and the coset permutation retains the same uniform bound.

The diffuse obstruction concerns the proposed kernel test only.
The free group example separates uniform approximation from exact equivalence.
Neither establishes a change of rank for a single central Fourier family.
This review makes no Task completion judgment.

### Source checks

I checked the title and pp. 4–6 and 12 of the 33-page Dritschel–Rovnyak author survey.
The isometric initial space and the closure of the outer range match after restriction.
Lemma 2.4 concerns an outer factor of a positive Toeplitz operator, consistent with the degree bound since \(B^*B\) has Fourier support in \([-l,l]\).
The rectangular construction and its translation bounds are proved locally.
I checked the Burger–Ozawa–Thom journal title and [Theorem 4.6 on printed p. 123](../../literature/pdf/BOT13.pdf#page=15).
Its deformation for \(F_\infty\) supplies the stated comparison.
I found no missing substantive source input and did not audit either source's full proof.
The introductory references to C1166, C761 and C777 give context and supply no premise for the five parts.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1168_v1.md#statement) | All five parts, central Fourier application and limits of the kernel test. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1168_v1.md#argument) | Complete proof including the support and shift constructions, ordered action, frame comparison, diffuse obstruction and uniform free group estimates. |
| [Finding](#finding) | [DR10, §4](../../literature/pdf/DR10--author-survey.pdf#page=12) | Inner and outer spaces and the factorization statement in the author survey. |
| [Finding](#finding) | [DR10, §2](../../literature/pdf/DR10--author-survey.pdf#page=4) | Shift conventions and outer polynomial degree in Lemma 2.4 on p. 6. |
| [Finding](#finding) | [BOT13](../literature/BOT13/readme.md#yin) | Journal Theorem 4.6 on p. 123 as a comparison for uniform approximation. |
