---
author: Yin
---

# Density of extreme ranks with a prescribed restriction

## Finding

At 2026-12-29T20:03 UTC an isolated agent outside proof development independently reviewed the whole statement and argument of [C2437 v1](../../claims/Yin_C_A2437_v1.md#statement) for Yin.
The initial review used the fixed working text (Git blob `2899617566015ba9b18989a1b0738414e6ae664b`), the relevant Task contract and the mathematical inputs below, without development discussion or previous findings on C2437.

**Verdict.** The proof establishes all three criteria in their stated scopes, including the choice of any one added letter and the rational example.
For unrestricted tracial models over a proper subfield, rank density requires vanishing finite weights, and in the enriched fibers it is equivalent to vanishing of the extra coordinate.
Sufficiency of vanishing weights alone in that case remains outside the conclusion.
This finding concerns the tracial comparison in A0009 v6 only.

### Extremality and approximation

The compact joint closure supplies a trace when only ranks are prescribed, also after retaining the extra coordinate.
Neighborhoods times positive integers give the required ultrafilter even for uncountably many rank coordinates.
In C2422 the interval of ranks consists of \(u\) for which both \(u\) and \(r-u\) are unnormalized ranks.
This covers every convex component \(u=t r_1\) in the full Sylvester rank space.
The central cuts there lift to projections commuting in rank with the letters.
If their limiting traces are zero or one, the closed convex hull gives only multiples of \(r\), and evaluation at the unit fixes the multiple.

For \(a(X_j)\to_\omega0\), C2432 gives a diffuse algebra of bounded outputs and commutation with it even after enlarging the ambient models.
Here fixed expression sizes propagate rank errors through inverses, and only bounded outputs require passage to the tracial product.
For diffuse \(\sigma\) the ordinary algebra of the limiting base letters suffices.
C2435 applies to each of these unital subalgebras, using tracial enlargements in one class and unchanged full matrix algebras in the other.
In the latter case diffuseness forces the sizes to diverge along the filter.

The lost domain in \(1-p_j\) has trace at most \(\tau_j(p_j)\) because the escaping part maps into \(p_j\).
Finite comparison in the corner allows the isometry to extend, giving total rank change at most \(2\tau_j(p_j)\).
Choosing \(\lambda\) off the countable atom set of the limiting corner unitary makes \(p\) an exact spectral projection of the new letter in the tracial product.
Rank commutation of projections implies tracial \(2\)-norm commutation here by uniform boundedness.
Thus C2435 forces scalar projections in the test above.
With diffuse \(\sigma\), both the ordinary base algebra and \(p\) lie in the new generated algebra, so it is an infinite dimensional finite factor.
C849 applies to the real and imaginary parts, giving trace extremality and hence joint extremality together with rank extremality.
Telescoping, including inverses, gives errors tending to zero with \(\eta\) for each fixed observation, while the other letters retain their entire limiting data.

### Obstructions

The kernel inside \(e_{11}\) loses at most \(n h(r)\) in trace.
Its \(n\) orthogonal copies commute as a sum with the matrix units, and the added unitaries act identically on their sum.
The resulting central projection has trace at least \(n^2(w/n^2-h(r))\).
Repeating a base diagonally leaves its generated algebra and normalized trace unchanged, so the rational fraction construction indeed gives a nonempty relatively open set.
For extra value \(\gamma>0\) the central mass there is eventually at least \(5\gamma/12\).
Compactness gives a positive component with \(h=0\), necessarily proper since the limiting \(h\) is positive.
For a trace atom one instead cuts in the limiting tracial representation, where \(h(r_\tau)\le h(r)\).
Even if the cut is the identity, its algebra is a matrix algebra, excluding type \(\mathrm{II}_1\).

Finite generation by the base letters and their inverses gives both presentation hypotheses of C990.
For weight \(c>0\), C2422 lifts the component of rank \(\rho_L\), using the original pair when \(c=1\).
The dominated actual rank kills the annihilator of \(L\), so the complex span of the represented algebra has dimension at most \(m^2\) and is already weakly closed.
At most \(m^2\) matrix atoms of sizes at most \(m\) share the normalized mass.
The complex kernel formula of C2419 is affine on actual traces, also for one letter by C2432.
It gives \(a(X)\ge c/m^4\) after restoring the component weight.
Continuity now gives a uniform obstruction in every approximating family.

### Realization and sources

In the successive averaging construction each weight can exceed \(\epsilon/2\) at most once, so \(N\) equal terms give the bound \(1/N+\epsilon/2\).
The finite constraints are imposed on restrictions while the neighborhood controls the whole extension.
For a block with algebraic word traces, C2424 realizes its rank over a finite extension and then restricts scalars.
Extremality makes this an indecomposable module rank, so its weight bounds the central trace of the block.
For a single letter the irreducible blocks are scalars and the same argument applies directly.
This suffices over \(\mathbb C\).

For matrices the real field generated by the full finite list is finite separable over its rational function subfield.
Conjugation invariance puts \(k\) in \(L_0(\mathrm i)\), which also contains every complex number algebraic over \(k\).
A transcendental trace therefore has a movable real coordinate.
Rational translation preserves algebraic independence, and the simple real root gives a nearby embedding preserving conjugation and fixing \(k\).
Applying it to the full tuple and the block basis preserves which minors vanish and hence all joint ranks and dimensions of intertwiner spaces.
Successive small moves avoid finitely many former trace values while preserving earlier strict inequalities.
Each moving class then occurs in at most one summand of the final average, whereas the fixed classes keep their small weights.
At a transcendental circle scalar every nonzero Laurent polynomial over \(\mathbb Q\) has rank one.
This rules out finite module components by their annihilating polynomials, although the trace is atomic.

I found no missing substantive source input.
I checked the cited Claim arguments at their uses and the recorded statements for [tracial products](../literature/AP18/readme.md#tracial-ultraproducts), [primitive elements](../literature/The26b/readme.md#yin-on-finite-field-extensions) and [simple real roots](../literature/dO14/Yin_U001.md#do14-u001).
The arbitrary index set and projection rounding are justified in C2432.
I did not re-audit the external proofs or the full Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2437_v1.md#statement) | All three criteria, both model classes, field and fiber quantifiers, one added letter and the example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2437_v1.md#argument) | Entire proof, including both choices of diffuse algebra, central cuts, finite weights and simultaneous variation. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Analytic and tracial comparison of word traces and ranks under restriction only. |
| [Finding](#finding) | [C849](../../claims/Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Extreme factorial laws applied to unitary tuples. |
| [Finding](#finding) | [C990](../../claims/Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Finite presentations, continuity, extraction and sum bound. |
| [Finding](#finding) | [C2419](../../claims/Yin_C_A2419_v1.md#decision-reviewed-rank-cost) | Matrix summands, normalization and kernel formula. |
| [Finding](#finding) | [C2422](../../claims/Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Both compact closures, central cuts, comparison, component lifting and lower semicontinuity. |
| [Finding](#finding) | [C2424](../../claims/Yin_C_A2424_v1.md#decision-reviewed-residual-faces) | Algebraic blocks, finite averaging and coefficient variation applied to the full tuple. |
| [Finding](#finding) | [C2432](../../claims/Yin_C_A2432_v1.md#decision-reviewed-moving-atoms) | One-letter kernels, scaled atom limit and commutation in larger algebras. |
| [Finding](#finding) | [C2435](../../claims/Yin_C_A2435_v1.md#decision-reviewed-relative-projections) | Scalar relative commutant with a small projection under either ambient convention. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#tracial-ultraproducts) | Tracial product and projection conventions. |
| [Finding](#finding) | [The26b](../literature/The26b/readme.md#yin-on-finite-field-extensions) | Primitive element for the finite separable extension in the variation argument. |
| [Finding](#finding) | [dO14](../literature/dO14/Yin_U001.md#do14-u001) | Local continuous real solution at the simple root. |
