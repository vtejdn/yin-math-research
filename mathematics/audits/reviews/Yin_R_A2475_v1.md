---
author: Yin
---

# Rank distance from scalar models in a tracial limit

## Finding

At 2026-12-30T01:16 UTC I independently checked the full statement and argument of [C2502 v1 through its initial decision](../../claims/Yin_C_A2502_v1.md#decision-initial), Git blob `e3cb982ceeba3c8a80194170be213828c1a7e904`.
I was an isolated reviewing agent with no role in developing the proof.
I read the proposal, then its fixed inputs and relevant supporting passages, consulting the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I received no development discussion, defense or earlier review of this proposal.
The argument proves the stated bound and conditional consequences.

The normalized volume bound persists under the finite augmentation, so C2499 gives the separate ranks along every convergent subsequence and a single dominating mixed rank for all the tests.
The constant group tuple needs no countability assumption since each regular expression uses finitely many entries.
Flattening the second factor and dividing by \(h\) preserves the tensor formula, and the two ranks give \(1\otimes p\) the same positive mass \(r(p)\).
The normalized restriction therefore has the same comparison properties on the corner, which is rank closed and stable under matrix relative inverses.
The commutative comparison applies there.
For a representation with regular trace the product trace gives the regular law on \(G\times H\), and the tensor formula gives agreement on the normal subgroup \(G\).
C2497 applies with quotient \(H\in\mathcal R\) and finite product denominator.
C2499 then permits simultaneous regular and rank closure.
Restrictions and directed unions require only the entries of a single matrix.
For direct sums and internal matrix units the two rectangular changes of coordinates factor the original matrix through its blocks and back, preserving each rank with the original corner weights.

In a finite set of normalizing loops a reversal has zero intervening coefficient under the centering rule for the whole vertex.
Otherwise moving coefficients past the letters leaves a nonempty reduced word, to which the trace hypothesis applies.
In the star graph any nonzero reduced closed path of positive length has centered excursions to successively distinct leaves, since an immediate return through the center would have a zero coefficient.
Freeness over \(W^*(D)\) gives the required vanishing, also for a path based at a leaf by cycling its exterior coefficients together and splitting off their expectation.
Tensoring the expectations with the identity preserves this test first on centered finite sums and then by separate normality.
Thus C839 identifies the spatial law, and C987 allows the affiliated first factor in the coefficient rings.
The pulled-back rank has the specified vertex ranks and lies between the reduced and greatest ranks, regardless of additional relations in the image.

For each leaf, every analytic edge projection \(P\) commutes with the amplified \(p_j\) because \(W^*(D)\) is commutative.
The symmetries \(1-2p_j\) act by order automorphisms preserving the objective, so they fix its largest optimizer even at a level of nonuniqueness.
On each class, taking any \(p_j\) as first matrix unit identifies the leaf block with matrices over \(E_G\otimes p_j D\).
The Moore–Penrose equations transport through this identification and compression is rank continuous.
Hence each diagonal block of the optimizer lies in the corresponding closed regular corner and extends by zero into \(E_0\).
The optimizer is an edge trial and dominates every optimal edge trial, giving equality at all \(0<t<1\).
The central and loop incidences have identical trial rings after transport, as does the auxiliary identity edge in matrix linearization.
Consequently C987 (3) gives equality on the whole presentation and thus on its image.

Either linear cost criterion gives the volume bound in (1) in the distinct fixed-label setting of C2496.
Scaling by \(1/q_l\) preserves rank, so its chain estimate bounds the ultralimit gap below by \((a-\alpha-\alpha/j)_+\) for every fixed \(j\).
Amplification repeats each chain \(h\) times before normalization.
Adding the complementary scalar corner when necessary puts the identity in the comparison algebra, so the gap at \(z\) vanishes.
The chain difference is a direct sum of \(j\) copies of the diagonal perturbation, and each rank changes by at most \(j\sum_i r(A_i)r(y_i-z_i)\).
This gives the factor \(2j\) in (2), strict positivity for \(j>\alpha/(a-\alpha)\) and the displayed special case at \(j=1\).

A strict violation with only torsion-free group inputs forces some product to have no finite common denominator, hence a nonintegral rank and a nonintegral nullity.
For quotients in \(\mathcal Q^+\), C399 v3 transfers integrality from \(G\) to each product, giving the asserted contrapositive.
C1114 then supplies the conditional torsion-free matrix, whose tail has divergent logarithmic integral for the summed trace.
This review establishes no such violation and does not resolve A0006.

The fixed project inputs cover the substantive uses identified here.
I checked their applicability at the scopes below, without a new audit of their full proofs or original literature.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2502_v1.md#statement) | All hypotheses, auxiliary variables, generated algebras, matrix amplifications, bound and conditional torsion-free assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2502_v1.md#argument) | Whole proof including both tracial graphs, descent of leaf optimizers, the chain perturbation and both implications. |
| [Finding](#finding) | [C2499](../../claims/Yin_C_A2499_v1.md#decision-reviewed-mixed-rank-limits) | Integral subsequences, ultralimit prescription, rectangular product ranks, spatial domination, commutative comparison and closure. |
| [Finding](#finding) | [C2497](../../claims/Yin_C_A2497_v1.md#decision-reviewed-relative-maximality) | Relative maximality with kernel \(G\), quotient \(H\) and finite product denominator. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced closed paths, tracial realization and passage to the represented law. |
| [Finding](#finding) | [C984](../../claims/Yin_C_A0984_v1.md#decision-reviewed-conditional-refinement) | Largest level maximizers for the projection input and nested coefficient rings. |
| [Finding](#finding) | [C987](../../claims/Yin_C_A0987_v1.md#decision-reviewed-incidence-defect) | Greatest and reduced graph ranks, zero incidence loss and linearization for arbitrary matrices. |
| [Finding](#finding) | [C2496](../../claims/Yin_C_A2496_v1.md#decision-reviewed-positive-mass) | Both fixed-label costs and the fixed-length chain rank gap for affiliated limits. |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Quotient classes and conclusion 1 for torsion-free direct products. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Conditional positive injective integral matrix and divergent logarithmic moment on a finitely generated torsion-free group. |
