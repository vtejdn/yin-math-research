---
author: Yin
---

# Independent review of the finite-system comparison and the scope of the matrix inequalities

## Finding

At 2026-12-21T10:11 UTC I found that the [argument of C1059 v1](../../claims/Yin_C_A1059_v1.md#argument) proves its full [statement](../../claims/Yin_C_A1059_v1.md#statement).
I checked Git blob `15baceab7821543eff5d2e26eae0994e9e76f160`.
For quadratic cost the classification concerns precisely the points satisfying the scalar boundedness test.
The topology assertion uses common bounds.
Neither finding here assesses completion of A0009.

I worked for Yin in a separate agent context and took no part in developing or repairing either argument.
I received the two review scopes, their mathematical inputs, the applicable rules and the human objective.
I formed the initial findings from the mathematics before reading the assessment tables or consulting earlier reviews of the inputs.
I received no proof-development dialogue, author defense or prior verdict on these arguments.

### Exact constraints

The zero-width summand permits the addition of zero rows, so comparison with the zero observation gives nonnegative gains even with empty blocks.
With empty backgrounds the exact comparison gives both product bounds.
The inclusion of the first input kills the lower row block of a triangular matrix and restricts its upper row to \(M\).
This bounds the second gain below by \(V(M)\), as required for the rectangular triangular axiom.
In the reverse direction the two block operations are invertible over any unital ring.
The resulting lower triangular partition has diagonal blocks \(T\) and \(\binom{DX}{S}\).
The rank of the latter dominates that of \(\binom{S}{C}\) by factorization.
This proves the comparison for arbitrary \(X\) without adjoint invariance.
I checked the normalization and all the axioms against [JZLA20, §2.4](../literature/JZLA20/Yin_U001.md#rank-and-closures), using the unit's inspection of arXiv v4, pp. 8–11.

### Slopes and the trace

Equality of Gram matrices gives two comparisons even for a nonproper cone.
The two scalar changes in (7) saturate the background inequalities in opposite directions.
Normalization fixes the increasing additive function of \(\log(1+s)\), and direct sums supply the factor \(n\) in (8).
The scalar bound with \(b=\sqrt h\,1\), the row inequality from pairwise differences and subadditivity control every increment in direction \(Q\) by \(O_Q(h)\).
This gives continuity along the translated positive rays and finite right slopes at their endpoints.

For \(d_P\) the diminishing-increment inequality survives division by \(h\) and passage to the right limit.
The two sides of the displayed identity for \(sA_1+A_2\) must then be constant in \(s\), since the secant on the right increases as its length decreases.
The increment on the left lies between \(d_P(A_2)-s d_P(A_1)\) and \(d_P(A_2)\).
Thus the additivity step includes the endpoint without assuming a derivative on the whole vector space.
The difference construction is well defined by cross addition.
Diagonal signs and direct sums identify the zero-background functional with the summed amplification of one state.

I checked (9) on the dense quotient and the norm estimate for \(d_P\) before any use of traciality.
The positive difference \(\tau-d_{t^2a^2}\) has mass at most \(t^2\tau(a^2)\).
The represented \(X^*QX\) stays bounded near zero, so both signs of \(t\) force the commutator coefficient to vanish.
The cone spans the algebra, giving traciality.
Adjoint isometry now gives bounded right actions whose orbit of the identity is dense.
This gives separation, and separate weak continuity extends the trace identity.
I checked these steps and the proof of the rectangular rank axioms in C844 against [R798](Yin_R_A0798_v1.md#finding), including its bounded GNS source check.
The last-output projection on the closure of the triangular range accounts for the second diagonal rank, and its kernel accounts for at least the first.
Elementwise bounds suffice for the actions, and each rank test involves only finitely many represented entries.

### Determination and converse

In (10) both functionals extend to the represented norm closure, where \(H\ge I\) has an inverse.
Cyclicity gives the graph projection trace \(n\), exactly the mass supplied by (8) on \(Y^*\Pi Y=H\).
The positive difference therefore vanishes on the whole corner.
The indicated corner element pulls back to \(Q\), with trace as in (11).
The right slopes at the two endpoints bound each secant, so integration of the continuous right slope determines the value on each ray.

In the converse the positive segment has a uniform lower bound, justifying the differentiated logarithm series.
Cyclicity cancels the congruence factors.
The contraction gives \(KK^*\le I\), and cyclicity matches the traces of positive powers on the two matrix sizes.
Approximating \(\log(1+x)\) by polynomials with zero constant term preserves that equality.
This verifies the comparison and, together with (9), the exact norm test.
An algebraic sum-of-squares bound persists under multiplication by \(b\) on the right of each factor.

The comparison inequalities are linear in the values and survive the stated pullbacks.
Common entry bounds give a common compact spectral interval for each test, including for a mixture of two laws.
Polynomial approximation and the uniform scalar error \(hR_a^4/2\) give the two directions of continuity, using polarization for general entries.
The positive moments determine the measure together with its total mass, and the normalized logarithm tends boundedly to the indicator of positive spectrum.
For a map with zero output rows and \(n\) inputs the value and rank vanish while the singular measure is \(n\delta_0\), consistent with the zeroth moment convention.

## Scope of L163

At 2026-12-21T10:11 UTC I found the corrections in [L163 v2](../../ledger/Yin_L_A0163_v2.md#algebraic-points), Git blob `dbcb477daabd0aac2b88ecd4c44e368f85aae90c`, supported at their stated scope.
I compared them with [v1](../../ledger/Yin_L_A0163_v1.md#proposition-unification-and-defect-limits), Git blob `1b65cc36b04389b02865052de86d252b8f16156d`.
This separate check covers the corrected uses of the definitions, finite-scale argument, endpoint and reductions.
It does not certify the other milestone summaries or proposed problems in v1.

The duplicated common rows reduce by invertible operations to the stated triangular test for (S4).
Evaluation at \(i\) separates \(t-i\) from its adjoint.
Ordinary rank after entrywise normalized trace satisfies (S1)–(S4) and gives zero on both off-diagonal matrix units and one on their product.
The full pivot and its augmented row have equal rank in the same fiber.
The unequal weights on two summands also distinguish pullback from invariance.

For the finite-scale congruence the path of positive Gram matrices gives zero log determinant for the unitriangular factor.
The two affiliated operations leave \(QBP\), with its initial support orthogonal to that of \(N\) and its final support orthogonal to that of \(M\).
The remaining orthogonalities follow from the direct sums.
The rank calculation thus works for fractional projection traces.

Removing the kernel term leaves exactly the decreasing positive-spectrum integral, with divergent negative limit for \(e^{-1/x}\).
The scales \(a=e^{-\beta_1}\), \(b=e^{\beta_2-\beta_1}\) satisfy the two requirements of C837, and the boundedly invertible metric has a bounded corner logarithm.
The product limit is [C1058, argument (2)](../../claims/Yin_C_A1058_v1.md#argument) in local \(L^1\).
At zero for \(B(z)=z\), \(A=2\), the difference vanishes at every scale while the proposed pointwise limit is \(\log 2\).
On the polynomial algebra a maximal nonzero minor gives the generic rank off a finite set, so diffuse laws can agree on all ranks and differ on moments.
The triangular product rule in C841 uses the two specified actions.
I compared the cited inputs at these uses with [R798](Yin_R_A0798_v1.md#finding), [R791](Yin_R_A0791_v1.md#finding), [R1017](Yin_R_A1017_v1.md#finding), [R993](Yin_R_A0993_v1.md#finding) and [R795](Yin_R_A0795_v1.md#finding).
I used existing source inspections without a new audit of the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |
| [Scope of L163](#scope-of-l163) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1059 statement](../../claims/Yin_C_A1059_v1.md#statement) | Both backgrounds, all hypotheses and conclusions, boundedness, pullback, affinity, topology, specialization and singular measures. |
| [Finding](#finding) | [C1059 argument](../../claims/Yin_C_A1059_v1.md#argument) | Whole proof in both directions, including the cone, slopes, trace, graph corner, logarithmic calculus and limits. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Definition of normalized rectangular Sylvester rank in §2.4. |
| [Finding](#finding) | [C844 representation](../../claims/Yin_C_A0844_v1.md#which-germs-occur) | Bounded left and right actions, separating vector and faithful normal tracial extension. |
| [Finding](#finding) | [C844 ranks](../../claims/Yin_C_A0844_v1.md#ranks-and-rational-charts) | Product, sum and triangular bounds for the tracial rank of each finite test. |
| [Scope of L163](#scope-of-l163) | [L163 v2 algebraic points](../../ledger/Yin_L_A0163_v2.md#algebraic-points) | Axioms, counterexamples, bordered rank and pullback. |
| [Scope of L163](#scope-of-l163) | [L163 v2 elimination](../../ledger/Yin_L_A0163_v2.md#triangular-elimination-on-supports) | Affiliated operations, support orthogonality and positive path for the determinant. |
| [Scope of L163](#scope-of-l163) | [L163 v2 limits](../../ledger/Yin_L_A0163_v2.md#limits-and-the-scope-of-the-reductions) | Residue, two scales, product limit, diffuse laws and triangular evaluations. |
| [Scope of L163](#scope-of-l163) | [L163 v1 Definition 1](../../ledger/Yin_L_A0163_v1.md#definition-submodular-matrix-functionals) | (S1)–(S4), including the adjoint requirement. |
| [Scope of L163](#scope-of-l163) | [L163 v1 Definition 2](../../ledger/Yin_L_A0163_v1.md#definition-scaled-tracial-logarithmic-functionals) | Normalization of the scaled logarithms and the tracial rank. |
| [Scope of L163](#scope-of-l163) | [L163 v1 Proposition 1](../../ledger/Yin_L_A0163_v1.md#proposition-exact-finite-scale-identities) | Finite-scale conditional and triangular calculations at the corrected determinant step. |
| [Scope of L163](#scope-of-l163) | [L163 v1 Proposition 2](../../ledger/Yin_L_A0163_v1.md#proposition-unification-and-defect-limits) | Final rank elimination and the reductions qualified in v2. |
| [Scope of L163](#scope-of-l163) | [L163 v1 principles](../../ledger/Yin_L_A0163_v1.md#refined-axioms-milestones-and-touchstones) | Corresponding interpretations of (C1)–(C5) only. |
| [Scope of L163](#scope-of-l163) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Axioms without adjoint symmetry. |
| [Scope of L163](#scope-of-l163) | [C844 ranks](../../claims/Yin_C_A0844_v1.md#ranks-and-rational-charts) | Bordered differences at a fixed rank and rank on affiliated columns. |
| [Scope of L163](#scope-of-l163) | [C844 residues](../../claims/Yin_C_A0844_v1.md#residues-and-normal-variations) | Kernel subtraction and extended limit. |
| [Scope of L163](#scope-of-l163) | [C844 law](../../claims/Yin_C_A0844_v1.md#which-germs-occur) | Recovery of moments from metric data. |
| [Scope of L163](#scope-of-l163) | [C837](../../claims/Yin_C_A0837_v1.md#projecting-a-solution-space) | Positive boundedly invertible metric and two-scale hypotheses. |
| [Scope of L163](#scope-of-l163) | [C1058 hypotheses](../../claims/Yin_C_A1058_v1.md#statement) | Full values and one finite logarithm. |
| [Scope of L163](#scope-of-l163) | [C1058 argument](../../claims/Yin_C_A1058_v1.md#argument) | Local convergence (2) and cyclic trace derivative. |
| [Scope of L163](#scope-of-l163) | [C1034](../../claims/Yin_C_A1034_v1.md#statement) | Power ranks on the constructible spectrum in the polynomial case. |
| [Scope of L163](#scope-of-l163) | [C841](../../claims/Yin_C_A0841_v1.md#statement) | Specified bimodule actions for triangular maps. |
