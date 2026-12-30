---
author: Yin
---
# The graph supremum for integral columns and conditional inverse rounding

## Finding

At 2026-12-30T14:44 UTC an isolated agent outside proof development independently reviewed the whole statement and argument of [C2559 v1](../../claims/Yin_C_A2559_v1.md#statement).
The agent first read the fixed mathematics and the A0006 v2 contract, then checked the specified dependencies and comparison statements.
No prior findings on C2559, development discussion or author defenses were supplied or used.
The proof establishes (1), the equivalence of the two uniform tests with an unspecified coefficient, and the conditional estimates (2) and (3), including the finite-width extension of (2).
One background comparison needs the qualification below.

On the kernel of \(B\), \(K\) is the identity and the projected residual is \(Pz\).
Thus \(J\) contributes zero there, the displayed formula for \(D\) uses precisely the positive singular spectrum, and \(Q\ge z^*Kz\) even for \(B=0\).
Injectivity permits dropping the residual throughout.
Scalar Jensen uses the state \(\mathrm t_r/r\).
Conjugating \(I+z^*Kz\) by \((I+z^*z)^{-1/2}\) gives the stated contraction formula by bounded determinant multiplicativity, with the normalized logarithm multiplied by \(r\).
The conjugated operator is bounded below by \(I-W^*W=(I+z^*z)^{-1}\), so norm continuity on the left and increasing spectral truncation on the right justify C2558 (6) even for infinite loss.

The perturbation of the top block is legitimate for a nonnormal operator.
For each finite set of distinct eigenvalues, polar decomposition of the injective addition map bounds the sum of the kernel traces by \(r\).
Faithfulness leaves only countably many exceptional shifts.
After a shift, \(z\) has range projection of trace \(r\), and the resolvent graphs approximate the identity on that range.
In particular \(\|p_s-p\|_2^2=2r-2\mathrm t_k(p_s p)\to0\).
Real coefficients in the resolvent polynomials and the finite group matrices can be approximated by rationals in norm.
The graph comparison passes to the limit for each bounded \(J_l\) before \(l\) increases.
Only the original score needs continuity in the shift.

Conversely \(0\le x f_N^2\le1\) gives the joint energy bound since \(g_N=1-x f_N^2\), and \(f_N(0)=g_N(0)=1\) makes the residual identity polynomial.
For fixed \(N,V'\), the positive lower bound on \(V'^*V'\) justifies cancellation of \(2r\log d\) in the limit.
Taking \(V'\to V_T\) next permits logarithmic compression.
Monotone convergence then gives the full graph trace.
For coordinate inclusions, \(f_N\) has degree at most \(2N\) and denominator dividing \(4^N\), so \(p_N\) has degree at most \(4N\) and denominator dividing \(16^N\).
The proposed \(d\) clears even the extra \(c^{-2}\) in \(w\).
The average coordinate projection is \((r/k)I\).
Hence a bound \(M\) on the prescribed scores with the larger charge implies \(D\le kM/r\), allowing this factor when bounding the unrestricted scores.
Conversely each prescribed score is at most \(D\) by (1), since the larger charge can only decrease the score.
This includes infinite loss, the empty lower block at \(r=k\), and equality at the lower end for \(B=I_k\).
At fixed order and common coefficient bound \(c\), the rank term lies in \([0,k\log c]\), so the one-column comparisons preserve both individual finiteness and the specified uniform bounds.
For an injective input the two changes of energy charge cost at most \(\log(c^2)\) and \(\log 2\).

For the uniform test, integrality gives \(\|Az\|_{\ell^1}\le\|Az\|_2^2\), and \(A^2\le cA\).
Applying the operator estimate to \(A^2\) therefore works with coefficient bound \(c^2\), preserving injectivity or bounded invertibility.
This changes the allowed multiplicative constant.
For rounding, the same integrality estimate on \(BF\) bounds every column energy by \(s^4\).
Factoring the positive sum and interchanging the two factors inside the remaining trace logarithm proves the required subadditivity.
The determinant comparison in (2) uses \(\mathrm t_k\log(B^{-1}YY^*(B^{-1})^*)=-2\mathcal P_G(B)+\mathrm t_k\log(YY^*)\), valid also for rectangular \(Y\) under the stated assumptions.
For \(Y=qU\) the triangle inequality and normalized Jensen give (3) after taking the infimum.
Square summability makes nearest-integer rounding finitely supported for real coefficients.
The bounded-denominator and sublinear logarithmic error consequences follow at fixed \(k,c\).

For arbitrary finite width, C2558 (1) with \(h=k\), denominator one and \(W=s^2\) gives the factor \(2(2k+5)\) in both comparisons.
In its proof the fourth-moment crossing is bounded by the paired sum by Cauchy–Schwarz, and conjugation averaging bounds the off-diagonal terms by \(k\,\mathrm t H\) in the limit.
Discarding high energies loses at most half the resulting lower bound.
Squaring the trace energy bound for the integral \(Bz\) gives exactly \(4(2k+5)^2s^4\).
No width-dependent operator estimate is needed.

The comparison with [C2550, item 3](../../claims/Yin_C_A2550_v1.md#statement) applies to a reduced positive matrix representing the logarithm up to a bounded additive correction under its hypotheses.
It would be false as a bound on the original dimension, since \(X=I_n\) has \(\det X_e=1\) for every \(n\).
Likewise [C1691](../../claims/Yin_C_A1691_v1.md#statement) concerns Schur pivots within the comparison with C1690 and C1692.
These comparisons play no role in the deductions.
The review uses bounded multiplicativity as an established input and covers neither the original source proof nor a resolution of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2559 statement](../../claims/Yin_C_A2559_v1.md#statement) | All hypotheses, both energies, all widths, the graph supremum and consequences. |
| [Finding](#finding) | [C2559 argument](../../claims/Yin_C_A2559_v1.md#argument) | Entire proof including the prescribed tests, uniform comparison, conditional rounding and background qualification. |
| [Finding](#finding) | [C2558 compression](../../claims/Yin_C_A2558_v1.md#logarithmic-compression) | Isometry and contraction forms of (6) and rectangular trace interchange. |
| [Finding](#finding) | [C2558 column selection](../../claims/Yin_C_A2558_v1.md#a-choice-inside-the-group) | Simultaneous logarithm and trace energy bounds in (1) for nonzero finite-width inputs. |
| [Finding](#finding) | [C2558 energy test](../../claims/Yin_C_A2558_v1.md#the-energy-of-an-integral-column) | Exact quantifiers of (5) as a conditional premise. |
| [Finding](#finding) | [HS07 bounded factorization](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded determinant multiplicativity with trace rescaling. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, individual and uniform quantifiers only. |
