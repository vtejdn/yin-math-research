---
author: Yin
---

# Division, determinant class and polynomial tests for graphs of groups

## Finding

At 2026-12-22T18:16 UTC I independently reviewed for Yin the entire [C1293 v1 candidate](../../claims/Yin_C_A1293_v1.md#decision-initial) registered at 2026-12-22T18:14 UTC.
I worked in a separate agent context and took no part in developing the argument.
For this initial review I received the candidate locator and the scope of the permitted inputs without proposer discussion, defenses or prior findings on this candidate.
I formed my findings from the statement, argument, applicable rules, mathematical dependencies and [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) before consulting the reviews of the supporting claims.

I find the argument valid for both individual conclusions and, under (2) over the two specified fields, the full comparison (4) and its uniform consequences.
The bounds retain the dependence on the traversal lengths.
This review makes no completion assessment for A0006.

### The two representations

In the first representation the diagonal expectation on each edge block retains exactly the two incidence blocks.
A centered edge step therefore crosses the edge and vanishes on the private inputs.
An alternating product with such a step can contribute to one base block only along a closed path of positive length.
At each immediate reversal the intervening centered vertex entry is within a single incidence.
The edge factors on either side preserve its zero subgroup expectation by the edge relation and bimodularity.
Continuing round a loop in the same orientation uses different incidences and imposes no reversal test.
Thus [the reduced path rule](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) gives precisely the required vanishing.
Neither this rule nor [the placement by matrix units](../../claims/Yin_C_A0983_v1.md#realizing-a-matrix-ring-as-a-coproduct) requires abelian or amenable edge groups.

For an infinite graph any alleged word identity involves finitely many relators, whose edges and vertices can be connected by finitely many paths in the fixed tree.
The finite graph test then applies, including for injectivity at the vertices.
Separate normality and subtraction of the subgroup expectations extend the centered tests to the von Neumann algebras.
This verifies the use of [C1287](../../claims/Yin_C_A1287_v1.md#algebras-on-the-inputs) beyond the hypotheses of its determinant estimate.

In the second representation conjugation by \(\operatorname{diag}(I,p_e^{-1}I)\) gives the terminal diagonal entry \(p_e^{-1}\phi_v(\iota_v(a))p_e=\phi_w(\iota_w(a))\).
The off-diagonal entries have forms \(a' p_e\) and \(p_e^{-1}b'\) with \(a',b'\) in the initial image algebra.
The vertex and edge maps separately preserve the common unit and summed trace by [right cosets](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Agreement on the base suffices even for tree edges with \(p_e\ne1\).

The individual incidence projections force the corner commutant to be block diagonal.
Within a block the imposed commutation acts entrywise.
Under (2) square summability kills all coefficients off \(A\), and the trace preserving subgroup expectation fixes the entry.
For the alternative hypothesis adjoining products and the empty product leaves the prescribed commutant unchanged.
All these operators have entries in \(kP\).
A finite orbit under \(\langle c\rangle\) is equivalent to commutation with some positive power of \(c\), verifying the example.
The trivial testing subgroup works for \(A=P\).

### Selection and elimination

Multiplying a reverse crossing equation by the forward unitary takes \(z-u_e^{-1}y\) to \(u_e z-y\).
This preserves its Gram matrix and gives the same convention in the second realization with \(p_e\).
In the vertex rows neighboring inputs are always at one vertex, including the endpoints at the base.
Thus the two Grams meet the freeness and individual factor requirements of C1292 with central base projection \(E_0\) of trace \(n-m\).
The input trace is \(n\), so the group case gives at most \(n(n+1)/2\) summands.
Their norms are at most one under (2), and their finite sum is bounded for the alternative hypothesis as well.
Since \(T=Z^*Z\), its kernel and the positive singular values of \(T^{1/2}\) give exactly (5), including the factor \(1/2\).

The unrotated path equations solve successively from the last vertex, giving \(g_0z_1=w x\).
There are \(2m\sum_\alpha s_\alpha\) auxiliary coordinates.
The pivot is unit triangular in evaluation order and the Schur complement includes the zero-length terms directly.
The ordinary logarithms of this pivot and both shears vanish by HS07, Proposition 2.24, with the inherited traces.
The positive singular distributions add on the resulting block diagonal matrix.
Each shear costs at most \(n\) times the logarithm of the maximum of one and its two norm bounds by C726 (4), even at logarithm \(-\infty\).
The finite inverse pivot expansion and absolute coefficient sums bound those norms by a computable polynomial in \(\max(1,\|z\|_\infty)\), proving (6).
With no traversals the pivot is empty and the incidence corner has trace zero.

By C513, part 1, the product with the locally indicable free group has the division property already without the extra logarithmic hypothesis.
Part 2 supplies determinant class when assumed on \(P\).
Hence (5) transfers integral nullity to the padded matrix, and (5)–(6) transfer finiteness.
Padding preserves the original rank and positive singular law.
In C1191 (7) the two matrices used to test a scalar expression remain over \(kG\) by conjugation stability and [the graph equations](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
Integral ranks force every nonzero scalar expression to have rank one, hence to be an [affiliated unit](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
This covers ordinary division expressions, and elimination over a division ring gives the converse.
Identity maps on the amalgamating subgroup in a tree of copies and identical embeddings at the two ends of each separate loop give the stated examples with transporter one.

### The finite list and source scope

For fixed lengths each traversal uses a transporter or its inverse, and each summand in \(F\) uses at most one extra label in one of the specified testing subgroups.
The zero and whole-corner choices need none.
The number of vertex labels is bounded by \(\sum_\alpha(s_\alpha+1)\).
One can number the label positions by occurrences and summands and use a common list across all the finitely many incidence patterns.
Unused positions can repeat allowed labels, and when there are no traversals no subgroup or transporter positions are needed.
The stack itself has integral polynomial coefficients in \(z\), even over \(\mathbb C\).

C1271 (1) applies to each such stack by integral ranks on the product.
The projection of a retained tuple subgroup to the free group is finitely generated with finite abelianization.
If nontrivial it would map onto \(\mathbb Z\) by [the free tree action criterion](../../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank), DW13 v3, Corollary 3.20.
Thus every generator of that tuple equals its projection to \(P\) in the product.
Deleting free letters throughout its test preserves the logarithm by subgroup inclusion.
For other pairs no equality is needed, since adding their projected losses can only increase the bound.
Taking the union of the polynomial sets increases the height, and the constant term there absorbs the fixed selection cost.
This verifies effectivity of the lists and bound without requiring an algorithm to select group elements.
For integer parameters a nonzero polynomial value has modulus at least one.
The fixed degree and coefficient sums give polynomial bounds on both these values and the test matrices' coefficient sums.
This yields the two asserted transfers, with the coefficient sum taken as specified when loop labels merge.

I found the source coverage sufficient at these uses.
I checked the cited interfaces and used [R1238](Yin_R_A1238_v1.md#finding), [R1243](Yin_R_A1243_v1.md#finding), [R677](Yin_R_A0677_v1.md#finding), [R456](Yin_R_A0456_v1.md#finding), [R1142](Yin_R_A1142_v1.md#finding) and [R1222](Yin_R_A1222_v1.md#finding) at their unchanged scopes.
I relied on the recorded external source checks, including [BBL21 (3.7)](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) for the bounded pair over the full base and [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) on finite tracial supports.
I did not re-audit the original source proofs or the full inductions behind C513 and C1271.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1293_v1.md#statement) | Both commutant hypotheses, division and determinant class, examples, (4), admissible labels and both integral consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1293_v1.md#argument) | Whole proof including both placements for arbitrary edge groups, (5)–(6), lengths, polynomial tests and projection to the ambient group. |
| [Finding](#finding) | [C1287](../../claims/Yin_C_A1287_v1.md#algebras-on-the-inputs) | Incidence algebras, free pair, loops and infinite graphs. |
| [Finding](#finding) | [C1287 equations](../../claims/Yin_C_A1287_v1.md#two-inputs-per-traversal) | Vertex and crossing coordinates, reversal and elimination without a chain. |
| [Finding](#finding) | [C1292](../../claims/Yin_C_A1292_v1.md#decision-reviewed-change-of-inputs) | Two realizations, group selection, length, equal nullity and logarithmic cost. |
| [Finding](#finding) | [C726](../../claims/Yin_C_A0726_v1.md#changes-of-metric) | Formula (4) for shears on a possibly singular square matrix. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded unit triangular matrices with summed trace. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#statement) | Parts 1 and 2 for the product with the free group. |
| [Finding](#finding) | [C1191](../../claims/Yin_C_A1191_v1.md#testing-scalar-expressions) | Formula (7) and the affiliated scalar rank criterion. |
| [Finding](#finding) | [C1271](../../claims/Yin_C_A1271_v1.md#statement) | Formula (1), computability and exact test conditions for both fields. |
