---
author: Yin
---

# Independent review of the dichotomy for fixed immersed graphs and the uniform estimate at bounded rank

## Finding

At 2026-12-27T19:16 UTC I found the full statement and argument of [C2121 v1, initial decision](../../claims/Yin_C_A2121_v1.md#decision-initial) correct at their stated scope.
I reviewed this version for Yin as a separate agent with no role in its development.
I formed my findings from the fixed mathematics, the relevant Task contracts and the necessary mathematical inputs, without development discussions, drafts, strategy material or prior verdicts on C2121.
I then checked the selected decisions and review coverage of the direct dependencies.

### The two growth regimes

Cutting an immersed path gives a pair of paths that determine it and loses a factor at most one.
Division by a fixed block length in (1) therefore gives the infimum, including eventual vanishing.
On a nonempty edge set the entries of the nonnegative matrix powers sum to \(a_{h+1}\) for the \(h\)-th power.
Exponential summability gives the stated positive vector, while \(Mv\le qv\) with \(q<1\) bounds all row sums of \(M^h\) by \(q^h\max v/\min v\).
The strict inequalities can be scaled by the reciprocal of the smallest coordinate or slack, whichever is smaller, and all coefficients are rational.

In the decaying case the sum over distinct path words is bounded above by the sum with multiplicities.
This is one deterministic language closed under inversion and nonempty subwords, so the constant prefactor in its exponential bound fits \(L^B\) in C2111 (3) for large \(L\).
The conclusion there applies to all lengths and needs no bound on the number of generators of this particular loop group.
Immersion makes reduced loops read reduced words, and (2) preserves the resulting free group.
C2117 excludes a free ambient group by nontriviality and the absence of a quotient of order two, which also handles properness for the edgeless connected graph.

A unit turn ends in an extra letter whose inverse is ordinary, so among \(h-1\) turns at least \(\lfloor(h-1)/2\rfloor\) cost at most \(\rho\).
This gives (5) and excludes circles in the nondecaying case.
After deleting a nonbridge, including a loop, the remaining connected graph has positive rank.
After deleting a bridge a tree on its terminal side would have an isolated vertex or a leaf away from the deleted edge, contrary to the original minimum degree.
An excursion to a cycle on that side thus implements a reversal without backtracking.
Consequently any first and last edges satisfying the joins to \(W\) can be connected to the ends of the given path by uniformly bounded transitions.
Each extension costs at least \(129^{-D}\) relative to the original, and its starting offset recovers the original path in at most \(D+1\) ways.
The common basepoint makes the extended words distinct for distinct extended loops.

### The critical case and the cycle count

At equality the full set of outgoing letters everywhere would give growth at least \(131/129\) on 66 ordinary pairs.
To reach a deficient vertex one may first take any outgoing edge avoiding cancellation, then use strong connectivity to reach an incoming edge there.
The missing letter cannot cancel that incoming edge.
The resulting continuation deletes at least one possible endpoint and introduces at most one successor per other endpoint.
Iteration yields \(U\), and reversal rules out \(U^{-1}\) as well.

The extra cyclic factors for a fixed \(W\) cost at least \(129^{-(|W|+1)}\).
Disjoint windows in (6) thus give the linear lower bound on \(Z\) at equality, and the window starting at \(3L-D\) gives the exponential bound above equality.
Every cyclic turn on the second side has exactly \(n\rho w(t,u)\) choices before excluding repeated vertices.
There are \(O(L)\) vertices, so distinctness costs a relative \(O(L^2/n)\).
Reduction ensures compatible slots.
Each simple cycle has length at least \(L+2\) for large \(L\), and the estimates in C2119 concern arbitrary compatible lists of \(O(L)\) prescriptions, including two disjoint cycles in the present range.
This proves the asserted estimates for the first moment and the disjoint part of the second moment uniformly before summation.

For a fixed underlying cycle the number of readings at equality is at most \(2(|W|+|U|-1)\), since the initial \(U\) must meet the specified interval in either orientation.
Above equality the bound \(2(3L+|W|)\) suffices.
Multiplying these bounds by the first moment gives \(o(Z^2)\) in both cases.
Distinct intersecting cycles are independent in homology over the field of two elements.
Their union has \(v'-e\le-1\) and at most \(6L+2|W|\) edges.
The [chain estimate used in C2119](../../claims/Yin_C_A2114_v1.md#size-of-the-underlying-graphs) applies for every fixed bound on the ratio of length to girth.
Marking the two intervals adds at most four cuts, so only the integer lengths contribute a polynomial factor in \(L\) to the number of unlabelled specifications.
For a chain outside those intervals either orientation has weight sum at most \(a_h\) at length \(h\), by inversion symmetry.
Summing the chain labels independently in the upper bound (7) of C2119 gives, after division by \(Z^2\),
\[
 O\!\left(L^{C'}n^{-1}(\beta/\lambda)^{6L}\right)=o(1).
\]
Here the total unprescribed length is at most \(6L\) and \(6c_0\log(\beta/\lambda)<1/2\).
The variance estimate follows, and only finitely many \(W\) are required.

The cycle relations supply inverse loops for the prescribed words.
At equality \(\pi(U)^{-1}\pi(Ut)=\pi(t)\) gives every allowed letter and inversion gives the remaining one.
Transport along a fixed path requires spelling a fixed conjugate at the original vertex, which still costs \(O_X(L)\).
Folding preserves the subgroup since crossings between identified endpoints lift after insertion of two mutually inverse labels.
Pruning moves the base by a fixed conjugation.
Its bounded additive errors in (2) are absorbed for long words, and injectivity covers the finitely many short nonidentity words.
The spanning tree basis uses at most one letter per edge of a loop, and conversion to any fixed generating list costs a fixed factor.
In the free case the right coset decomposition preserves the identity trace, singular measures and affiliated inverses used by C2111.
This gives integral rank, kernel projections over \(D_G\) and a nonnegative omitted-zero logarithm for integral matrices, with deletion on the free subgroup itself.
In the generating case substitution preserves the actual group-ring entries.

### Uniformity and limits

There are at most \(r\) nonempty components.
After suppression, \(\sum_v(\deg v-2)\le 2r\) bounds the number of branch vertices, and retaining one mark per circle leaves boundedly many edges.
Finite labels allow stabilization of every bounded subdivision.
Any nondecaying pruned component of the fixed part would be an excluded fixed subgraph for all large indices.
Finite trees contribute only bounded end pieces, so one common \(z>1\) gives finite \(B\) and \(z\sqrt{\rho}<1\).
By (5) each directed long traversal of length \(d\) has weighted cost \(O((z\sqrt{\rho})^d)\).
Hence \(D_i\to0\) while both sums over partial end traversals from or to an endpoint stay bounded.
For paths meeting endpoints, empty gaps have their positions fixed by neighboring nonempty pieces, so \(B/(1-D_i B)\) bounds the middle sum without a multiplicity per empty gap.
Paths inside a single traversal require at most \(2e(Y_i)\) starts and a geometric sum per start.
This yields one constant times \(e(Y_i)z^{-h}\) for every \(h\), contradicting the violations once \(i\) exceeds that constant and \(1-1/i\ge z^{-1}\).
The empty graph cannot violate (4).
For each fixed \(r\) only finitely many connected labelled graphs without leaves with at most \(m_r\) edges and \(\lambda\ge1\) need the generation event.
A component containing one of them also generates at every basepoint, so the simultaneous implication includes graphs selected after sampling.

The five selected inputs cover the required uses.
I checked the corresponding review bindings in [R2075](Yin_R_A2075_v1.md#finding), [R2080](Yin_R_A2080_v1.md#finding), [R2086](Yin_R_A2086_v1.md#finding), [R2088](Yin_R_A2088_v1.md#finding) and [R2077](Yin_R_A2077_v1.md#finding).
The folding attribution and the free determinant attribution are covered there.
I found no missing source for the new deductions and relied on the recorded source checks for the inputs without a fresh audit of the external papers.
This finding concerns the fixed Claim and gives no completion judgment on A0001, A0003 or A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2121 v1 statement](../../claims/Yin_C_A2121_v1.md#statement) | Both alternatives, threshold test, finite lists, length and matrix consequences, bounded rank and simultaneous scope in (1)–(4). |
| [Finding](#finding) | [C2121 v1 argument](../../claims/Yin_C_A2121_v1.md#argument) | Whole proof including (5)–(7), the missing word, all parts of the second moment, conjugations and the uniform estimate. |
| [Finding](#finding) | [C2106](../../claims/Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Matching law, quotient, signed letters and turn weights. |
| [Finding](#finding) | [C2111](../../claims/Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | One fixed language in (3) at all word lengths and the matrix arguments for an embedded free subgroup. |
| [Finding](#finding) | [C2117](../../claims/Yin_C_A2117_v1.md#decision-reviewed-minimum-generators) | Nonfreeness of the ambient group with probability tending to one. |
| [Finding](#finding) | [C2119](../../claims/Yin_C_A2119_v1.md#decision-reviewed-critical-alphabet) | Prescriptions (4)–(5), exact second-side counts, disjoint pairs and bound (7) for short unions of boundedly many chains. |
| [Finding](#finding) | [C2108](../../claims/Yin_C_A2108_v1.md#decision-reviewed-strong-convergence) | Folding and pruning with a change of basepoint, independently of the degree estimate for small lists. |
