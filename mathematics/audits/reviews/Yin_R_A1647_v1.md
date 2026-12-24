---
author: Yin
---

# Relative logarithms under perturbations and separation of block pivots

## Finding

At 2026-12-24T14:35 UTC I independently checked the full [initial proposal](../../claims/Yin_C_A1687_v1.md#decision-initial) for Yin.
I had no role in developing the proof.
I read the fixed statement and argument, then the bounded logarithm calculation and selected decision in C1681.
The isolated review excluded development discussions, defenses and prior findings on the proposal.

**Mathematical conclusion.** All three assertions hold with the stated constants and quantifiers.
The proposal includes no separate examples.

For (1), the Neumann bound on \(V^{-1}\) holds even at \(t=1\) and \(\|K\|=1/2\).
In the resolvent derivative put \(Q=(A+uI)^{-1}\).
The integrand for the half logarithm is the average of \(QAZQ\) and its adjoint, since \(VZ=K\).
The bounds \(\|QA\|\le\min(1,9B/(4u))\) and \(\|Q\|\le(b/4+u)^{-1}\) for \(u>0\) give the asserted integrable majorant uniformly in \(t\).
The integral below \(9B/4\) contributes \(\log(1+9B/b)\), and the upper tail is bounded by the integral of \((9B/4)u^{-2}\) there, equal to one.

For (2), \(T^{-1/2}L_j^*TL_jT^{-1/2}\to I\) for both \(T=H\) and \(T=I\).
The two spectral enclosures therefore admit common endpoints \(e^{\pm\epsilon_j}\) with \(\epsilon_j\downarrow0\).
Congruence by \(Y_jU_j\) on the original order bounds and logarithmic order give a total left error at most \(\epsilon_j\), regardless of conditioning.
With \(\kappa_j=\|Y_j\|\|Y_j^{-1}\|\ge1\), the two applications of (1) cost at most
\[
4\|U_j-I\|\big(1+\log(1+9B/b)+2\log\kappa_j\big).
\]
Both errors vanish by the stated hypotheses, and both perturbations are eventually invertible.

For (3), each leading compression retains the lower bound \(b\) in its corner.
At the minimum over the earlier coordinates the quadratic form is at least \(b\|v\|^2\), and the trial value at \(w=0\) gives the upper bound \(B\|v\|^2\).
The indicated right multiplication of the triangular factor recovers \(C\) and \(S_i+C^*A^{-1}C=F\).
Thus \(bU^*U\le H\le BI\).
For a fixed superdiagonal the product of its adjoint with itself is block diagonal with entries bounded by \(\|U\|^2\) in their corners.
The sum of the scaled norms is at most \(\sqrt{B/b}\sum_{r\ge1}e^{-rl}=\theta\).
The spectrum of \(SD_l^2\) lies in \([be^{-2(n-1)l},B]\), and \(UD_l=D_l(I+K)\) gives the required congruence.
Subtracting \(\log D_l^2\) cancels the scale exactly in the commuting comparison term.
The resulting bound decays as \(O((1+l)e^{-l})\) for fixed \(n,b,B\), with zero actual error for \(n=1\).

**Source scope.** The cited [bounded calculation](../../claims/Yin_C_A1681_v1.md#bounded-positive-logarithm) supplies the norm resolvent identity and differentiation under a uniform spectral lower bound.
Inversion reverses order on each positive shifted argument, so the same integral gives logarithmic order.
Neither use depends on the trace or the unbounded extensions in C1681.
I treated faithful representation and continuous functional calculus as basic \(C^*\)-algebra background.
I found no missing substantive source input within this argument.
This finding covers C1687 alone and makes no assessment of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1687_v1.md#statement) | All hypotheses, constants, norm bounds and limits in (1)–(3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1687_v1.md#argument) | Complete perturbation and pivot arguments, including conditioning, corner bounds, scaling and cancellation. |
| [Finding](#finding) | [C1681](../../claims/Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Only the bounded resolvent calculation for differentiation and logarithmic order in a unital \(C^*\)-algebra. |
