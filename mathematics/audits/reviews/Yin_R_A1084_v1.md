---
author: Yin
---

# Independent review of optimal projections and coset support for quasi-regular twists

## Finding

At 2026-12-21T18:14 UTC I found that the [argument of C1131 v1](../../claims/Yin_C_A1131_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1131_v1.md#statement) for Yin at working file Git blob `d8dc2481664883e0863a13d196ef5a2732a1782e`.
I worked in a separate agent context and took no part in development or repair.
I received the objective, fixed input and scope without development dialogue, author defenses or prior verdicts.
I formed my findings from the proof and its mathematical inputs before consulting assessment outcomes and earlier project reviews.
This finding concerns the Claim alone.
In particular, the tensor and compression obstructions leave the general subgroup support question open.

### Column comparison and the converse

For a rectangular operator \(D\) the traces of \(D^*D\) and \(DD^*\) sum the same squared entry norms in \(L^2(M)\), also for arbitrary index sets.
Polar decomposition therefore compares the two supports without subtracting infinite dimensions.
The unitary of C1102 acts separately on each group coordinate, giving the normal twist in any representation dimension.
Compressing the twist to the distinguished coset retains exactly the group elements in the subgroup, proving (10).

For (1) the decreasing limit of the largest cuts as prices increase to \(u\) dominates every optimizer there.
It is itself optimal by monotone continuity and the uniform bound on the slopes in the fixed matrix size.
This gives left continuity, with the opposite limit giving the smallest cut.
Complementation exchanges the two extremes at complementary prices, so the exceptional set in the stated identity is at most countable.
The invertible shear in (12) and its inverse preserve the input and take trial ranges over \(E\) to trial ranges over \(E\) by matrix regularity.
They preserve both dimensions in (1), forcing invariance of the largest cut, which splits by the two signs.

Translation of a single inserted row by \(g\) multiplies its coefficient by \(g\), explaining the factor \(g^{-1}\) and the finite row assertion.
In (13), \(\Phi(p)Y\) kills an input \(\xi\) precisely when \(B\xi\) belongs to the direct sum of the block kernels defining \(r\).
For a subgroup projection \(e\), faithfulness identifies the vanishing of the compressed Gram form with \(pA_j e=0\).
Thus the cut of \(r_j\) is still a subgroup projection by the assumed support property and maps into \((1-p)_u\) by (12).
C1123 (2) applies to the projection \(1-p\) since \(E_G\) is stable under every finite-dimensional unitary twist.
This proves (14) with the correct order, including when either type of summand is absent.
The intersection bound (11) for \(\operatorname{lp}(B)\) then bounds the lost dimension from above, giving (3) after reversing the price.
The uniform rank bound for \(L-L'\) controls both sides in a rank limit.

For (4) the intersection term with \(L\) is supermodular even after reversing order by complementation.
For increasing trials the intersections decrease inside \(L\), where the trace is finite.
For decreasing trials the possible drop in \(u_L\) at the limit can only raise the objective.
These two facts suffice for the tail joins with summable losses and for attaining both extreme optima on either trial lattice.
Comparing a meet at the smaller price and a join at the larger forces nesting.
The intervals between extreme traces at different prices are disjoint, and the bound \(n\) on slopes makes the one-sided limits optimal even at ties.
The integral comparison gives equal maxima, hence unique optimizers over \(E\) off the exceptional set, and rank closedness gives both extremes at every real price.

For a single insertion, \(s(\mathbb E_H p)\) is the least subgroup cover of \(p\) by faithfulness.
It preserves the rank cost and strictly raises the objective at positive prices unless it equals \(p\).
Complementing the cover gives the asserted objective with constant \(tn-\mathrm t(P)\).
C725 (6) interchanges the complete lattices over \(E_G\) and \(M_H\) with their actual intersection as common lattice.
By C1126 equality of values for every subgroup input recovers the largest cuts even at ties.
This direction requires neither a field hypothesis nor identification of \(E_G\cap L^0(M_H)\) with \(E_H\).

### Intertwiners and the norm limit

The graph has \(bn\) input coordinates and its column belongs to (2) after adjoining the finite identity block.
After projection by \(\Psi(1-p)\) the graph column has kernel inside \(\Phi_W(p)\) of dimension \(b\mathrm t(p)-h(p)\), giving the stated defect formula.
The linear trace term averages exactly by (11).
The two nonnegative defects detect the two off-diagonal blocks, and taking adjoints gives the other equation for a matrix projection.
For each fixed equation the full measure set of valid prices approaches every interior price from below.
Normality and left continuity give (5) there without intersecting uncountably many full measure sets.

In the example for \(H=1\) the Gram form is scalar, and each row of the isometry is a scalar times a group unitary.
The omitted squared coefficients control the norm of the tail, so normalization of finite truncations gives the claimed norm approximation.
The compressed Gram scalar vanishes precisely when \(pa=0\), and otherwise the cost is one.
This proves uniqueness at \(1-a\) throughout \(0<t<1\).
For \(\mathbb Z\) each nonzero rational function of the circle coordinate has full support, giving a rank-discrete field with no semicircle projection.
The trivial subgroup still has support since every projection over \(\mathbb C\) uniquely maximizes its own intersection objective.

### Tensor substitutions

Undoing the twist in (15) makes the remaining labels \(h^{-1}x_j\).
Independence of at most \(m\) block columns forces each nonzero component to have at least \(m\) other positions at \(o\).
For a fixed nonzero family member, every point of its support therefore selects a label occurring at least \(m\) times.
The label \(tH\) selects the right coset \(Ht^{-1}\), giving the necessary bound also for blocks.

At \(k_0=1+md\) the distinct labels recover each ordered partition uniquely, and its coefficient is nonzero by the scalar minor hypothesis.
The finite family in (16) is square summable.
For fixed \(h\) in the support exactly one translated label equals \(o\).
Among the \(m+1\) positions in \(D\) the sign of the term with distinguished position \(i_b\) changes by \((-1)^{(j-1)m+b-1}\) on sorting.
All other blocks agree, leaving precisely the alternating maximal minors of \(C_D\), whose column sum with these signs vanishes by repeated-row expansion.
Fixing extra labels before twisting gives the same restriction on all active terms.
This proves scalar sufficiency, with no general block sufficiency inferred.

Under \(2m>k-1\) the majority set and each translate by an element outside \(H\) are disjoint.
On the majority set the compression equals the subgroup twist of \(\mathbb E_H(P)\).
Its eigenspace at one is the range of the twist of \(P_-\), since \(1-\mathbb E_H(P)=\mathbb E_H(1-P)\).
On each exact set of distinguished positions \(J\), the common range for all \(i\in J\) has trace \(\mathrm t(P_-)\) per tuple.
The block map there has scalar nullity \(\ell(|J|-m)\), giving (7a) by orthogonal summation.
This includes the empty sum for \(m=k\), the single tuple for \(m=k-1\), and zero contribution from a zero \(P_-\) even for infinite multiplicities.

The free group row has dense range because its adjoint kernel would require a square summable vector constant along infinite \(a\)-orbits.
Its kernel has trace one and projection over \(R_G\) by matrix regularity.
Finite right coset support would give a finite flow on the free Cayley tree in each second coordinate.
A leaf contradicts conservation for a nonzero such flow, so even the single row with injective blocks has zero substitution kernel.

### Finite compressions

The intersection \(Q\wedge Q'\) leaves equal residual traces \(b_s\).
Its contribution cancels on each fiber, bounding the total positive drop by the residual trace of \(Q\).
A simple path to arbitrarily small weight uses each directed pair at most once, giving (8).
Negating the criterion of C411 gives the uniform bound on finite sets with a factor of two from symmetric difference.
Positive superlevel sets are finite, and integrating their one-sided differences gives (9) by (17).
For \(P=1\) the diagonal orbit retains the same point projection at every power, while tuples with one exceptional coordinate already give infinite trace above each indicated level on the whole space.

### Evidence and limits

I checked the cited passages and the corresponding scope of [R359](Yin_R_A0359_v1.md#rank-filtrations), [R363](Yin_R_A0363_v1.md#crossed-product-filtrations), [R676](Yin_R_A0676_v1.md#finding), [R1079](Yin_R_A1079_v1.md#finding) and [R1076](Yin_R_A1076_v1.md#finding) for the lattice, support and finite twist inputs.
For the conjugation, finite tensor argument, graph device and action convention I checked the relevant passages with [R1060](Yin_R_A1060_v1.md#finding), [R1074](Yin_R_A1074_v1.md#finding), [R1079](Yin_R_A1079_v1.md#finding) and [R353](Yin_R_A0353_v1.md#amenable-actions).
C1131 tests the scope of the argument of C1120 without applying its finite-dimensional concentration estimate to infinite orbits or assuming a division ring.
I found the source coverage adequate, including [JZ19, Sections 3–4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for matrix regularity and the [Fourier identification in Luc22](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) at \(d=1\) with Haar probability.
I reused the recorded source inspections without a new audit of the originals.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1131 proposal](../../claims/Yin_C_A1131_v1.md#decision-initial) | Fixed proposal and selected inputs at the specified blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1131_v1.md#statement) | All three equivalent tests, intertwining, entrywise failure, scalar threshold, block necessity, majority dimension, free group example and compression bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1131_v1.md#argument) | Whole argument through (17), including rank limits, both extreme optimizers, the norm example, signed minors and arbitrary multiplicities. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Matrix regularity, rank closure, complete trial lattices, extrema and their one-sided limits for (1). |
| [Finding](#finding) | [C421](../../claims/Yin_C_A0421_v1.md#decision-reviewed-crossed-product-filtrations) | Tracial comparison (6) for the two integrals in (11). |
| [Finding](#finding) | [C725](../../claims/Yin_C_A0725_v1.md#decision-reviewed-changes-of-field) | Symmetric interchange (6) for complete sublattices without field assumptions. |
| [Finding](#finding) | [C1126](../../claims/Yin_C_A1126_v1.md#decision-reviewed-graph-coefficients) | Equivalence of support and common-lattice equality of maxima at all prices. |
| [Finding](#finding) | [C1123](../../claims/Yin_C_A1123_v1.md#decision-reviewed-conditioning-twists) | Stability of the rank closure and (2) for the finite-dimensional twist of a projection. |
| [Finding](#finding) | [C1102](../../claims/Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Conjugation on group coordinates and its direct use for arbitrary representation spaces. |
| [Finding](#finding) | [C1120](../../claims/Yin_C_A1120_v1.md#decision-reviewed-twist-descent) | Finite tensor copies, positive substitution kernel and normalized concentration compared with (6)–(9). |
| [Finding](#finding) | [C1127](../../claims/Yin_C_A1127_v1.md#decision-reviewed-subgroup-tests) | Graph defect calculation for (5), without the integral penalty argument. |
| [Finding](#finding) | [C411](../../claims/Yin_C_A0411_v1.md#decision-reviewed-amenable-actions) | Finite set definition of amenability and its negation in (9). |
