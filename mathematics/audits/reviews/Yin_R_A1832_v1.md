---
author: Yin
---
# Sharpness of the angular exponent for bounded operators

## Finding

At 2026-12-25T05:10 UTC an independent agent for Yin checked the full [initial proposal of C1869](../../claims/Yin_C_A1869_v1.md#decision-initial) and found the proof valid for every stated \(b,\delta\).
The reviewer had no role in proof development and received the fixed proposal and its mathematical prerequisites in isolation, without development dialogue, defenses or prior findings on the submission.
The comparison used below was checked directly in the bounded case from the [initial argument of C1868](../../claims/Yin_C_A1868_v1.md#argument).
This finding covers neither the other assertions of C1868 nor Task completion.

The density integrates to one and the partition by \(m\) gives a countable sum of algebras of measurable matrix fields with a faithful normal tracial state.
The norm bound follows from \(1+2u\le3\).
In [C1866](../../claims/Yin_C_A1866_v1.md#one-bounded-example), with \(\beta=b/(1+b)\) and \(y=u n^{1-\beta}\), the bound \(\exp(2nu)\) suffices for \(y\le1\).
For \(y>1\) the binomial indices satisfy \(j<m\), hence \(j\le n^\beta y^{-b}<nu\).
The quantity \(y^{-b}\log(2e y^{1+b})\) is bounded there, so the estimate survives summation over at most \(n+1\) terms independently of the field law and block size.

For any scalar shift the positive logarithm is bounded above uniformly in the fibers, so truncation from below justifies integrating the triangular determinant formula even at a singular shift.
The resulting potential is that of the phase law, which has finite positive logarithmic moment.
Uniqueness gives the asserted Brown probability and \(L=0\).
The power traces are the phase moments, all zero in positive degree for \(\delta=1\).
With \(s=1-r\), the estimate for \(J_1\) follows by integrating \(Cs/(s^2+x^2)\) against the density.
After scaling, convergence at zero requires \(\delta>0\) and convergence at infinity requires \(\delta<2\).

For singular values \(\sigma_j\) of the pencil the fiber excess is
\[
 G=\frac1{2m}\sum_j\log(1+h^2/\sigma_j^2).
\]
This nonnegative formula permits either order of integration, including infinite values at isolated matching angles in a fiber.
At angle one, \(c_0^{-b}\log 2\ge4\) makes the modulus of the inverse entry at least \(e^{2T}\) on \(0<u\le c_0T^{-1/b}\) for large \(T\).
One term then gives \(G\ge T/m\), and \(T\int_0^{c_0T^{-1/b}}u^{b+\delta-1}\,du\) has order \(T^{-\delta/b}\).

For the mean, the integral of \(\log^+(A/d)\) is at most \(\int_0^\infty C A e^{-t}\,dt\), proving the arc bound even for \(A\ge2\).
The bound \(\log(5/d)\) thus controls the discarded small fibers by their mass and gives the stated scalar estimate on the short arc.
Off that scalar arc the scalar excess is at most \(e^{-T}/2\).
On the remaining matrix fibers \(m/u\le2e^{T/4}\), and \(d>4u\) gives \(\sigma_j\ge d/2>2e^{-c_1T}\).
For \(A\le d\le4u\) each inverse summand is bounded by \(d^{-1}(4u/d)^{m-1}\), giving \(h\|B_\zeta^{-1}\|\le e^{-T/2}/2\).
For \(d\le A\) the regularized norm is at most \(\sqrt{37}u\), so the arc bound with \(B=7u\) applies.
As \(u^{-b}\le m\le2u^{-b}\), the residual mean is bounded by \(Cu e^{-Tu^b/16}\).
After integration the factor \(T^{-(1+\delta)/b}\) multiplies a bounded integral with density \(v^{(1+\delta)/b-1}e^{-v/16}\).

For the endpoint the normalized block weight lies between \(a^2/2\) and \(a^2\).
The block contributes at most \(Csa^2/(s^2+a^2)\) to \(J_1\), and the filler kernel equals \(s/(1+r)\).
At \(T=m\log(2)/4\) the modulus of the inverse entry again exceeds \(e^{2T}\) for large \(m\).
Here \(T/m\) is constant and \(a>e^{-c_1T}\) eventually, giving the pointwise lower bound of order \(a^2\) and the mean upper bound of order \(a^3\) after weighting.
All constants are uniform in \(m\) for fixed \(b\).

For both constructions the required part of C1868 follows from its bounded increasing iteration for \(Q\).
The lower bound \(Q\ge(1+h^2)I\) at the limit makes \(D\) invertible, and \(Y^*Y\le I-h^2D^{-2}\) makes \(Y\) strictly contractive.
Expanding the factorization recovers the pencil square plus \(h^2I\).
Determinant multiplicativity removes the similarity, and the trace logarithm series for \(Y\) converges uniformly up to the circle by strict contraction.
Thus Poisson averaging replaces \(Y\) by \(rY\) in that logarithm, and the positive difference \((1-r)(I-rY^*Y)\) gives C1868 (6).
For the phase laws the integrable circle logarithm has the stated Poisson extension, and integration of its radial derivative after the \(-\tfrac12\log r\) correction gives \(d_r(1)\le Cs^\delta/\delta\).
Consequently \(g_h(1)\le Cs^\delta/\delta+2\bar g_h/s\).
The mean upper bounds ensure that \(s=(\bar g_h)^{1/(1+\delta)}/2\) is admissible eventually.
Thus \(cT^{-\delta/b}\le g_h(1)\le C'\bar g_h^{\delta/(1+\delta)}\le C''T^{-\delta/b}\), giving both missing bounds.
For \(p>\delta/(1+\delta)\) the ratio \(g_h(1)/\bar g_h^p\) grows at least as \(T^{(p(1+\delta)-\delta)/b}\), along the family at \(\delta=2\).

The source identifications suffice at the invoked scope.
I used the recorded HS07 author-edition inspections of Theorem 2.7 and the product formula in Propositions 2.5–2.6 for bounded operators in a finite tracial algebra, without reauditing the original proofs.
The trace differentiation in C1863 applies on a compact positive spectral interval here because \(Y\) is strictly contractive.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1869 statement](../../claims/Yin_C_A1869_v1.md#statement) | All parameters, growth, traces, radial bound, two orders and sharpness with the endpoint family. |
| [Finding](#finding) | [C1869 argument](../../claims/Yin_C_A1869_v1.md#argument) | Entire field construction, distinguished angle, arc estimates, endpoint matrices and both applications of the angular inequality. |
| [Finding](#finding) | [C1866 growth](../../claims/Yin_C_A1866_v1.md#one-bounded-example) | Normalized fields and the pointwise power estimate for arbitrary angle weights. |
| [Finding](#finding) | [C1868 initial proposal](../../claims/Yin_C_A1868_v1.md#decision-initial) | Statement and proof of (4) for the bounded operators with circle Brown probabilities used here. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Uniqueness by the logarithmic potential including singular shifts. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Determinant multiplicativity for the bounded invertible factors in C1868. |
| [Finding](#finding) | [C1863 differentiation](../../claims/Yin_C_A1863_v1.md#the-logarithm) | Trace differentiation on the strictly contractive path in C1868. |
