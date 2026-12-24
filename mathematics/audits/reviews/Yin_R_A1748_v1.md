---
author: Yin
---

# The two circulation bounds under half-turn exchange

## Finding

At 2026-12-24T22:24 UTC an independent agent for Yin checked the full [proposal of 2026-12-24T22:23](../../claims/Yin_C_A1786_v1.md#decision-initial).
The reviewer had no part in developing the proof and received the fixed proposal, its necessary mathematical inputs and applicable rules in isolation from development discussions, defenses and prior findings on the submission.
Both (2) for each maximizing circulation and (1) pass.

The pivot \(b\) leaves \(-b^{-1}-(v/u)ab^{-1}-w/u-(z/u)a\), since \(D+vw=uz\).
Thus the right factor \(b^{-1}\) and pivot contribute zero and the scalar normalization costs exactly \(\log|u|\).
This use of ordinary multiplicativity also holds before finiteness of the logarithm is known.

Every moving row frees its identity column at the head and needs one column at the tail.
Local balance suffices because every entry of \(S\) is nonzero.
The two types distinguish rows even for \(r=s\), and neither shift is zero, so a moving entry cannot coincide with its identity entry.
For reverse scoring, subtracting \((\zeta^q-1)/(\zeta^r-1)\) from \(V\) kills its value at \(a\) and leaves a nonzero value at \(b\).
At a column \(y=t_jh\), the increment of \(V\) on moving to \(xy\) is \(\zeta^j V(x)\).
Every simple cycle using an edge outside the optimal union has strictly negative total gain, so increasing just those outside edge weights sufficiently little leaves all cycle gains nonpositive.
The resulting finite row adjustments give strict slack there and preserve the common shift under right translation by \(H\).
The equal-level comparison therefore applies on the countable group \(H\) without an order assumption.
Each of the two diagonal trace terms gains a factor \(d\) under induction.
Subtracting \(2d\log t\) gives the trace of \(\log(A^*A+t^{-1}I)\) in the induced coordinates, and likewise for \(B\).
The bounded upper majorant for \(t\ge1\) permits decreasing limits even at zero spectrum.

Every simple cycle in the oriented difference is independently feasible to toggle and has zero score change by optimality and additivity.
Two such cycles would give a third optimum.
Translation preserves both the signs and types on the unique cycle, since it sends each circulation to the complement of the other.
Its fixed-point-free involution advances the cycle by half its length, so the two half-products agree and their common image is \(d/2\).
Torsion-freeness makes the full product \(p^2\) of infinite order.

At a cycle vertex the incoming and outgoing transfers replace just one of the two rows.
Expanding along the forced identity rows leaves every entry of the indicated minor, since every local bijection extends.
Extra moving entries in columns consumed by those identities cannot affect the expansion.
After stripping the common row factor, a pivot of modulus \(P_j\) leaves each alternative with modulus \(|\det S[O_j,I_j]|/P_j\) and its own group factor.
These moduli are positive even for full minors because \(\det S=z/u\).
The pivot row is supported at that vertex alone, so the other endpoint is unchanged.

Along an added arc the next coefficient is scalar and the transfer uses \(t_i^{-1}xt_j\).
Along a removed arc the moving coefficient is the next one and the transfer uses its group inverse.
Thus factoring the next coefficients extracts one matching product, and substitution leaves the conjugate of \(p^2\) with scalar modulus equal to the other product divided by the extracted one.
This also works for two vertices, where only one substitution is needed.
The infinite-order binomial formula includes equal product moduli.
Restoring common pivots and off-cycle blocks therefore gives the larger of the two sums in (2) before scaling.
The singleton entries \(S_{ab}\) and \(S_{ba}\) occur equally often by equality of the total outgoing and incoming type \(a\) counts.
The geometric mean of their moduli is \(\sqrt{|D|}/|u|\), giving (1) together with the four remaining moduli.

The cited interfaces suffice at their indicated scopes.
In particular the induction and score calculation uses no odd-order interpolation, and the [HS07 source record](../literature/HS07/Yin_U001.md#affiliated-logarithms) covers ordinary multiplicativity with summed matrix trace.
I found no missing source input in the proposal.
This review accepts the cited results at those interfaces and covers neither a fresh audit of their underlying sources nor completion of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1786_v1.md#statement) | Both choices of scored type, the exchange hypothesis and both bounds for all allowed coefficients. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1786_v1.md#argument) | Entire proof including the two-vertex case, common pivots and the paired singleton estimate. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary multiplicativity and zero logarithms of shears in the logarithmic ring argument. |
| [Finding](#finding) | [C1492](../../claims/Yin_C_A1492_v1.md#decision-reviewed-odd-abelian-covers) | Coset coordinates, regular trace and cocycle increments in the score construction. |
| [Finding](#finding) | [C1493](../../claims/Yin_C_A1493_v1.md#decision-reviewed-optimal-permutations) | Finite adjustment retaining the union of maximum matchings. |
| [Finding](#finding) | [C1418](../../claims/Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Equal-level comparison (3) on the induced matrix. |
| [Finding](#finding) | [C1491 v2](../../claims/Yin_C_A1491_v2.md#decision-reviewed-extreme-products) | Infinite-order binomial integral including a tie in modulus. |
