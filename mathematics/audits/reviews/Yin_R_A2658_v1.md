---
author: Yin
---

# Independent review of integral moment approximation for orbit sums

## Finding

On 2026-12-31T05:03 UTC an isolated agent for Yin reviewed the entire statement and argument of C2675 v1 without participating in proof development.
The initial inputs were the fixed mathematics and contract listed below, the indicated Conway pages and the applicable rules.
The reviewer received no development discussion, author defense or earlier review conclusions.
I find the argument complete for both coefficient rings, arbitrary target groups and orders, and every local limit specified in the statement.

The uniform first index over the identity label realizes the normalized trace, including for infinite target groups.
For each color the high moment bound on discarded rows tends to zero by taking the upper limit in the sequence first and then increasing the moment order.
The fourth moment controls the resulting trace Hilbert norm error on either side.
For a product of length \(b\ge1\), the stacked suffix maps have range projection dominated by the direct sum of the discarded spectral projections.
Polar decomposition bounds the trace codimension of their joint kernel accordingly.
Intersecting with the high singular subspace gives a tail \(O(t^{-2-2/b})\) at \(t=R^b\), integrable against \(t\,dt\) at infinity.
This justifies telescoping even when restoring the original inputs alongside the added bounded operators without any uniform norm bound on the former.

The finite color and radius restrictions have finitely many marked types and exhaust the root component even with countably many colors.
Right translation exchanges the roles of the indices with inversion of the relative group label.
On each bounded pair domain the expected counting measures are finite, so agreement on cylinders extends to all measurable tests there and then to the exhaustion.
This proves (2) directly and propagates the vanishing spectral mass above each rational polynomial norm bound to all vertices.
Countable intersection and coefficient continuity give a contractive unital representation of the input algebra.

I checked Conway VIII.5.14 and VIII.5.16 on printed pages 250–253 and accept the statements for this use without a full audit of their proofs.
The inclusion shares the identity, so each unit cyclic vector defines a state that extends to the larger algebra.
The cyclic inner products agree on the subalgebra, giving a reducing copy of each original summand.
The embedded vectors generate the larger representation, a necessary point for the conclusion about spectral measures.

The invariant recurrence runs backwards because its constant coefficient is a signed unitary monomial.
It gives all integral shifts and determines the averaged circle moments from the input alone.
For \(L(\mu_j+\check\mu_j)\) each moment is twice the real part of a diagonal entry in \(D\), hence an integer.
I checked the required part of C2426 directly.
Bounded gaps of approximate atomic periods and the zero square mean for the atomless coefficients force integer atomic coefficients and hence a period.
For the atomless part \(\beta\), successive weak limits in \(L^2(\beta)\) preserve integral pairings of powers.
If infinitely many coefficients survive, choose a nonzero weak limit \(v\) of powers with exponents escaping to infinity in absolute value, minimizing its positive integer squared norm.
If \(v\,d\beta\) has infinitely many nonzero moments, a subsequence of distinct translates of \(v\) has a nonzero weak limit of the same norm by minimality.
Strong convergence and integer squared distances force eventual equality, contradicting atomlessness.
Thus \(v\,d\beta\) has finite Fourier support and is absolutely continuous, yet \(v\) vanishes on the absolutely continuous part of \(\beta\) by Fourier decay, a contradiction.
No prime congruence is needed.
Haar expectation eliminates the countable possible atoms simultaneously at all vertices for every nonconstant monomial.
Positivity passes absolute continuity to each summand, and centrality makes every Haar null spectral projection vanish on the generated space.

In (3) the relative permutation \(\beta\ne1\) moves the identity coordinate, so each error term vanishes weakly.
The weak limit preserves reduction and discrete entries, with finite row and column supports from the norm bound \(L\).
These entrywise limits are measurable independently of the state extensions.
Replacing one occurrence at a time gives mixed moments by bounded convergence, also for adjoints and when all sums were input colors.
For \(L=1\) the error sum is empty.

For each fixed pair \((\alpha,\beta)\) in the error, distinct exponents give orthogonal group labels.
The triangle inequality gives \(L(L-1)/\sqrt N\) without any orthogonality across pairs.
Traciality from (2) permits bounded factor replacements after fixing \(N\).
If the rounded error has trace Hilbert seminorm \(\epsilon\), each discarded fraction is at most \(\epsilon^2\) by discreteness and (2).
The final error is at most \((1+2L)\epsilon\), with rounding itself costing at most a factor two.
The output bound \(L^2\) holds on every approximating graph.
Finite propagation and right translation give group-ring matrices of the same orders, so a diagonal choice of finite tests preserves the original inputs and supplies all the added sums along one subsequence.

The direct sources suffice at the inspected scopes.
C2674 supplies the comparison list and L17 the mass transport convention only.
This implication about moments establishes neither determinant lower bound in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2675 v1 statement](../../claims/Yin_C_A2675_v1.md#statement) | All hypotheses, simultaneous approximation, local limits and spectral conclusions. |
| [Finding](#finding) | [C2675 v1 argument](../../claims/Yin_C_A2675_v1.md#argument) | Entire proof including trimming, representation, circle measures, recovery and return to matrices. |
| [Finding](#finding) | [C2426 v1 circle argument](../../claims/Yin_C_A2426_v1.md#what-positivity-and-integrality-force-on-a-circle) | Integer Fourier coefficients through finite Fourier support of the atomless part. |
| [Finding](#finding) | [Conway VIII.5.14](../../literature/pdf/Con90.pdf#page=265) | Printed pages 250–252, cyclic representation and identification on the smaller algebra. |
| [Finding](#finding) | [Conway VIII.5.16](../../literature/pdf/Con90.pdf#page=267) | Printed pages 252–253, state extension for the unital inclusion. |
| [Finding](#finding) | [C2674 v1 statement](../../claims/Yin_C_A2674_v1.md#statement) | Comparison of the finite tuple in condition 4 only. |
| [Finding](#finding) | [L17 v1 definition](../../ledger/Yin_L_A0017_v1.md#mass-transport-atoms) | Comparison of the ordered pair identity only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope comparison with both lower-bound questions only. |
