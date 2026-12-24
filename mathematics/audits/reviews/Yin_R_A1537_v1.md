---
author: Yin
---

# Finite coefficient tests for free crossed products

## Finding

On 2026-12-24T04:43 an isolated agent independent of proof development checked the full [initial proposal](../../claims/Yin_C_A1577_v1.md#decision-initial) of 2026-12-24T04:41, including the algorithm and the stack estimate for two measurements.
The reviewer received the fixed proposal, mathematical prerequisites at the invoked scope and applicable rules, with no development dialogue, defense or earlier review of this proposal.
Both conclusions hold under the stated finite tests.
No mathematical correction is required.

### The two measurements

Each occurrence has its own two coordinates, even when words or generators repeat.
Solving from the right gives a bounded graph over the original inputs, and reversing an equation by a unitary leaves its kernel and Gram unchanged.
The original coordinates give the graph map a lower bound of one.
Thus each closed low spectral subspace maps onto a closed subspace of equal trace dimension on which the stack has norm at most the same threshold.
The dimension formula against the strictly upper spectral subspace gives the desired inequality on closed lower intervals.
The entire kernel is carried onto the new kernel, so subtraction gives the inequality off zero, including thresholds that are atoms.

The two ends for a generator collect all its occurrences in the chosen orientation.
The diagonal blocks of either algebra lie in the base by normalization of \(\mathcal M\).
In a centered alternating product, a reversal of a generator would require a diagonal block of the intervening centered first factor, even if the two occurrences have different indices.
Each surviving term with a crossing therefore has vanishing expectation, since testing its coefficient against any element of \(\mathcal M\) still gives zero trace.
The independent signs remove precisely the off-diagonal blocks in each algebra.
With no crossings both algebras equal the base and the second Gram vanishes.
Zero input size separately gives zero nullity and zero integral.

### The invoked stack bound

I checked [C1576 at its initial argument](../../claims/Yin_C_A1576_v1.md#argument) for \(m=2\), using the sum trace of mass \(n\).
Clipping the Grams preserves the kernel and can only increase the integral of the stack by order on its support.
The [pair identity](../../claims/Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) applies after normalizing the trace.
In the [resolvent argument](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum), the expected resolvent stays invertible at each negative point, so [interior subordination](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) suffices for this base.
The sum of the trace derivative bounds for increasing the shifts is \(\mathrm t(C_s^{-1}(C_s-sI))\le n\).

For \(D=C_s/3\), the compression pivots lie between \(s'=s/3\) and one.
On the signed diagonal the pivot is the compression to the intersection.
Minimizing over that diagonal gives \(A_0^*D_U A_0\le 2S\), leaving one copy of \(S\ge s'I\) for the floor.
The restricted addition has full supports on both sides, so moving the product across preserves the logarithm with this floor, even for nonclosed range.
Since \(D_U\le I_U\), the resulting operator dominates \(D_U^{1/2}(A_0 A_0^*+s'I_U)D_U^{1/2}\).
The [congruence](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and [triangular](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) formulas thus give the addition error in C1576, including at most \(n\log 3\) from the increase of depth in \(2J\).
With the [finite inequality](../../claims/Yin_C_A1575_v1.md#finite-inequality), the kernel pivots and the upper spectral estimate give (6) with constant term \(n(3\log 3+1)\).
The meet bound gives \(\beta\le\nu\), and each fixed positive spectral measure has \(J_u/u\to0\) by dominated convergence.
Division yields equality without integrability, and monotone convergence covers infinite depth.

### Descent to the tests

Removing the transports sends each fixed source block through \(\alpha_i\), and restoring them uses its inverse.
The row of two projections transforms by the output unitary and two input copies of its inverse.
Consequently the finite terms require only word translates, arithmetic, adjoints and relative inverses.
For a first-list inclusion, \(Q-(P\wedge Q)\) has trace exactly the required difference, and zero trace forces equality by faithfulness.

On affiliated columns the equations for \(A^\dagger v\) impose the initial support and \(Ay=AA^\dagger v\).
Conversely every vector on the initial support belongs to the affiliated image of \(A^*\).
Separate copies for repeated arguments and separate outputs keep all graph equations within (1).
The graph gives the output image of \(JP_0\), and rank-nullity on \(P_0\) gives (4) regardless of auxiliary nonuniqueness.
Thus the maximum uses integer combinations of test ranks, and the denominator assertion follows by subtracting nullity from the original input size.

For bounded \(R\), compression of the graph projection to the output has support equal to the left support of \(R\) and dominates \(JP_0J^*\).
The affiliated image gives the same support for the latter.
Comparison with \(RR^*\) at squared thresholds and then restriction of \(B\) to \(P_0\) give the two lower spectral count inequalities.
The latter restriction retains all of \(\ker B\), so kernel subtraction occurs before extension by zero.
This covers \(Y_1\) and every addition row, while the disjoint crossing pairs give \(Y_2Y_2^*=2I\) on their outputs.
Integrating yields (3) at each depth, with repetitions absorbable by their finite multiplicities.
The construction and constant depend only on the formal data and \(\delta\).

The cited interfaces suffice at this scope.
The relative inverse identities are algebraic in the actual affiliated ring, with rectangular supports obtained from polar decomposition.
The review uses the recorded source units for the stated external inputs and does not re-audit the original source proofs or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1577_v1.md#statement) | All formal matrices and rational gaps, finite tests, nullity, common denominator and all logarithmic depths. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1577_v1.md#argument) | Whole proof including both spectral comparisons, freeness, transfer and the finite construction. |
| [Finding](#finding) | [C1576](../../claims/Yin_C_A1576_v1.md#decision-initial) | Initial statement and proof for two measurements with finite sign groups, including the kernel and integral limits. |
| [Finding](#finding) | [C1575](../../claims/Yin_C_A1575_v1.md#decision-reviewed-finite-filtrations) | Common terms, finite search, inclusion tests and addition error used for the stack. |
| [Finding](#finding) | [C1345 v2](../../claims/Yin_C_A1345_v2.md#passing-from-paths-to-the-stack) | Two inputs per traversal and reversal of crossing equations. |
| [Finding](#finding) | [C1287](../../claims/Yin_C_A1287_v1.md#algebras-on-the-inputs) | Centered incidence products with the enlarged private block. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Graph representations, supports and positive lower spectral counts. |
| [Finding](#finding) | [JZ19 U1](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Algebraic relative inverse, adjoint and support identities. |
