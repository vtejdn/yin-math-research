---
author: Yin
---

# Review of the width and matching obstructions for overlapping rectangles

## Rectangles

At 2026-12-13T06:34 UTC a separate agent for Yin reviewed the complete finite argument selected by [the rectangles decision](../../claims/Yin_C_A0442_v1.md#decision-rectangles) of 2026-12-13T06:24 UTC.
The reviewer had no part in developing the argument.
The reviewer received the fixed claim and the requested scope, checked the relevant Task contracts and formed initial findings before consulting the source units and original passages below.
No development discussion, draft or earlier project verdict on this argument was used.

**The stated bounds and exclusions hold under their specified hypotheses.**
They obstruct the particular test \(\lfloor S\rfloor<\operatorname{rk}_G X\le S\) with nonintegral \(S\).
An integer upper bound below \(S\) does not imply integrality of the rank below that bound.

### Regular rank and support

For these bounded convolution matrices, polar decomposition equates the traces of the initial and final support projections, with the ordinary matrix trace on each side.
The range inclusion for a product and the corresponding inclusion for its adjoint bound its rank by each factor's rank and hence by the intermediate dimension.
Factoring a sum through the direct sum of its summands now gives subadditivity.
In (1)–(3) the block products have sizes \(k\) by \(k\) through \(d_B\) coordinates.
Only terms at a common cell are combined and their group labels coincide there.
The output rank of this amplification is exactly \(k\operatorname{rk}_G X\).
The projection example presupposes a simultaneous assignment, with orthogonality required locally at a cell.
The rank inequality at each cell gives \(r_{ij}\ge1\) for general (2), whereas taking traces in the projection case gives equality.

For \(D>\|X\|^2\) the functions \(1-(1-t/D)^l\) increase on the spectrum of \(X^*X\) to the indicator of \(t>0\) as \(l\) increases.
Normality of the trace gives the required limit, including a possible atom at zero.
One can take an integer \(D>|E|^2\) by the triangle inequality for the individual cell operators.
Each trace then uses only finite products and their identity coefficients, conditional on determining these equalities in the group.
Together with (3), a strict lower certificate would force \(|J|-\operatorname{rk}_G X\) to be nonintegral in [A0001](../../tasks/Yin_T_A0001_v1.md#contract).
The calculation produces neither a scalar zero product for [A0002](../../tasks/Yin_T_A0002_v1.md#contract) nor the division-closure and commutator conclusions required in [A0003](../../tasks/Yin_T_A0003_v3.md#contract).

For any set of rows the two output pieces cost at most the number of neighboring inputs and the number of complementary rows respectively.
The maximum deficiency \(c\) is nonnegative by the empty set.
Adding \(c\) universal columns meets Hall's inequality for every nonempty row subset, and a subset attaining the deficiency forces at least \(c\) unmatched rows in the original graph.
This proves the support bound even with isolated indices.

### The quadratic estimate

For (4)–(7) the attainable lengths form a compact interval.
The lower endpoint after adding \(a\) is the maximum of \(0,2m-s-a,a-s\), which gives the asserted induction including one summand and exact cancellation.
The squared norm expansion counts ordered pairs, has zero diagonal after subtraction and uses the same nonnegative coefficients for both graph estimates.
Moving mass between nonadjacent positive coordinates leaves an affine objective because their shared term and both squares vanish.
An endpoint preserves or increases the value while shrinking support.
In a remaining clique fix two blocks meeting in column \(j\).
A third avoiding \(j\) would meet them at two distinct columns by the four-cycle exclusion, producing a six-cycle.
Hence every pair contributes at just \(j\), where the squared norm bounds the objective by the squared total mass.
Zero support and singletons give zero, and transposition gives the column bound.

Passing to the matched square retains every incidence at each surviving cell, even if indexed blocks become equal there.
All nonempty intersections remain products and the discarded weight is nonnegative.
For (8), Cauchy–Schwarz pairs \(\sqrt{p_B b_B}\) with \(\sqrt{p_B/a_B}\).
The first sum of squares times \(x_i\) is precisely the row marginal by rectangularity.
Summing the second with weights \(x_i\) over all rows gives the retained weight.
The transposed estimate uses reciprocal factors.
Adding gives twice the upper bound, while the two coefficients for each ordered pair have product \(x_i^2y_j^2\).
Their arithmetic mean therefore gives (9) with no extra factor.

The matching absorbs every linear term once, giving the finite lower bound \(L\) on \(f\).
At a regularized minimum \(v=(s,t)\) one has \(\epsilon\|v\|^2\le f(0,0)-L\) and \(\nabla f(v)=-2\epsilon v\).
Only convergence of the finitely many marginals is needed.
Even if the factors diverge, \(M\rightarrow1\) and the mass tends to \(h\), proving (5) when \(F_{ij}/r_{ij}\ge1\) throughout.
For (2), failure of this condition requires \(2m_{ij}>r_{ij}\) and \(4m_{ij}(r_{ij}-m_{ij})<r_{ij}\) at the same cell.
In particular \(d_B\le k/2\) throughout precludes failure.
A single square block of weight one and side greater than one confirms the limitation of the hypothesis \(r_{ij}\ge1\) alone.

### Restricted matchings and exact weights

In (10), disjointness makes \(UV\) agree with \(X\) precisely on the designated part of its support and vanish elsewhere.
The two invertible block operations preserve rank by the product inequality in both directions.
Each designated rectangle adds one edge in lifting a restricted matching, whether used or unused.
Conversely a maximum lifted matching cannot miss both new vertices of a pair.
Replacing a lone incident edge by the diagonal frees an old vertex without affecting any other new pair.
Two off-diagonal incidences collapse to a genuine cell by rectangularity, with the original endpoints still distinct across pairs.
Thus every pair costs exactly one edge in the reverse direction, also covering the case of no designated rectangles.
This uses (1) without cycle or weight restrictions.

Under (11) a cell has at most one share above \(1/2\).
Its reduced weight equals the sum of all the others there, including the zero case at weight one.
Without such a share the largest weight is at most the sum of the others, proving (12) throughout.
For (13) each other column of each block at the matched cell requires at least that block's reduced weight in additional blocks.
The absence of four-cycles excludes reuse of a block through the matched cell, repetition along one block and coincidence of these other columns across distinct incident blocks.
Reusing an additional block across two incident blocks would consequently form a six-cycle.
This proves the row count, and summing over distinct matched rows and then transposing gives both bounds for every matching.

Adding (13) gives \(\sum_B(c_B+f_B)(n_B-1)w_B\le0\).
For a matching attaining \(h_{\mathcal D}\) the perimeter comparison permits replacing \(c_B+f_B\) by \(u>0\) without increasing this sum, including equal perimeters.
Only designated blocks can have \(p_B>w_B\), and each has \(n_B\le1\).
Thus \(\sum_B n_Bp_B=h_{\mathcal D}\le S\).
Failure requires a strictly larger unused perimeter than a repeated one among positive reduced weights for every restricted maximum matching.
If either class is empty a positive separating \(u\) exists.

With at most two blocks per cell, a singly covered cell forces its block to be isolated of weight one.
In each nontrivial component with a weight different from \(1/2\), alternating complementary weights forbid odd cycles.
The smaller part covers each cell exactly once and has size at most the weighted total of the component.
The remaining half-weight blocks retain all their cells, so (5) applies to their union when nonempty.
Rank subadditivity suffices even when components share row or column indices.
Removing unit weights costs at most their number in rank and subtracts exactly that integer from \(\lfloor S\rfloor\).
Consequently all three stated necessary conditions on a successful residual projection example follow.
The unrestricted inequality \(h_{\mathcal D}\le S\) under (11) remains undecided by this proof.

### Sources and limits

The cited passages support the stated uses.
I checked the following originals and compared both cited source units at the indicated scope.
I used the bounded spectral theorem, polar decomposition and normal traciality as standard foundations.
No prior independent finding was substituted for a step of this proof.

* CMNR26, arXiv:2502.05136v1, p. 8, Theorem 2.18 gives the left-covering criterion used above.
  I accept this statement for the finite augmented bipartite graph without a new audit of Hall's theorem.
  Lemma 6.1 and Theorem 6.4 on pp. 16–17 concern projections on incident graph edges.
  Their local equations motivate the projection example without ensuring simultaneous feasibility for general rectangles.
* MS65, Theorem 1, pp. 533–534, transfers mass between nonadjacent vertices at a maximum of the unweighted objective.
  The affine endpoint argument above checks the change to weighted ordered pairs directly.
* Gur04, printed pp. 461–464, Proposition 4.1, Remark 4.3 and Theorem 4.6 agree with the qualitative comparison through Gur04-U002.
  The positive map sending \(Y\) to the diagonal matrix with entries \(\sum_j r_{ij}Y_{jj}\), using zeros off the support for the weights, preserves the diagonal scaling problem.
  A perfect matching guarantees at least as many positive output entries as positive input diagonal entries for positive semidefinite inputs, hence rank non-decrease.
  The normalization iterates stay diagonal on both marginals.
  The claim independently establishes the required approximation.
* MD26b, arXiv:2611.36189v1, pp. 9–13, uses shifted triangular relations to factor sums, then finite-field interpolation to recover a direct sum.
  Proposition B.1 on pp. 24–25 and the cited shear unit require the actual conjugation relations and infinite-order elements for the characteristic-zero obstruction.
  Neither mechanism is presumed for \(X\).
  In the proposed Euclidean complex the based boundary reads \(\ell_{Bi}g_{ij}r_{Bj}^{-1}=1\) in each component.
  The apex and tip links have shortest possible circuit lengths at least \(4(\pi/2)\) and \(8(\pi/4)\) respectively.
  Lemma 5.1 concerns a hyperbolic metric in the source.
  This review covers the local link calculation only and leaves the Euclidean global curvature and torsion-freeness argument outside the finite conclusions.

This is a review of the specified source uses, with no full-paper proof audit, priority search or Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Rectangles](#rectangles) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Rectangles](#rectangles) | [Statement](../../claims/Yin_C_A0442_v1.md#statement) | All three obstructions and the unconditional matching bound under (1), with the exact cycle, weight and matching quantifiers. |
| [Rectangles](#rectangles) | [Argument](../../claims/Yin_C_A0442_v1.md#argument) | Complete proof (1)–(14), lower certificate, both perimeter criteria, component reduction, residual conditions, local links and source comparisons. |
| [Rectangles](#rectangles) | [Hall criterion](../../literature/pdf/CMNR26--arxiv-v1.pdf#page=8) | Theorem 2.18 and the augmented graph application. |
| [Rectangles](#rectangles) | [Projection comparison](../../literature/pdf/CMNR26--arxiv-v1.pdf#page=16) | Lemma 6.1 and Theorem 6.4, pp. 16–17, local incidence equations only. |
| [Rectangles](#rectangles) | [Mass transfer](../../literature/pdf/MS65.pdf#page=1) | Theorem 1, pp. 533–534, and its weighted adaptation in (7). |
| [Rectangles](#rectangles) | [Scalar scaling](../literature/Gur04/Yin_U002.md#gur04-u002) | Qualitative specialization of Theorem 4.6, checked against the published article. |
| [Rectangles](#rectangles) | [Triangle comparison](../../literature/pdf/MD26b.pdf#page=9) | Equations (4.4), (4.6)–(4.10) and Lemma 5.1, pp. 9–13, as motivation only. |
| [Rectangles](#rectangles) | [Shear comparison](../literature/MD26b/Yin_U001.md#shear-rank) | Characteristic-zero scope of Proposition B.1, pp. 24–25. |
