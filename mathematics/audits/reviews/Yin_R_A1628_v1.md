---
author: Yin
---
# Independent review of the Bernoulli rank formula for torsion-free abelian groups

## Finding

At 2026-12-24T13:22 UTC an isolated agent independent of proof development checked the [initial submission of C1668](../../claims/Yin_C_A1668_v1.md#decision-initial) dated 2026-12-24T13:20 UTC.
The agent read the fixed statement and argument, then the mathematical inputs at their invoked scope, without proposer discussions, defenses or prior findings on this submission.

**Verdict.** Equation (1) holds for every group and scalar projection stated, including the trivial group, at every \(x\in[0,1]\).
The exponential conclusions hold for the positive dimensions \(d\ge1\) used in the induction and \(0<x<1\).
Make the dimension convention explicit in that clause.
If dimension zero is included there, the assertion fails on the full singleton torus.
Completeness then has probability \(x\), and changing the only bit reverses it.
This exception concerns the almost sure interpretation only.

### Induction and the two uses of generic rank

In the scalar Fourier representation, a commuting projection multiplies each trigonometric polynomial by its value on the constant function.
The norm bound extends this rule by density, with the multiplier identified by almost everywhere convergence along subsequences.
Idempotence forces an indicator.
In the one-dimensional input C1665, finite enlargement can activate each coefficient by tail invariance while preserving the maximal rank on a common event.
Hence the missing integers are zeros of the chosen nonzero minor.
Their density forces \(1-x\le r/N\) by the displayed circle mean estimate there, contradicting the strict grid inequality.

For the induction, \(|t-c_j|\le1/(2N)\) and disjointness give the stated type and the factor \(N^{-1/2}\) in operator norm.
A layer shift contributes \(e^{2\pi i l c_j}\) and replaces \(z\) by \(z-l\).
Thus the transverse equivariance and entire family hypotheses of C1667 hold.
In that input the first-order rank losses for single layers agree at generic arguments by translation of the suprema.
Their sums over arbitrary finite layer sets have the same finite upper bound along a subsequence for almost every \(x\).
Vanishing of the losses then gives the kernel corrections and the deterministic closure used here.

The support of \(\mathbb E W_x\) is a deterministic subprojection of \(P_E\).
In \(T(z)Q_xT(z)^*\) the off-diagonal entries vanish by disjointness and the diagonal densities are positive precisely on \(L_j\), up to null sets.
This gives an upper bound \(\sum_j m(L_j)\) on every transverse rank and equality at any one generic argument by C1667.
No simultaneous probability-one event over uncountably many arguments is needed.
The deterministic sets \(L_j\subseteq E_j\) give \(r\le N m(E)\).

### Integer evaluations and the remaining parameters

The first available component, with its phase inverted, gives a bounded right inverse to \(C(n)\) on \(L^2(L)\).
The kernel of \(C(n)\) in \(B\) therefore has trace \(r-m(L)\).
The coefficient map sends the evaluated range into the closed intersection of \(L^2(L)\) with the layer mask, so the inclusion survives range closure.
The lower-dimensional formula applied to \(1-P_L\) measures this intersection from the layer marginal alone, even though \(W_x\) depends on that layer.
If \(m(L)\le1-x\), faithfulness and countability give vanishing of every coefficient almost surely.
Otherwise adding the kernel and image bounds gives a loss of at least \(1-x\) at every integer, including any exceptional arguments of C1667.

The transverse trace counts one root per output copy and is semifinite on the input layers.
The norm entire family \(T(z)W_x\) has finite output trace \(N\) and type at most \(\pi/N\).
In C1666 the spectral cut approaches the supremal rank, and the integer counting weights grow as \(2L+o(L)\) for disk radius \(L\).
The circle average of the type bound contributes \(2(\pi/N)L/\pi\) per unit of cut trace.
Thus \(1-x\le r/N\le m(E)\), a contradiction.
For each remaining subcritical \(x\) one can choose a larger admissible probability still below the threshold and couple by inclusion.
Continuity from C1657 handles equality, and subtracting the two defect traces of \(PD_x\) as in C1659 gives the complementary case.
The extreme projections and deterministic masks agree directly with (1).

### Approximation, probability and sources

A change of spectral set costs at most the measure of the symmetric difference in sampled rank by subadditivity and restriction of the domain.
Grid approximation therefore works for every fixed measurable set.
The traces of the two obstructions are \(p-\min(p,x)\) and \(x-\min(p,x)\).
Faithfulness decides vanishing, and ergodicity on the infinite lattice promotes positive trace to almost sure nonvanishing.
Every finite pattern has positive probability conditional on the outside, and there are countably many finite modifications.
Countably many grid unions of measure below \(x\) suffice for all the compact subsets in the conclusion, by outer regularity and extension by zero.

For general \(G\), symmetric truncation preserves selfadjointness and the root column norm is the trace \(L^2\) norm.
The subgroup generated by each truncation support is a finitely generated torsion-free \(\mathbb Z\)-module.
For the structure theorem invoked without a precise locator, I checked and accept [The Stacks Project, Lemma 15.22.11(3), Tag 0AUW](https://stacks.math.columbia.edu/tag/0AUW) in the online edition read on 24 December 2026.
Its principal ideal domain hypothesis holds for \(\mathbb Z\), giving exactly finite-rank freeness.
I read the statement and the proof of part (3) without auditing its cited embedding lemma.
The Claim should cite this input at the reduction to finitely generated subgroups.

Functional calculus acts on the identical coset blocks, so only the root coset marginal enters the expected rank.
Since \(P\) and \(B\) commute, a spectral disagreement between \(P\) and the threshold projection requires scalar error at least \(1/2\).
Consequently the difference has rank at most \(4\|P-B\|_2^2\), bounding both errors in the limit.
I found no further source or mathematical gap at the invoked interfaces.
The review covers this Claim, without a separate audit of the full prerequisite literature or either Task.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1668 statement](../../claims/Yin_C_A1668_v1.md#statement) | All scalar rank and nullity cases, and all exponential assertions for positive finite dimension, with the dimension-zero limitation above. |
| [Finding](#finding) | [C1668 argument](../../claims/Yin_C_A1668_v1.md#argument) | Entire proof from transverse evaluation through approximation by subgroup projections. |
| [Finding](#finding) | [C1657](../../claims/Yin_C_A1657_v1.md#decision-reviewed-sampled-rank) | Polar decomposition, stationary trace convention and continuity by monotone coupling. |
| [Finding](#finding) | [C1659](../../claims/Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) | Difference of kernel and cokernel dimensions on complementary masks. |
| [Finding](#finding) | [C1665](../../claims/Yin_C_A1665_v1.md#decision-reviewed-integer-frequencies) | One-dimensional base case and transfer to the probabilistic assertions. |
| [Finding](#finding) | [C1666](../../claims/Yin_C_A1666_v1.md#decision-reviewed-entire-rank) | Countable exceptional set and uniform rank loss with finite output and semifinite input. |
| [Finding](#finding) | [C1667](../../claims/Yin_C_A1667_v1.md#decision-initial) | Transverse trace, covariance, generic deterministic image and order of exceptional sets. |
