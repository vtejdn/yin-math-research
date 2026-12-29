---
author: Yin
---

# Recognition of ranked rational stalks and maps between reflected rings

## Finding

At 2026-12-29T18:32 UTC I independently reviewed for Yin the entire statement and argument of [C2409 v1](../../claims/Yin_C_A2409_v1.md#statement), Git blob `a1456812e96d47a036b8b89b3c5c789bfe84e3b2` over HEAD `b3beded274ebd0232ae7a68b59062447d7c418ef`.
I worked in an isolated agent context outside proof development, with the fixed Claim, Task scope, applicable rules and necessary inputs.
I received no prior verdict on C2409, development discussion or author defense.
I checked the argument and its mathematical inputs before consulting the earlier reviews of the supporting Claims.

**The recognition criterion, reflection, detecting point results, arrow correspondence and discontinuity example hold as stated.**
The criterion applies to compact convex bases with ranked stalks at every point, including mixtures.
It covers the rational stalk question in WM4(c) of [A0009 v6](../../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) at that scope.
The reconstruction at a detecting point recovers \(V(R)\) and the corresponding maps between reflected rings.
The rest of the Task contract lies outside this review.

### Localization and specialization

The free identity ranks on both sides of each full square matrix equal its size, as required by the extension theorem used in C814.
The product denominator with off-diagonal block \(-C_1B_2\) gives the positive mixed term \(B_1L_1^{-1}C_1B_2L_2^{-1}C_2\).
Thus even for a subset of full matrices the triangular denominators suffice, and evaluation in the full stalk supplies an extension.
Eliminating \(L\) in the border \(H=\left(\begin{smallmatrix}L&C\\-B&A\end{smallmatrix}\right)\) gives \(A+BL^{-1}C\) and forces (4).
Coordinate insertion and subadditivity show that changing any entries by elements of the common zero ideal preserves every indicated rank.

For \(x\succeq y\), the rank deficit carries fullness of \(L\) from \(x\) to \(y\).
Projection onto the pivot rows and columns gives \(z(H)\ge z(L)\) for every \(z\), even where \(L\) fails to be full.
Hence vanishing of the fraction at \(x\) forces vanishing at \(y\) by the continuous affine difference \(z(H)-z(L)\) and faithfulness at \(y\).
This proves descent, and the original coefficients and inverse entries force the transition maps and their composition.

For universal pivots (4) gives an affine continuous inverse to restriction on ranks.
A square fraction full everywhere has universally full border, whose inverse yields the inverse Schur complement.
For a map to a ring satisfying the two stated conditions, pullback of its ranks forces invertibility of each pivot and annihilation of the common zero ideal by joint detection.
This proves unique factorization, including the case of no ranks, when only the zero ring can be such a target.
The two maps between the stalks before and after reflection preserve ranks by (4).
Their composites fix the original coefficients and therefore every successive inverse entry, proving the claimed natural identifications.

### Recognition and arrows

Simultaneous equality of polynomial matrices identifies exactly the representatives of a matrix in the generated subring.
The remaining constraints are the normalized rectangular Sylvester axioms with their size bounds, including zero dimensions.
For the families from \(R\), the subring is its quotient by the intersection of all scalar rank kernels, so the solutions are exactly the original ranks.
By (2) the closed constraints have no common solution with \(c+\sum_i c_i z_{M_i}\le0\), so compactness already gives a finite contradiction.
Including bounds for every variable mentioned suffices since any bounded assignment on these variables extends to the product by zeros.

Conversely the continuous affine coordinates give an embedding with compact convex image.
A basic neighborhood of an omitted rank gives a finite projection in which it still lies outside that image.
Strict separation there leaves a positive margin on both sides, so rational approximation on the bounded box preserves the signs.
This contradicts the finite implication and proves surjectivity.
At each point (4) and faithfulness identify the kernel of localized evaluation with rank zero, and (1) supplies surjectivity on scalars.
The resulting ranked isomorphisms commute with every transition by agreement on coefficients and the forced images of inverse entries.
The test quantifies over families and over inequalities, with finiteness required separately for each certificate.
The empty data are realized by the zero ring.

For a dense sequence the partial barycenters with residual mass at the first point have a cluster point by compactness.
Each continuous affine function there equals its weighted sum, so positivity of every weight gives detection without a metrizability assumption.
At any detecting point the pivot sets and extended zero ideals coincide with the universal ones by the two affine tests above.
Thus \(D_t\) realizes any realizable data with this point, and the prescribed families form a copy of \(D_t\) by evaluation at \(t\).

A ring map induces continuous affine restriction, since each rank coordinate pulls back to the coordinate of the image matrix.
Each full pivot at the restricted rank becomes invertible in the target stalk, and (4) gives rank preservation there, hence descent through rank zero.
The induced stalk maps commute with transitions by uniqueness on the original ring.
For an arbitrary arrow, pullback of continuous affine tests by \(f\) shows that \(f\) preserves \(\succeq\).
For the map built from \(h_t\), commutation with \(p_{ty}\) identifies its evaluation on \(A\) at each \(y\) with the map through \(h_y\).
Matrix rank preservation then recovers \(f(y)\), and uniqueness on inverse entries recovers \(h_y\).
Evaluation at \(t\) recovers the ring map because \(V(B)=U_t(B)\) and extension from \(A\) is unique.
This also gives independence of \(t\) and compatibility with composition.
Only \(P(B)\) needs a detecting point, and if \(P(A)\) is empty neither side admits a map.
Together with recognition this proves the stated contravariant equivalence.

### Continuity and source scope

The least endpoint whose initial segment has no finite subcover would be covered by one open set on a final neighborhood, leaving at most a smaller initial segment.
This proves compactness, and the specified clopen intervals separate points and form a basis.
For the constant field bundle, C2406 identifies rank with integration and the stalk with sections on the closed support by clopen elimination and extension.
Testing clopen indicators gives support inclusion, so the transitions are restrictions.
Inner regularity on \([0,\omega_1)\) gives compact approximations whose ordinal bounds have countable supremum.
The open tail below the endpoint is therefore null, isolating the endpoint in each support that contains it and excluding a detecting point.
The compatible indicator restricts on the continuous family of Dirac masses to the discontinuous endpoint indicator.
This excludes automatic continuity of arbitrary compatible families.

I found the source coverage sufficient for these uses.
I checked the cited Claim arguments at the interfaces above and matched the established external inputs to the recorded source inspections below.
I did not re-audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2409_v1.md#statement) | All data, quantifiers, recognition tests, reflection, detecting points, arrows and continuity limitation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2409_v1.md#argument) | Whole proof including (1)–(4), empty cases, naturality and ordinal example. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Base ring recognition and morphisms for ranked rational stalks only. |
| [Finding](#finding) | [WM4(c)](../../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) | The touchstone with ranked stalks supplied at all points. |
| [Finding](#finding) | [C814](../../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Realization at full matrices over arbitrary unital rings and faithful quotient. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Rank space, rational stalks, border identity and inversion. |
| [Finding](#finding) | [C2406](../../claims/Yin_C_A2406_v1.md#decision-reviewed-division-stalks) | Integrated ranks and restriction to closed supports for the constant field bundle. |
| [Finding](#finding) | [R767](Yin_R_A0767_v1.md#realizations-and-rank-comparison) | Earlier review of full-matrix realization in C814. |
| [Finding](#finding) | [R798](Yin_R_A0798_v1.md#ranks-charts-and-residues) | Earlier review of compactness and rational charts in C844. |
| [Finding](#finding) | [R2377](Yin_R_A2377_v1.md#ranks-support-and-gluing) | Earlier review of integration and stalks on closed supports in C2406. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Section 2.4 on rectangular Sylvester ranks. |
| [Finding](#finding) | [Li21](../literature/Li21/readme.md#yin) | arXiv v2, Theorems 2.4 and 8.4 for full maps on equal finite free modules. |
| [Finding](#finding) | [Mun00](../literature/Mun00/readme.md#yin) | Theorems 26.6 and 37.3 for compact to Hausdorff bijections and arbitrary products of compact intervals. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Theorem IV.3.9 for a singleton and a disjoint compact convex projection in finite dimensions. |
| [Finding](#finding) | [BHV08](../literature/BHV08/readme.md#regular-probability-measures) | Appendix A.3, p. 316, on regular measures for compact Hausdorff bases without countability. |
