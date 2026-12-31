---
author: Yin
---

# How much of the height of trajectories pays for the continuous Brown law?

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md) at the integral estimates of [C2607](../claims/Yin_C_A2607_v1.md#statement).
I want logarithmic tests on the continuous Brown measure of an arbitrary matrix \(T\) over the actual rational regular closure of a group satisfying the determinant sign, with a bound also covering unbounded nonnormal operators.
The intended use is to separate the continuous and atomic costs in independent tensor products as in [C2609](../claims/Yin_C_A2609_v1.md#statement).
For the nonnormal case the omitted logarithm of \(q(T)\) is not given directly by the Brown integral off the zeros of \(q\).

## The trajectory and its kernel

The height \(H(W_n)\) of the trajectory through power \(n\) is subadditive by [C676](../claims/Yin_C_A0676_v1.md#statement) and [C2294](../claims/Yin_C_A2294_v1.md#the-graph-bound-over-the-rationals).
Write \(G_n=\sum_{i=0}^n(T^i)^*T^i,\ L_n=\tfrac12\ell(G_n)\), with full summed trace logarithm, so \(L_n/n\to\int\log^+|z|\,d\mu_T(z)\) by [C1505 (5)](../claims/Yin_C_A1505_v1.md#statement).
An integral row on \(W_n\) is isometrically represented by \(q(T)G_n^{-1/2}\).
In particular \(H(W_n)\ge L_n\) by using the first coordinate.
If \(T\) is integral the column in the other direction gives equality.
The available amount per degree is \(\beta=\lim_n (H(W_n)-L_n)/n\).

Put \(b_n(E)=H(W_n(E))-L_n(E)\) with the restricted trajectory volume.
The integral row for \(q\) on \(W_n(E)\) has kernel \(W_n(K)\) for \(K=E\cap\ker q(T)\).
Apply the product formula for the first projection from the trajectory, triangularized on its subspace over \(K\).
The row logarithm is \(\mathcal P(q(T)|_E)+L_n(K)-L_n(E)\).
Thus \(b_n(E)\ge b_n(K)-\mathcal P(q(T)|_E)\) and \(b_n(E)\ge H(E)\) from the first projection.

The section argument of [C1514](../claims/Yin_C_A1514_v1.md#statement) would use a second long trajectory to remove a fixed union of generalized eigenspaces.
The simpler [C1565 (1)](../claims/Yin_C_A1565_v1.md#statement) needs only a lower bound linear in the exponent on \(\mathcal P(f(T)^j)\).
Take \(E_j=\ker f(T)^j\).
The integral row with \(n=j\deg f\) yields \(\mathcal P(f(T)^j)\ge b_n(E_j)-b_n(1)\).
To retain the height of every fixed \(E_l\), apply the row of \(f^l\) on \(W_n(E_j)\) for \(j\ge l\).
The cost for doing so is bounded above independently of \(j\) by the full positive logarithm of \(f(T)^l\).
On \(E_l\) the lower height bound of C2294 and the volume limit in C1505 subtract exactly the archimedean part of the height.
After \(l\to\infty\), use \(f=q^m F\) with \(F\) killing a fixed finite set of orbits and finally \(m\to\infty\), as in C1565.
This should give \(-\deg q\) times \(\beta\) less the leading-coefficient heights of **all** atoms as lower bound on the continuous integral.
