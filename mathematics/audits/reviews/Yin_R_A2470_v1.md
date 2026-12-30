---
author: Yin
---

# Relative maximality of regular rank over iterated graph quotients

## Finding

At 2026-12-30T00:56 UTC I found the full statement of [C2497](../../claims/Yin_C_A2497_v1.md#statement) proved, including the variants and the approximation consequence.
I reviewed the proposal through its [initial decision](../../claims/Yin_C_A2497_v1.md#decision-initial), Git blob `48d7b942d94a847151a74d2bf505cff9100bad22`, as an isolated agent with no role in developing the proof.
I read the proposal and then checked the cited mathematical inputs without proposer discussion, defenses or prior findings on the proposal.

At finite index the coset changes of coordinates put the entire twist over the subgroup, even for a nonnormal subgroup.
The intertwining unitary fixes the identity fiber, giving regular rank \(m r_J(B)\) with the summed matrix trace.
The constant summand contributes \(B\), so domination on the complement forces \(\rho(B)\le r_J(B)\).
This includes index one with zero complement.

The involution on the ordinary coproduct squares to the identity on both generating rings.
The selfadjoint support idempotents in the Moore–Penrose equations are unique even there, since mutual absorption on one side implies mutual absorption on the other by adjunction.
Consequently conjugation agrees through every matrix relative inverse operation generating \(R_N\).
The lifts satisfy the cocycle relations, and the common injective left multiplier reduces coset independence to bounded coefficients with disjoint Fourier supports.
These checks justify (3) as a ring isomorphism.
In C983 both choices of vertex ranks have exactly the same pullback on \(\mathbb C N\).
Increasing the first vertex rank cannot decrease the greatest extension, and the old greatest extension already dominates the actual affiliated rank.
This gives (4) for arbitrary Sylvester ranks.

Subgroup restriction gives \(d(N)\mid d(J)\) when the latter is finite.
For every orbit, the two ranks give its chosen minimal projection the same positive mass by (4).
Dividing by this mass preserves comparison on all rectangular corner matrices.
C1436 supplies the cyclic natural extensions for the lower rank, and each block stabilizer is locally indicable.
Hence C814 applies with only the trivial subgroup to check in its finite abelianization condition, where division ring elimination gives equality.
The rectangular products from the matrix units recover the whole orbit rank in both directions, and the central orbit sums recover the original rank.

The two applications in an extension use the preimage first as ambient group and then as kernel.
Directed unions need only finite supports, and limit ordinals add no new groups.
In the graph induction each vertex quotient is at an earlier stage.
At each incidence \(D\le V\), the inclusion \(N\le D\) reduces C1443 (1) to agreement for \(N\le N\).
Both regular closures are rank closed since distinct elements have distance at least \(1/d(V)\).
For a projection input the integral defining the conditional objective reduces to the dimension of its meet with the trial projection.
Thus C987 (3) has zero integrand almost everywhere at both ends of each edge, including loops.
The identity leaf for general matrices has identical filtrations, and the linearization shifts both ranks equally.
Finite connected subgraphs with the required tree paths embed and exhaust all finite supports.
The separate tree assertion uses the proved comparison at each vertex and needs no uniform denominator.

Product compactness gives cluster ranks by subnets even for an uncountable matrix set.
The relator differences generate the kernel ideal, and subadditivity with coordinate embeddings kills matrices over it, so any chosen lifts give the prescribed restriction.
For a matrix with \(n\) inputs the squared singular measure has mass \(n\).
On a common interval \([0,M]\) with \(M>0\), the polynomials \((1-x/M)^k\) decrease to the indicator of zero.
Taking the trace limit for fixed \(k\) and then letting \(k\) grow bounds the upper limit of the kernel masses by the kernel mass in the regular representation.
Thus every cluster rank dominates regular rank and equals it by (1), proving convergence.
In the tensor case kernel elements act on the second factor alone, and canonical lifts from the first have exact ranks.

The stated inputs cover the nontrivial interfaces checked here.
I used the proved project results at the scopes below without reauditing their entire dependency chains or the original external proofs.
The maximality conclusion requires domination on every rectangular matrix, and Task completion lies outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2497_v1.md#statement) | All rectangular ranks, the relative comparison, finite index, tree and directed union variants, convergence and the tensor application. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2497_v1.md#argument) | Whole proof from the coset twist through the ring isomorphism, extension order, all corners, induction, finite graph comparison and cluster ranks. |
| [Finding](#finding) | [C983](../../claims/Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest extension for compatible unital rings, monotonicity at fixed edge rank and linearization with a common rank shift. |
| [Finding](#finding) | [C1436](../../claims/Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Coset independence, orbit matrix units, division coefficient corners and cyclic natural extensions of the normalized regular rank. |
| [Finding](#finding) | [C814](../../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Maximality over the locally indicable block stabilizer against any dominating normalized Sylvester rank. |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Stages of the quotient class and tree presentations with transported stabilizers. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Rank denominators on regular closures, generic maximizing projections and inclusions of finite subgraphs. |
| [Finding](#finding) | [C1443](../../claims/Yin_C_A1443_v1.md#decision-reviewed-quotient-filtrations) | Filtration agreement for edge groups containing the kernel inside the specified vertex groups. |
| [Finding](#finding) | [C987](../../claims/Yin_C_A0987_v1.md#decision-reviewed-incidence-defect) | Canonical group trace and vanishing of the integrated incidence bound for every finite linearization. |
| [Finding](#finding) | [C679](../../claims/Yin_C_A0679_v1.md#statement) | Normalized rectangular Sylvester rank axioms only. |
| [Finding](#finding) | [Keh25](../literature/Keh25/Yin_U001.md#exact-accepted-interfaces) | Theorem 1.22 for the product of compact intervals indexed by matrices, as in C814. |
