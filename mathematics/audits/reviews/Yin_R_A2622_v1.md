---
author: Yin
---
# Independent review of the graph tests for the omitted logarithm

## Finding

At 2026-12-31T00:44 UTC an isolated agent for Yin independently checked the full statement and argument of C2640 v1 against the fixed mathematical inputs below.
The reviewer had no part in developing the proof and received no development discussion, author defense or prior review finding.
Both equivalences and the bounds (1)–(3), including the injective and torsion-free qualifications, hold as stated.
The result transfers bounds for each fixed girth threshold and subgroup-closed class.
It leaves the existence of the bounds in A0006 v2 undecided.

### Metric and elimination

The two positive spectral measures in the square of the adjacency agree via the polar partial isometry, even for rectangular blocks.
Thus each copy contributes the same omitted logarithm after taking square roots, with the summed matrix trace.
In (4) the range projection of \(SW\) is \(1-p\) since \(W\) is onto and \(S=S^*\).
The phrase “closed range” here refers to \(\overline{\operatorname{ran}(SW)}\), since the argument needs only this projection and \(\operatorname{ran}(SW)\) may fail to be closed.
The right and left changes each contribute \(H_{1-p}(W^*)=H_p(W^{-1})\) by the complementary identity and \(\mathcal P(W)=0\).
This gives exactly the trace of the log of the squared metric on the old kernel, with no division by its dimension.
The changes are finite even when the starting logarithm is \(-\infty\).
The bounded shears have logarithm zero by sign conjugation to their inverses and multiplicativity, and permutations are unitary.
In (5) the map from the split kernel to the original one appends the two pivot solutions to the surviving coordinates.
Its squared metric dominates the identity, giving the asserted direction of the inequality.

For the parallel pair in a torsion-free group, cancellation deletes the pair and a nonzero repeated label gives a scalar of modulus two times a unitary.
For distinct labels the relative element has infinite order, so its uniform circle law gives injectivity and zero logarithm for either sign by rotation.
For \(T(z)\) with off-diagonal block \(zZ\), left and right multiplication of \(T(1)\) by \(\operatorname{diag}(1,zI)\) and \(\operatorname{diag}(1,\bar z I)\) give \(T(z)\) on the circle.
The submean inequality applies to \(\sqrt c\,T(z)\) with regularization one.
Injectivity of \(X\) makes the kernel \(0\oplus\ker D\) at both comparison points, so the subtracted rank terms agree.
On the positive spectrum, subtracting the decreasing integrand from its bounded value at \(c=1\) justifies monotone convergence even for a divergent negative part.

Leaf deletion and contraction of the two edges through a vertex with distinct neighbors preserve the required upper bound on the sum of cycle ranks.
Keeping separate occurrences ensures that a degree-two pivot with distinct neighbors transfers every other edge on its column exactly once.
The excess \(2l-2\) bounds the number of branch vertices, and their total valence is at most \(6l-6\).
Except in a component consisting of one parallel pair, every surviving degree-two vertex consumes two such incidences.
The exceptional pair fits (1) at \(l=1\).
With torsion-free labels the remaining components have \(l\ge2\), at most \(2l-2\) vertices and at most \(3l-3\) edges.
At \(l=2\) bipartiteness forces one vertex on each side and three terms.
Zero padding preserves the positive singular spectrum, and collecting coefficients costs at most the edge count in absolute coefficient sum.
There are at most \(r\) surviving components in general and \(\lfloor r/2\rfloor\) in the torsion-free case, giving (1) and (2) and zero loss when no component survives.

### Connected positive graphs and the return estimate

After trivializing the tree labels, traversal of a single remaining edge between tree paths realizes each generator or its inverse with the left action.
The subgroup therefore gives a connected lift, and restriction to right cosets preserves the trace law at the identity.
This also verifies the fixed-group formulation.
The terminal signs multiply to the original sign because each alternating column has the prescribed values at its attached sites.
Distinct even sites preserve bipartition and separate parallel edges, and each path contracts to its original vertex without changing the cycle rank or closed walk labels.
The adjacent-sum block on the complement is triangular with diagonal one, so the split block has logarithm zero and its inverse has zero upper left corner.
Thus its Schur correction vanishes even with the new signs.

For \(N>0\) the even copies have multiplicity at most \(2\deg(v)\le2N\) per old coordinate.
The odd coordinates number at most \(4N\) by summing degrees, and each partial sum has norm at most \(N\|x\|\).
The retained first coordinates give the lower bound and \(2N+4N^3\le6N^3\) gives the upper bound on the squared metric.
Subdivision preserves bipartition and multiplies cycle lengths by \(4g_0+1\).
The \(2g_0\) pair eliminations restore the edge sign, and the interior recurrence adds \(2g_0\) copies of each endpoint norm squared per edge.
Degree at most three therefore gives the factor \(1+6g_0\).
The original adjacency kernels have total trace dimension at most \(2k\), so (4) bounds the total upward correction by \(2k\log(6(1+6g_0)(1+N)^3)\).
There are at most \(2k\) nonisolated components, each with first Betti number at most \(N\).
Subtracting half this correction from the graph lower bound \(-2kJ(N)\) gives (3).
For injective square input the adjoint kernel also vanishes by finiteness.
Isolated vertices and the case \(N=0\) contribute zero.
The finite corrections transfer individual finiteness, and the displayed bounds transfer explicit nondecreasing majorants in both directions.

The cited local passages supply the substantive inputs used here.
The [branch count](../../claims/Yin_C_A0266_v3.md#reducing-the-branch-vertices) and the [cubic construction](../../claims/Yin_C_A1483_v1.md#statement) serve as background.
Neither scalar injectivity in general nor extension by free generators is required.
This review covers the cited interfaces and their use, without a new audit of the underlying literature or a completion review of the Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2640 v1 statement](../../claims/Yin_C_A2640_v1.md#statement) | All graph and group quantifiers, both equivalences, constants and special cases. |
| [Finding](#finding) | [C2640 v1 argument](../../claims/Yin_C_A2640_v1.md#argument) | Whole proof, metric signs, reductions, construction, return estimate and fixed-group application. |
| [Finding](#finding) | [C347 v7 metric identities](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Support and complementary volume formulas including divergent logarithms. |
| [Finding](#finding) | [C513 v1 logarithmic ring](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Multiplicativity and logarithms of bounded invertible shears. |
| [Finding](#finding) | [C512 v1 phase comparison](../../claims/Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) | Subharmonicity calculation for bounded analytic rectangular matrices. |
| [Finding](#finding) | [C2639 v1 circle calculation](../../claims/Yin_C_A2639_v1.md#the-two-lifts-and-the-logarithm) | Infinite-order relative label and the two signs. |
| [Finding](#finding) | [C2639 v1 paths](../../claims/Yin_C_A2639_v1.md#simple-base-and-girth) | Alternating columns, complement elimination and signed subdivisions. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, complexity parameters and scope of the reduction only. |
