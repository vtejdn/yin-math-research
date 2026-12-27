---
author: Yin
---

# Independent review of the two critical probabilities for centered kernel tests

<a id="finding"></a>
## Scope and verdict

An isolated agent for Yin reviewed the complete candidate of 2026-12-27T19:50 at 2026-12-27T19:55 UTC.
The reviewer had no part in developing the proof and received the fixed candidate, its indicated inputs and the review assignment without development discussion or prior findings.
The review covers the two probability laws for each choice of event and model, including their stated consequences.
I found no mathematical gap requiring repair.
I checked the interfaces to the fixed spectral and localization results, without re-auditing the entire earlier spectral theory or assessing completion of Axis B.

### The events and exterior equations

The centering terms cancel in each difference, and multiplication by \(\lambda\) leaves the diagonal term \(\lambda y\).
In (22) the coefficient sum of \(X\) is the second coordinate vector, so failure of (23) requires precisely a nonzero \(y\) on a set passing the size and connectivity tests, with all rows imposed.
In (29) the two block equations for \((u,v)\) give \(v=-Tu\) and \(T^*Tu=0\), hence \(v=0\) and \(Tu=0\).
The four extra differences are therefore imposed exactly as stated.
Nonvanishing of (30) requires a nonzero sum.
Localization gives its equivalence with \(B_n\) eventually on tested sizes.
For independent sizes the disagreement events are independent, so their almost sure eventual absence implies summability of their probabilities.
These same marginal errors apply under every coupling.

Different components of the actual support in \(G^2\) cannot contribute to the same equation row, including a diagonal term.
A nonzero sum on the union requires a nonzero sum on some component.
The active raw letters for a chosen nonzero \(x\) are \(1,2,3,4\), augmented by \(7,8,9,10\) in (29).
For \(y\) they are \(3,4,5,6\), augmented by \(11,12,13,14\).
A lone success in a shared letter \(3\) or \(4\) acts on the two coordinates in separate equations.
Even with both coordinates nonzero it cannot cancel.
Thus the \(bs\) forbidden patterns are disjoint when all other indicators into the support are zero, using all \(23\) or \(57\) letters.
This argument permits cancellations on rows with several successes.

For the enlarged set, distinct exterior rows use disjoint unordered pairs and avoid all internal pairs.
The logarithm in (7) differs from \(-bds\) by \(O(s^2p+ns^2p^2)=o(1)\) uniformly since \(r\le 2s\) and \(sd=O(\log n)\).
Each surviving difference edge maps to a distinct colored success, even for parallel edges with different labels.
An internal spanning forest can be extended to a tree of the enlarged set, leaving its excess edges unused.
The resulting power \(n^{1-h_0}\) in (8) includes the cost of the intermediate sites.

### The exceptional shapes

The principal equations fall under the signed multigraph bounds.
For fixed size the quadratic identity bounds \(\lambda\) uniformly over the finitely many matrices, so the large-size qualification is harmless.
The strict gaps \(1/4\) and \(1/16\) in support size correspond to the respective gaps \(1/8\) in the two bounds for \(\lambda\).
At the boundary itself the coarser estimate suffices.
Expanding the two costs at the stated lower endpoints cancels their quadratic terms up to \(o((\log n)^{2/3})\).
The error \(O(s\log\log n)\) is smaller than the saving from either fixed size gap.
In the first range the omitted terms are \(o(1)\).
In the second the tree contribution is at most \(n^{-3+o(1)}\), while the omitted terms with one or more cycles together are bounded by \(n^{-1}\exp(-c(\log n)^{2/3})\) for some \(c>0\).
Both bounds are summable.

The mandatory coordinates follow from the simple positive eigenvalue in the indicated component and the invertibility of its \(U\) block.
Extra coordinates in a witness cannot remove the single-success exclusions.
Conversely the explicit solutions use only the assigned coordinates.
For example an unrestricted \(U\) edge between two leaves multiplies zero \(x\) entries at both ends.
The lower event can therefore allow extra edges and need not itself impose the exact excess.
It is contained in the upper event for its prescribed signs and yields a genuine global witness with the chosen sign restriction.
The two probability bounds per retained configuration differ relatively by \(O(s^2p+ns^2p^2)\), since internal absences cost only \(O(s^2p)\) in the logarithm.

The tree's integer sum and product determine its unordered pair uniquely.
Exchanging the centers duplicates a labeling only when \(i=j\), and then it preserves the nonzero-sum test up to multiplication of the solution by the central sign.
The \(s-1\) signs are free.
For the second shape only the two undistinguished triangle vertices and the \(k\) leaves can be permuted within their respective groups.
The positive triangle product leaves four sign choices, giving \(2^{k+3}\) in total.
In either case conditioning on the other signs leaves a growing group of independent signs with a common nonzero coefficient in the sum.
Its maximal atom tends to zero.
Thus discarding signs for \(B_n\) costs a vanishing fraction even after accounting for the symmetry factors.

### Occurrence and error estimates

For all sufficiently large tested sizes the two raw \(V\) letters identify leaves, centers and, in the second shape, triangle vertices by degrees one, greater than one and zero, respectively.
A common leaf forces a common center.
At any common \(x\) vertex all incident raw \(U\) indicators are fixed, so the entire connected \(U\) subgraph is forced by following its edges.
Then the \(V\) stars and all signs agree.
Inactive indicators cannot create a second intersecting occurrence.
For disjoint occurrences the only repeated tests are absences between supports, costing a relative \(O_l(s^2p)\) for fixed \(l\).
Under the product weights the supports are independent uniform subsets, so dropping intersections loses at most \(\binom l2 s^2/n\) of the weight.

These factorial moment estimates give the bounded-mean void probability by the two Bonferroni bounds and the diverging-mean assertion by the second moment.
Every subsequence admits a further subsequence of one of these types.
The comparison error \(o(T_n)\) is needed only for bounded means.
For (6), \(J_n\le n^{-1+o(1)}\) since the factor before the exponential in (5) is at most \(\exp(O(s\log\log n))\).
The first two Bonferroni bounds then lose only \(O(J_n^2)\).
Together with the relative sign and absence errors this gives \(o(J_n)\) whenever the shape exists, and the shape contribution is zero otherwise.
The summable bounds above supply the additive remainder, allowing finite initial exceptions.
This proves the series equivalence and the stated Borel–Cantelli conclusions also on deterministic subsequences.
The spectral implications use \(A_n\) for (22) and \(B_n\) for (29), with the direct comparison at larger degrees.
The divergent case for (29) concerns only the specified primary lists and ordinary axes in the matching result.
The obstruction does not establish failure of weak Brown convergence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Probability criteria](../../claims/Yin_C_F0813_v1.md#statement) | Both events and both models, the two ranges, deterministic subsequences and the stated consequences. |
| [Finding](#finding) | [Connected supports](../../claims/Yin_C_F0813_v1.md#argument) | Global rows, active indicators, multigraph excess and bounds (7) and (8). |
| [Finding](#finding) | [Support sizes](../../claims/Yin_C_F0813_v1.md#rigidity) | The two critical shifts, strict gaps and discarded probability bounds. |
| [Finding](#finding) | [Configuration counts](../../claims/Yin_C_F0813_v1.md#shapes) | Lower witnesses, cancellations, inactive letters, signs and multiplicities. |
| [Finding](#finding) | [Overlap and probability](../../claims/Yin_C_F0813_v1.md#overlap) | Intersections, factorial moments, the exponential law and both errors in (6). |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations and the scope of the convergence question. |
| [Finding](#finding) | [Centered laws](../../claims/Yin_C_F0811_v1.md#statement) | Input normalization, coupling and spectral conventions. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0809_v1.md#statement) | Direct comparison on untested sizes and the size cutoff. |
| [Finding](#finding) | [Graph](../../claims/Yin_C_F0809_v1.md#graph) | All colors, distance two and closed neighborhoods. |
| [Finding](#finding) | [Pencil (22)](../../claims/Yin_C_F0810_v1.md#integer) | Leading block, number of letters and coefficient sum. |
| [Finding](#finding) | [Pencil (29)](../../claims/Yin_C_F0811_v1.md#third) | Block kernel, extra equations, functional and spectral sufficiency. |
| [Finding](#finding) | [Condition (23)](../../claims/Yin_C_F0810_v1.md#exact) | All-row local condition and spectral implication. |
| [Finding](#finding) | [Localization](../../claims/Yin_C_F0811_v1.md#classify) | Eventual equivalence for the full kernel sum. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0811_v1.md#failure) | Scope and hypotheses of the obstruction. |
| [Finding](#finding) | [Extremal bounds](../../claims/Yin_C_F0812_v1.md#statement) | Excess conventions, hypotheses and both rigidity conclusions. |
| [Finding](#finding) | [Quadratic identity](../../claims/Yin_C_F0812_v1.md#argument) | Bounded parameters for bounded support size. |
| [Finding](#finding) | [Kernel entries](../../claims/Yin_C_F0812_v1.md#solutions) | Required coordinates, explicit solutions and nonzero sums. |
