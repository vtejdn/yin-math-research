---
author: Yin
---
# Diagonal relations with arbitrary additional positions

## Finding

At 2026-12-22T17:47 UTC I completed an initial independent review for Yin of the entire [C1290 v1](../../claims/Yin_C_A1290_v1.md#statement) submitted at [2026-12-22T17:43 UTC](../../claims/Yin_C_A1290_v1.md#decision-initial).
I was a separate agent with no role in developing the proof.
I read the statement and argument, then checked the specified dependencies at their uses and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I received no development discussion, author defense or earlier review of this claim.
I find the proof complete at its stated hypotheses, including the conditional application, both module actions and the assertions on the integer line.
The result is conditional on the stated hypotheses and this review gives no verdict on completion of A0006.

### Orders and specialization

For the conditional application the unnormalized matrix trace in [C1193](../../claims/Yin_C_A1193_v1.md#when-the-bound-controls-determinants) matches the contract.
At bounded size and coefficient sum there are only finitely many templates up to naming the support, with bounded positive logarithmic moments.
Consequently the assumed failure gives a fixed template with unbounded negative moment.
The [rank loss argument](../../claims/Yin_C_A1193_v1.md#losing-rank-in-whole-units) gives an escaping subsequence with convergent markings and a positive integral loss.
All its paired subgroups and the required products lie in the same torsion-free family, including the limits since a word whose power is trivial there is itself trivial along the ultrafilter.
The tensor hypothesis holds by separate markings, so the scalar bound and rank integrality apply to each fixed product.

The [regular graph rank formula](../../claims/Yin_C_A1191_v1.md#testing-scalar-expressions) transfers integrality to regular expressions.
A nonzero scalar in the rank limit thus has full support along the ultrafilter.
The [border and pivot arguments](../../claims/Yin_C_A1239_v1.md#localization-and-first-tor) give the division quotient and local units for each product, and evaluation into the valuation ring in the loss case.
In the other case [C1191](../../claims/Yin_C_A1191_v1.md#two-alternatives) identifies the evaluations with the limit and the nonzero values have order zero.
This verifies strict positivity precisely on the radical, counting infinity.
If the radical vanished in the rank limit on \(P\), the evaluation would factor through the division quotient and preserve all polynomial ranks by elimination.
Thus a singleton has an attained finite positive order.

For mixed \(P,H\) the paired group is the graph of the projection of \(H\) to \(P\), and for \(H,G\) it is the graph of the other projection.
The pair \(P,G\) gives \(H\) by definition.
Equal entries recover that entry, so the minimum after duplication is exactly the original one even with independent choices in the other positions.
The same is true under ordinary extension by unused positions.
The product inequality then places the indicated ideals in the numerator and makes the radical act trivially on each layer, giving both actions in (1).

### The two mixed tests and the moving pair

I checked [the common scaling argument](../../claims/Yin_C_A1280_v1.md#evaluations-and-the-common-leading-scale) separately at each assignment.
The discrepancy between \(\log t_j\) and a section at \(\gamma\) is bounded along \(\omega\), giving a positive finite scalar multiplier in the limit.
[C1191](../../claims/Yin_C_A1191_v1.md#leading-coefficients) gives an invertible limit with integrable absolute logarithm at equality, and zero at strictly higher order.
[Joint convergence](../../claims/Yin_C_A1191_v1.md#taking-limits) applies to the scaled middle terms together with the unscaled outer terms, whose reductions use the marked copies because their denominators are invertible there.
Errors of vanishing rank remain so under scaling.

At \((U,K,G^C)\) the second sum in (3) vanishes exactly since its middle entries use only constant groups.
The first sum can involve the whole ultraproduct on \(U,G^C\).
Only the missing \(R\) position needs the standard copy of \(N\) to obtain (4).
For \(b=[b_j]\) bounded on \(U,G^C\) and \(d\) a fixed group word in \(N\), the projection omitting \(C\) takes
\[
 b\otimes d\longmapsto
 [({\rm id}\otimes\tau_{G^C})b_j]\otimes d .
\]
Indeed the trace pairing with every bounded sequence on \(U,K\) agrees before and after this replacement at each index.
The partial trace is contractive in operator norm and in trace \(L^2\), so the formula descends and extends by density on simple tensors.
The bounded transform of \(A_U\) already omits \(C\), hence is fixed by this projection and belongs to \(M(U)\bar\otimes N\).
Inverting the transform gives the required affiliated inclusion.
This does not require the separate scaled middle entries to omit \(C\).

At \((U,U,G^C)\) the first sum is the image of the entire first mixed sum under the normal inclusion keeping \(M(U\times G^C)\) and placing \(N\) in the second moving block.
Each scaled middle entry is unchanged under this inclusion, and the standard outer entries agree on every marked generator.
For the second sum the starting test is \((K,U,G^C)\), where the first sum vanishes.
The diagonal on these two blocks is symmetric, so the surviving value is the flipped \(A_U\).
The diagonal at equal assignments is induced by the actual group diagonal on \(U_j\).
Faithfulness of the [product inclusions](../../claims/Yin_C_A1279_v1.md#inclusions-and-a-repeated-diagonal) now gives (5) with no remaining positions.

Only \(Q'\) needs a marked homomorphism onto \(K\).
The projection supplies it, the mixed term equals \(\eta a_{Q'}\), and the leading limit is zero or has integrable positive logarithm.
Thus [C1279 (2)](../../claims/Yin_C_A1279_v1.md#a-shared-quotient) forces \(a_{Q'}=0\).
The paired subgroup preserves the singular law of \(a_{Q'}\) in \(A_Q\), so \(A_Q=0\).
The injective diagonal in (5) forces \(a_Q=0\), contradicting attainment.
This also covers \(Q'=Q\) and \(C=\varnothing\).

### Consequences and source scope

For a fixed pair the ideal in (2) maps to zero in (1), as does every other pair since its diagonal is supported off one of the two blocks.
A nonzero coefficient acts invertibly on the nonzero surviving class on either side.
On the line every relation, its coefficients and the error have a common finite stage, and equality holds at some further stage by the direct limit.
All defining matrices and division expressions are finite, and subgroup inclusion preserves invertibility in both directions by rank.
Together with order preservation this justifies the passage without injectivity of the localization maps.
Separated copies of a support attaining \(\gamma\) exclude every bounded interval length by (1).
At a minimum, products in the radical have order at least \(2\gamma>\gamma\), giving the asserted quotient of the conormal module.
A finite generating list up to translation would have to contain a finite order and would force its minimum on the entire radical.
Its conormal images would then contradict the interval obstruction.

For the projection in (4) I checked the undated 338-page Anantharaman–Popa draft, [§5.4 and Proposition 5.4.1, pp. 75–76](../../literature/pdf/AP18.pdf#page=81) and [Theorem 9.1.2 and Remark 9.1.3, p. 140](../../literature/pdf/AP18.pdf#page=146).
I accept the tracial ultraproduct and the identification of trace-preserving expectation with orthogonal projection on bounded inputs.
The algebras here have faithful normal tracial states and the inclusions are unital, with no factor assumption.
I checked the statements and projection argument without reauditing the foundational results.
The linked proof inputs also match the [graph equations](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails), [bounded transforms](../../claims/Yin_C_A1077_v1.md#coordinates-on-the-generators), [coordinate change estimate](../../claims/Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) and [linearization](../literature/Coh06/Yin_U002.md#coh06-u002) used in the cited arguments.
I found no unresolved source issue at these uses.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1290 statement](../../claims/Yin_C_A1290_v1.md#statement) | All product assumptions and the conditional application, (1), both actions in (2), and all three assertions on the line. |
| [Finding](#finding) | [C1290 argument](../../claims/Yin_C_A1290_v1.md#argument) | Whole proof, including (3)–(5) with arbitrary other positions, pairwise separation, the direct limit and both minimum arguments. |
| [Finding](#finding) | [C1280](../../claims/Yin_C_A1280_v1.md#evaluations-and-the-common-leading-scale) | Extension of the tests and scaling to every finite assignment. |
| [Finding](#finding) | [C1191](../../claims/Yin_C_A1191_v1.md#leading-coefficients) | Rank alternatives, valuations, reduction and joint affiliated limits at a common order. |
| [Finding](#finding) | [C1193](../../claims/Yin_C_A1193_v1.md#when-the-bound-controls-determinants) | Application to the tensor-stable family of torsion-free marked groups. |
| [Finding](#finding) | [C1239](../../claims/Yin_C_A1239_v1.md#localization-and-first-tor) | Border inversion, division quotient and evaluation in the valuation ring. |
| [Finding](#finding) | [C1279](../../claims/Yin_C_A1279_v1.md#decision-reviewed-shared-quotient) | Normal inclusions, placements on moving positions and the implication (2) for the marked quotient of the paired subgroup. |
| [Finding](#finding) | [AP18 §9.1](../../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2 and Remark 9.1.3 for bounded elements in the trace square closure after projection in (4). |
