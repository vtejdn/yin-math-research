---
author: Yin
---

# Integer rank and the sharp singular value estimate for at most one nonperiodic orbit

## Finding

At 2026-12-24T16:58 UTC I independently checked the full statement and argument of [C1718 through its initial decision](../../claims/Yin_C_A1718_v1.md#decision-initial) for Yin.
I had no role in developing the proof.
I received the fixed proposal and checked its mathematical prerequisites at the invoked scope in isolation, without proposer discussion, defenses or prior findings on this submission.
The argument passes conditional on [C1717 as submitted](../../claims/Yin_C_A1717_v1.md#decision-initial).
I found no further mathematical gap or source omission.
This finding leaves the proof of C1717 and completion of the underlying Tasks outside its scope.

The normalized matrices are over \(\mathbb C\), and their word counts are exactly those in C1715, before any identifications among group labels.
The last implication of that result supplies both subexponential growth and \(m\le1\).
These are also sufficient as direct hypotheses for the application of C1717, whose growth convention agrees with [C1716](../../claims/Yin_C_A1716_v1.md#statement).
The periodic cycles are finite in number since the periods are bounded on a finite alphabet.
The fixed crossing monomial and the periodic changes of coordinates therefore give only finitely many possible word tests, including the test on the residual label when present.

If that label equals the identity, the residual rank must be evaluated after specialization.
Otherwise all nonzero powers have trace zero, so the circle law is Haar and a nonzero maximal minor vanishes only on a null set.
This gives precisely the generic rank \(k\) with the summed trace.
For row and column selections \(P,J\) with \(L=PZJ\) invertible of size \(k\), the selected columns span those of \(Z\) and \(P\) is injective on their span.
Thus \(ZJL^{-1}PZ=Z\) over the relevant field.
Every nonzero denominator in the rational case is invertible in the affiliated ring and has inverse in \(D_\Gamma\).
The zero inner inverse covers \(k=0\), including empty blocks.
C1717 now gives the rank shift and the Moore–Penrose assertion, and the kernel projections are \(I-T^\dagger T\) and \(I-TT^\dagger\).

Write \(S\) for the square compression with diagonal \(Q_1,L,Q_2\).
Its size is the sum of the two \(Q_b\) sizes and \(k\), equal to the rank of \(B\) by the stated elimination.
For an affine diagonal block of size \(l\) with nonzero determinant polynomial, the inverse norm exceeds \(t\) only where the determinant has modulus at most a constant times \(1/t\).
The arc near a root of order \(j\le l\) has length \(O(t^{-1/j})\), and the trace counts at most \(l\) singular values per point.
This proves the claimed tails for \(L^{-1}\) and, by direct sums, \(Q_b^{-1}\).
The constant cases and identity summands are bounded.

In the triangular inverse each product uses a subset of the diagonal factors, once each, separated by bounded entries.
For \(d=d_1+k+d_2>0\) the thresholds for that subset multiply to at most \(t\) for \(t\ge1\), and each positive weight contributes a loss \(O(t^{-1/d})\).
The sum and product inequalities of C1710 apply to these affiliated matrices with no independence assumption on the labels.
They give the same order for the inverse of \(S\) after a constant rescaling.
For \(d=0\) all factors are bounded.
The dimension bound gives \(d\le n-h_1-h_2+k=r\), even in the presence of stabilizing identities.

With \(m_A\) the strict upper tail, contraction gives \(m_S(s)\le m_B(s)\).
Subtracting from their common rank bounds the positive count for \(B\) by that for \(S\), which is at most \(m_{S^{-1}}(1/(2s))\) by polar decomposition.
For the stabilized relation \(B'=E T' F\), one has \(m_{B'}(cs)\le m_{T'}(s)\) for \(c\ge\max(1,\|E\|\|F\|)\).
Rank equality and \(cs<1\) thus transfer the bound to \(T\) without counting any added identities.
Uniformity follows from the bounded changes and finitely many constant block and minor choices, using the size bound on the count away from zero.

The integral of \(Cs^{1/r}\) against \(ds/s\) on \((0,1]\) equals \(Cr\) for \(r>0\), while rank zero gives an empty logarithmic integral.
Deleting zero letters preserves every surviving word, and each remaining integral letter costs at least one unit of the total absolute sum.
This proves the finite-list uniformity.
For the Jordan example the only letter has invertible powers, and the determinant vanishes to order \(r\) at angle zero while the other \(r-1\) singular values stay bounded below.
The rank is \(r\) almost everywhere and the punctured arc gives a lower count of order at least \(s^{1/r}\), including \(r=1\).

The source check covers the stated internal inputs and the direct calculations above.
Only the elementary inequalities and Jordan calculation of C1710 enter, so its general free word hypothesis is unnecessary for the compression estimate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1718 statement](../../claims/Yin_C_A1718_v1.md#statement) | Both hypotheses, rank and finite tests, division closure, sharp power, logarithmic bound and integral uniformity. |
| [Finding](#finding) | [C1718 argument](../../claims/Yin_C_A1718_v1.md#argument) | Whole argument including the full rank compression, transfer through stabilization, degenerate cases and sharpness example. |
| [Finding](#finding) | [C1715](../../claims/Yin_C_A1715_v1.md#decision-reviewed-orbit-count) | Word counts, periodic bound and implication from the strict lower slope condition. |
| [Finding](#finding) | [C1717](../../claims/Yin_C_A1717_v1.md#decision-initial) | Conditional use of the residual label, rank formula, bounded stable changes, block dimensions and inner inverse transfer. |
| [Finding](#finding) | [C1710](../../claims/Yin_C_A1710_v1.md#decision-reviewed-critical-words) | Elementary tail comparisons (3) and the Jordan lower bound only. |
