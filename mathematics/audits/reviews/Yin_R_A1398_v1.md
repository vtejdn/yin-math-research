---
author: Yin
---
# Relative stable flatness across a tree and extension of derivations

## Finding

At 2026-12-23T16:26 UTC I independently checked the full statement and argument of [C1442 v1 through its initial decision](../../claims/Yin_C_A1442_v1.md#decision-initial).
I found no mathematical gap in the three assertions.
I worked in an isolated agent context outside proof development, with the fixed proposal, the mathematical inputs at their cited scope and the applicable rules.
I received no development discussion, defense or earlier review of this proposal.
I checked the cited interfaces against the project arguments and source units without reauditing the original publications or assessing completion of either Task.

### Coefficients and derivations

In the coset argument of C1436, left multiplication by the common injective contraction makes all the finitely many coefficients bounded in the subgroup von Neumann algebra.
Their translates have disjoint Fourier supports regardless of the quotient or denominator.
Actual subgroup inclusions preserve relative inverses, and normality makes conjugation preserve \(R_N\).
This gives the embedded crossed product used throughout.

For \(\sum a_i b_i=0\) the extra term in left linearity is \(\delta(x)\sum a_i b_i=0\), and \(\sum (a_i\otimes1-1\otimes a_i)b_i=\sum a_i\otimes b_i\).
After the first tensor the quotient is the right \(B\)-module \(T\), so the second tensor needs exactly the indicated first Tor vanishing for injectivity.
Multiplication then identifies the new kernel with \(I_T\) compatibly with the universal differences.
By JZ19, Proposition 6.1 the maps to the actual regular closures are ring epimorphisms, so comparison in a triangular ring is legitimate.
Conjugating the extended coefficient map and precomposing it by conjugation agree on \(\mathbb C N\), hence on \(R_N\).
The group map already respects the lift cocycle in \(N\), giving the required derivation before scalar extension.
The same epimorphism argument on \(\mathbb C G\) ensures uniqueness.

### Graph comparison

I read incidence agreement as equality of the generic maximizing filtrations of C399 v4 for every matrix size and input projection.
In the group presentation of C399 v3 every stabilizer contains \(N\) because \(N\) acts trivially.
The corresponding ring relations identify the copies of \(R_N\) along the spanning tree, and every remaining letter acts on this copy by its edge relation.
Together with the relations inside the stabilizers these give the inverse crossed product map, including for loops and infinite graphs.

Each edge inherits a finite denominator from an endpoint by trace preservation.
Semisimplicity therefore applies separately at each stabilizer, so even the two differently restricted \(R_G\)-modules at an edge are summands of free modules over its regular closure.
The natural balancing isomorphism and positive Tor vanishing follow by sums and summands on both sides.
The retraction in C398 (8) uses finite paths and the graph relations alone.
After the first tensor, coset freeness lets one induce free resolutions from the stabilizer rings, so the positive Tor vanishing just checked applies to the induced terms against \(R_G\).
For \(r_1t_e=t_e r_2\), the tensors \(a r_1\otimes b\) and \(a\otimes r_2 b\) give identical images in both vertex terms, with \(t_e\) on the left of \(b\) at the first vertex and on the right of \(a\) at the second.
Thus changing the balancing preserves the differential and multiplication on the cokernel.
C399 v4 supplies C398 (1) and (5) for the graph of regular closures even without a common denominator.
This kills the kernel, identifies the cokernel and leaves no higher Tor by the short exact sequence.

### Towers and directed unions

Lifts of \(G/K\) give the same left bases in \(B\) over \(A\) and in \(T\) over \(R_K\).
Consequently induction takes \(R_K\) to \(T\) and the degree-zero comparison is multiplication \(R_K\otimes_A T\to T\).
Left \(R_K\)-freeness reduces this map and higher Tor to the hypothesis at \(K\).
In the composition argument the augmented complex splits over \(T\) since all terms are free and the successive kernels are projective.
The resulting acyclicity against every left \(T\)-module justifies dimension shifting along a free right \(T\)-resolution, including degree one by right exactness.
For the union, the bar contraction in C1430 inserts the unit, and freeness follows by taking bases over \(\mathbb C\).
Finite expressions and finite tensors lie at a common stage, where injectivity detects cycles and the multiplication kernel in degree zero.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1442_v1.md#statement) | All three assertions with the stated scalar, stabilizer, incidence, normality and fixed-kernel conditions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1442_v1.md#argument) | Complete proof including the coefficient embedding, universal derivations, both graph resolutions, tower, composition and union. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Proposition 6.1 for ring epimorphisms to actual regular closures. |
| [Finding](#finding) | [C1436](../../claims/Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Disjoint coset argument independent of denominator and local indicability. |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Tree presentation and incidence transports for actions without inversions. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Agreement of filtrations, local semisimplicity and conclusion 1 for arbitrary connected graphs. |
| [Finding](#finding) | [C398](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Left splitting of (8) for either presentation and application of (1) and (5) to the graph of regular closures. |
| [Finding](#finding) | [C1430](../../claims/Yin_C_A1430_v1.md#decision-reviewed-bar-heights) | Free bar resolution and inclusions of tensor terms over the field. |
| [Finding](#finding) | [C664](../../claims/Yin_C_A0664_v1.md#decision-reviewed-vertex-products) | Comparison with the earlier graph calculation, without importing its localization hypotheses. |
| [Finding](#finding) | [NR01](../literature/NR01/Yin_U001.md#higher-tor-boundary) | Definition 0.1 including every positive degree. |
