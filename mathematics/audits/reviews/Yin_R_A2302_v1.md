---
author: Yin
---

# Independent review of the spectral and denominator bounds for abelian fractions

## Finding

At 2026-12-29T13:19 UTC I reviewed the complete statement and argument of [C2334 v1, initial decision](../../claims/Yin_C_A2334_v1.md#decision-initial) as an isolated agent for Yin.
I had no part in development and received the fixed proposal and its declared inputs without discussion of the proof or earlier findings.
I found no gap in the stated conclusions.
I checked the cited results at their uses and did not re-audit their full proofs, external sources or the surrounding Task.

The common right contraction in C764 preserves the kernel and transfers lower spectral counts back by inverse images.
Its use before restricting to the countable subgroup is legitimate since the modified coefficients alone enter the word tests.
The admissible markings are closed even with torsion allowed elsewhere, since each failure of a designated infinite order has a single power witness.
All diagonal factors of the auxiliary block are invertible in the affiliated ring, giving the rank shift in (5).
For fixed \(h\), replacing a single factor of a trace word costs at most its \(L^2\) error times the other operator norms.
Making the replacements successively gives uniform approximation by continuous functions without assuming uniform norm bounds for a sequence of Fourier truncations.

For (6) put \(p=\mathbf1_{[0,t]}(|T(c)|)\).
Intersecting \(p\) with all the auxiliary cuts loses at most the sum of their complementary traces, which tends to zero.
The last coordinate identifies the cut input with its closed graph up to a bounded isomorphism, preserving trace dimension.
The affiliated equations restricted to that input give a norm bound \(t\) for \(M(c)\) on the graph, so the graph meets the spectral subspace strictly above \(t\) only in zero.
Thus \(|M(c)|\) has at least \(\tau p\) mass at or below \(t\).
In the unnormalized trace this gives
\[
 b_h(c)\le a+1-\tau p+(ht^2/D)\tau p .
\]
The error term is at most \(ht^2/D\) because \(\tau p\le1\).

At each marking C2333 preserves a basis of \(K\) by positive equalities.
Monotonicity in \(h\) and compactness give (7) on the entire perpendicular unit sphere in one neighborhood.
There (6) excludes extra relations when the basis equalities hold.
The full kernel case needs only those equalities.
After a finite subcover, forgetting the neighborhood conditions preserves sufficiency of each listed subspace, and some applicable list still gives the full kernel.
Rescaling the orthogonal component gives precisely the distance in (1).

For trivial right coefficients the reductions in C2333 involve no return to a nontrivial right subgroup.
With a derivation fixed, each cleared coefficient identity is integral linear in the original weights, so it certifies a rational subspace through the given relation.
Every denominator remains on a nonzero power of a promised direction, even when a new realization identifies some of the commuting basis words.
This verifies both sufficiency and availability of the enumerated certificates.
The strict moment inequalities admit finite interval checks on the sphere, and compactness excludes each impossible uncovered word pattern by finitely many constraints as in C2293.
The enumeration therefore terminates without deciding the word problem in any supplied group.
The integral defining rows separate integer vectors outside the kernel by a positive distance.
For matrices the maximum of the entry distances vanishes exactly on the intersection of the inverse images, and C764 transfers the count from an entry at the same threshold.
The finitely many rational projections in the effective case permit the stated computable bounds.

The combined rank gap forces equality in (2).
The rational span of the coordinate images in the complex quotient has a finite rational basis even for an irrational kernel.
Clearing denominators in that basis retains \(qAn=Bm\ne0\), so some nonzero row value is divisible by \(q\).
Multiplying all nonzero row values in absolute value gives the asserted common multiple and polynomial bound.
In (4) conjugation preserves the commutations within each translated product, and expansion uses at most \(2^d\) terms per product.
Both targets are nonzero since \(P\ne0\) and \(1-b\) is invertible for the designated infinite-order label.
For the congruence example C2013 supplies a deficient square, and \(VP=0\) gives \(ZP=P/q\) for every lift.
The exclusion as precision grows holds for each fixed term cap \(k\) with tolerance depending on \(P,k,d\).
The central tests of C764 use the first target, while C2328 concerns the multiplier in the modular equation.
The proof gives no logarithmic control of the remaining spectrum.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2334_v1.md#statement) | All scalar and matrix conclusions, effective cases, divided residuals and (4). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2334_v1.md#argument) | Whole proof from the bounded reduction through (5)–(7), the finite and effective tests, rational coordinates and applications. |
| [Finding](#finding) | [C2333](../../claims/Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Positive transfer and the integral operations and power identities in the reductions used for enumeration. |
| [Finding](#finding) | [C764](../../claims/Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) | Affiliated conventions, contraction and subgroup reductions, matrix counts, rational span and fixed right factors. |
| [Finding](#finding) | [C2293](../../claims/Yin_C_A2293_v1.md#decision-reviewed-cyclic-rank-gap) | Triangular linearization, monotone moment test and finite certification of a cover. |
| [Finding](#finding) | [C2013](../../claims/Yin_C_A2013_v1.md#decision-reviewed-congruence-graph) | Existence in (1) of a deficient square congruent to the identity on a finitely presented torsion-free group. |
| [Finding](#finding) | [C2328](../../claims/Yin_C_A2328_v1.md#a-modular-factorization) | Comparison with the bound for a modular multiplier. |
