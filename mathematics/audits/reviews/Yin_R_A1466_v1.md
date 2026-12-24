---
author: Yin
---
# Similarity, growth subspaces and escaping logarithmic mass

## Finding

At 2026-12-24T00:00 UTC an isolated agent independent of proof development checked the full statement, argument and examples of [C1507 v1 through its initial decision](../../claims/Yin_C_A1507_v1.md#decision-initial) dated 2026-12-23T23:58 UTC.
The agent received the fixed proposal and its mathematical prerequisites without proposer discussion, defenses or prior findings on this submission.
The argument passes at the stated interfaces.
In particular this finding assumes the closed-power test and assertions (2) and (3) of [C1506 v1](../../claims/Yin_C_A1506_v1.md#decision-initial) at its initial decision.
That premise still requires separate resolution for unconditional acceptance.
The review checks the applications of the other inputs at the scopes below and makes no Task completion finding.

### Single operator

Right multiplication by the common unitary in (3) gives exactly the indicated domain, since the remaining term added to the closed off-diagonal operator is bounded.
The recursion for the upper right entry adds \(\lambda^n U^n XU^{-n}\) to \(Y_n\).
In the first test \(r<1\) forces the second input coordinate to vanish in the limit.
In the second test \(\lambda/r<1\) kills the first diagonal contribution even at the permitted upper growth rate.
For finite integral the affine equation cancels the off-diagonal term under the shear.
Applying covariance also to the inverse identifies the second space with the closed range of the column \((Y,I)^{\mathsf t}\), which is the graph with second coordinate in \(\operatorname{dom}Y\).
Its meet and join with the first coordinate follow from injectivity of the second-coordinate parametrization and density of that domain.

For divergent integral the first output coordinate minus the first diagonal contribution stays bounded, so multiplication by \(H_n\) forces the second output coordinate to zero.
Conversely the proposed inputs give outputs \((v,H_nv)\) and have bounded norms.
These estimates survive trace-preserving enlargement by the matrix units.
At a circle of zero Brown mass the closed disk and closed exterior have full union and Brown-null intersection.
The Brown lattice laws and faithfulness therefore force distinct growth projections for every logarithmically integrable candidate there.
Two-sided covariance transports equality of the corresponding right ideals, contradicting this distinction.
Compression preserves membership by the [logarithmic ring property](../literature/HS07/Yin_U001.md#affiliated-logarithms), and normalizing the nonzero corner trace preserves finiteness.

### Limits and separation

The [singular tail comparison](../../claims/Yin_C_A1504_v1.md#truncating-the-positive-logarithm) with norm error one and rank error zero bounds the tail of \(|T_n|\) between half the tails of \(Y_n\) at \(R+1\) and \(R-1\) for \(R>1\).
This checks tightness in the single case and the first factor \(1/2\) in (1) after reciprocal thresholds, including atoms by threshold dilation.
For each fixed input, strong convergence with the common bound gives weak convergence of the laws of \(H_n\).
The open cut at \(2\epsilon\) therefore bounds the mass of \(H\) on \([0,\epsilon]\) by the supremum of the corresponding masses of \(H_n\) below \(2\epsilon\).
Spectral comparison from \(H\le H_n\) gives the reverse limiting inequality without exchanging the family supremum with pointwise convergence.

In both cases the second space is parametrized by \((I,H)^{\mathsf t}\), including \(H=0\).
Normalizing this column gives (4) and trace \(1/2\) for \(f\).
In the ultraproduct the trace dimension formula equates the two complementary meets since the two traces sum to one.
The kernel in the second corner contributes exactly half the zero mass of the ultraproduct of \(H\).
Continuous cutoffs apply on a common compact interval, and the sequence chosen within \(1/j\) of each supremum at scale \(1/j\) realizes the lower bound for every free ultrafilter.
This verifies attainment after passage to the ultraproduct.
The distance is \(\|H\|/\sqrt{1+\|H\|^2}\).
The strict alternatives of C1342 suffice since finite \(\Delta\) allows a larger spacing in \((\log 2)\mathbb N\), while infinite \(\Delta\) exceeds every spacing.
No norm assertion at equality is needed, and the limiting tail vanishes exactly for \(\Delta=0\).

### Group examples and sources

The padded Gram operator has the squared positive singular values of \(B\) with all added and kernel directions assigned value one, giving \(d\tau\log A=2\mathcal P_G(B)\) even for a zero matrix.
The fixed coefficient bound controls the positive logarithm.
The centered diagonal calculation in C1343 gives scalar freeness with the normalized trace, and its [relative inverses](../literature/JZ19/Yin_U001.md#regular-closure-definitions) handle a nontrivial kernel.
For injective \(B\) each elimination is an invertible congruence of a positive affiliated unit.
The diagonal pivot is the Gram operator of a column of an injective square root, hence injective, and the remaining block is again a positive unit.
This uses only [scalar division closure in the ambient affiliated ring](../literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra).

C1114 gives the divergent scalar with \(d=1\), where the single letter on the second diagonal list is conjugated by the first.
Failure of [A0004](../../tasks/Yin_T_A0004_v2.md#contract) gives nonintegral rank by subtracting kernel dimension from the number of columns.
This matches C1396 at \(k=1\), preserving finite presentation and torsion-freeness through the free product.
The cited interfaces supply these examples and the analytic inputs at the indicated scopes.
I found no missing source needed for these deductions and did not re-audit the underlying example constructions or the original proofs of the cited literature.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1507_v1.md#statement) | All six equivalences, graph and corner claims, both limiting masses, uniform criteria and group examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1507_v1.md#argument) | Full deduction from the stated premises through the two growth tests, escaping mass and algebraic realization. |
| [Finding](#finding) | [C1506](../../claims/Yin_C_A1506_v1.md#decision-initial) | Closed powers, covariance and Brown identification assumed at the stated scope only. |
| [Finding](#finding) | [C1505](../../claims/Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Brown traces and lattice operations at a null circle. |
| [Finding](#finding) | [C1342](../../claims/Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Inverse limits, affine solution, small tails and strict spacing alternatives. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#tracial-ultraproducts) | Bounded representatives, quotient calculus and ultralimit trace. |
| [Finding](#finding) | [C1343](../../claims/Yin_C_A1343_v1.md#decision-reviewed-integer-columns) | Dyadic unitary, scalar freeness and kernel correction in the regular closure. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Unconditional injective integral scalar and divergent logarithm in a finite presentation. |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Conditional injective divergent matrix with trivial central subgroup and finite presentation. |
