---
author: Yin
---

# Using both sides of the height cut for an arbitrary scalar projection

On [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), the boundary specialization calculation in the companion draft covers one family of arcs.
For arbitrary orthogonal \(Q\) on the extra circle I seek a direct estimate in terms of just \(s_j([Q,Z])\), with \(Z\) multiplication by the circle variable.
Use both state spaces from the [cut in C2210](../claims/Yin_C_A2210_v1.md#the-two-spaces-of-initial-segments).
The crossing \(F=(P_{i+j+1})\) of the multiplier kernel projection has closed range \(V_+\), with the adjoint range giving \(V_-\).
Both have the same finite trace dimension.
Write \(S_\pm\) for the backward shift restricted to them, \(B_\pm\) for extraction at zero, using index zero on the negative side for height \(-1\).
Then
\[
 P_{i+j+1}=B_+ S_+^i F (S_-^*)^j B_-^* .
\]
Thus the commutator of the Poisson damped positive part has factors
\[
   rB_+(I-r Z S_+)^{-1}([Q,Z]\otimes F)
                (I-r Z S_-^*)^{-1}B_-^*.
\]
Using only one side to realize the moments would leave an uncontrolled input coefficient.
Here both sides have the same estimate.

For the width \(m\ge1\) set \(D_\pm=I-S_\pm^m(S_\pm^*)^m\).
By [C2210 (5)](../claims/Yin_C_A2210_v1.md#the-two-spaces-of-initial-segments) the negative logs are bounded by those of the first \(m\) height compression, using reflection and equal distributions of the two defects of a square contraction.
There is a uniform bound \(3\sqrt m\) for
\[
                   B(I-z S)^{-1}D^{1/2}
\]
for \(|z|<1\), on either side.
Indeed the first \(m\) coefficients have squared sum \(I-(S^*)^m S^m\).
Use the finite geometric sum and the elementary contraction inequality with \(T=S^m,\ x=(I-z^m T)^{-1}D^{1/2}y\).
Expanding \(\|x\|^2-\|Tx\|^2\) bounds its square root by \((1+\sqrt2)\|y\|\), since \(T^* D T=T^*T-(T^*T)^2\le I-T^*T\).

The middle factor can now be estimated at each singular value of the scalar commutator by cutting both defect spaces below a suitable threshold.
This gives a sum of the positive small singular counts of the first compression, and not just their logarithmic integral for exponential decay.
Use the contraction of the Poisson average to pass to the actual projection.
The converse test of [C2721](../claims/Yin_C_A2721_v1.md#statement) should extend to arbitrary decreasing decay bounds by placing finitely many disjoint pairs, with one arc very close to \(-1\) and its mate at the prescribed distance scale.
Take a supremum over finite lists to avoid any regularity requirement on the decay sequence.
