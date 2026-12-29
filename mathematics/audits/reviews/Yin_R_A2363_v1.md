---
author: Yin
---

# Division points, their closed face and the comparison with the prime spectrum

## Finding

At 2026-12-29T17:24 UTC I completed an initial independent review of [C2393 v1](../../claims/Yin_C_A2393_v1.md#statement), working tree blob `5fa1d7544f7a04ad1762747a466d409bf95640eb` at checkout `296cfc98c46922e3f0a881be069eaaeeba16c921`.
I was the reviewing agent in a separate context outside proof development.
I received the fixed Claim and the relevant Task scope and followed their required mathematical inputs without access to development discussions, drafts, defenses or prior verdicts on the Claim.
I checked the entire statement and argument, including both examples.
This finding concerns the rank and stalk comparison in A0009 v6 only.

**The proof establishes all four numbered conclusions.**
One additional assertion about visible points in [the prime spectrum comparison](../../claims/Yin_C_A2393_v1.md#why-the-prime-spectrum-obstruction-remains-valid) is false.
The sentence “Their restrictions need not map all visible points to visible points” contradicts [C2346, equation (1)](../../claims/Yin_C_A2346_v1.md#spaces-sections-and-arrows).
For every arrow \(f:Y\to X\), one has \(\epsilon_X(fy)=\epsilon_Y(y)\), so \(f^{-1}(X_\bullet)=Y_\bullet\).
This sentence needs correction and is excluded from the positive finding.
No deduction of the four conclusions uses it.
The example of \(\mathbb F_3\) already settles the comparison, since its three additive characters include two nonzero at \(1\), whereas there is just one prime.

### Projected equations and the two summands

I checked the [dimension argument in C982](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) on arbitrary left modules.
In an implication of formulas, lifting the second witnesses in the first universal quotient gives a shear after which the second equations contribute precisely their witness rank.
This proves independence of presentation by testing both implications.
Projection cancels the intermediate witness rank, and the graph of a matrix gives the image formula even when its action is only additive on the module.
Scaling covers positive mass, and the size bound forces all values to vanish at zero mass.

Addition on a product has kernel parametrized by the intersection via \(x\mapsto(x,-x)\), proving (4).
For nested formulas of equal dimension, the increases under intersection and sum with a fixed formula are nonnegative and total zero by (4).
Subtracting kernel dimensions gives equality for matrix images as well.
This justifies the substitutions modulo zero dimension, including transitivity by triple intersection.
Both deficits in (1) are nonnegative affine functions of finitely many coordinates, so simultaneous vanishing defines a closed face.

For (3) the two product bounds follow from the image formula and \(M(E^n)\subseteq_d E^m\).
For the complementary rank, (1) and (4) give \(d(\operatorname{im}M+E^m)-me=\rho(M)-\rho_E(M)\).
In the notation \(V,W\) of the proof, \(M(V\cap W)=MV\cap E^m\) and the restrictions to \(V\cap W\) and \(V\) have the same kernel.
Invariance gives \(d(E^n\cap W)=ne\), so subtracting \(d(V\cap W)\) removes at least \(ne\).
This proves the product bound by the right factor, and image inclusion gives the other bound.
In both constructions the second block projection has the indicated image and its kernel contains the first diagonal contribution, giving triangularity after the additive mass correction.
Zero matrices, block sums and the unit give the stipulated zero values, additivity and masses.

In (6), \(BE^n\subseteq_d E^m\) and solvability for \(C\) give \(d(BE^n\cap CE^l)=d(BE^n\cap\operatorname{im} C)\).
The latter intersection is \(B(H\cap E^n)\), with kernel \(E^n\cap\ker B\) on that domain.
Thus (6) holds and the two parts take values \(e,0\) on \(E\).
After normalization the nonzero parts lie at the endpoints.
Conversely (3) acts as identity and zero on those respective endpoints, proving uniqueness by linearity, including absent parts.

### Stalks, extremes and measures

I checked the [full matrix realization](../../claims/Yin_C_A0814_v1.md#realizing-full-matrices-by-units) and the [border calculation](../../claims/Yin_C_A0844_v1.md#ranks-and-rational-charts).
A full square matrix acting on free rows has rank equal to both identity ranks, exactly the extension hypothesis in Li.
Block triangular denominators stay full under formation of products.
Eliminating \(D\) in the border with rows \((D,C),(-B,A)\) gives \(D\) and \(A+BD^{-1}C\) on the diagonal.
This forces the extended rank, preserves integrality and makes a full square fraction invertible by inversion of its border.
Coordinate insertion and subadditivity give descent through the ideal of elements of rank zero.
Consequently an integral rank gives a division stalk, and elimination over a division stalk forces ordinary integer rank.

Unary dimensions on a division stalk are zero or one by right vector space dimension.
Successive coordinate projections of image formulas and their kernels recover every matrix rank as a sum of unary dimensions.
When every unary dimension is an endpoint, both components in a proper convex decomposition must agree on all these dimensions, hence on every rank coordinate.
If some unary dimension lies strictly between zero and one, the splitting precludes extremality in the face.
The minimal compact face argument works in the product of real coordinate spaces.
A point outside the closed convex hull already separates from it on finitely many coordinates by compactness, where Euclidean separation applies.
In particular an empty boundary forces an empty face.

On the compact space of integer ranks the unary indicators separate points and intersections realize their products.
Their span therefore includes the finite Boolean combinations and, by finite subcovers, all clopen indicators.
Uniform approximation and Riesz representation give uniqueness on regular probabilities without a countability restriction.
Positive normalized functionals on real continuous functions form a closed subset of the product of the intervals bounded by the respective uniform norms.
The continuous barycenter map thus has closed convex image containing the boundary and contained in the face, proving the affine homeomorphism.
The nonempty face is consequently a Bauer simplex.
In C2346 the orbit of \((x,L_bx)\) stays inside the graph of \(L_b\), forcing the admissible translations to commute with \(L_b\) and recovering their action from evaluation at the unit.
In C2361 character separation identifies kernel inclusion with reverse inclusion of left row spans.
Testing the pulled back equations on all left translates gives precisely the kernel of the entrywise image matrix, so restriction preserves integrality and gives the asserted pushforward.
For the zero ring the unit and zero requirements are incompatible, giving empty rank and probability spaces.

### Examples and source scope

On commutative rings division generation gives the fraction field of the quotient by the kernel, with contraction under restriction.
Minors and scalar tests give both topology inclusions.
On \(M_n(\mathbb C)\), equivalent orthogonal diagonal units have equal ranks summing to one.
Reduction of the underlying complex matrix to a partial identity therefore forces complex rank divided by \(n\), excluding integer points already at \(n=2\).
Discrete character separation in C2346 gives visible points for every nonzero ring.
Mixing the two coordinate ranks of \(\mathbb C\times\mathbb C\) gives more than its two primes.

In the free algebra example the shift separates the four exponent triples independently at every word position, in every characteristic.
Reduction modulo \(\epsilon\) therefore sends every nonzero original element to a nonzero constant, so both scalar ranks are one there.
The two Schur complements at \(b\) are \(0,\epsilon\), of ranks \(0,1/2\).
In the second realization a full square matrix gives a bijection on finite right \(D_0\)-spaces whose inverse is right \(L\)-linear.
Every nonzero constant already reached in the stalk image has rank one and hence its inverse is reached too.
Division generation gives \(D_0\), then subtraction gives \(\epsilon\), proving surjectivity onto \(L\).
In the first realization the same generation gives exactly \(D_0\).
Positive weight components preserve each full pivot by the size bound, and the affine border formula forces vanishing on the common zero ideal.
They thus descend to \(L\).
Pivoting at \(1\) leaves \(-\epsilon^2=0\) in the triangular test, forcing the upper bound \(1/2\).
Elimination of units followed by reduction over \(D_0\) of the remaining coefficients of \(\epsilon\) makes that single value decisive on every matrix.
Attainment forces equality in both components, proving extremality.

I checked the statements and applicability of Li's Theorems 2.4 and 8.4 and the Riesz theorem in BHV08, without auditing their source proofs.
Liu and Zhang's valuation and general simplex theorem and Reyes's obstruction for \(n\ge3\) are comparisons.
The classical attributions for the compact convex hull argument and integer division envelopes are supplied below, separately from the local verifications.
I found no unresolved external premise for the four conclusions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2393 statement](../../claims/Yin_C_A2393_v1.md#statement) | All definitions, hypotheses and conclusions 1–4, including empty cases. |
| [Finding](#finding) | [C2393 argument](../../claims/Yin_C_A2393_v1.md#argument) | Entire proof and comparisons, with the false assertion on visible points identified above. |
| [Finding](#finding) | [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) | Base ring comparison via ranks, stalks, commutative specialization and functoriality only. |
| [Finding](#finding) | [C2346](../../claims/Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Reconstruction by characters, visibility and the unit condition for arrows. |
| [Finding](#finding) | [C2361](../../claims/Yin_C_A2361_v1.md#decision-reviewed-equations-and-trace-ranks) | Equation kernels, pointwise compact rank space and restriction along unital maps. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Formula implication, products, projection, image and kernel dimensions. |
| [Finding](#finding) | [C814](../../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Localization, fraction presentations, full pivots and faithful quotient. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Border formula (4), rational stalks and division generation. |
| [Finding](#finding) | [Li21](../literature/Li21/readme.md#yin) | ArXiv v2, pp. 4–5 and 27–28, matrix and map ranks and extension at full matrices. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Rank conventions and attribution of division envelopes on p. 10 of v4 around Theorem 2.8. |
| [Finding](#finding) | [LZ26](../literature/LZ26/readme.md#yin) | Lemma 4.9 and Theorem C, valuation and simplex comparisons. |
| [Finding](#finding) | [BHV08](../literature/BHV08/readme.md#regular-probability-measures) | Appendix A.3, printed p. 316, positive functionals and unique regular measures. |
| [Finding](#finding) | [Rey12](../literature/Rey12/readme.md#yin) | Theorem 1.1 and the convention on unital maps. |
| [Finding](#finding) | [Han04](../literature/Han04/readme.md#yin) | Theorem 21, printed pp. 12–13, Krein–Milman for compact convex sets in locally convex spaces. |
| [Finding](#finding) | [Mun00](../literature/Mun00/readme.md#yin) | Recorded Theorem 37.3 and §46 on product compactness and the pointwise topology. |
