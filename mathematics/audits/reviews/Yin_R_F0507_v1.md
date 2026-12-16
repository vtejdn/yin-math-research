---
author: Yin
---

# Scalar observation of a frame under reflected changes

## Finding

At 2026-12-16T01:46 UTC an isolated Codex reviewer for Yin checked the entire [F0503 v1 candidate](../../claims/Yin_C_F0503_v1.md#decision-reflection-candidate) dated 2026-12-16T01:44 UTC.
The reviewer took no part in proof development and formed the initial findings from the candidate, its mathematical inputs, the Task scope and applicable rules, without prior findings, development dialogue or proposer defenses.
The reviewer then verified the applicable independent coverage of [the width estimate](Yin_R_F0500_v1.md#finding), [the ordered grids](Yin_R_F0501_v1.md#finding) and [the marked differences implication](Yin_R_F0505_v1.md#finding) at their unchanged inputs.

The proof establishes the stated observation for every admissible frame, for each prescribed event and assignment of scores and transpose columns.
The cited project results and elementary estimates account for the proof inputs, with no unresolved source issue identified.
This finding does not supply the hypotheses in the Wigner model or establish completion of the Task.

### Choice of constants and probability

The binary label and the score are defined on unordered configurations before the auxiliary ordering.
The same graph and ordering serve both probability estimates.
After each \(k_p\) from F0497 take \(L_p\) a sufficiently large multiple of \(qh+1\) for F0501, whose lower bound needs neither the final group size nor any later length.
The number of possible coefficient vectors at a pair is at most \(\sum_{j=0}^{2k_p}2^j\binom nj\le n^{5k_p}\) eventually.
The weights are fixed scalars, so the menus precede the marks and remain constant on the disk.

For a row degree \(N\) of mean \(\mu\), the bounds \(\mathbb E 2^N\le e^\mu\) and \(\mathbb E 2^{-N}\le e^{-\mu/2}\) give exponential decay in \(b_n\) at both cutoffs since \(b_n/10\le\mu\le b_n\).
Rows use disjoint marks, so even summing over \(2^n\) subsets gives an exceptional probability \(e^{-c n b_n}\) for at least \(n/20\) bad rows.
At least \(n/10\) positive rows remain, each supplying at least \(b_n/(40a)\) groups eventually.
The two exponential errors together with \(n^{-B_0-2}\) fit \(n^{-B_0}\) for large \(n\).
These are joint bounds on failure with membership in the event, with no division by its probability.

### Holomorphic columns and area

For each alternative choose a point in \(D\) giving the asserted lower log bound and project the holomorphic vector \(B^{\mathsf T}W_i'\) onto a unit direction attaining its norm there.
The logarithm of the resulting scalar modulus has the same upper bound \(w+O(1)\) and is bounded above by the log vector norm.
Its submean on the triple-radius disk centered there gives the claimed mean deficit, since that disk lies in \(4D\) and contains \(D\).
The area ratio is nine, and the deficit at a violation of (4) is at least \(g/8\) for a nonnegative upper bound.
There are at most \(\prod_p(1+2L_p)\) tests per group and at most \(2nb_n/a\) groups.
Dropping below \(\theta nb_n/a\) successful groups loses at least \((1/400-\theta)nb_n/a\) groups, so the relative area cost is \(O(w/g)=O(n^{-1/2000})\).
This uses only the stipulated holomorphy of the observed columns and a fixed norm bound on \(B\).
One can omit residual null sets for all the alternatives by finiteness, and for (2) separately for each tested \(Y\).

### Cancellation and the common functional

At each point under consideration \(\dim\ker(CY_i)\ge h-r=r\).
A single isometry into this kernel kills every block \(BCY_iR\) contributed by a reflected edge, including when \(CY_i\) has smaller rank.
The common background cancels and the remaining center block is \(BX\).
For \(v=B^{\mathsf T}W_i'\), the inequality \(\|v^{\mathsf T}X\|\ge s_{\min}(X)\|v\|\) follows by using the adjoint on \(\bar v\).
The two residuals at scores \(t'\ge t\) and \(t\) thus give \(s_{\min}(X)\le2e^{-t+2w+g/8}\), even though \(v\) can change with the alternative.

The disjoint position alphabets and exclusion of other marked neighbors in F0497 ensure that simultaneous replacements add their indicator changes without collisions.
Including zero for the unchanged choice, this gives every sum of the \(m\) finite sets for this same \(R\).
The determinant case of F0496 uses dimension \(r^2\) and degree \(r\), so \(m=r^2(r-1)+1\) suffices, including \(m=1\) for \(r=1\).
It gives one functional for all packet differences of a single part.
If \(Q\) is a bounded right inverse of \(C\), the lifting \(X\mapsto QXR^*\) has Hilbert–Schmidt operator norm at most \(\|Q\|\).
Thus the composed functional has norm at least \(1/\|Q\|\).
Subtracting the second replacement from the first and dividing by \(d_{il}\) gives the distinguished term with coefficient \(+1\), and the other terms have the negatives of the prescribed menu coefficients.
The normalized error is at most \(K n^3 e^{-t+2w+g/8}\le e^{-t+g}\) eventually, for a fixed \(K\).

The packet pairs and pool are fixed for all parts before varying the point.
Only the successful part and functional need vary, as allowed by F0501.
Zero extension preserves the degree bound and each vectorized block has norm at most \(\sqrt h e^w\le e^g\) on \(2D\).
With threshold \(t-g\), F0501 gives error \(e^{-t+21g}\), within (3), since the ordinary bilinear coordinate pairing is \(\operatorname{Tr}(u^{\mathsf T}Y_l)\) under matching vectorizations.
Its family count, leaf fraction and dimension apply unchanged, and the smaller of its area exponent and \(1/2000\) suffices here.
The factor bounds affect only constants and how large \(n\) must be.
The probability event is uniform over the frames, and failure of the final conclusion depends only on the marks, so every ordering above a failing configuration is exceptional.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Frame observation](../../claims/Yin_C_F0503_v1.md#statement) | Full hypotheses, quantifiers, ambient law, precision, dimensions and area conclusion. |
| [Finding](#finding) | [Successful grids](../../claims/Yin_C_F0503_v1.md#grids) | Complete proof from parameter choices through the degree, score and log deficit estimates. |
| [Finding](#finding) | [Reflected changes](../../claims/Yin_C_F0503_v1.md#rank) | Cancellation, additive grid, least singular value, normalization, fixed choices and removal of the ordering. |
| [Finding](#finding) | [Regular chart](../../claims/Yin_C_F0492_v1.md#statement) | Branch, disk and degree conventions only. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended almost-sure problem only. |
| [Finding](#finding) | [Ordered grids](../../claims/Yin_C_F0497_v1.md#statement) | Probability, successive choices, label, score, distinguished leaf and common pool. |
| [Finding](#finding) | [Disjoint symbols](../../claims/Yin_C_F0497_v1.md#cell) | Distinct position alphabets and collision exclusion for additive changes. |
| [Finding](#finding) | [Base injections](../../claims/Yin_C_F0497_v1.md#base) | Exclusion of all marked neighbors outside the group. |
| [Finding](#finding) | [Marked differences](../../claims/Yin_C_F0501_v1.md#statement) | Uniform implication with fixed menus, varying witnesses, shifted threshold and admissible disk. |
| [Finding](#finding) | [Width estimate](../../claims/Yin_C_F0496_v1.md#statement) | Determinant case on all sums and one common functional on all differences of the selected part. |
