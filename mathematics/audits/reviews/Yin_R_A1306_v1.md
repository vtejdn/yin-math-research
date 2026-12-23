---
author: Yin
---

# Uniform logarithmic bounds for matrices on products of trees

## Finding

At 2026-12-23T02:36 UTC I independently reviewed for Yin the entire [statement](../../claims/Yin_C_A1351_v1.md#statement) and [argument](../../claims/Yin_C_A1351_v1.md#argument) of [C1351 v1 registered at 2026-12-23T02:32 UTC](../../claims/Yin_C_A1351_v1.md#decision-initial).
I worked in a separate agent context and took no part in proof development.
I received the fixed claim, the applicable rules and the assignment scope, then examined the mathematical inputs and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
I formed my findings before consulting the separate review records for the dependencies.
I received no previous finding on this claim, proposer discussion or defense.

The proof establishes (2) and (3) and both consequences under the stated hypotheses.
I found no unresolved mathematical step.
The constants can depend on the displacement bound, number of factors, stabilizer index bound, shape and number of terms.
This finding gives no effective constants or assessment of Task completion.

### Reductions and group hypotheses

The permutation kernel acts on the two colors of each tree, so the joint kernel has index \(q\le l!2^l\) in the original group.
Intersection with a subgroup preserves local indicability and cannot increase the relative index.
In the left coset decomposition \(g r_c=r_f h\), the action on the subgroup coordinates is by \(h\) and its displacement test is the original test after applying \(r_f^{-1}\).
Each diagonal spectral trace at a coset representative equals that at the identity by right translation.
Summing gives the factor \(q\), also for singular rectangles.
The term count grows by the same factor.

In a component with \(v\) terms, transport along a spanning tree accumulates error at most \(vD\) in either direction.
The two endpoint errors and the term error give \((2v+1)D\) after the diagonal unitary changes.
Disjoint components add their positive singular measures, including zero contribution from isolated coordinates.
These reductions involve finitely many shapes and placements.
Upon repeating or restricting the variables, identically zero tests disappear and coinciding tests cost at most their finite multiplicity.
At zero trees C1271 (2) applies with index bound \(d\), one letter and one scalar per term.
Taking \(|f|^2\) preserves the vanishing test and doubles the absolute logarithm off zero.

For actions preserving factors without inversions, C399 v3 with trivial kernel gives integral ranks for the locally indicable subgroups.
By C399 v4 (4) the tuple stabilizers lie in the hierarchy with denominators dividing \(d!\).
The induction in C1347 v2 uses this same multiple at each first-tree vertex and then for the graph by C399 v4 (2).
It gives individual determinant class before the uniform argument.

In the bounded part of each tree ultraproduct a finite geodesic lifts coordinate by coordinate on a set in \(\omega\).
A cycle or an inverted edge would also lift by finitely many tests.
An element fixing a tuple at bounded distance from the given sequence moves that sequence by at most twice this distance.
Thus the stabilizer is the entire ultraproduct of the corresponding stabilizers.
More than \(d\) distinct cosets would be witnessed simultaneously at the sites.
A nontrivial generating tuple with finite abelianization would likewise give a finite list of relations of full exponent rank, ruling out every nonzero homomorphism to the integers at those sites.
This verifies the same stabilizer condition for every choice of point sequence.

The fold on the amalgam is faithful on each conjugate of a copy.
Its kernel acts freely without inversions on the tree of copies and so do its subgroups.
A nontrivial finitely generated subgroup over a locally indicable subgroup either lies in this free kernel or has a nontrivial finitely generated image mapping onto the integers.
Surjectivity of the fold preserves the index in the tuple stabilizer.
This argument includes the case \(H=J\), available at a vertex with no used edges.

### Uniformity for the moving trials

Failure at a fixed placement supplies finite \(M_j>jH_{\mathcal B_j}\) by individual determinant class.
Thus \(L\) contains bounded sequences, is convex and additive, and excludes \(M\).
For a nonzero quotient of Gaussian integer polynomial values both squared moduli are eventually listed and nonzero on a set in \(\omega\).
Their absolute logarithms divided by \(M_j\) tend to zero there.
This verifies C1349 (1) on the countable conjugation-stable field and permits a single choice of \(E,\iota\) throughout.

For a first-tree vertex, the tuple stabilizers of its action on the remaining factors are precisely the original stabilizers with that vertex fixed.
The preceding group checks give a common denominator for the sites of the folded action and give C399 v4 (3) for \(K_H(x)\le K_\Omega(x)\) by conclusion 3.
Only the bounded displacement subgroup needs this intersection property.
For each fixed finite word matrix on its labels, one set in \(\omega\) bounds all displacements, also for inverse letters.
The bound may depend on the list and the words.
Induction on the remaining factors therefore gives C1349 (2) uniformly in all scalar values on that set.
Substitution of the fixed integer polynomials preserves integrality in real coordinates and increases the logarithmic norm term by at most a fixed factor including the constant term.
This supplies both hypotheses of C1350 for arbitrary point lists without invoking the desired result at the current number of factors.

### Paths, metrics and logarithms

A lifted spanning tree can be translated to contain \(o\).
Each geodesic step after undoing its prefix is obtained from the chosen outgoing edge by a stabilizer element.
The endpoint gives the final stabilizer element since both representatives send \(o\) to \(go\).
At most \(u\lfloor D\rfloor\) traversals give finitely many incidence patterns up to relabeling, even for infinite quotient graphs.

In a vertex equation for \(y_i\), the identity and the suffix preceded by \(a_i\) give exactly the same point in the remaining factors.
In the original output row the discrepancy is at most \(D\) since the full label sends \(p\) to \(gp\).
This also tests the length-zero terms.
All scalar factors belong to \(E\).
In a forward crossing the difference is \(z_i'-u_e y_i\).
In a reverse crossing the rotated difference is \(u_e z_i'-y_i\).
In both cases the two inputs after transport have equal points, so the two scalar entries are allowed over the edge.

The terminal edge subgroup is \(u_e^{-1}H_v u_e\) when the initial edge image is \(H_v\).
Conjugating by \(u_e\) and moving the points by \(u_e\) identifies the allowed labels, regular operations and compressed trace logarithms.
The edge trials of C1350 depend only on that subgroup action, its list and the common scalars.
Thus the two vertex applications can use different ambient groups.
The full metric splits into private and individual incidence blocks.
Signs and diagonal sums on exactly these blocks give the largest optimizers by C1344, including ties.
C1350 identifies each incidence optimizer with the edge optimizer, and the transported pair gives the edge flag by the same direct sum argument.
Couplings inside an incidence remain intact even for points in different classes.
The private contribution to the second logarithmic difference is zero.

The Gram matrices retain the placement of C1287.
Centered edge entries cross between separate incidences, and an immediate reversal forces a centered vertex entry over the intervening edge subgroup.
The reduced path rule gives freeness over the full base, also for loops.
Only a finite path is involved in each such test.
The two Grams are bounded at each site.
For \(s>0\) the resolvent expectation is bounded below by \((\|T\|+s)^{-1}I\), so the interior subordination identity gives the shifts of C1345 v2 by norm passage to the negative axis.
Their sum is \(C+sI\), and increasing both to \(C\) costs at most \(\mathrm t(C^{-1}(C-sI))\), bounded by the fixed input size.
This error disappears in the quotient, as does \(\log(1+\|T\|)\) by the scalar bounds and fixed sizes.

C1350 supplies the kernel trials, addition costs and measurement logarithms for the rectangular vertex and transported edge rows.
Refine the finitely many flags simultaneously and choose ordered representatives for the endpoints.
On each interval the sum of the two restricted ranks dominates the stacked rank, which is at least the trial dimension minus \(\nu_j\).
Multiplying by the actual interval lengths and summing gives the lower contribution \(-\nu_j(-\log s_j)\) before taking classes.
If the total length has zero class, the same term has zero class by bounded nullity.
This verifies the sign and the treatment of varying kernels in (5) of C1345 v2.

Removing the kernel term leaves the integral of \(\log(t+s_j)\) against the spectral measure of \(T_j\) on \((0,\infty)\).
Its upper bound has zero class and it decreases to \(2\mathcal P(Z_j)\) at each site.
The estimate holds for every sequence of regularizations, so individual finiteness allows approximation within one without a uniform convergence assumption.
Undoing the row unitaries leaves a unit triangular auxiliary pivot with Schur complement \(B_j\).
After zero padding, the pivot and eliminating shears have ordinary logarithm zero, and their inverses have the positive parts of their log norms in \(L\) by finite evaluation.
The singular correction in C726 (4) is bounded by the fixed input size times the corresponding log norm bound.
Thus \([\mathcal P(B_j)]=0\), contradicting \([-M_j]\ne0\).

### Consequences and source coverage

For (3) one uses the collected support.
The nonzero tests have integer modulus at least one, and their polynomial growth gives the logarithmic cost, with the zero matrix handled separately.
In the graph case successive lifts of a based loop cost at most one per traversal, with no displacement cost for the intervening stabilizer elements.
For the original actions a common rank denominator is \(d!(l!2^l)!\) by finite-index restriction.
At a fixed placement all group letters are unitary and word identity tests give joint star moments of the algebraic ultraproduct.
The bound holds for every parameter tuple with the same list and constant.
C1348 therefore gives simultaneous algebraic sublevels and its exact equality on a set in \(\omega\) for each moving tuple and allowed embedding.

I found the source evidence adequate for these uses.
I checked Diekert and Weiß, arXiv v3, pp. 25–31, in particular the coset and incidence conventions, Lemma 3.17, Theorem 3.19 and Corollary 3.20.
I accept these statements for actions without inversions and used the retained Luc22, BBL21 and HS07 source checks at the scopes below.
I did not re-audit the original source proofs.
For the unchanged supporting results I checked the relevant bindings and relied on [R341 v3](Yin_R_A0341_v3.md#whole-finding), [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations), [R1222](Yin_R_A1222_v1.md#finding), [R1297](Yin_R_A1297_v1.md#finding), [R1299](Yin_R_A1299_v1.md#finding), [R1302](Yin_R_A1302_v1.md#finding), [R1303](Yin_R_A1303_v1.md#finding), [R1304](Yin_R_A1304_v1.md#finding) and [R1305](Yin_R_A1305_v1.md#finding).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A1351_v1.md#decision-initial) | Dated open revision and input selection. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1351_v1.md#statement) | All parameters, hypotheses, (2)–(3), graphs and moving ranks. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1351_v1.md#argument) | Whole proof including both reductions, ultraproducts, copies, uniform induction, point assignments, matched flags, elimination and consequences. |
| [Finding](#finding) | [C1350](../../claims/Yin_C_A1350_v1.md#statement) | Entry spaces, measurements, direct sums and agreement over each incidence. |
| [Finding](#finding) | [C1349](../../claims/Yin_C_A1349_v1.md#scalar-field) | Scalar field and common isomorphism at the chosen error scale. |
| [Finding](#finding) | [C1349 ring](../../claims/Yin_C_A1349_v1.md#group-and-ring) | Polynomial bound for every word matrix and the subgroup rings used by C1350. |
| [Finding](#finding) | [C1348](../../claims/Yin_C_A1348_v1.md#statement) | Rank sublevels and (3) with the common denominator. |
| [Finding](#finding) | [C1347 v2](../../claims/Yin_C_A1347_v2.md#products-of-trees) | Induction with the unchanged common multiple and individual determinant class. |
| [Finding](#finding) | [C1345 v2](../../claims/Yin_C_A1345_v2.md#argument) | Equations (2)–(5) and elimination with the new trial lattices verified here. |
| [Finding](#finding) | [C1344](../../claims/Yin_C_A1344_v1.md#a-finite-flag-and-a-measurement) | Finite sums, signs, direct sums and the two logarithmic estimates. |
| [Finding](#finding) | [C1271](../../claims/Yin_C_A1271_v1.md#statement) | Bound (2) for complex scalar parameters at zero factors. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#statement) | Hierarchy, graph and finite-index rank groups, and (3) for all subgroups by conclusion 3. |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) | Tree presentation, stabilizers and free actions. |
| [Finding](#finding) | [C399 v3 conclusion 1](../../claims/Yin_C_A0399_v3.md#conclusions) | Locally indicable quotient with trivial kernel. |
| [Finding](#finding) | [Diekert and Weiß](../../literature/pdf/DW13--arxiv-v3.pdf#page=25) | Pages 25–31 on paths, quotient presentations, lifts and free actions. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusions and spectral calculus. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Finite-index change of trace for the singular law. |
| [Finding](#finding) | [C1287](../../claims/Yin_C_A1287_v1.md#algebras-on-the-inputs) | Placement of incidence blocks and freeness. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) | Reduced path rule with separate ends of loops. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Negative axis limit and trace derivative for the shifts. |
| [Finding](#finding) | [C1287 shifts](../../claims/Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) | Equation (3) for the full base algebra. |
| [Finding](#finding) | [BBL21](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Interior identity (3.7) for bounded free Grams. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded unit triangular operators. |
| [Finding](#finding) | [C726](../../claims/Yin_C_A0726_v1.md#changes-of-metric) | Formula (4) for singular matrices under left and right elimination. |
