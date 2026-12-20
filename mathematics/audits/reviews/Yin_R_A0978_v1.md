---
author: Yin
---

# Simultaneous directed bounds for the distance to normal ranks

## Finding

At 2026-12-20T20:00 UTC I independently reviewed for Yin the full [statement](../../claims/Yin_C_A1019_v2.md#statement) and [argument](../../claims/Yin_C_A1019_v2.md#argument) of [C1019 v2 registered at 2026-12-20T19:56 UTC](../../claims/Yin_C_A1019_v2.md#decision-initial).
I worked in a separate initial review context and took no part in proof development.
I received the fixed claim, its mathematical inputs, the applicable rules and the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I saw no proposer discussion, defense or earlier review of this claim.
After forming my findings I compared the relevant independent coverage of C1016 and C1017 in [R974](Yin_R_A0974_v1.md#finding) and [R975](Yin_R_A0975_v1.md#finding).
I checked the required arguments of C1018 v2 directly.

The proof establishes (T) with a single competing rank and the attained minimum (2), including (3), (4) and the unitary example.
I found no unresolved mathematical step in this one-variable result.
This review makes no assessment of Task completion.

### Directed discrepancies

On every common cut C1016 (4) gives the losses of \(\sigma\) at successive powers, starting at \(U_i\) and increasing to \(W_i\).
The corresponding losses for a normal realization are constant because the coefficients and the substituted variable have commuting spectral projections.
In C1017 (1) the sign for \(\rho-\sigma\) therefore gives \((W_i-y_i)_+\) as a supremum.
For \(\sigma-\rho\) it gives \((y_i-U_i)_+\) already at the first power.
The unrestricted formula uses the smaller matrix dimension for rectangular tests and allows both signs separately.
Clearing Laurent exponents by a common power preserves both ranks.

In merging the lists one can keep the labels of \(\sigma\) first.
For each label of \(\rho\) the matching cuts are disjoint, and the remaining cuts have zero loss for \(\sigma\).
Consequently the unlisted finite mass \(z=I_N-y_\infty-\sum_i y_i\) appears only in the second direction.
Thus
\[
 d_+=\tau\left(\sum_i(W_i-y_i)_+\right)=m-A,\qquad
 d_-=\tau\left(z+\sum_i(y_i-U_i)_+\right)=1-H .
\]
All sums of losses are bounded by the terminal masses.
These identities also apply when the original list is empty.

### Conditional allocation and the four values

By C1014 the Bézout equations off the equality cuts make the listed kernel projections disjoint.
Testing every projection of \(C\) identifies their expectations, since those projections belong to \(Z\) by C1016.
The residual projection for the full list of \(\rho\) annihilates every monic kernel by factorization, the equality cuts and faithfulness as in C1018.
If \(B\) carries no probability without point masses, the spectral law of the substituted variable is supported on countably many atoms.
At an atom \(\lambda\), the residual lies under \(I_N-r_\lambda\), since every term of the join defining \(r_\lambda\) forces a monic kernel there.
This verifies the generic event bound even for a list omitting some finite labels.

The equivalence after (5) keeps the coordinate bounds \(x_i\le h_i\) in force on both sides.
C1018 (3) supplies the lift for the subset inequalities.
The conditions on \(q_i\) alone would impose no separate cap smaller than the event capacity.
All applications in the proof impose the caps explicitly.
For the lift, finite trace pairings characterize expectation by C839.
The weak-star compact intervals and finite separation argument of C1005 apply to each finite collection of pairings.
For nonnegative step multipliers the maximum upstairs assigns the unit on each piece to an eligible maximizer.
Integrating the conditional subset bound on the active indices above each threshold gives exactly the upper bound by this maximum, excluding separation.
Thus the lift also works for a countable list with unused mass.

For a finite prefix \(P\), submodularity and feasibility force unions of tight sets to be tight.
A coordinate below its cap remains in a tight set, which may be intersected with \(P\) while the outside coordinates vanish.
The union \(J\) of these sets gives the upper bound \(g(J)+\sum_{i\in P\setminus J}h_i\) with equality.
All comparisons are measurable in \(C\), so the deficit supremum precedes the trace.
The empty set permits a zero deficit.
For countably many labels the supremum need not be achieved by a finite subset, for instance with zero root events and infinitely many strictly positive scalar caps.
The attained maxima are the allocation totals.

Zero extension preserves every finite inequality by monotonicity.
The product of weak-star intervals is compact and finite inequalities are closed.
Along a convergent subnet the trace of each sublist sum converges by the uniform tail bound \(\sum_{\rm tail}\tau(h_i)\to0\).
Normality gives convergence of both the partial cap sums and the increasing finite deficit maxima.
The same subnet thus attains every prescribed nested maximum.
Splitting a coordinate preserves feasibility in both directions since including both copies leaves the event union unchanged.

### Attainment and the interval test

Capping finite weights by \(W\) without the generic weight, or by \(U\) with it, gives \(A\le a\) and \(H\le b\).
Interchanging the two caps in this pair of allocations gives \(A+H\le s\).
For a split allocation let \(p,r,t\) denote the traces assigned to the first parts, remainders and generic coordinate.
C1018 selects roots measurably by nested squares and finite division, followed by Borel membership in \(B\).
On the generic part its countably disjoint choices avoid all monic equations in the atomic case.
In the other case product integration gives zero kernel for each monic polynomial because the independent law gives zero mass to each finite root set.

Completing the densities in \(D\) with the remaining mass at a scalar in \(B\) preserves the trace of every element of \(N\).
The weighted corners have faithful traces on their supports, and the product variable is normal and affiliated even for unbounded selections.
Its spectral projection at zero vanishes in the Laurent case.
The prescribed kernel and generic contributions give \(A\ge p+r\) and \(H\ge p+t\), since the first parts fit under both caps.
In particular \(A+H\ge 2p+r+t\).
Both orders give \(p=R(U,0)\) and \(p+r+t=R(W,1)\).
The middle total is \(a\) in the first order and \(b\) in the second.
Hence (7) forces precisely \((a,s-a)\) and \((s-b,b)\), regardless of extra matches from the scalar completion.

For interior convex combinations both product trace weights are positive.
The common cut coordinates and generic weight are affine by C1016, while the two capped rewards are concave.
Their lower bounds on the segment already sum to \(s\), forcing equality in both.
In particular \(s-b\le a\).
The other three pairwise comparisons between the lower and upper endpoints in the interval test are exactly (T).
Setting \(\alpha=\beta\) gives (2) with attainment even for a singleton segment.

For \(a_\infty=I_N\) both maxima with generic cap one equal one.
For unrestricted spectra the full finite caps are feasible on their supports, yielding \(R(W,0)=m\) and \(R(U,0)=\sum_{i,j}\tau(w_{i,j})/j\).
These substitutions give (3) and (4).
In C1018 the two distinct irreducible quadratics have unit-circle roots exactly on the lower interval of mass \(1/2\).
Their equal length-one weights sum to one, so either finite maximum is \(1/2\) by using one whole weight on that event.
Equation (3) then gives \(1/2\).

### Source scope

I checked the [Bach comparison](../literature/Bac13/Yin_U001.md#bac13-u001) against [Propositions 3.2 and 3.3, printed pp. 21–22](../../literature/pdf/Bac13--arxiv-v2.pdf#page=23) of arXiv:1111.6453v2.
The finite cap calculation also merits direct attribution to [Proposition B.4, printed p. 155](../../literature/pdf/Bac13--arxiv-v2.pdf#page=157).
With \(F=g\) and upper bounds \(z_i=h_i\), that proposition gives exactly the minimum over subsets of each prefix and the intersection with the coordinate upper bounds.
The minimum is nondecreasing by monotonicity of \(g\) and nonnegativity of the caps, so the greedy increments of Proposition 3.2 are nonnegative.
This comparison concerns the finite scalar calculation.
The submitted proof supplies that calculation and the countable conditional argument locally.
I found no unverified external premise and did not re-audit the external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1019_v2.md#statement) | Both rings, arbitrary allowed Borel set, all four values, simultaneous bounds (T), attained distances and example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1019_v2.md#argument) | Whole proof including (5) through (7), finite and countable allocations, unlisted mass, both orders, convex mixtures and all specializations. |
| [Finding](#finding) | [C1018 spectral values](../../claims/Yin_C_A1018_v2.md#admissible-spectral-values) | Normal affiliated realization, trace inclusion, allowed sets and generic event. |
| [Finding](#finding) | [C1018 roots](../../claims/Yin_C_A1018_v2.md#root-events) | Borel selection and countable choices on the generic event. |
| [Finding](#finding) | [C1018 necessity](../../claims/Yin_C_A1018_v2.md#necessity) | Constant losses, disjoint kernels and residual projection. |
| [Finding](#finding) | [C1018 allocation](../../claims/Yin_C_A1018_v2.md#allocating-the-trace) | Finite and countable conditional lifting, including repeated events and totals below the identity. |
| [Finding](#finding) | [C1018 realization](../../claims/Yin_C_A1018_v2.md#normal-realization) | Weighted product, generic component, trace and Laurent inverse. |
| [Finding](#finding) | [C1018 example](../../claims/Yin_C_A1018_v2.md#two-polynomials-competing-on-one-event) | Distinct irreducibles, unit-circle events and weights. |
| [Finding](#finding) | [C1017](../../claims/Yin_C_A1017_v1.md#distances) | Unrestricted directed formula, central tests and rectangular normalization. |
| [Finding](#finding) | [C1016](../../claims/Yin_C_A1016_v1.md#parameters-and-representation) | Power losses, full supports, countability, terminal masses and product traces. |
| [Finding](#finding) | [C1016 common labels](../../claims/Yin_C_A1016_v1.md#convex-structure) | Subdivision on equality cuts and affinity including the generic mass. |
| [Finding](#finding) | [C1014](../../claims/Yin_C_A1014_v1.md#factoring-on-central-cuts) | Coprimality and monic factorization on cuts. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) | Trace characterization and faithfulness of expectation. |
| [Finding](#finding) | [C847](../../claims/Yin_C_A0847_v1.md#recovery-by-three-kernels) | Commuting spectral coordinates for the central coefficients. |
| [Finding](#finding) | [C1005](../../claims/Yin_C_A1005_v1.md#separation-and-the-value-of-the-support) | Weak-star compactness and separation in the conditional lift. |
| [Finding](#finding) | [Bac13](../literature/Bac13/Yin_U001.md#bac13-u001) | Comparison with the finite greedy calculation in Propositions 3.2 and 3.3. |
| [Finding](#finding) | [Bac13 Appendix B](../../literature/pdf/Bac13--arxiv-v2.pdf#page=157) | Attribution for the scalar cap formula in Proposition B.4. |
