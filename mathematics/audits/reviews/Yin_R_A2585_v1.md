---
author: Yin
---
# Partial logarithmic bounds on conjugation orbits

## Finding

At 2026-12-30T20:23 UTC an isolated agent who did not develop the proof independently checked the full statement and argument of [C2605 v1](../../claims/Yin_C_A2605_v1.md#statement).
The agent used the fixed mathematical inputs below and the applicable rules, without prior findings, development discussion or author defenses.
I find the equivalences and all stated consequences valid at their indicated scopes.
In the sparse example, the position number means the position **within** the subsequence, so \(\omega_{n_k}=1/k\) for increasing \(n_k\).
Using \(1/n_k\) instead could give a convergent sum.

The coefficient sum bounds the operator norm, hence \(0\le L_e-2J^-\le k\log D_e\) at finite loss for order \(k\), with simultaneous divergence.
The polynomials increase to the required integrand on the normalized Gram spectrum, including value zero at the kernel.
This proves the trace test even for varying ranks.
Finite word tests and cylinder nonemptiness in \(0'\) make strict exceedance decidable in \(0''\) after existential search.
Unboundedness passes to a child at every level, and the forbidden bounded prefixes are enumerable in \(0''\).
Thus \(X_0\) decides emptiness of the resulting closed class.
In the relativization of [C414](../../claims/Yin_C_A0414_v1.md#choosing-a-single-low-oracle), each finite stage leaves a nonempty closed class relative to \(0''\) with the previous choices fixed.
The divergence choices decide the jump of the limiting join, and the diagonal avoidance bit cannot choose an impossible child of an extendible prefix.
The selected high-loss replacements each need only a fixed finite cylinder and \(0'\).

The weight tests require at most three jumps, and each chosen schedule is computable separately.
Preservation of the first \(t\) bits at stage \(t\) decides every final word bit in \(X_0\).
The full reserve and all nonreserved assignments together cost at most two units of weight.
An infinite-weight output domain therefore leaves arbitrarily large unused indices of sufficiently small weight for each repetition.
Any unmet repetition would eventually see one, contradicting the stage rule.
The distinct assignments force strict errors exceeding \(n\), even if finitely many errors are allowed.

The positions partition the positive integers with computable arities.
The final cyclic entries recover \(X_0\), while finite support and [C2604's word tests](../../claims/Yin_C_A2604_v1.md#the-quotient-and-the-finite-initial-segment) give the converse reductions.
The [pair embedding](../../claims/Yin_C_A2604_v1.md#encoding-the-tuples) preserves the whole marked pair off the exceptional set for each fixed \(e\), since even the last entry has constant type there.
Subgroup inclusion preserves singular laws.
For a fixed orbit the reserve sequence needs no oracle.
A total majorant at \(v_i\) bounds the running time of the \(i\)-th diagonal computation if it halts.
Inductively, given \(Z\) from the majorant, the compiled \(X_0\)-machine makes only translated \(Z\)-queries.
Answering those from \(Z\) and counting simulated steps yields \(Z'\), through \(X_0'\), without assuming \(X_0\) initially.
Conversely \(X_0'\) decides strict exceedance uniformly, so finite losses admit total bounds.
For any one finite collection of final markings the choices can be hardwired, giving word tests in \(B\) and rational cut decisions in \(B'\).
This yields individual computability without a uniform choice of those programs.

The [C413 linearization](../../claims/Yin_C_A0413_v1.md#a-fixed-linear-pencil) uses only the two letters even for inverse steps.
The finite triangular pivot and its inverse are uniformly bounded, as are both eliminations.
By [C448 (4)](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold), multiplying by such a factor shifts logarithmic depth by at most \(\log C\) in each direction after removing the unchanged zero mass.
Integration costs at most the matrix order times \(\log C\), also for right multiplication by taking adjoints.
The pivot has bounded negative cost, so \(L_e\le 2J^-(M)+C_e\) and the reverse comparison hold even at infinite loss.
Testing \(2k(n)+C_e+n\) therefore forces \(J^-(M)>k(n)+n\).
Rank follows from increasing support traces, and the positive log trace is effective by Lipschitz approximation on a bounded interval, giving the asserted individual pencil computation.

For the neighborhood test, each finite collection of retained cylinders restricts an unused coordinate by only finitely many bits.
Its original marking admits arbitrary loss there.
The limit preserves those cylinders and each fixed changed coordinate.
Infinite weight at the limit leaves an unused witness for any unmet pair, with a positive lower bound valid at all sufficiently late visits.
This contradicts inaction and forces unbounded weighted losses for every eligible prescription.
The reciprocal weights under individual finiteness are upper semicontinuous and can approach zero near the constant array in every coordinate.

Finite patterns at each budget and the rank bound give the claimed existential equivalence, including conversion to lower bounds.
The [C1114 torsion-free implication](../../claims/Yin_C_A1114_v1.md#statement) gives a nonintegrable tail under failure of complex strong Atiyah.
Otherwise every finite power of \(H\) meets the rank hypothesis of [C2604 (2)](../../claims/Yin_C_A2604_v1.md#statement).
Infinite negative cost forces one divergent finite test, preserved by restriction to its finite product of summands and zero padding.
The reduction leaves the partial estimates under \(\mathsf I\) and explicit budget bounds unresolved.
It does not complete the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).

The cited project inputs cover the uses checked above.
I found no missing substantive source for the local deductions.
I used C2604 (2) and the C1114 implication as fixed results and did not re-audit their upstream proofs, external literature or discovery history.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2605 statement](../../claims/Yin_C_A2605_v1.md#statement) | All quantifiers, weight schedules, orbit and pencil conclusions, computability and implications. |
| [Finding](#finding) | [C2605 argument](../../claims/Yin_C_A2605_v1.md#argument) | Whole proof, including both diagonal arguments, all direct applications and the limits of the reduction. |
