---
author: Yin
---

# Independent review of bounded degree and a common tail on subsets

## Finding

At 2026-12-22T19:32 UTC I found that the [argument of C1300 v1](../../claims/Yin_C_A1300_v1.md#argument) proves its [full statement](../../claims/Yin_C_A1300_v1.md#statement), including the uniform error version of (2).
I checked the revision registered at 2026-12-22T19:29 UTC.
I reviewed it for Yin as a separate agent with no role in proof development or repair.
I received the fixed claim, the dependency scope, the applicable rules and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for context.
I formed my findings from the argument and its mathematical inputs before consulting the reviews of those inputs.
I received no proposer discussion, defense or earlier review of this claim.

### Uniformity in degree one

Restriction to the counted indices preserves all subset values there.
The empty count is trivial, and lowering a positive threshold can only increase the count.
For \(R\ge1\) the number of levels with \(R2^{l/2}<t\) tends pointwise to zero and is bounded by \(2\log(1+t)/\log 2\).
Integration against \(\mu\) controls all four series of trace costs independently of the size and coefficients.
The common right projection may depend on the coefficients.
On its further intersection with the finitely many individual modulus cuts, the binary series gives the indicated combination by norm convergence, including the expansion of one by all ones.
These intersections exhaust the projection in trace, so the uniform norm bound there gives the tail comparison with the strict upper spectral projection.

For \(n\ge1\) the truncation at \(L\) loses at most \(nF(L)\) in the joint comparison and \(F(L)\) from each singleton.
Thus \(K\) stays fixed as \(n\) varies and each truncated singleton has mass \(>3\rho\) above \(\epsilon\).
For right and left cuts \(p,q\) of \(T\), polar decomposition gives
\(\tau(1-p),\tau(1-q)<\rho\) and bounds the codimension of \(\ker((1-q)c_i)\) by \(\tau(1-q)\).
Intersecting that kernel and \(p\) with the strict upper subspace for \(|c_i|\) leaves trace \(>\rho\).
There \(qc_ip\) agrees with \(c_i\), so its low subspace at \(\epsilon\) has zero meet with this intersection.

I checked the bounded trace differentiation in C1279 (4).
The two inverse square roots on their respective cuts each have lower bound \((1+K^2)^{-1/2}\), giving the stated mixed derivative lower bound \(c\).
Subtracting \(c|z_i|^2\) gives the full increment \(c\) in each circle average, conditionally on the previous phases.
The upper estimate uses \(1+T^*T\le n^2(1+n^{-1}\sum_i c_i^*c_i)\) and inverse order in the derivative comparison of trace logarithms.
Each truncated tail is dominated by \(F\), so integration of the nonnegative derivative of \(\log(1+t^2/n)\) bounds each individual term by the same integral.
After division by \(n\) the upper bound tends to zero by the given logarithmic moment, contradicting fixed \(c>0\) for unbounded \(n\).

### Restriction and limits

In (3) the alternating sum retains precisely the terms containing \(D\).
Subtracting its value at the empty set leaves just the displayed linear sum.
With \(h=2^d\), both sums together cost at most \(hF(t/h)\) in trace on the indicated cuts.
The capped tail \(G\) allows mass \(1-G(0+)\) at zero and satisfies
\[
  \int_0^\infty \frac{G(t)}{1+t}\,dt
  \le h^2\int_0^\infty\frac{F(s)}{1+s}\,ds<\infty .
\]
Thus the degree one bound is uniform in \(D,n\).
Each offending set is counted at least once, and the expectation bound is \(C_\delta d\binom md/(n-d+1)\).
One can choose \(n\) separately for each fixed \(m,\delta\), then take \(\delta\downarrow0\) with \(m\) fixed.
Restriction keeps precisely the coefficients indexed inside the chosen subset.
For any \(t>0\) the surviving top coefficients have tails at \(t\) less than \(\delta\) once \(\delta<t\).

All coordinates at fixed \(m\) are tight by the common bound and finite sums.
In C1191 the bounded transforms have joint limiting moments and tightness excludes an atom at one in each limiting modulus.
The inverse transform in C1077 and continuity of polynomial substitution give one realization for the values and their finite sums.
Spectral recovery for a scalar polynomial uses total mass one and the square root of the squared singular variable.
Thus errors tending to zero in measure vanish by faithfulness.
The upper bound passes on the open ray \((t,\infty)\), while the singleton lower bound passes on the closed ray \([\epsilon,\infty)\).
This gives at least \(\epsilon\) above \(\epsilon/2\) even if an atom forms at \(\epsilon\).
The induction bound at degree \(d-1\) is independent of \(m\), giving the required contradiction.

### Disjoint blocks

Inversion on subsets follows by summing the alternating signs over each interval of subsets.
A coefficient inside the union has weight one in (2) if it meets every block and zero otherwise by pairing choices of a missed block.
For a partition of a set into \(d+1\) nonempty blocks every surviving proper subset has size at least \(d+1\), so induction from singleton blocks eliminates all such terms.
In the approximate case every block choice on a fixed restriction is covered by the original uniform bound.
The simultaneous limit retains every nonempty law and gives all the exact identities there.
Since \(F(0+)>0\) for a nonzero law, some fixed \(\epsilon>0\) counts every singleton, contradicting the bound for arbitrarily large restrictions.

### Sources and limits of the finding

I checked the uses of C1279 and C1191 against [R1230](Yin_R_A1230_v1.md#finding) and [R1142](Yin_R_A1142_v1.md#finding), and the underlying continuity and spectral recovery against [R1034](Yin_R_A1034_v1.md#finding) and [R1031](Yin_R_A1031_v1.md#finding).
I used the recorded inspections of [affiliated operations by closure](../literature/Miy26/Yin_U004.md#miy26-u004), [support traces](../literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness), [product ranks](../literature/MSY23/Yin_U004.md#lemma-59-a-local-domain-aware-proof) and [compact products](../literature/Keh25/Yin_U001.md#exact-accepted-interfaces) without rechecking the original proofs.
I found no missing substantive source at the scope used.
The comparison with C1290 supplies no premise.
This finding covers neither an application to group determinants nor completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1300 statement](../../claims/Yin_C_A1300_v1.md#statement) | Uniform count under (1) with varying tracial algebras and both assertions for (2). |
| [Finding](#finding) | [C1300 argument](../../claims/Yin_C_A1300_v1.md#argument) | Whole proof, including varying laws, restriction, degree reduction, both limits and cancellation. |
| [Finding](#finding) | [C1279](../../claims/Yin_C_A1279_v1.md#argument) | Binary cuts, mixed derivative, phase averages and the sublinear trace estimate. |
| [Finding](#finding) | [C1191](../../claims/Yin_C_A1191_v1.md#taking-limits) | Joint affiliated realization, convergence of singular laws and preservation of relations under errors vanishing in measure. |
| [Finding](#finding) | [C1077](../../claims/Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Tightness, bounded transforms and continuity for finitely many affiliated coordinates. |
| [Finding](#finding) | [C1074](../../claims/Yin_C_A1074_v1.md#spectral-measures-and-inverse-operations) | Weak convergence of squared singular laws in the scalar case. |
