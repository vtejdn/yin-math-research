---
author: Yin
---

# Finite twists, Fourier support and integrated ranks for general metrics

## Finding

At 2026-12-29T14:55 UTC I found the full statement and argument of [C2352 v1 through its initial decision](../../claims/Yin_C_A2352_v1.md#decision-initial) valid under the stated hypotheses.
I reviewed the working copy with Git blob hash `9b2bc7b2c3594fcfe3fd53853126455a4e2d6454` as an isolated agent outside proof development.
I received the proposal first and checked its named inputs at the scopes below, using the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for normalization and scope.
I saw no proposer discussion, defense or earlier review of this argument.

The fixed height exists by C676 and the simultaneous choice in C730.
Pullback by each automorphism permutes the twist conditions, so compactness bounds each coordinate of the orbit of a height.
The left invariant mean applied with the inverse in the argument preserves the affine constraints and gives the claimed invariance.
The metric comparison in C730 applies as in C1286 because the metric changes and their inverses are bounded in the ambient algebra.
In particular projection onto a block is contractive in the matching metrics, and dimensions add across its kernel and image.
This proves the lower bound for block infima against arbitrary trials.
At a differentiability point the dimensions of nearly optimal joins and meets have the same limit by submodularity and the two difference quotients.
Their difference bounds the rank distance, giving C730's unique limit.
The jumps of the one-sided slopes of the summands have the same sign, so block limits exist wherever the sum is differentiable.

For the regular action of a quotient of order \(b\), the second twist splits by \(x^{-1}y\) into \(b\) copies of \(D=\Delta C\).
If a trial \(W\) for \(D\) has error below \(\epsilon\), the error of \(\Delta W\) for \(\Delta D\) is below \(b\epsilon\) by block additivity and (1).
The same bound holds on projecting to the diagonal block since the kernel has nonnegative error.
Writing \(p\) for the diagonal block projection, \(p\Delta(P_W)p\) is the product of \(p\Delta(P_W)\) with its adjoint, so its support gives precisely the closed projected image.
Conjugation by the diagonal lifts identifies the compatible algebra with matrices over the kernel algebra.
Thus support and the join of right translates preserve compatibility, and regular operations keep the projections over \(R\).
Submodularity bounds the error of this join by \(b^2\epsilon\).
Right invariance determines each block from column \(1\), where disjoint quotient supports recover a single matrix over \(R\) whose twist is the joined projection.
Faithfulness makes that matrix a projection, giving the reverse infimum bound as \(\epsilon\downarrow0\).

For an arbitrary action, the product with the regular action of its image has \(m\) free orbits, proving (2) with the unnormalized trace.
Rank distances scale by \(m\), so twisted minimizing sequences give the asserted projections.
In column \(1\) the subgroup blocks allow exactly the orbit \(q(A)\) as possible row indices, also for a nonsurjective map after replacing its target by its image.
Uniqueness gives invariance under the stated automorphisms, and square summability excludes infinite orbits.
This proves (3) and subgroup von Neumann algebra membership in the equality case.
Transport by a height-preserving isomorphism preserves all trial values and rank limits.

On the rank closure the compressed metric with the identity on the complement has common positive lower and finite upper bounds.
Its polynomial moments converge under rank approximation since the trace of a bounded difference is bounded in absolute value by its norm times its rank.
By uniform approximation of the logarithm, any sequence realizing the extended height in the limit also realizes the full objective there.
Lower semicontinuity and C417's rank continuity of joins and meets then give attainment at the limit and submodularity there.
The two-parameter comparison forces nesting by faithfulness, and the metric lower bound forces eventual vanishing.
Integrating the slopes gives the first line of (4), with the inequality from the full trial.
For the restricted infimum, intersection with \(S_t\) bounds its right derivative above by \(d(W\cap S_t)\) almost everywhere.
Absolute continuity and eventual vanishing give the stated lower bound at zero.

For each differentiability point \(u<0\), C731 (4) gives finite height for \(S_u\cap\ker T\) and \(TS_u\), and bounds the restricted logarithm below.
Conjugating the extended inverse compression by \(C^{1/2}\) gives the projection onto \(C^{1/2}S_u\), proving the inverse comparison.
After pivoting on the kernel, the Schur complement dominates the Gram operator of \(T\) on \(S_u\ominus(S_u\cap\ker T)\), which is injective there.
Decreasing positive regularization gives its trace logarithm \(2\mathcal P(TP_{S_u})\) even for nonclosed range.
For \(t\ge0\) in the common domain, nesting makes the kernel intersection equal to \(S_t\cap\ker T\) independently of \(u\).
Since \(|u|d(S_u)\le n|u|\) and \(j_C\) is Lipschitz, passage to zero from below gives the second line of (4) by rank-nullity, including coupled blocks.

The five fixed inputs cover the cited uses, and I found no missing source dependency.
I did not re-audit their upstream proofs or assess completion of A0006.
The support conclusion supplies no descent to the subgroup's regular closure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2352_v1.md#statement) | All hypotheses, height choice, (2)–(4), limiting projections, blocks and transport. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2352_v1.md#argument) | Whole proof including both twists, quotient and orbit support, extension, nesting and both integrals. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Compact convex family of heights, integral inequalities, submodularity and invariances. |
| [Finding](#finding) | [C730](../../claims/Yin_C_A0730_v1.md#decision-reviewed-scalar-minimum) | Simultaneous fixed height, metric change, trace scaling and unique rank limit. |
| [Finding](#finding) | [C1286](../../claims/Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) | General metric submodularity, projection and block estimates, compression and Schur complement. |
| [Finding](#finding) | [C731](../../claims/Yin_C_A0731_v1.md#heights-in-the-rank-closure) | Lower semicontinuous height and (4) for integral maps at finite extended height. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity of supports, joins and meets, valid also for the rational closure. |
