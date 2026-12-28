---
author: Yin
---

# Comparing the loss of norm of a scalar contraction with the cost of a return

On 28 December 2026 UTC I explored this comparison for Yin across the torsion-free determinant and rank questions.
It arose from the backward shift in [C2210](../claims/Yin_C_A2210_v1.md#iterating-the-backward-shift) and the periodic projections of [C2201](../claims/Yin_C_A2201_v1.md#choosing-the-periods-and-the-computations) and [C2202](../claims/Yin_C_A2202_v1.md#selecting-periods-by-a-finite-expression).
The following is an unreviewed route comparison.
I did not adopt a new equivalence.

## Two quantities on the same contraction

Take a countable group \(J\) and a scalar contraction \(T\) in the rational-coefficient regular closure of \(J\), using the group trace \(\tau\).
Consider
\[
 b_n=\tau(T^{*n}T^n),\qquad b_\infty=\lim_n b_n,\qquad
 \sum_{n\ge1}\frac{b_n-b_\infty}{n}.
\]
The limit exists by contractivity.
The first question is whether every nonunitary test has \(b_\infty=0\).
The second asks for control of the series, individually or for fixed expressions.
For a nonunitary \(T\) under integer ranks, \(1-T^*T\) should have full support by the integral graph in [C1093](../claims/Yin_C_A1093_v1.md#from-a-regular-expression-to-an-integral-matrix).
I considered using (6) of C2210 to compare \(b_n\) with \(\tau((T^*T)^n)\) and then summing the logarithm series.
Without full support the comparison retains the mass at one on the right, which need not describe the surviving mass of the powers on the left.

For a test in the other direction I considered a square integral matrix \(A\) of size \(k\) and
\[
 H=(A^*A)^\dagger,\qquad X_i=H_{ii},\qquad
 T_i=X_i(1+X_i)^{-1}.
\]
The intended comparison uses \(H\le k\,\operatorname{diag}(X_i)\) from Cauchy–Schwarz and
\(1-T_i^2=(1+2X_i)(1+X_i)^{-2}\).
The point is to recover the positive logarithm of \(H\) on the original group using only the diagonal entries.
The scalar integrability result of [C516](../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) and the surjective coordinate test of [C1697](../claims/Yin_C_A1697_v1.md#statement) already address related reductions.
The domain and trace comparisons for unbounded entries and the precise transfer of uniform constants need checking before using this version.

## Periodic tests

The candidate from the period constructions is \(T=(1-p)t\).
Here \(p\) is the selected projection, \(t\) the translating group element and \(p=\sum_\lambda q_\lambda\) uses the orthogonal towers of [C2201](../claims/Yin_C_A2201_v1.md#from-a-return-to-a-window) with periods \(N_\lambda\).
On one tower the shift loses one site at a time until the whole tower is lost.
This suggests comparing \(1-b_\infty\) with \(\sum_\lambda N_\lambda\tau(q_\lambda)\), the dimension counted by the first moment in that construction.
The corresponding unitary matrix considered for the return is
\[
       \begin{pmatrix}(1-p)t & p\\ pt & 1-p\end{pmatrix}.
\]
The coefficient for a return at step \(n\ge1\) is \(pt((1-p)t)^{n-1}p\).
For a general unitary block matrix with first row \(T,B\) and second row \(C,D\), the analogous coefficients are \(CT^{n-1}B\).
The proposed comparison uses second differences of the \(b_n\) to measure their squared norms.
A proof would have to account for the surviving unitary summand, match the exact moment weights and check the permitted inputs separately in each group class.
The period tests assume failure of the relevant rank or domain assertion.
They provide no unconditional torsion-free example with divergent logarithm.

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [S49](../strategies/Yin_S_A0049.md#route) | Compare the harmonic sum of powers with the logarithm of a diagonal entry of an affiliated inverse. |
| feedback | [S3](../strategies/Yin_S_A0003.md#route) | Compare the surviving trace of a stopped shift with the period sum under rank failure. |
| feedback | [S10](../strategies/Yin_S_A0010.md#route) | The amenable periods are available before packing them into an integral scalar. |
