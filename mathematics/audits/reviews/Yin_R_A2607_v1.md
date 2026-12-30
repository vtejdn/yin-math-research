---
author: Yin
---
# From a repeated-phase rank gap to a scalar kernel of dimension below one half

## Finding

At 2026-12-30T22:55 UTC an isolated agent who took no part in the proof development independently checked the full [statement](../../claims/Yin_C_A2626_v1.md#statement) and [argument](../../claims/Yin_C_A2626_v1.md#argument) of C2626 v1.
The initial inputs were the fixed mathematics, the A0006 v2 contract and the applicable rules.
The reviewer saw no earlier findings or development discussion.
The argument establishes the stated implication, including the strict upper bound and both applications.

The Fourier supports of the finitely many projection entries generate a countable subgroup.
Decomposition over right cosets preserves each scalar trial and the dimensions of the intersections and of the eventual scalar kernel, including on passing back from the smaller wreath product.
Complementing both spaces and the trial adds \(d-\dim_G V-\dim_G W\) to both sides of the gap.
The zero and full trials force \(i,j>0\), and C2625 (3) forces both singleton dimensions to be at least two.

The two stacks in C2470 use only bounded convolution coefficients and the inverse lamp, so C1376 (4) applies to every finite observation.
Duplicating the phase at \(x\) still gives rational minors in independent variables.
For distinct choices at \(x\), subtracting the two vanishing inner products in C2470 gives orthogonality between the first and second singleton images at the respective choices.
Conditionally on the exterior, the ranges of the two phase-averaged observation projections are therefore orthogonal by Fubini.
The dimensions of the sums from two samples on each side are deterministic, each at least two and together at most five.
One side thus has a plane unchanged by resampling its own phase, with the same side available everywhere by covariance.
If that plane were fixed, the lifts from the changed field in C2470 (8) would give every one-site vector in the plane, while the kernel is the graph of \(Z^*\) on \(I\).
Rank-nullity would attain the scalar bound.

For a finite observation \(F\) on \(I\), the adjoint \(F^*\) identifies \(\operatorname{ran} F\) with the sum of the corresponding \(K_x\), taking the projected site blocks to those planes.
Thus even incidence of the two overlap lines is detected by rational rank tests.
Along a nonidentity occurrence \(s\), the nonincreasing integral increments after the first plane are at most one and cannot reach zero since the dimension is at least \(ni\).
Coincident incident lines would propagate along the orbit through the identity, producing a rank-one projection whose expected diagonal traces are constant on every infinite right orbit of \(s\).
Their sum could not be one.
Consequently the \(n+1\) successive lines spanning \(n\) planes are independent, excluding all powers with exponent of absolute value at least two.

A disjoint pair gives a lift vanishing at the second site, hence invariance under changing its phase.
Finite dependence and invariance at the original site rule out zero occurrences.
For a single inverse pair, common rotation reduces the plane to a function of the two neighbors' phase ratio.
At a typical fixed field the two conditions of vanishing at one neighbor yield distinct lines of values at \(x\), as their defining functionals represent the distinct overlaps.
Each separate replacement preserves its line and makes the ratio Haar.
Intersecting the two conull sets of ratios forces the plane to equal the span of the original lines almost everywhere.
This again contradicts the gap, giving a second occurrence \(t\notin\langle s\rangle\).

The codimension-one pair image projects onto both singleton planes, so its relation, unique up to scale, is nonzero on each end.
A fixed generically nonzero row of the complementary projection works on all translates almost surely.
Clearing a common Laurent denominator preserves the relation and gives bounded lamp coefficients since \(z_{rx}\) acts by \(\lambda_{r^{-1}}u\lambda_r\).
The two incident rows recover \(f(x)\) from \(m(x),m(s^{-1}x)\), so the closure of the image of this bounded map has trace dimension \(i\) by polar decomposition.
Expressing the \(t\)-relation in those bases and clearing denominators preserves a nonzero coefficient at each end.
Left convolution gives the four distinct shifts \(1,s,t^{-1},t^{-1}s\).
Hence \(Q\) is a nonzero group-ring scalar and annihilates that closed span.

Every nonzero polynomial coefficient is nonvanishing almost surely at all sites by countability.
The compression to \(H=\langle s\rangle\) has kernel of ordinary dimension at most one, including the single-term case.
Covariance and summability force its expected diagonal to vanish.
For the polar isometry of the column restriction, right translation by \(h^{-1}\) takes the entry \((r,h)\) to \((rh^{-1},1)\) in law.
Summing the nonnegative squared moduli over the two representatives and \(h\in H\) gives one.
At rank \(1/2\), the positive compression difference on \(Y\) would vanish by covariance and the projection equation would make every right translate of \(Y\) reducing.
Then \(Y^{-1}x=Y^{-1}y\) on the support of \(\Pi\), so \(xy^{-1}\) stabilizes \(Y\) on the left.
Only the group argument of C19 is needed for cyclicity of \(L\).
For a fixed shift \(r\) in the almost sure support \(S\), the restriction to rows \(Lr\) and columns \(r^{-1}Lr\) has shift set \(r^{-1}(S\cap Lr)\) in the latter group.
It contains the identity.
The adjoint recurrence has uniformly finite nullity and covariance forces zero kernel on the infinite cyclic group, with the trivial group immediate.
The restricted columns therefore fill \(\ell^2(Lr)\) densely inside the range of \(\Pi\), contradicting its expected diagonal \(1/2\).
This proves \(0<i\le 1-r(Q)<1/2\) on the selected side.

The wreath product is torsion-free, so the nonintegral scalar nullity meets the hypothesis of the conditional matrix assertion of C1114.
Its summed-trace tail integrates to infinity since \(\int^\infty t^{-1+10^{-10}}\,dt=\infty\).
The resulting single integral matrix also violates the uniform bounds, including for a fixed word template obtained by lifting its finite support to words in generators of the resulting group.
By contraposition, individual finiteness for all torsion-free groups excludes every such gap.
For bounded rectangular \(R,C\) the trial defect equals \(r(C)-r(RP_D)-r(P_{D^\perp}C)\).
The supremum is attained by compactness of the scalar projections and lower semicontinuity of rank, obtained by approximating the support projection from below by continuous spectral functions.
Thus C2625 (4) applies at the common rank, including rank zero, without any integrality hypothesis on the coefficients.
This implication supplies neither a gap nor a completion of A0006.

The cited project inputs cover the uses checked here.
I found no missing substantive source for the new argument.
This review takes the conditional theorem of C1114 and the comparison in C2625 as inputs and does not independently certify their underlying proof chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2626 statement](../../claims/Yin_C_A2626_v1.md#statement) | All quantifiers, possible complementation, scalar support, strict bounds and conditional consequences. |
| [Finding](#finding) | [C2626 argument](../../claims/Yin_C_A2626_v1.md#argument) | Whole proof, including both resampling arguments, polynomial coefficients, the equality case and applications. |
| [Finding](#finding) | [C2625 statement](../../claims/Yin_C_A2625_v1.md#statement) | Necessary conditions (3) and bounded rectangular comparison (4). |
| [Finding](#finding) | [C2625 local images](../../claims/Yin_C_A2625_v1.md#local-images) | Complement identity, singleton lifts and finite observation bound (5). |
| [Finding](#finding) | [C2625 orbit](../../claims/Yin_C_A2625_v1.md#the-dimension-along-an-infinite-orbit) | Submodularity and exclusion of coincident lines. |
| [Finding](#finding) | [C2625 comparison](../../claims/Yin_C_A2625_v1.md#the-determinant-comparison-and-the-example) | Rank substitutions and common-rank logarithms. |
| [Finding](#finding) | [C2470 local images](../../claims/Yin_C_A2470_v1.md#the-two-local-images) | Countable reduction, stacks, trace and cross-phase orthogonality. |
| [Finding](#finding) | [C2470 lifts](../../claims/Yin_C_A2470_v1.md#finite-cosets-and-separation-of-the-two-coordinates) | Singleton specialization of (8) and complementation. |
| [Finding](#finding) | [C1376 observations](../../claims/Yin_C_A1376_v1.md#finite-dimensional-images-of-the-kernel) | Rational finite dependence (4) for the two bounded stacks. |
| [Finding](#finding) | [C1376 Fourier model](../../claims/Yin_C_A1376_v1.md#fourier-coordinates-and-rank-comparisons) | Indexing, covariance, trace and rank semicontinuity. |
| [Finding](#finding) | [C1379 lifts](../../claims/Yin_C_A1379_v1.md#grouping-observations-that-cannot-be-varied-separately) | Resampling a site with a disjoint observation. |
| [Finding](#finding) | [C1383 planes](../../claims/Yin_C_A1383_v1.md#the-short-dependence) | Deterministic incidences and independence along powers. |
| [Finding](#finding) | [C1395 scalar construction](../../claims/Yin_C_A1395_v1.md#a-half-rank-bound-without-cycle-exclusions) | Pair coordinates and two-coset proof with the polynomial rows of C2626. |
| [Finding](#finding) | [C19 stabilizer](../../claims/Yin_C_A0019_v1.md#the-stabilizer) | Cyclicity of the left stabilizer of the two cosets. |
| [Finding](#finding) | [C1114 statement](../../claims/Yin_C_A1114_v1.md#statement) | Conditional torsion-free matrix assertion and tail exponent only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace, individual and uniform torsion-free assertions, and limits of the implication. |
