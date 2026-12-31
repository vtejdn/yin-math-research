---
author: Yin
---
# Independent review of the finite kernel tests with auxiliary group coordinates

## Finding

At 2026-12-31T23:21 UTC I found the full statement and argument of [C2843 v1](../../claims/Yin_C_A2843_v1.md#statement) valid on the specified inputs.
I reviewed the working revision as an isolated agent outside proof development, with the fixed mathematical text, the indicated supporting results and their invoked arguments, and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I saw no prior findings or development discussion.
This review checks the use of the supplied mathematical results and the new reasoning, without reopening those results or their underlying source audits.
I found no missing direct input in the extension.
The conclusion concerns the stated families and tests, leaving the unrestricted determinant questions open in this review.

### Rings and ranks at an arbitrary level

At each step the old letters have trivial new labels.
Commuting the new letters past the old ones leaves the new part of a kernel word equal to the identity by the imposed relations.
Closure under relative inverses and uniqueness therefore identify the new coefficient ring with the entire predecessor ring.
At actual groups the predecessor acts in the first tensor factor, so its matrix ranks with summed traces are preserved and [C2840 (1)](../../claims/Yin_C_A2840_v1.md#comparing-with-an-independent-group-coordinate) applies even to its affiliated coefficients.
The new tuple degrees come from the last group alone.

The common convex quotient preserves the inclusions because equality of predecessor ranks identifies the rank-zero ideals on restriction, also at the subsequent standard part.
The rank bound on sums of squares preserves positive definiteness.
In particular a representative of a coefficient projection gives a projection lift by taking its range projection.
Full ordered rank in a corner kills both complementary supports of a square matrix by faithfulness, giving the required inverses and stable finiteness.
The first inequality of [C1587 (7)](../../claims/Yin_C_A1587_v1.md#ranks-and-upper-integrals-in-one-ordered-space) applies after lifting the leaves and computing by relative inverses.
When the inversion inputs and final center are units, its right side is zero, so the final boundary is a unit.

For \(c=s(p)>0\) each nonzero homogeneous term is a corner unit of real rank \(c\).
In [C1582 (2)](../../claims/Yin_C_A1582_v1.md#tables-retaining-exact-comparisons) its coefficient has that same rank by multiplication by the inverse ambient word.
Thus \(k\) distinct labels give normalized rank at least \(1/k\).
For compression, reversing the two diagonal multiplications in C2843 inserts \(p\) on either side of the unshifted degree block, which fixes it.
The two product inequalities give equality of ranks.
Splitting the degree image as a transverse group and one infinite cyclic factor, take lifts \(w_\alpha t^i\) in that order.
For a fixed interval, the transverse compression is then the compression of the matrix with blocks \(\operatorname{Ad}_{t}^{i}(C_{j-i})\) for \(X=\sum C_jt^j\).
The transverse boundary fraction tends to zero, with singleton boxes in transverse rank zero.
The remaining interval boundary fraction tends to zero even with the fixed factor \(1/c\), giving [C814 (3)](../../claims/Yin_C_A0814_v1.md#a-laurent-series-realization).

Every nontrivial finitely generated subgroup has such a direction, and elimination over \(F\) covers the trivial subgroup.
[C814](../../claims/Yin_C_A0814_v1.md#statement) therefore gives integrality and maximality on each subgroup.
For a rational value the normalized rank is the rank of the bordered matrix over \(F*M\) minus the size of its invertible pivot.
Thus each nonzero scalar in the generated division closure has full normalized rank.
This assertion is confined to that closure.
The ambient auxiliary corner may have projections of arbitrarily small positive rank.
Relative inverses lift the degree-kernel coefficients, so distinct-degree separation gives the same \(1/k\) bound for their nonzero terms.
[C1588](../../claims/Yin_C_A1588_v1.md#uniqueness-from-maximality) supplies Hughes freeness and uniqueness.

### Group operations and the ordered comparison

The [subgroup proof of C2836](../../claims/Yin_C_A2836_v1.md#subgroups-and-the-older-class) still applies to intersections in unions, the orbit of small total boundary and the restricted tree actions.
For rule 3 substitution of a finite tuple preserves eventual agreement on each word, and the generated subgroups inherit the embeddings.
The stages needed for these subgroups have a common ordinal bound since the chosen inputs form a set.

The separate induction for extension quantifies over all finite levels at once.
The hypotheses just checked restrict to subgroups, so [C2831](../../claims/Yin_C_A2831_v1.md#cosets) and [C2832](../../claims/Yin_C_A2832_v1.md#tree-actions-of-the-covers) use precisely the earlier subgroups in rules 1 and 2.
In a directed union each rational expression uses finitely many labels and the sections agree by generation.
For rule 3 the new group coordinate commutes with the predecessor, including \(p\), so (2) preserves the pulled-back action and twists.
Its distinct labels remain distinct by injectivity of \(\iota_j\).
The induction stage decreases from \(M\) to \(J_j\) even though the list grows by one.
Elimination over the resulting embedded division ring gives ordered rank \(r_j(X_j)\theta\) with the same \(\theta=\bar\rho(p)\).
The fixed representative words give eventual multiplicativity by the single relation for each pair.
Using predecessor representatives of the original summands in (1) now bounds \(\bar\rho(X)\) above by \(r_j(X_j)\theta\).
The real cut is \(s(X)/c\) since any strict comparison of \(s(X)\) with \(a c\) for rational \(a\) forces the same comparison of \(\bar\rho(X)\) with \(a\theta\).
This checks the hypotheses of [C2842](../../claims/Yin_C_A2842_v1.md#lifting-an-ordered-comparison) before using its extension conclusion.

### Original comparisons and strict enlargement

Only the original kernel needs the gap for the finite block decomposition.
In each required embedded division ring the second inequality of C1587 (7) controls the inverse boundary cost from the controlled leaves and inverse costs, with zero defects.
[C1586, consequence 1](../../claims/Yin_C_A1586_v1.md#consequences) thus places the ring in the original controlled subring.
For [C1587](../../claims/Yin_C_A1587_v1.md#the-logarithmic-estimate) this gives the orbit rank formula and the bound for both \(X\) and \(X^\dagger\).
The original trimming and grid arguments need only these estimates and the finite integer formulas.
For [C2828](../../claims/Yin_C_A2828_v1.md#reduction-of-the-matrix) the full blocks give coordinate differences involving at most two conjugates, and the Schur complement uses the stated row restriction after the common shifts.
The controlled sections transport by conjugation and suffice for both reductions.
The inner inverse and the two zero-cost projections then control \(X^\dagger\) without a section on the whole group.

The original vanishing bits identify the coefficient rings and twists, hence the standard part division rings by uniqueness.
The sections wherever needed agree on rational expressions.
For a fixed formula the increasing open bounds admit a uniform constant on a compact fiber.
Projecting the closed failure set then gives a finite-coordinate neighborhood, also for uncountably many auxiliary tables.
Finite subcovers and finite subsystems retain the original instance hypotheses and types of tests, with no test of an auxiliary product.
An enumeration with uniform word decisions allows dovetailing the finite lists and their conditions, including repetitions, without recognizing embeddings or waiting for the enumeration to end.

In [C2830](../../claims/Yin_C_A2830_v1.md#realizing-only-the-required-degrees) the length bound is needed only for the original tuple choices, including the additional finite comparisons of C1588.
The integral tests on \(N^J\) still give the error \(2M\alpha^{1/J}\) in the small-error case and the exact integer selection at zero by the strict \(1/4\) comparison.
The original positive-singular-value convention, large-error bound and specialization to \(N=1\) are unchanged.

Finally the base graphs have all edges across sites and respectively zero or one edge within each site.
The site permutations preserve these graphs, giving the [C2838 systems](../../claims/Yin_C_A2838_v1.md#projection-through-a-graph-product) down to \(Q_0=1\).
C2840 and C2836 place the covers in the earlier class with the required comparison.
The [finite section recursion](../../claims/Yin_C_A2839_v1.md#sections-at-a-finite-depth) and the free product normal form decide the marked words uniformly, including depth zero.
The covers converge to the locally indicable [group of C2833](../../claims/Yin_C_A2833_v1.md#statement), so rule 3 applies while [C2836 excludes the limit](../../claims/Yin_C_A2836_v1.md#exclusion) from the earlier class.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2843_v1.md#statement) | All group operations, comparison scopes, effectiveness hypotheses and strict enlargement. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2843_v1.md#argument) | Entire proof and the use of the specified inputs, including the corners without a coefficient gap, simultaneous induction and finite extraction. |
