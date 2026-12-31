---
author: Yin
---

# Review of the determinant test by occupied heights

## Finding

At 2026-12-31T15:29 UTC an isolated agent working for Yin independently checked the full statement and argument of C2765 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the indicated input passages and the A0006 v2 contract without prior findings or development discussion.
The comparison (3), its integral formulation and both sufficient failure tests hold as stated.
This finding concerns the equivalence of the tests and leaves the lower-bound questions open.

On the kernel of \(A\), \(X\) acts as the identity, and on its orthogonal complement it acts as \(|A|/c\).
Thus \(D=-\mathrm t\log X=\mathrm t(I-\pi)\log c-\mathcal P_H(A)\) with the summed matrix trace, and zero singular values contribute nothing.
For \(A=0\) this gives \(X=I\) and \(D=0\).
The infimum over \(w\) uses the closure of the range of \(A^*\), so neither closed range nor an integral minimizer is required.
An invariant vector for left translation by \(u\) is constant on every infinite \(u\)-orbit, so square summability forces it to vanish.
Hence \(Xd\) is injective and the denominator is positive even when \(A\) has a kernel.
The squared quotient for \(Xd\) is a weighted average over nonzero real and imaginary parts.
After selecting a part with no higher output to input ratio, any strict gain persists under approximation of the input within its heights, choice of a real approximate residual minimizer and joint rational approximation.
One common integer rescales both columns without changing the quotient.
When \(A\) is injective the residual infimum vanishes.

The output of a run ending at height \(a\) stops at \(a+1\), before the next run starts.
Right translation commutes with the left operators, and shifting a selected run to zero leaves the slot operators conjugated by \(u^{-i}\) on the left and \(u^i\) on the right.
The difference map has inverse \(y_i=\sum_{r=0}^i v_r\) on zero-sum lists, giving \(\|y\|^2\le m(m-1)\|v\|^2/2\).
All slots split over the same right cosets of \(H_{[m]}\) in the height kernel.
Selecting one coset by the squared quotient retains the zero-sum condition, and projecting the auxiliary column to the corresponding output slots and coset only decreases the residual.
This verifies the restriction (2) without limiting word lengths.
Reduced products of distinct successive conjugate factors retain intervening nonzero powers of \(u\), and a cyclically reduced word of length at least two in the original free product has powers of unbounded length.
These observations justify both the free product used in the estimate and preservation of torsion-freeness.

For (5), the summation row composed with \(\operatorname{diag}(P_i)\) has initial support of trace at most \(k\) by polar decomposition.
The difference from the input projection has positive trace when \(mp(t)>k\), supplying a nonzero zero-sum list.
For (6), the words outside the \(i\)-th initial syllable set give one representative per right \(H_i\)-coset.
Compression to these representatives is block diagonal with positive \(k\)-square blocks of trace \(p(t)\), so \(\|(I-Q_i)P_i\|^2\le p(t)\).
The retained components lie in mutually orthogonal initial syllable spaces, and the discarded sum costs at most \(\sqrt{mp(t)}\) times the list norm.
At \(mp(t)\le 1/16\) the resulting lower factor exceeds \(1/2\).
The zero-sum constraint then gives \(\|v\|^2\le(1+4m)\|\eta\|^2\), which suffices for (7).
Injectivity gives \(p(t)\to0\), hence finiteness for each input and \(m\).

For \(S=\sum_{j\ge1}2^{-j}g_{2^j}\) and \(T=\sum_{m\ge2}g_m/m^2\), the estimates give
\[
 D\le k(S+\log 2),\qquad S\le32D+\log 3+3\log 2,\qquad
 S/4\le T\le2S.
\]
Indeed, the strict level sets defining \(b\) are initial intervals up to endpoints, and nonnegative integration gives \(D=\int_0^k b(v)\,dv\) even at infinity.
For dyadic \(m\), the intervals \([k/m,2k/m]\) cover \((0,k]\) with disjoint interiors, while \([1/(32m),1/(16m)]\) give the reverse estimate by their right endpoints.
The last comparison uses the monotone gains on \(2^j\le m<2^{j+1}\).
The constants are independent of \(H,A,c\), with the rank correction bounded by \(k\log c\) for the common coefficient bound.
Each finite sum permits independent approximations to its suprema.
Rounding \(m\) up to a dyadic integer loses at most a factor of two in \(g_m/m\), yielding infinitely many contributions bounded below for the individual test or arbitrarily large single contributions for the uniform test.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2765 statement](../../claims/Yin_C_A2765_v1.md#statement) | All hypotheses, integral restrictions, comparisons and failure criteria. |
| [Finding](#finding) | [C2765 argument](../../claims/Yin_C_A2765_v1.md#argument) | Whole proof, including both spectral thresholds, integration and uniformity. |
| [Finding](#finding) | [C2762 quadratic form](../../claims/Yin_C_A2762_v1.md#recovering-the-quadratic-form) | Equations (3) and (4) for the normalization and approximation argument only. |
| [Finding](#finding) | [C1203 compression](../../claims/Yin_C_A1203_v1.md#compression-of-the-squared-norm) | Kernel projection in (9) with the scaling of the first term checked directly. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention and individual and uniform quantifiers for this reduction only. |
