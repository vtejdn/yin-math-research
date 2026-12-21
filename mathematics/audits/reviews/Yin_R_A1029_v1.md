---
author: Yin
---

# Independent review of comparison and splitting for finite observations

## Finding

At 2026-12-21T11:23 UTC I found that the [argument of C1072 v1](../../claims/Yin_C_A1072_v1.md#argument) proves its full [statement](../../claims/Yin_C_A1072_v1.md#statement).
I checked the working file with Git blob ID `a56e687f27ce4681db05485997f7ea4e6e8853f8`.
This finding concerns the two specified backgrounds and makes no decision on completion of A0009.

I reviewed the proof for Yin in a separate agent context and took no part in developing or repairing it.
I received the mathematical scope, human objective, applicable rules and fixed input without development dialogue, author defenses or prior verdicts.
I formed my findings from the statements, proofs and rank definition before consulting the assessment tables and the exact-constraint check in [R1018](Yin_R_A1018_v1.md#finding).

### Comparison and exact constraints

Deleting zero rows preserves both preorders in both directions.
Splitting zero against zero therefore gives zero, and identity comparison gives nonnegativity.
Projection and inclusion preserve the observation on the active block and give the required opposite background comparisons, even for zero input width.
After splitting a direct sum, the additional background on the unused block is thus immaterial in each term.
The equations, inequalities and individual limits are preserved by convex combinations.

For \(e=0\) the extra rows \(eD\) disappear, so splitting over an empty background recovers every gain from the empty-background values.
These satisfy the hypotheses of [C1059](../../claims/Yin_C_A1059_v1.md#decision-reviewed-comparison).
I rechecked its [exact argument](../../claims/Yin_C_A1059_v1.md#exact-constraints) over a unital ring.
Unrestricted changes of variables over empty backgrounds give both product bounds, and the first input inclusion kills the lower block in the triangular test.
Conversely the two invertible block operations use \(TX=HS\) and leave diagonal blocks \(T\) and \([DX;S]\).
Factorization by \(C=UDX\) gives the last rank bound in the required direction.
The resulting differences telescope under splitting and vanish on repeated observations.
I used the recorded [JZLA20, §2.4](../literature/JZLA20/Yin_U001.md#rank-and-closures) inspection of arXiv v4, pp. 8–11, for the rank axioms.
No tracial representation or adjoint symmetry enters this use of C1059.

### Quadratic cost and normalization

Equal Gram forms allow both comparisons, and the factor \(\sqrt{a/b}\) in the substitution respects both independent rescalings.
Splitting equal halves accounts for the factor two in (3) and identifies (2) with the stated limit.
At fixed total \(P\), splitting gives additivity for a sum bounded by a strict fraction of \(P\).
Every partial sum in a common refinement retains this bound.
Thus the integer extension is well defined, and monotonicity on each ray justifies real homogeneity even if the cone fails to be proper.
For \(d_{P+E}(E)\) the bound \(E\le P+E\) suffices because the divided direction satisfies the strict bound.
Subtracting corresponding divided directions leaves the base comparison unchanged.

The scalar normalization and direct sums fix the mass at each identity.
The lower bound for \(\beta(K)\) uses all \(t>0\) and requires no continuity of the point.
The two diagonal blocks of \(U^*U\) attain their respective lower bounds because their masses sum to at most \(n+p\).
This argument uses only comparison by \(U\).
For a square substitution preserving the base, the comparisons for complementary directions sum to equality, including at the enlarged totals used for \(W\).
In the converse, increasing the direction cannot increase the mass of the original base in the new total, so the complement is nondecreasing.
The enlarged totals then satisfy the required comparison, and additivity at their common total gives splitting.

### Estimates and tightness

The difference of the two measurements is positive on the smaller domain, which contains both \(E\) and its complement in \(P+E\).
This gives the base increment estimate, and the substitution \(\sqrt{k}\,Z\) fits the enlarged base even for rectangular \(Z\).
The diagonal sign preserves \(U^*U\), so averaging inside its dominated cone removes the mixed entries without changing the measurement.
The two surviving blocks give the claimed adjoint identity with unnormalized masses.
The product estimate with two factors scaled by \(t^{1/4}\), the sum bound and the scalar bounds on rectangular units together justify the generator test.

In the polynomial example let \(K=N(j)^{1/2}X(j)P(j)^{-1/2}\).
Cyclicity and \(KK^*\le I\) give trace comparison.
Each fixed coordinate is rational and bounded along positive integers, so its limit exists and preserves the finite identities and comparisons.
For every fixed \(t>0\), \(tj^2/(1+tj^2)\) tends to one.
The limiting point therefore fails exactly the required condition at zero.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1072 statement](../../claims/Yin_C_A1072_v1.md#statement) | Both backgrounds, rank characterization, equivalent quadratic rules, estimates, generator criterion and independence of tightness. |
| [Finding](#finding) | [C1072 argument](../../claims/Yin_C_A1072_v1.md#argument) | Whole argument in both directions, including empty blocks, common totals, mass, square substitutions and limiting example. |
| [Finding](#finding) | [C1059](../../claims/Yin_C_A1059_v1.md#decision-reviewed-comparison) | Both background conventions and the exact comparison in both directions for normalized Sylvester matrix ranks over any unital ring. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Recorded definition of normalized rectangular Sylvester rank in §2.4. |
