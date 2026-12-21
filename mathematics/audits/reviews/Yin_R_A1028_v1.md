---
author: Yin
---

# Independent review of column exchange and recovery of unbounded marked observations

## Finding

At 2026-12-21T11:11 UTC I found that the [argument of C1071 v1](../../claims/Yin_C_A1071_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1071_v1.md#statement).
I checked the working file with Git blob hash `074cf72b7d9722093fc8e42fa4cfa18bcedc8957`.
The exchange assumption ranges over all fitting backgrounds.
Uniqueness concerns the generated realization determined by the potential.
This finding makes no assessment of Task completion.

I reviewed the mathematics for Yin in an isolated agent context and took no part in developing or repairing the proof.
I received the objective, the fixed Claim, its input scope and the applicable rules.
I formed my initial findings from the statement, argument and mathematical inputs before consulting assessment tables or earlier reviews.
I received no proof-development dialogue, author defense or prior verdict.

### Integrating the columns

I checked the unitary changes, homogeneity, splitting and stacked column identity in C1068 before its boundedness assumption.
Completing the square in (5) uses an allowed linear substitution in both the mark and the remaining fitting variables.
In (6) the cross terms involving \(v^*Bz\) cancel, and stacking with separate fitting variables gives the sum of the two costs even though they share a mark input.

Adding fitting columns and merging proportional ones make the integrand decreasing and bounded by \(q(C)\).
Exchange at the preceding background permits each adjacent transposition, and the later fitting columns change only by permutation.
The costs in a step of size \(h\) are bounded by those at the two full block endpoints since the missing portions of the step can be added as fitting columns.
The resulting upper and lower sums converge to the same integral, proving (7) for any width.
The empty background thus gives \(P\) directly, including additivity on independent blocks, the value \(\log 2\) at the unit and the quadratic bound at zero.

### Symmetry and comparison

The change of variable \(s=r/(1+t)\) covers every interval with positive endpoints as \(r,h\) vary.
In the resulting integral the mean of \(sf(s)+g(s)\) with weight \(ds/s\) equals \(p\).
Monotonicity of \(f\) and \(g\) bounds the right and left means in opposite directions by the endpoint values in the limit.
This proves (8) pointwise.
The two applications of (6) have nonnegative excesses summing to zero by (8), hence give adjoint symmetry after scaling and integration.
Dependence on \(X^*X\) then yields dependence on \(XX^*\), and adding a square witness increases the increment by a nonnegative gain.

After taking adjoints the two hypotheses of C1059 give exactly the observation inequality and the background identity in (9).
Removing \(aI\) leaves a fitting scale \(a/\sqrt{1+a^2}\) and mark cost factor \(a^2/(1+a^2)\).
The substitution \((d,z,v)\) has zero residual on the left and uses the entire right cost as its variable cost.
It is linear over the original algebra in the permitted variables.
The limit in \(a\) therefore establishes the full comparison.
The reverse implication from a potential to exchange uses column permutation invariance, which follows from comparison in both directions by a scalar unitary.

### The realization and recovery at zero

C1066 applies to \(P/\log 2\) by the bound at zero.
Polar decomposition matches the two spectral measures off zero with summed traces, and zero contributes nothing to the logarithm.
The error in the empty-background integrand is at most \(s q(C^*C)\) by (6).
Monotone convergence on the represented side gives (10), and applying it to \((x^*x)^m\) controls all moments up to order \(4m\).
Conversely the moment condition includes order two.

For (3) the affiliated minimum is attained by \(Z_0\), and the square witness survives substitution of the right minimizer for the marks changed by \(U\).
The minimum has finite trace by domination by \(C^*C\).
The inequality \(UU^*\le I\) and polar decomposition bound the trace after a rectangular contraction, giving substitution.
The summed trace gives splitting on diagonal blocks and the tracial state gives the unit normalization.
In (11) the logarithmic increment from C1062 applies since square integrability implies logarithmic integrability.
The resolvent identity gives \(L(I+tL)^{-1}\), dominated in the spectral integral by the integrable \(L\) even at zero.

Equality of the integrated costs determines the decreasing integrand at every positive parameter by the two one-sided averages.
At zero these averages only give the lower bound on \(Q\).
I checked the square expansion in (12), which permits \(0<t\le 2\delta\epsilon\).
In (13) the identity \((1+\delta^{-1})\delta=1+\delta\) gives the same coefficient for the costs of the new variable and its lower residual.
The two coefficients in (14) form an isometry on the input, and the enlarged mark \(C'\) is tested at the positive parameter \(t^2\).
The extra cost is \(O(\epsilon)\) when \(\gamma=\delta=\epsilon\), uniformly in the chosen \(t\).
This gives the missing upper bound without assuming continuity of \(Q\).
Empty blocks contribute zero throughout.

Finally the empty background forces the potential, and the right derivative in (11) recovers every mark.
Finite single-entry limits imply continuity at zero on entries, so the generator test in C1062 removes the entire invariant term.
The same monotone convergence argument gives square integrability of each image, which suffices for the converse construction.

### Evidence

I checked the applicable arguments against [R1026](Yin_R_A1026_v1.md#finding), [R1018](Yin_R_A1018_v1.md#finding), [R1023](Yin_R_A1023_v1.md#finding) and [R1020](Yin_R_A1020_v1.md#finding), including the use of [C1064](../../claims/Yin_C_A1064_v1.md#the-extension-theorem) and [R1022](Yin_R_A1022_v1.md#finding) for continuous extension in C1066.
For each of those five Claims the text with its initial selector and without the later decision reproduces the reviewed blob hash.
I used the existing inspections of [AP18, §7.2](../literature/Miy26/Yin_U004.md#miy26-u004) and [HS07, author edition pp. 3–7](../literature/HS07/Yin_U001.md#affiliated-logarithms) for affiliated operations and determinant multiplicativity in finite tracial amplifications.
I found these sufficient at those uses and did not re-audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1071_v1.md#statement) | All fitting backgrounds, equivalence of the three conditions, all moments, normalization, continuity, uniqueness and recovery in both directions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1071_v1.md#argument) | Whole proof including (5)–(14), the partition and endpoint arguments, adjoints, comparison, affiliated minima, limits and empty blocks. |
| [Finding](#finding) | [C1068](../../claims/Yin_C_A1068_v1.md#decision-reviewed-marked-systems) | Quadratic substitution and splitting, unitaries, homogeneity, independent systems and stacked marks before any boundedness test. |
| [Finding](#finding) | [C1059](../../claims/Yin_C_A1059_v1.md#definition-of-the-spectrum-of-finite-systems) | Quadratic comparison, dimensions, normalization, zero maps and direct sums. |
| [Finding](#finding) | [C1066](../../claims/Yin_C_A1066_v1.md#decision-reviewed-general-representation) | Both directions of continuous tracial representation on arbitrary unital complex algebras with involution and uniqueness of the generated realization. |
| [Finding](#finding) | [C1062](../../claims/Yin_C_A1062_v1.md#decision-reviewed-scale-decomposition) | Generator test, logarithmic increments with summed traces and spectral integration for affiliated matrices. |
