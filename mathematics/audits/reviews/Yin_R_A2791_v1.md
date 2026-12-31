---
author: Yin
---

# Essential norms and overlap for three unitaries

## Finding

At 2026-12-31T19:52 UTC a separate agent for Yin independently checked the entire statement and argument of [C2803 v1](../../claims/Yin_C_A2803_v1.md#statement).
The reviewer had no role in development and received the mathematical text and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope comparison, without earlier assessments, development discussions or other reviews.
The argument establishes (1)–(3) and the stated application to spectral projections under the given hypotheses.

For the group example, minimality makes each product \(x^*y\) for \(x,y\in Me\) a scalar multiple of \(e\).
Orthogonality forces this product to vanish, so the trace bound on the number of orthogonal ranges forces finite dimension.
The powers of a nonidentity element translate finite supports off every fixed finite support, also entrywise in matrices, contradicting finite dimension for the translates of \(e\).
For each matrix summand of \(A\) with units \(u_{ij}\), the corresponding part of the relative commutant is the image of the diffuse corner \(u_{11}Mu_{11}\) under \(x\mapsto\sum_j u_{j1}xu_{1j}\), with inverse compression by \(u_{11}\).
The halving constraints are normal and hence weak operator continuous on the bounded interval.
Separability gives countably many separating real coordinates, so the nested maximizing faces have a singleton intersection.
The interior spectral projection reduces the extreme point, and on this projection both order bounds have slack at least \(\delta\).
Thus both signs of the constraint-annihilating perturbation are allowed even when its pieces do not commute with the extreme point.

For \(q=q_m\), pairing \(qX^{1/2}C_{ij}X^{1/2}q\) with \(a q\) reduces by cyclicity and the prescribed observations to
\[
 \tau(qX^{1/2}a^*X^{1/2}C_{ij})
 =2^{-m}\tau(X^{1/2}a^*X^{1/2}E_A(C_{ij})).
\]
This is the pairing with \(X^{1/2}E_A(C_{ij})X^{1/2}q\), also for noncommutative \(A\).
The squared norm of every \(Yq\) with \(Y\in A\) is \(2^{-m}\|Y\|_2^2\).
The rectangular trace identity gives the summands \(\tau(Z C_{ij}Z C_{ji})\) with no matrix-size divisor.
Normalization cancels the dyadic factor, and compact maps vanish in norm along the resulting orthonormal sequence for \(X\ne0\).
The zero input is immediate.
At \(p\), orthogonality of the trace projection gives the second inequality of (1), with the scalar case dividing \(\sum_{ij}\tau(p)|D_{ij}|^2\) by \(\tau(p)\).

Since \(a_0V_0+a_1V_1=Bp-a_2V_2\), the error in replacing \((a_0V_0+a_1V_1)^*(a_0V_0+a_1V_1)\) by \(a_2^2p\) is at most \(2a_2\epsilon+\epsilon^2\).
Division by \(2a_0a_1\) and substitution for \(V_2\) give the asserted affine approximations in \(H=\operatorname{Im} C_{01}\) for all positive fixed coefficients.
The spectral averages of \(H\) lie within their partition intervals, so \(\|H-E_A H\|\le\epsilon\).
Put \(d=\max_{ij}\|C_{ij}-D_{ij}\|=O(\epsilon)\).
For nonnegative weights the residual in (1) is at most \(d^2\tau(p)(\sum_i\lambda_i)^2\).

The adjoint into the corner compresses on both sides by \(p\), yielding exactly the displayed operator with coefficients \(\bar\lambda_i\lambda_j\).
The norm error after replacing both contractions is at most \(2d(\sum_i|\lambda_i|)^2\).
Interchanging \(i,j\) pairs adjoint terms of \(L\).
In each nonzero block bounded elements are dense by compression, and a nonzero partial isometry multiplied by orthogonal subprojections of its initial support yields infinitely many orthogonal vectors.
For the largest scalar \(s\) among nonzero blocks, compact perturbations therefore give
\[
 s-2d\le\|\Phi_\lambda\|_{\rm ess}^2\le\|\Phi_\lambda\|^2\le s+2d .
\]
This bound is independent of the number and traces of the blocks.

In the equal case both \(C_{12}\) and \(C_{20}\) equal \(-p-C_{10}+O(\epsilon)\).
Each forward and reverse pair contributes \(2(1/4+h_bh_c)/9+O(\epsilon)\) on a block.
The three diagonal terms contribute \(3/9\), and a diagonal block realizes the maximum product \(\max_b |h_b|^2\).
At \(p\) each off-diagonal squared norm before weighting differs from \(\tau(p)/4+\tau(H^2)\) by \(O(\epsilon\tau(p))\).
These give both constants in (3).
Projecting the included corner input off the global constants is contractive and changes the output by at most rank one.
The spectral cutoff gives \(\|Bp\|\le e^{-h}\), so the quadratic excess estimate is uniform even for varying nonnegative weights.
It supplies no integrability or determinant conclusion for A0006.

The simultaneous halving step is a Lyapunov-type projection splitting result proved directly here.
Checking its bibliographic attribution remains separate from this mathematical review, whose inputs excluded literature.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2803_v1.md#statement) | All hypotheses, estimates (1)–(3), uniformity and spectral application. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2803_v1.md#argument) | Entire proof including diffuseness, halving, trace normalization, compact perturbations, corner blocks and both equal-weight formulas. |
