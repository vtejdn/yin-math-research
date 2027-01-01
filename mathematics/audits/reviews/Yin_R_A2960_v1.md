---
author: Yin
---

# Signed and absolute sums for three real unitaries

## Finding

At 2027-01-01T22:14 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_A2969_v1.md#statement) and [argument](../../claims/Yin_C_A2969_v1.md#argument) of C2969 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the cited mathematical inputs and the review instructions, without development discussions, assessments or prior findings.
The argument establishes (1)–(5) at the stated scopes.

### Coefficients and signs

For \(X=U_iQ_sU_j^*\) and \(Y=U_kQ_tU_l^*\), the real coefficient pairing divided by \(m\) is \(\tau(X^*Y)\).
The coefficient lists have norms \(\sqrt{\tau(Q_s^2)}\) and \(\sqrt{\tau(Q_t^2)}\), so the sum converges absolutely and cycling \(U_j\) to the end gives \(U_l^*U_j\) in (6).
For the error in replacing \(U\), the identity for \(I+U+U^*\) gives
\[
  2\|Q_s(U+I/2-A)Q_t\|_1
  \le 2\|RQ_s\|_2\|Q_t\|_2+\|Q_s\|_2\|RQ_t\|_2.
\]
The two residuals use the maximum of \(x/(1+tx^2)\) for \(x\ge0\).
In positions \(12,23,31\) the factors are \(U,U^*R-U^*-I,R^*-I-U^*\), all giving \(-I/2+A\) up to this order of error.
The reverse positions give \(-I/2-A\).
Cycling to the second factor interchanges \(s,t\) and the other multiplier stays bounded.
The linear trace \(\tau(Q_sQ_t A)\) is real and equals its own negative by adjunction and cyclicity.
The two minus signs from \(J_{lj}=-J_{jl}\) and \(A=-A^*\) give \(+J_{ik}J_{jl}\) in (1).
The second trace is \(\|Q_s^{1/2}A Q_t^{1/2}\|_2^2\), symmetric by adjunction.
Both traces are nonincreasing by positivity of each resolvent difference paired with a positive operator.
Each of \(C\otimes C,J\otimes J\) is symmetric and maps into \(W\), so only eigenvectors in \(W\) contribute to the contraction with \(B\).

### Weights and kernels

Subtracting \(\nu\) removes exactly the zero atom in (7).
For \(0<\lambda<1\) the terms through \(\lfloor\log_2(1/\lambda)\rfloor\) sum to order \((1+\log(1/\lambda))^\beta\) with the first weight in (7).
The geometric tail is bounded by the same order, and \(\lambda\ge1\) costs a bounded amount.
All sums here are nonnegative.
Shifting a finite sum by \(d\) leaves a bounded initial contribution, weight differences of order \(O_{d,\beta}((j+1)^{\beta-1})\) and nonpositive terminal terms.
This proves (7) even when the moment is infinite.

Combined vanishing cancels both equal-scale terms at each index.
The remaining differences pair \(Q_s-Q_t\ge0\) with \(Q_t\) or \(A Q_t A^*\), both positive contractions, giving the bound \(r_{j-d}-r_j\).
Separate vanishing leaves only the summable residual with weighted cost \(O(1+d)\).
For the absolute estimate, \((Q_s-Q_t)^2\le Q_s-Q_t\) controls the change of the earlier entry.
Completing the upper block as in [C2895](../../claims/Yin_C_A2895_v1.md#restriction-to-four-coefficients) changes the bottom right entry by the first two row sums minus the third column sum.
The other changes use at most one sum each.
Thus the error paired with the original or completed entries costs \(O(\sqrt{r_j/2^j})\), uniformly in the earlier scale.
For injective \(R\) and finite \(L_{\alpha+1/2}\), the two series in (7) converge with weights whose geometric mean is \((j+1)^\alpha\) when \(\beta=\alpha+1/2\).
Cauchy–Schwarz gives (4), which is automatic for infinite \(L_{\alpha+1/2}\).

In (3) the two coefficients \(1/2,-1/2\) meet the norm and cancellation conditions.
The trace multiplier is \(x/[2(2+x)(1+x)^2]\), zero at the kernel and positive elsewhere.
For \(0<\lambda<1\), \(j=\lceil\log_2(1/\lambda)\rceil\ge1\) puts \(x=2^j\lambda\) in \([1,2)\).
The bounds by \(x\) and \(x^{-2}\) on the two tails give the weighted comparison for every \(\beta>0\), including divergence.
This checks the summation used in [C2867](../../claims/Yin_C_A2867_v1.md#the-weighted-mixed-difference) directly for the new multiplier.
The change from \(H\) to \(|R|\) halves the logarithm and the contract's trace multiplies it by \(m\), giving negative part \(mL_1/2\).

### Wreath product and source scope

Writing \(S\) for the shift, the signed triple in [C2895 (1)–(2)](../../claims/Yin_C_A2895_v1.md#a-lower-bound-after-summation) gives \(R=1-x_0^{-1}-S=-ST^*\), hence \(H=TT^*\).
The scalar coefficient equals \(\tau(Q_t u_i^*g u_j)\) by reality and adjunction.
The profile in [C2170 v2 (4)](../../claims/Yin_C_A2170_v2.md#exact-fourier-and-wreath-continued-fraction-profiles) at \(c=t-1\) is \(1/t+(1-1/t)p_t\), consistent with [C1849 (1)](../../claims/Yin_C_A1849_v1.md#statement) at \(a=0\).
Thus \(\nu=0\) and \(r_j\asymp(j+1)^{-2}\).
The first series of (7) has tail comparable to \(\sum_j(j+1)^{\beta-3}\).
This yields the claimed sufficiency below \(3/2\) by (4) and decreasing the weight, and the signed divergence at weight two by (3).
For fixed forms with \(P\ne0\), C2895 (2) applies with \(s=2^{j-d}\) and \(t=2^j\).
Its bilinear operator norms are bounded by the respective coefficient norms, so the error eventually falls below \(c\|P\|/2\).
The lower bound then forces harmonic divergence at weight one.

For \(N=2^k\ge4\), the ceilings of the maximum offsets on the two halves of \([N,2N)\) are at most \(3N/4,N\), respectively, and each is at most \(D_k\).
Monotonicity permits these integer shifts even for real earlier scales.
After telescoping, all positive terms have index at least \(N/4\), so their sum is \(O(D_k/N^2)\).
Since \(\sum_{N\le j<2N}(j+1)^2r_j=O(N)\), Cauchy–Schwarz gives precisely \(O(\sqrt{D_k/N})\) plus the summable completion error.
Summation proves the sufficiency of (5), including the stated power gaps because \(D_k=O(1+N^{1-\varepsilon})\).

The cited fixed inputs cover the uses above.
The review checked applicability of the upstream arguments and took the wreath profile and the polynomial lower bound as supplied results, without a new full-chain audit of their proofs.
The local estimates need no additional external theorem, and the review found no missing source.
The cover interpretation applies to matchings represented by real unitaries over the group von Neumann algebra.
The result gives no general bound on \(L_1\) and leaves the two lower-bound questions of A0006 v2 open at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2969 v1 statement](../../claims/Yin_C_A2969_v1.md#statement) | All hypotheses and conclusions (1)–(5), including variable forms, kernel conventions and the fixed wreath example. |
| [Finding](#finding) | [C2969 v1 argument](../../claims/Yin_C_A2969_v1.md#argument) | Entire proof, including (6)–(7), the trace signs, absolute estimates and both block telescopes. |
| [Finding](#finding) | [C2895 v1 statement](../../claims/Yin_C_A2895_v1.md#a-lower-bound-after-summation) | Applicability of the signed triple, profile (1) and lower bound (2). |
| [Finding](#finding) | [C2895 v1 argument](../../claims/Yin_C_A2895_v1.md#restriction-to-four-coefficients) | Trace pairing and completion at equal scales. |
| [Finding](#finding) | [C2867 v1 argument](../../claims/Yin_C_A2867_v1.md#the-weighted-mixed-difference) | Geometric summation for the multiplier used in C2969 (3). |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero normalization and scope comparison only. |
