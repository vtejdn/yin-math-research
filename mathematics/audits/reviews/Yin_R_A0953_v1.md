---
author: Yin
---

# Detecting an individual central Fourier coefficient by integral matrices

## Finding

At 2026-12-20T17:24 UTC I independently reviewed for Yin the full statement and argument of [C995 v1 registered at 2026-12-20T17:21 UTC](../../claims/Yin_C_A0995_v1.md#decision-initial).
I was the isolated reviewing agent and took no part in proof development.
I received the fixed claim, its mathematical inputs, the applicable rules and human requirements, with the contracts of [A0009](../../tasks/Yin_T_A0009_v1.md#contract), [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0003](../../tasks/Yin_T_A0003_v3.md#contract), [A0004](../../tasks/Yin_T_A0004_v2.md#contract) and [A0005](../../tasks/Yin_T_A0005_v1.md#contract) for scope.
I formed my initial findings from the mathematics before consulting the reviews of the inputs.
I received no previous verdict on C995, proposer dialogue or author defense.

The proof establishes both parts, including the prescribed class, the bound on the number of doublings and the projection in the rational rank closure.
There is no unresolved mathematical step at this scope.

### The two weights

Write \(r_h(X)={\rm t}(h\operatorname{lp}X)\).
Equality of the traces of the two supports on every central cut gives weighted nullity \(b\tau(h)-r_h(X)\) in width \(b\).
For a projection \(p\), \({\rm t}(h^*p)=\overline{{\rm t}(hp)}\) by traciality.
Thus real and imaginary parts of a vanishing test vanish separately as tests with selfadjoint weights.
For the second test alone one may use just the selfadjoint part of \(h\otimes h^*\) when only its real pairing vanishes.

In [C994](../../claims/Yin_C_A0994_v1.md#passing-to-the-rank-closure) the graph equations for relative inverses use adjoints of the original entries and integer signs.
The dimension of the projected solution of \(Su+Vw=0\) on \(b\) coordinates \(u\) is the full kernel dimension less that of the witness kernel.
On pairing with \(h\) it gives \(b\tau(h)-r_h([S\ V])+r_h(V)\).
The identity test kills the mass.
This proves vanishing on the projections of the star-regular closure, and the bound \(\|h\|_\infty\operatorname{rk}(X-Y)\) for the absolute difference follows by summing the cut bounds over a central step approximation.
This gives vanishing on the subsequent rank closure.
The two tensor embeddings preserve supports, relative inverses and ranks, so \(D=T\otimes L-L\otimes T\) and \(K=L\otimes L-D^\dagger D\) lie over the rank closure of the star-regular closure of the tensor ring.

Put \(F_{\lambda i}=K_i(\lambda)-K_{i-1}(\lambda)\).
For central projections \(e,f\), [C992](../../claims/Yin_C_A0992_v1.md#two-independent-tensor-factors) gives
\[
 {\rm t}((e\otimes f)K)
   =\sum_{\lambda,i}{\rm t}(eF_{\lambda i}){\rm t}(fF_{\lambda i}).
\]
The two corner dimensions cancel against their product in the normalized traces.
A zero corner gives zero directly, and overlap of \(e,f\) is harmless in independent factors.
The operators in both copies are restrictions of \(T\), so the same \(\lambda\) occurs on both sides of each product.
Expanding a step weight and its adjoint conjugates only the second pairing, since the increments are projections by nesting.
The bound \(\sum_{\lambda,i}{\rm t}(F_{\lambda i})\le {\rm t}(L)\) gives countable support and bounds the sum of absolute products for weights of norm at most \(B\) by \(B^2{\rm t}(L)^2\).
It also supplies domination for uniform approximation.
Hence (3) is real and nonnegative, so vanishing of its real part kills each pairing separately.

In [C993](../../claims/Yin_C_A0993_v1.md#a-corner-over-the-original-coefficients) the two constant terms come from projections over the rank closure of the star-regular closure in the first factor.
The internal kernel at \(z\) has projection \(F_{z1}\).
The construction commutes with every central cut, so these three vanishing pairings give zero weighted nullity for the pencil.
For the polynomial system, the inverse to projection onto \(x_0\) sends \(x_0\) to \((z^i x_0)_{i=0}^l\) on every cut.
Grouping tensor factors identifies the next square with level \(2^{j+1}\) and its weight with \(h[j+1]\).
A scalar can be placed in one factor, giving \((A[z])^{[m]}=A^{[m]}[z]\).
After \(k\) adjunctions the available indices are \(0\le j\le r-k\).
Only the input ring for each step needs adjoints.

### The class and subgroup support

In the left regular representation, centrality and square summability force every nonzero coefficient to lie on a finite class, also for uncountable \(G\).
The inverse class average pairs with the diagonal sum to give exactly \(a_g\) by the trace characterization of the center expectation.
Its adjoint averages the original class.
Product classes and product traces therefore give the inverse average for \((g[j],g[j]^{-1})\) in precisely that order.
Each word stays nonidentity, so the mass is zero and the sign relating the rank test to the coefficient is minus.

Elementary tensors of group elements give all basis elements of the integral group ring of the direct power.
Vanishing for every integral matrix through level \(r\) would therefore kill the original complex coefficient by the iteration.
The one-parameter case refers to coefficients in \(\mathbb Z[z]\).
For \(r=0\) the original matrix suffices, and adjoining real and imaginary parts followed by \(i\) gives a finite list in general.
An integral matrix intertwines coordinate conjugation on its domain and codomain, so conjugation preserves the kernel and its orthogonal complement.
Applying the kernel projection to real basis vectors gives real Fourier entries, and averaging over the finite class preserves reality.
This argument concerns the integral witnesses, with no reality requirement on \(a_g(X)\).
Finite products preserve finite generation and presentation by adjoining the cross commutators, and torsion is tested coordinatewise.

The trace pairing characterizes the subgroup expectation as Fourier restriction, since the subgroup elements form an orthonormal basis of its trace Hilbert space.
If support fails at \(m\), pad to \(2^s\ge m\).
For any central test in the larger algebra, slicing by the extra trace gives a central test on the first factor since the original test commutes with that factor.
This verifies the amplified expectation formula, and padding with identities retains the offending coefficient.
Each later word retains the padded word in its first block, hence remains outside \(H^{2^{s+j}}\).
Conversely, support for all complex matrices on all powers includes the specified integral tests.
A finite normal subgroup of maximal order contains every other one since their product is finite and normal.
Coordinate images of a finite normal subgroup of a power are finite and normal, giving precisely the stated largest subgroup there.

### The rational projection

The complex group algebra generates its group von Neumann algebra on every power.
Thus [C991](../../claims/Yin_C_A0991_v1.md#consequences) gives the extremality criterion, since central rank and nullity sum to the width.
Its identity (1) also forces a nonscalar rank if the complex rank closure contains a proper nonzero central projection.
The corresponding nullity has a nonzero coefficient off the identity by faithfulness of the group trace.
The first part now supplies the integral matrix \(Y\).

I checked the [comparison argument](../../claims/Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure) over \(E_{\mathbb Q}\) separately.
The same relative inverse equations apply with the inherited involution, and the three terms of [C417, (8)](../../claims/Yin_C_A0417_v1.md#operations-and-limits) each cost at most the rank of the difference.
Hence \(p=I-Y^\dagger Y\) lies over this ring.
Finite joins use row ranges, and the rank distance from the finite joins to the ambient join tends to zero by normality.
Complements give meets.
[Rank completeness](../../claims/Yin_C_A0977_v1.md#equality-in-the-original-factor) uses finite trace, measure completeness and closed rank sublevels, independently of the coefficient field.

After padding to a common size, chains of orthogonal matches admit unions and positive traces make the nonzero matches countable.
The tails of the inverse maps in either direction have rank bounded by the summed dimensions of the corresponding tail pieces.
Orthogonality and rank continuity therefore preserve the two inverse equations on summation.
Any nonzero compression between the remainders would give another match by its supports.
The join of the ranges of all left translates of one remainder is thus orthogonal to the other.
This join reduces every matrix over the ring by invariance under multiplication and adjoints.
Matrix units force a repeated diagonal entry, central in the ambient algebra by commutation with the group.
This proves disjointness of the two central supports inside the required ring.

Cutting the matched inverse equations by arbitrary ambient central projections gives equality of the center-valued dimensions.
For \(d=Z_{G^{2^j}}(Y)\) on the witness group, comparison of \(l\) copies of \(p\) against \(k\) identities therefore gives a central cut \(c_{k/l}\) satisfying
\[
 \mathbf 1_{\{d>k/l\}}\le c_{k/l}\le\mathbf 1_{\{d\ge k/l\}}.
\]
Joining over positive rationals \(k/l>t\) gives the strict upper cut at every \(t\ge0\), including at atoms.
Complements and countable joins give all Borel spectral projections.
A nonscalar bounded positive \(d\) has a proper nonzero strict upper cut.
No scalar functional calculus inside the rational ring is assumed.

### Source coverage and limits

I used [R952](Yin_R_A0952_v1.md#finding) for C994 with both closures and [R949](Yin_R_A0949_v1.md#finding) for C991 at their unchanged scopes.
I checked the tensor and pencil interfaces against [R950](Yin_R_A0950_v1.md#finding) and [R951](Yin_R_A0951_v1.md#finding), and the graph, inverse and expectation inputs against [R791](Yin_R_A0791_v1.md#finding), [R359](Yin_R_A0359_v1.md#rank-filtrations) and [R793](Yin_R_A0793_v1.md#finding).
I accept [JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses and star-regular generation and [FK86, Sections 1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) for the finite-trace affiliated operations and measure completeness at their recorded inspection depth.
I found no missing source input at these uses and did not re-audit the external proofs.

[C789](../../claims/Yin_C_A0789_v1.md#statement) and [R741](Yin_R_A0741_v1.md#finding) supply the comparison with bounded nilpotence and detection in the star-regular ring itself.
C995 obtains the projection in its rank closure, with no finite-stage conclusion.
This review makes no Task completion judgment and gives no integrality, denominator or division-closure conclusion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0995_v1.md#statement) | Both parts for arbitrary discrete groups, exact word and scalar list, reality, all powers, subgroup support, extremality and rational central projection. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0995_v1.md#argument) | Whole argument including (3), the real part test, both closures, iteration, class averages, padding and comparison over the rational ring. |
| [Finding](#finding) | [C994](../../claims/Yin_C_A0994_v1.md#decision-reviewed-weight-detection) | Closure passage, formula for two central cuts, scalar step and tensor iteration with the complex weights checked here. |
| [Finding](#finding) | [C991](../../claims/Yin_C_A0991_v1.md#decision-reviewed-tracial-interval) | Complex extremality and central generation, and the comparison operations checked over the rank closure over the rationals. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Matrix regularity, inverse estimate and projection limits. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) | Center and subgroup expectations characterized by trace pairing. |
| [Finding](#finding) | [C789](../../claims/Yin_C_A0789_v1.md#decision-reviewed-integral-detection) | Comparison only with the earlier bounded nilpotence and finite-stage statement. |
| [Finding](#finding) | [C992](../../claims/Yin_C_A0992_v1.md#decision-reviewed-tensor-eigenmodules) | Independent corner dimensions and summability of increments. |
| [Finding](#finding) | [C993](../../claims/Yin_C_A0993_v1.md#decision-reviewed-corner-pencil) | Rectangular pencil on every central cut with parameter-free projections. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular graphs and matrix relative inverses on affiliated columns. |
| [Finding](#finding) | [C977](../../claims/Yin_C_A0977_v1.md#equality-in-the-original-factor) | Rank completeness in finite trace. |
