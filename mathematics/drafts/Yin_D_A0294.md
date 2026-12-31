---
author: Yin
---

# All nodes on the circle at once

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) combine the Hankel spaces of [C2723](../claims/Yin_C_A2723_v1.md#statement) with the continuous representative in [C2722](../claims/Yin_C_A2722_v1.md#statement).
On the boundary the positive part is \(z B_+(I-z S_+)^{-1} F B_-^*\).
The backward shifts \(S_\pm\) have no unit-circle eigenvectors, so these inverses exist in the finite affiliated corners there.
Together with the adjoint part this gives a continuous expression in measure agreeing with the actual projection at every point after removing the extra kernels.
For the divided difference of order \(q\ge1\) at arbitrary unit nodes, the positive part has \(q+1\) resolvents.
The two outside factors have tail cut at \(3\sqrt{m/\delta}\) by (6) of C2723.
Each of the \(q-1\) interior factors has tail cut at \(2m/\delta\) from \(I-(S^*)^m S^m\) by telescoping the geometric identity.
Use the same comparison with the first compression \(X\) for each cost.
The negative part uses the expression \((z-S_-)^{-1}\), with its own outside factors.
This gives a tail bound at \(18m(2m)^{q-1}/\delta^q\) of at most \(2(q+1)b_X(\delta)\).
By [C927 (3)](../claims/Yin_C_A0927_v1.md#what-a-single-power-sequence-can-force), summing positive logarithmic integrals instead charges the first compression only linearly in \(q\).
The graph of C2210 supplies a reverse test for each order at the single node \(-1\), and the first order also recovers the original logarithm exactly after a scalar factor.
No assumption of integer ranks is needed until transferring the first compression estimate to the base.
