---
author: Yin
---

# Forward and reverse convergence of conditional spectral subspaces

## Finding

At 2026-12-20T16:35 UTC an isolated Codex reviewer for Yin checked the entire [initial submission of C986](../../claims/Yin_C_A0986_v1.md#decision-initial) dated 2026-12-20T16:32 UTC.
The reviewer had no part in proof development and received the statement, argument, specified dependencies, review requirements and [Task scope](../../tasks/Yin_T_A0009_v1.md#contract).
The reviewer formed initial findings from the mathematics before consulting the reviews of the dependencies.
No proposer discussion or earlier review of C986 was supplied.

**The full argument supports the stated conclusions.**
The scalar convergence theorems follow as special cases.
Their bibliographic identification is a separate issue recorded below.
This review makes no finding on completion of A0009.

### Limit algebras and optimizers

The proof of [C417, (8)](../../claims/Yin_C_A0417_v1.md#operations-and-limits) uses only the relative inverse equations and the product and sum bounds on rank.
It gives continuity with factor three, including at a singular matrix, in the present tracial setting.
The rectangular inverses belong to each stage by the orthogonal column construction of [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns).
Entrywise approximations to a finite matrix over the increasing limit can be taken in one stage at a time by nesting.
Their range projections converge in rank by continuity of \(A\mapsto AA^\dagger\).
For a decreasing sequence the intersection contains the same relative inverse of each of its elements in every stage.
Both limits are therefore admissible for the given common map.

For any increasing net of projections the rank distance to its join is the trace deficit, tending to zero by normality.
This gives ambient joins by applying it to finite joins, and decreasing meets follow in the same manner.
In [C932](../../claims/Yin_C_A0932_v1.md#the-image-lattice) a row of generators transports its range because \(f(A)f(A^\dagger)f(A)=f(A)\).
Thus finite joins are preserved and the transported meet has the dimension of the ambient meet by modularity.
Normality and equality of dimensions then identify the monotone limits, with no assertion about images of orthogonal complements.

The common map gives a single objective throughout.
In [C984, (6)](../../claims/Yin_C_A0984_v1.md#construction-and-comparison-on-a-trial-subspace) intersection dimensions increase along an inclusion by at most the dimension increment.
Comparison via the meet controls the integral up to \(K\) by \(K\operatorname{rk}(U-W)\), and a single integrable tail of \(Y\) controls the rest.
This gives rank continuity, including along monotone nets.
The joins of the intersections lie below the intersection for the join, giving supermodularity.
The [maximization argument](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) applies since finite joins have loss bounded by the sum of the losses.
At different levels all optimizers are ordered, so nonempty open intervals between the two extreme optimal dimensions are disjoint.
This checks countability of the exceptional set in the limit algebra.

In the finite induction the previous join or meet is a trial in the next algebra.
Supermodularity bounds the sum of its two new objective values from below, and maximality bounds each from above by the new optimum.
Each therefore retains at least the previous trial value.
For increasing algebras the approximations give convergence of the optimal values, and the two tail projections have objective at least \(a_r(t)\).
For decreasing algebras the order \(l,\ldots,r\) yields the bound \(a_l(t)\).
After taking \(l\to\infty\), both tail projections belong to the algebra over \(B_r\).
For each fixed \(j\) all tails starting at \(r\ge j\) thus lie over \(B_j\), so their two monotone limits lie over the intersection.
Each limiting trial has objective at least \(\lim_j a_j(t)\) and at most \(a_\infty(t)\).
This gives equality in the decreasing case even at ties.

At a unique level the two limits coincide with \(W_t^\infty\).
For \(j\ge r\), both \(W_t^j\) and \(W_t^\infty\) lie between \(K^r\) and \(J^r\).
Their difference annihilates \(K^r\) and \(I-J^r\), so its rank is at most \(\dim J^r-\dim K^r\), tending to zero.

### Integrals, common cuts and scalar limits

The [projection rank formula](../../claims/Yin_C_A0932_v1.md#the-spectral-distribution) follows by decomposing the kernel of \(P-Q\) into common range and common kernel.
Each of the three dimensions in the formula is decreasing in the level, so bounded convergence and the finite interval sums apply.
The [closed cuts in C984](../../claims/Yin_C_A0984_v1.md#conditional-spectral-projections) give the same integrals as open cuts since only atoms differ.
Their integrals above \(L\) equal the positive-part traces, each bounded by \({\rm t}((Y-LI)_+)\) by C984 (7).
This tends to zero by integrability.
Right endpoint sums approximate truncation at \(L\) in norm within one mesh, hence in trace norm within \(n\) times the mesh.
The bound \(\|P-Q\|_1\le\operatorname{rk}(P-Q)\) follows from \(-I\le P-Q\le I\).
It passes through the sums and the same tail bounds give (2).

The finite join comparison starts at a nonnegative value since zero is a trial.
Thus \(L\dim J_L\le m_Y(J_L)\le{\rm t}(Y)\) for the join including the limit cut.
On its orthogonal complement all the operators agree with their bounded truncations after right multiplication.
The positive nodes avoiding the exceptional levels can be chosen with arbitrarily small mesh.
The additional deleted projections have total trace at most \(\epsilon/2\), and their join has at most that trace.
On the remaining projection the right products at the finitely many nodes of each fixed partition eventually agree simultaneously.
The two approximation errors give the asserted bound of twice the mesh without requiring the common projection to commute with the resolutions.

For scalar inclusions, rank distance on events is the probability of symmetric difference.
Finite truncation of countable unions and approximation of the finite unions in a common stage give the completed generated event algebra modulo null sets.
Rank convergence implies convergence in measure, so no additional events arise.
In the decreasing case common representatives exist modulo null sets by completeness, equivalently by taking the limit superior of representatives from the successive fields.
Only the event projections are needed.
Their objective before the penalty is \(\int_W Y\), so the largest maximizing events are the closed upper cuts of ordinary conditional expectation.
The common cuts with discarded measures tending to zero have union of full measure, giving almost sure convergence in addition to trace norm convergence.

### Chain estimate

The directed finite subchains containing both endpoints give increasing joins and decreasing meets in the upper algebra.
For each choice of \(Z_t\) their objective bound passes to the limit by rank continuity.
The constrained comparison in C984 (3) applies because joining a constrained optimizer to the global largest optimizer leaves a global optimizer.
The constrained optimizer therefore lies below the global one.
Integration of the constrained dimensions gives the first inequality of C984 (3) and hence (4) of C986.

Both envelopes decrease in \(t\).
The [finite grids in C984](../../claims/Yin_C_A0984_v1.md#an-estimate-by-one-second-moment) use only nesting, so they allow jumps of either envelope.
The mixed differences of meet dimensions are nonnegative by modularity and telescope to the prescribed joint tails with total mass \(n\), including the axes.
Rectangular sums converge since each coordinate contributes at most \(nK\) times the mesh to the upper and lower sum difference on a square of side \(K\).

With \(Z_t\) set to zero beyond \(R\), the two second moments on grids up to \(K\ge R\) tend to \(H_R\) and \(\int_0^K 2s\dim V_s\,ds\).
The mixed moment tends to the joint integral on the rectangle of sides \(R,K\).
Cauchy–Schwarz followed by \(K\to\infty\) bounds this integral by \(\sqrt{H_R L}\), where \(L={\rm t}(D_+^2)\).
Thus \(H_R\le4L\), including \(H_R=0\) or \(L=0\).
The lower endpoint moment is finite since \(a_-\le a_+\) and twice the integral of each value function is its second moment.
Consequently the full mixed integral \(I\) is finite and \(2I\ge H+{\rm t}(D_-^2)\).
On the original two families separate monotone limits in C984 (8) now bound the squared integrated rank by
\(n(H+L-2I)\le nG\).
The two ranks for \(K_t\le V_t\le J_t\) sum to \(\dim J_t-\dim K_t\).
This gives (3) also for zero gain and for either kind of tail including its limit under the stated moment hypothesis.

### Source coverage

I checked the relative inverse conventions against the [JZ19 inspection of Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and compared the applicable parts of [R359](Yin_R_A0359_v1.md#rank-filtrations), [R791](Yin_R_A0791_v1.md#finding), [R890](Yin_R_A0890_v1.md#finding) and [R942](Yin_R_A0942_v1.md#finding).
The project inputs cover the proof steps used here.
I did not re-audit the original external proofs.
The initial submission gives no checked source locator for the classical upward and downward convergence theorems for conditional expectation.
That comparison still needs attribution.
Neither theorem is a premise of the argument.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0986_v1.md#statement) | Both limits, exceptional levels, integrated rank and trace norm, almost uniform convergence, scalar recovery and the endpoint bound for arbitrary chains. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0986_v1.md#argument) | Whole proof, including both envelopes, the common projection, scalar event algebras, the two truncations and the limiting estimate. |
| [Finding](#finding) | [C984](../../claims/Yin_C_A0984_v1.md#decision-reviewed-conditional-refinement) | Optimizers, spectral cuts, scalar objective, trial comparison, tail bounds and the grid proof of (8). |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity, projection approximation and monotone nets, with [lattice maximization](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice). |
| [Finding](#finding) | [C932](../../claims/Yin_C_A0932_v1.md#the-image-lattice) | Source and image lattices, with the [difference rank](../../claims/Yin_C_A0932_v1.md#the-spectral-distribution). |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Rectangular relative inverses and range projections in the regular subring. |
