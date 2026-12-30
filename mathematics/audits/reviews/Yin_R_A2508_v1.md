---
author: Yin
---

# Changes of successive Gram matrices and the rational augmentation example

## Finding

At 2026-12-30T09:52 UTC an isolated agent who had no part in developing the proof independently checked the full statement and argument of C2530 v1.
The mathematical inputs were the four fixed Claims identified below.
No prior findings, development discussion or author defenses were used.
The argument establishes (1)–(5) and the stated consequences within their respective hypotheses.

### The difference and its zeros

Selfadjointness of the square cancels \(SN+NS\), so both squares commute with both parts.
The two products of \(I-N\) with its adjoint equal \(R^2\ge I\).
Thus \(U\) is unitary, and \(U^*S=SU\) is selfadjoint with modulus \(|S|\le R\).
This proves (6) even on the kernel of \(I-T\).
In the trace of \((U^*-I)S\), each term has the form \(\mathrm t(N^a f(R)S)\) for \(a=1,2\).
Cycling one \(N\) past \(S\) negates each trace.
Expansion then gives the first identity and the difference \(2\mathrm t(S^2-R+\sqrt C)\).
In the commuting calculus, \(R-\sqrt C=S^2/(R+\sqrt C)\), with \(1\le R+\sqrt C\le2L\).
The lower bounds for \(R-I\) and \(\sqrt C\) give the factor \(1/(L(L+1))\) after accounting for the leading two.
Faithfulness makes a zero lower bound equivalent to annihilation of the support of \(S^2\) by both \(C\) and \(N\).
On this reducing projection \(S^2=I\), and on its complement \(T=N\).
Both summands give zero difference, including when either is absent.

### Counting and the integral endpoint

For the summed trace, \(\|T_j\|_2^2\) is the sum of the squared absolute values of all coefficients over all entries.
The coefficient \(\ell^1\) bound also controls the operator norm.
The two factors in the trace lower bound have coefficients in \((2q)^{-2}\mathbb Z\), so each strict step consumes at least \((2q)^{-4}/(L(L+1))\) of the telescoping initial bound \((K/q)^2\).
At every step \((I+T_j)A_j=C_j\) gives kernel inclusion.
At equality the kernel grows from \(P_j^+\) to \(P_j^++P_j^-\), since \(I-N_j\) is invertible on the skew summand.
The formula \((S_j^2-S_j)/2\) puts the growth in \((8q^2)^{-1}\mathbb Z\), and the available dimension is \(k\).
The remaining steps have (4), with \(P_j\) the kernel projection of \(C_j\).
Adjacent such steps share \(C_j\), giving both constancies.
The bounds hold on every finite prefix, so an infinite string has only finitely many exceptions.

With terminal zero, backward factorization gives bounded inverses of both commuting factors at every link.
For integral coefficients C2529 (1) applies even with torsion.
On the support of the skew part the polar conjugation and real coefficients cancel odd traces, while on the complement convergence of integral odd traces forces eventual constancy and hence symmetry in the open interval by the moment argument.
Invertibility excludes an atom at zero in either singular law, so their difference formula forces zero trace and equal laws.
Consequently C513 gives
\[
  2\mathcal P(A_j)=\mathcal P(C_j)=2\mathcal P(A_{j+1})=0
\]
by backward induction, with no kernel convention or infinite subtraction at issue.
Tracing (2) now gives the squared norm drop \(2\|S_j\|_2^2\), including at the terminal link.
Zero drop forces \(T_j=0\) by faithfulness applied to \(\log(I+N_j^*N_j)\).
Otherwise integrality of \(2S_j\) gives a drop of at least \(1/2\).
Monotonicity then gives the initial segment and its length bound.
Collecting coefficients under a group homomorphism preserves the equations and cannot increase the bound.
For the normalized endpoint in C2074, augmentation sends \(zI\) to \(I\) and \(z^{-1}(I-H)\) to zero.

### Rational construction and scope

With the \(X\) coordinate first, \(A_3^*A_3=X\otimes I_8\) and \(I-T_3^2=A_4^*A_4=I\).
The smaller eigenvalue of \(X\) exceeds \(2\alpha-\alpha^2>\alpha^2\), ensuring \(R>I\) and \(v>0\).
Reducing the numerator sums in (8) by \(X^2=3X-I\) gives \(159043925X-57056164\) after division by \(53^2\) for the first, then \(21675X-7394\) and \(21336\) for the others.
The first equals \((7225X+169)^2-2210^2\).
Thus \(L_0^{-1}=L_0^*/(R^2-1)\) exists over the rational algebra, and conjugation by \(L_0\) preserves skew-adjointness.
The two lifted matrices commute separately with \(N,S\) and hence with the orthogonal projection \(P\).
On its range and complement (6) gives \(R-v=\alpha\) and \(R+v=\beta\), respectively.
The corresponding squares of \(T_1\) are \(\theta^2\) and \(1-\beta^2\), and those of \(T_0\) are \(1-(1+\theta)^2\) and \(1-\beta^2\).
These verify both preceding links without assuming that the two lifted matrices commute with each other.
As a cross-check I also multiplied the rational matrices of order sixteen exactly, verifying (8), the projection, all four links and skew-adjointness of \(T_0\).
Repeating \(T_0\) preserves the equation and the same finite list for all \(n\ge4\).
Direct sums give the specified multiples with bounds fixed at each width.
The agreement with C2074 is the augmented block formula, without any assertion of a negative input of size eight, a lift or sign characters.

### Source scope

The cited Claim interfaces suffice for these uses.
The logarithmic input is the multiplicativity recorded in C513 for bounded invertible matrices with summed trace.
I did not re-audit its underlying literature, the construction of the negative input to C2074 or any broader Task.
The discovery discussion supplies no premise of this proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2530 statement](../../claims/Yin_C_A2530_v1.md#statement) | All hypotheses, bounds, equality cases, finite and infinite conclusions, quotient consequences and rational widths. |
| [Finding](#finding) | [C2530 argument](../../claims/Yin_C_A2530_v1.md#argument) | Entire polar calculation, count, integral endpoint and rational construction with the direct uses below. |
| [Finding](#finding) | [C2529 single square](../../claims/Yin_C_A2529_v1.md#a-single-square) | Formula (1) for integral matrices over any discrete group with invertible square difference. |
| [Finding](#finding) | [C2529 odd traces](../../claims/Yin_C_A2529_v1.md#odd-traces-and-the-two-laws) | Polar conjugation, reality, integral moments and singular laws in that application. |
| [Finding](#finding) | [C513 logarithms](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Multiplicativity and the logarithm convention on bounded invertible square matrices. |
| [Finding](#finding) | [C2074 equations](../../claims/Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step) | Integral strings and identity images of the Gram multipliers. |
| [Finding](#finding) | [C2074 trace calculation](../../claims/Yin_C_A2074_v1.md#the-trace-calculation-and-quotients) | Trace expansion with vanishing traces obtained here without signs. |
| [Finding](#finding) | [C2074 endpoint](../../claims/Yin_C_A2074_v1.md#local-realizations-and-failures) | Ordinary augmentation of the normalized one-link block matrix. |
