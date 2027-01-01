---
author: Yin
---

# Independent review of the two cubic templates in C2957

## Finding

At 2027-01-01T20:55 UTC an isolated agent for Yin reviewed the complete statement and argument of [C2957 v1](../../claims/Yin_C_A2957_v1.md#statement).
The agent had no role in proof development and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the applicable rules without proposer discussion, assessments or earlier findings.
The argument establishes both templates at the stated quantifiers.
The conclusions for torsion-free groups are reductions, leaving both lower bounds to be established or refuted.

### Fixed positions, constants and laws

The [fixed list in C2955](../../claims/Yin_C_A2955_v1.md#coefficients-in-a-single-list-of-signed-positions) bounds the local degree of the modified input by \(8b\) even when padding makes the formal list longer.
The trace-one kernel summand there couples the \(k\) units of input mass with multipliers in \([1/2,8]\), including the zero atom.
The added mass \(k_0-k\) couples with units using multipliers in \([1,B]\).
The change of logarithm on the first summand is the regular rank of \(T\) times the mean log of the multiplier, hence belongs to \([0,k\log 8]\).
These facts give \(E_0\) including the zero matrix case.

For the second template \(H^*H\) is positive injective with logarithm \(2\mathcal P(H)\).
The signed permutations of [C2761 (1)](../../claims/Yin_C_A2761_v1.md#a-matrix-of-free-translations) at weight one give exactly the \(P\) required by [C2764 (1)–(2)](../../claims/Yin_C_A2764_v1.md#the-positive-matrix).
Expanding the product before collection fixes all signs and positions.
The upper logarithmic correction is \(2E_0+2k_0\log(1+l_0)\), also with simultaneous divergence.
The extreme height slice survives unchanged for \(P\) and for \(P^*\) at opposite ends in every characteristic.
On the free subgroup cosets, contracting the identity matching yields the free Cayley tree in either orientation.
The [averaging argument of C2955](../../claims/Yin_C_A2955_v1.md#left-inverses-of-the-incidence-maps) applies since inverse signed permutations preserve each coefficient norm.
The denominator \(l_0^{1/p}-l_0^{1-1/p}\) decreases to its strictly positive value at \(p_0\).
Composition in reverse order gives the uniform bound through \(p_0\).
For larger \(p<2\), C2764 gives a bound for each input and exponent, with equivalent norms on the finite type space.

### The graph and the two orientations

The marked list contains generators and has fixed length, so [C2929](../../claims/Yin_C_A2929_v1.md#marking-and-lengths) applies also with repeated or trivial occurrences.
The preliminary direct and free products preserve torsion-freeness and finite presentation when the given group is retained.
The [paths of C2930](../../claims/Yin_C_A2930_v1.md#signed-occurrences-and-positive-paths) recover each signed term by parity and preserve its transport without that sign.
Identity paths connect the original vertices and the four added loops generate the fiber action.
The split count is bounded independently of \(N\).
The fixed nonempty list of original occurrences gives paths of length comparable to \(N+1\), each with more than \(N\) internal pairs.
Thus the starting graph has the degree, connectivity and size needed for [C2956](../../claims/Yin_C_A2956_v1.md#the-changed-graph).
The [commutator argument of C2953](../../claims/Yin_C_A2953_v1.md#commutators) applies to the actual amalgam, so both gaps and all square selections use only the constants for \(g\).
The [prime-field criterion](../../claims/Yin_C_A2930_v1.md#finite-vectors-and-common-input-slots) applies before and after the unit pivots and in both directions of the graph.
Composition and tensoring over each field preserve the injections on finite vectors.

Multiplying the changes of [C2956 (2)](../../claims/Yin_C_A2956_v1.md#quantitative-elimination) by finite changes costs fixed factors in row and column sums and term counts.
An additive shift of the approximation parameter absorbs these norm factors.
Adjunction exchanges the two bounds.
This proves the required approximation and preserves the left inverses after extension over right cosets.
The [singular comparison in C1483](../../claims/Yin_C_A1483_v1.md#matrix-comparison) applies in both directions to (5).
Adding the remaining identity mass to the coupling and comparing tails gives (2) with the stated \(D\).
The zeros agree and the logarithmic error on the positive mass is at most \(m\log D_1\), proving (3) without subtracting divergent integrals.

### Finite inverse moments

For \(K=H'\), enlarging the coordinate sets coset by coset costs at most \(k_0|S|\) coordinates in total.
The ordinary inverse trace bound from C2764 at \(\epsilon=1\) adds over the resulting blocks, including identity summands.
On a subspace with output norm ratio at most \(e^{-t}\), the positive compression has Rayleigh quotient at most \(e^{-t}\).
The minimum principle thus gives (6) even for a subspace mixing different cosets.

For either orientation the approximated right change has lower bound at least half the original one for large \(t\).
Its image has dimension unchanged, support enlarged by at most \(C(1+t)^c\), and middle output ratio bounded by \(C'e^{-t}\) by (5).
Applying (6) at \(t-\log C'\) with exponent \(2\beta\) absorbs the polynomial loss.
For \(j\) factors the successive coordinate counts are bounded by \(3^j|S|\) independently of translations.
Pullback cannot increase codimension, so excluding the low singular spaces at \(e^{-t/j}\) costs at most \(j C_{j\beta}3^j|S|e^{-\beta t}\) dimensions.
On the intersection the strict lower ratios multiply.
This proves the required estimate for every fixed product.
The squared singular threshold for \(Q_{Z,W}\) is \(e^{-2t}\), so integration converges for \(\beta>2\sigma\).
Applying the resulting bound at \(\sigma/\epsilon\) and taking the concave power on the normalized finite law gives exactly (4).

### Transfer and source scope

The two size inequalities imply \(f(m)/N\to0\) for either template, so the search terminates without an effective rate.
The strict [C2929 test thresholds](../../claims/Yin_C_A2929_v1.md#matrix-tests) follow from \(8h(j+1)<N\).
Constant matrices have identical laws.
For integral coefficients the squared product of their positive singular values is the sum of squares of all minors of order equal to the rank, hence at least one, with the empty product for rank zero.

The upper side of (3) gives the transferred cost \((F+E)/r\), while the cubic input in reverse has budget \(3m\).
For the finitely presented restriction, one can retain the whole two-generator group in both templates.
In particular the [single-pair embedding used by C1397](../../claims/Yin_C_A1394_v1.md#pairs-of-generators-with-a-shared-center) with designated central subgroup \(C=\{e\}\) embeds a finitely presented torsion-free input group into such a group without changing the coefficient budget or regular law.
This justifies the first transfer without assuming finite presentation of a support subgroup.
For the injective test, either assertion first forces integral ranks by [C1397, parts 1–2](../../claims/Yin_C_A1397_v1.md#statement).
Only then does its estimate with normal subgroup of order one give size at most \(k\), budget \(9(k+b)^2\) and the stated half-cost and logarithmic loss.
The [C1114 scalar](../../claims/Yin_C_A1114_v1.md#statement) meets the injectivity and divergence hypotheses, and retaining its whole group keeps the involutions of its [scalar construction](../../claims/Yin_C_A1114_v1.md#from-a-matrix-to-one-element).

The cited fixed results supply the required inputs at these scopes.
I found no missing source for a new substantive step.
This review checks the applications of those results and does not independently certify their entire upstream proofs, external sources or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2957 v1 statement](../../claims/Yin_C_A2957_v1.md#statement) | Both templates, all estimates, group classes and quantifiers. |
| [Finding](#finding) | [C2957 v1 argument](../../claims/Yin_C_A2957_v1.md#argument) | Whole argument including fixed inputs at their cited uses, finite inverse moments, transfers and torsion example. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, coefficient budget and both lower-bound questions for comparison with the reductions only. |
