---
author: Yin
---

# Independent review of the kernel comparison for graphs of large girth

## Finding

At 2026-12-30T01:30 UTC I verified the full statement and argument of [C2506 v1](../../claims/Yin_C_A2506_v1.md#decision-initial) through the initial decision, Git blob `fd4985cb1c0915eb4c54fd4859366b18edf94929`.
I worked as an isolated review agent outside proof development, with the proposal and its fixed mathematical inputs, without proposer discussion or prior findings on this proposal.
I first checked blob `7102d0d966ac35bc20eb1337c882f1c4768d71fe` and found that averaging uses (9) simultaneously across all levels.
I then checked the wording above (10) in the stated revision, which makes this direct use of (9) explicit.
I find the comparisons and the cycle application valid.

The identity representation of \(\mathcal M\) and the finite set of free generators meet the hypotheses of [C1128 (1)](../../claims/Yin_C_A1128_v1.md#tensor-products-with-free-groups).
Augmentation preserves coefficient ranks, so the spatial rank dominates the original rank.
In the left regular action, steps prepend letters with the sign given by the arrival row and departure column.
Reversal cancels the last step, and a reduced word records a unique walk from a fixed root.
The tree compression thus gives the vertex block after applying the group trace.
The complements of the roots are direct sums of branches with invertible shifts at \(i\epsilon\).
In (4) the minus sign on the branch term gives \(A=\epsilon I+\sum_t H_{vt}\operatorname{Im}(m_{t\to v})H_{tv}\).
Multiplying \(\operatorname{Im}(-m^{-1})\) on the left by \(m\) and on the right by \(m^*\) gives \(\operatorname{Im}m\), yielding (5) and the coisometry in (6).
For (7), the missing branch adds \(H_{vw}m_{w\to v}H_{wv}\) to \(M_v^{-1}\), and the other term in \(Q_{vw}B_{wv}\) supplies \(A_v^{-1/2}H_{vw}\) on the \(w\) coordinate.

Each \(P_{vw}\) is a contraction.
Summed over oriented edges, the traces of \(I-P_{vw}^*P_{vw}\) total at most \(n\) by (5), and reversing the edges and using cyclicity gives at most \(2n\) for the other terms of the weights.
In (9) the term for the reversed edge charges the \(2Q_{vw}^*Q_{vw}\) part of \(W_{wv}\), distinct from the part used if that edge itself is selected.
Each first endpoint charges its vertex term at most once.

Each walk without immediate reversal through depth \(L\) is simple, since its first repetition would close a cycle of length at most \(L\).
Two different such walks ending at the same vertex would contain a cycle of length at most \(2L\) between their first divergence and a subsequent meeting.
Thus (9) applies once to all edge rows, including \(B_{vw}\) for an edge start.
For a \(Z_v\) start, the proof of (9) leaves \(2Z_v^*Z_v\) unused because the root is absent among the first endpoints.
Hence \(\sum_{j=0}^L F_j\le\langle S\xi,\xi\rangle\).
Iteration of (6) charges the error at each vertex at most once for each terminal depth, so summing gives
\[
 (L+1)F_0\le \langle S\xi,\xi\rangle+L\epsilon\|\xi\|^2 .
\]
This proves (10), including walks that terminate early.

Conjugating (10) by \(K^{1/2}\) gives \(\|CK^{1/2}\|\le1\).
The vertex inequality consequently bounds \(K_{vv}\) by \(M_v A_v M_v^*\) in that order.
The corner inverse identity gives \(\mathrm t(p)-\epsilon\mathrm t(K)=\eta\mathrm t(KS)\).
Cyclicity and the row bounds charge at most \(2n\) for the vertices and \(3n\) for the edges.
The net \(\epsilon E(K)\) is bounded by \(q\), and its other upper bound decreases ultraweakly to \(\hat q\) by spectral calculus and normality.
Thus any weak star cluster point satisfies (1), including the trace order by augmentation.

Regrouping the self-adjoint dilation respects the edge labels since reversing the edge takes adjoints of the letters.
Its nullity difference is twice the rank difference, and compression to the input cannot increase the positive trace losses.
For \([U,-I]\) the sum of input and output sizes is \(n+2m\), giving the trace norm constant \(10(n+2m)\) before division by \(L+1\).
The first graph block is \((I+U^*U)^{-1}\).
In the self-adjoint case the rotated upper right difference is \(\Delta a-i\Delta c=-i\Delta(c+ia)\) and the lower left is its adjoint.
Consequently the trace norm doubles that of \(\Delta(c+ia)\), with \(c+ia=(U-iI)^{-1}=y(H-z)^{-1}\), giving \(15n\) in (3).

The common left multiplier in [C2504](../../claims/Yin_C_A2504_v1.md#excluding-small-trees) is invertible in \(D\) and bounds the coefficient row by functional calculus on its product with its adjoint.
It preserves the pattern and both ranks on each principal submatrix.
Off \(W\) the remaining graph has the required girth, and [C2504 (3)](../../claims/Yin_C_A2504_v1.md#large-integral-multiples) applies uniformly in the size and heights, including the group case via the regular closure there.
Subtracting the loss in (2) gives (11) by monotonicity under compression, with the empty complement immediate.
For \(\beta>\alpha\), the union of a maximal such packing meets every short cycle and must contain at least \((1-\alpha/\beta)N\) vertices, proving the claimed count.

I checked the interfaces of the two accepted inputs at the scopes below.
I did not re-audit their upstream proofs, assess priority or review completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2506_v1.md#statement) | All hypotheses and conclusions of (1) through (3), the rectangular common lower bound, (11), cycle packing and the group case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2506_v1.md#argument) | Whole proof including tree compression, recursion, simultaneous weighting across all levels, inversion and limit, dilation, graph projections and principal deletions. |
| [Finding](#finding) | [C1128](../../claims/Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Greatest spatial rank in (1) compared with augmentation over the coefficient algebra, blob `b33ef800c788bd63dfc1ea6c8ca1c5d7216fa21d`. |
| [Finding](#finding) | [C2504](../../claims/Yin_C_A2504_v1.md#decision-reviewed-singular-forest) | Twisted kernel estimate (3) on principal submatrices, common bounded reduction and integral group ranks, blob `2b6dd21a4d4c60b37d546998fe3135cac012a4c5`. |
