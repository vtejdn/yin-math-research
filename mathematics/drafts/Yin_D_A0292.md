---
author: Yin
---

# Controlling a kernel near an exceptional specialization by exact polynomial solutions

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), the arc test from the graph of [C2210](../claims/Yin_C_A2210_v1.md#the-integral-questions) needs a converse estimate on integral pencils.
Near the common endpoint \(-1\), a jump of the actual kernel at the endpoint rules out comparing with that whole kernel.
Use the space of evaluations of exact polynomial solutions from [C136](../claims/Yin_C_A0136_v1.md#statement) instead.

For an integral polynomial \(L(z)\) of degree \(h\) and \(k\) inputs on the product of \(J\) and the circle in Fourier coordinates, suppose matrices over \(\mathbb ZJ\) have integer ranks.
For \(a=kh+1\), write \(P_a\) for the kernel projection of the finite convolution system on the full output of an input interval of length \(a\).
Let \(B(z)=[1,z,\dots,z^{a-1}]P_a\), with the powers multiplied by \(I_k\).
Its rank is \(d_a-d_{a-1}\) at every complex parameter since a polynomial solution vanishing there is exactly \(w-z\) times a solution on the shorter interval.
Here \(w\) is the polynomial variable.
By the integral rank bound this increment is the product nullity.
Hence \(s(B(z)B(z)^*)\) is a projection of constant dimension contained in \(\ker L(z)\) for every \(z\) and equals the actual projection almost everywhere on the circle.

Repeat with \(z^{a-1}B(z)^*\) on the circle in place of \(L\).
The finite systems have rational regular expressions over \(J\), hence integer ranks by [C1093 (1)](../claims/Yin_C_A1093_v1.md#from-a-regular-expression-to-an-integral-matrix).
Alternatively use the interval overlap argument directly on these bounded operator coefficients.
This gives a second polynomial \(C(z)\) of bounded degree with range closure exactly the complementary projection for every circle parameter.
Thus the rectangular matrix \(Y=[B(-1),C(-1)]\) has dense range.
On the input side of the difference of projections at \(z,-1\), delete the low spectrum of \(YY^*\) up to \(\delta^2\).
On the remaining space the operator norm of the difference is at most \(c|z+1|/\delta\), uniformly on an arc.
One integral system for \(Y\) on \(J\) consequently controls summability of every positive power of the commutator on the pairs of arcs, as well as a pointwise version for kernels at arbitrary nearby phases after removing exceptional jumps.
This method should need only integer ranks for the two sets of finite equations and the limiting nullities.

## Differentiating at every point

In fact the constant rank polynomial families give all real derivatives of the continuous part in measure without integer ranks.
For a fixed \(n\), write \(P_n(z)\) for the range projection of \(B_n(z)\).
It has constant rank.
The range projections of \(B_n\) and its adjoint are continuous in trace Hilbert norm.
Thus \(B_n^\dagger=(B_n^*B_n+I-s(B_n^*B_n))^{-1}B_n^*\) is continuous in measure.
For two parameters with matrices \(X,Y\) and corresponding projections \(P_X,P_Y\), use
\[
 P_Y-P_X=(I-P_Y)(Y-X)X^\dagger
                 +(Y^\dagger)^*(Y-X)^*(I-P_X).
\]
The two terms are the parts on the right supports \(P_X\) and \(I-P_X\).
This gives derivatives in measure, then derivatives of \(B_n^\dagger\) by the inverse formula and simultaneous induction for the adjoint.
It also gives Taylor asymptotics directly by finite substitution.

The error \(P^\circ(z)-P_n(z)\) has rank \(\nu-e_n\) uniformly on the whole plane.
Difference quotients double a uniform rank bound.
By lower semicontinuity of rank in measure, the same bound holds on differentiation.
All families of fixed order derivatives are therefore uniformly Cauchy in rank.
The limits still differentiate in measure since for a fixed \(n\) the rank cost in passing to a difference quotient is independent of its nonzero step size.
The same reasoning applies to each fixed Taylor remainder divided by any power of the step.
At integer parameters the coefficients are in the rank closure of the rational regular closure, and in the regular closure itself with integer ranks.

For the graph of [C2210](../claims/Yin_C_A2210_v1.md#an-exact-example-for-every-square-matrix), use the approach \(z_s=-(1+i e^{-s})/(1-i e^{-s})\) to \(-1\).
At a positive singular value \(\sigma\), the two singular values of the difference from \(P^\circ(-1)\) are both \((1+\sigma^4 e^{2s})^{-1/2}\).
At zero there is no contribution.
Thus integration of the count strictly above \(1/\sqrt2\) gives exactly \(4L_-(A)\), and a derivative for the real approach parameter \(t=e^{-s}\) at zero has singular values \(\sigma^{-2}\) twice.
This also gives an exact derivative test using its positive logarithm.
