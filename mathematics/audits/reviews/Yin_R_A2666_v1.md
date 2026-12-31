---
author: Yin
---
# Inverse cost after adjoining two halving equations

## Finding

At 2026-12-31T05:59 UTC an isolated agent for Yin independently checked the full statement and argument of [C2683 v1](../../claims/Yin_C_A2683_v1.md#statement) and found no gap, including in the uniformity of (2) and the application (3).
The reviewer took no part in developing the proof and received the fixed mathematical text, the specified dependency passages and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) without prior findings or development discussion.

The [indicator construction](../../claims/Yin_C_A1484_v1.md#prescribing-the-logarithms) gives invertible \(B\), polynomial \(N\) and \(-\mathcal P(B)/N\to\infty\).
Restriction to right cosets preserves the operator norm and the regular trace law under inclusion.
Only old column \(i\) gains one incidence, and the added rows have absolute sums three.
Eliminating the two subdiagonal entries by successive shears uses bounded pivots with bounded inverses at each \(L\).
The [summed trace determinant rule](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) therefore applies without any kernel correction.
The logarithm increases by \(2\log 2\), so division by \(N+2\) preserves the divergence.
Both added residuals vanish identically.

The [column construction and (7)](../../claims/Yin_C_A2006_v1.md#the-finite-input-columns) give the residual estimate uniformly by restriction of the entire array to one column.
The polynomial term count there holds before the final translations, so arbitrary integer coefficients at \(K\) sites cost at most \(K\) times the original bound.
The [prime factors](../../claims/Yin_C_A1108_v1.md#parameters-and-the-split-weights) are odd.
The [actual link](../../claims/Yin_C_A1484_v1.md#short-explicit-edge-replacements) has odd original determinant and the edge transitivity required for the [deletion formula](../../claims/Yin_C_A1483_v1.md#an-edge-replacement-of-prescribed-girth).
Thus \(v_2(d_L)=1\), and the [link size](../../claims/Yin_C_A1484_v1.md#effect-on-the-whole-list) gives \(\log(2d_L)=o(\sqrt L)\).
Multiplication by four kills the old entries and the first new entry modulo two.
The last contribution survives since a nonempty finite support cannot be invariant under right translation by \(a\).

In one nonzero left coset part of a multiplier, the maximal possible product length forces a longest prefix and all \(m\) positive steps without cancellation.
At least \(2^{m-1}\) suffixes work even for the empty prefix, each multiplying the nonzero prefix coefficient by the unit \((-1)^m\) over every stated prime power ring.
This proves (5) and excludes a denominator at \(p\) by minimal clearing and reduction.
Applied to \(4E\) at \(p=2\), it contradicts the surviving support of size at most \(2K\) whenever \(2^{m-1}>2K\).

For the chosen \(m\) this strict inequality holds even when \(2K\) is a power of two.
A chain of at most \(A-1\) intersections followed by one suffix has length at most \(2r(A-1)+r\) after removing the initial center.
The [prefix maps in (8)](../../claims/Yin_C_A2006_v1.md#exact-division-in-the-free-group) preserve the resulting ball, and simultaneous vanishing of the tests would give a right factor \(h^m\) on every component.
At depth \(j<m\) all terms with exponent above \(j\) disappear, so a nonzero test coefficient has denominator dividing \(2d_L Q^{j+1}\), even if \(m>r\).
The norm bound \(2M^m\) and the disjoint component supports give the displayed lower bound in C2683 by Cauchy–Schwarz.
With \(s=\log(2K)\ge\log 2\), its logarithmic cost is \(O(\sqrt L+s\sqrt L+s\log L+s^2)\), as required uniformly in \(K\).
Right multiplication by the residual costs at most its operator norm in the trace Hilbert norm, yielding the second inequality of (2).

After removing the common power of two, right multiplication by each entry of \(W\) permutes the support within its own coordinate.
Thus \(K=(N+2)|\operatorname{supp}Y|\) even with repetitions, and \(s=o(\sqrt L)\) makes the loss in (3) at most \(o(L)\).
Decomposing output coefficients by left cosets preserves the sum of their squares, so the squared lower bound \(e^{L-o(L)}\) exceeds the modified [C2006 test](../../claims/Yin_C_A2006_v1.md#statement) threshold \((N+2)e^{L/4}\).
This argument decides neither the original test nor the Task.
The cited local inputs were checked at their uses, with no further source needed for these deductions.
The review does not certify the underlying literature, the entire proofs of the input claims or Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2683_v1.md#statement) | Entire setup, logarithmic loss, divisibility obstruction, uniform estimates and translated rows over arbitrary overgroups. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2683_v1.md#argument) | Whole proof, including the cited input hypotheses, parity, support, coefficient estimates and comparison with the modified inverse test. |
