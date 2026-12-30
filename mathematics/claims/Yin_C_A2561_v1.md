---
author: Yin
---

# Inverse rounding can cost an arbitrarily large trace square norm at bounded logarithmic loss

I tested the rounding conditions of [C2559](Yin_C_A2559_v1.md#what-the-estimate-with-a-multiplicative-constant-implies) for Yin on 30 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route).
A fixed scalar template on a torsion-free abelian group separates the two errors.
It can also be added to arbitrary inputs in such a way that the scalar coefficient matrices of the new input include all the negative matrix units.

## Statement

Use left convolution and the regular trace \(\tau\), summed on matrix diagonals as \(\mathrm t\).
Write \(\|V\|_2^2=\mathrm t(V^*V)\).
On the free abelian group on \(x,y\) use the positive integral scalar
\[
  a_n=(1-x)^*(1-x)+(1-y)^*(1-y)+(1-x^n+x^{2n})^*(1-x^n+x^{2n})
\]
for integers \(n\ge2\).
It has augmentation one, total coefficient sum at most \(17\), and a bounded inverse separately at each \(n\).
One has
\[
    0\le \mathcal P(a_n)=\tau\log a_n\le \log17,\qquad
    \tau(a_n^{-1})=O(1),\qquad \tau(a_n^{-2})\asymp n .               \tag{1}
\]
Even after any change of ambient group by an embedding, for any row coisometry \(U\) of finite width over its group von Neumann algebra, every real \(q\ge1\) and every integral row \(F\) of that width,
\[
            \eta=\|q a_n^{-1}U-F\|_2
                    \ge c q\sqrt n-C q^{3/2}                        \tag{2}
\]
for absolute constants \(c,C>0\).
In particular the infimum of \(q+\eta\) is of order \(\sqrt n\), although the logarithmic error \(\tau\log(1+a_n^{-2})\) at \(q=1,F=0\) stays bounded.

Let \(G\) be torsion-free, and \(X\) a positive boundedly invertible integral group matrix of order \(k\) on \(G\).
There is a positive boundedly invertible integral matrix \(B_n\) of order \(k+1\) over \(G*\mathbb Z^2*\mathbb F_{2k}\) with
\[
    \varepsilon B_n=(\varepsilon X)\oplus1,\qquad
    \|B_n\|_{\ell^1}\le\|X\|_{\ell^1}+17(2k+1)^2,\qquad
    \mathcal P(B_n)=\mathcal P(X)+\mathcal P(a_n).                    \tag{3}
\]
The coefficient matrices include \(-E_{ij}\) for all \(1\le i,j\le k+1\).
In particular both dimension conditions of [C2541 (1)](Yin_C_A2541_v1.md#statement) hold even with complex spaces in the strict condition.
Equation (2) holds with \(a_n\) replaced by \(B_n\) and constants depending only on \(k\), for all finite widths with \(UU^*=I_{k+1}\) and all integral \(F\) of the matching shape.
The estimates also work if \(U U^*\) in either test is bounded above and below by fixed strictly positive scalar multiples of the identity, with constants allowed to depend on those bounds.

Thus for any fixed initial order the quantity \(\log(2+q+\eta)\) in C2559 (3) can be forced above any prescribed finite threshold, chosen even after seeing \(X\), at the bounded cost of (3).
The assertion concerns all choices of the rounding matrix, dilation and right coisometry on the **new** input.
It leaves open the more general multipliers and the logarithmic error test in C2559 (2).

## Argument

### The two inverse moments

Under Fourier transform the value of \(a_n\) at \((e^{it},e^{iu})\) is
\[
           2-2\cos t+2-2\cos u+(2\cos nt-1)^2 .
\]
This is strictly positive on the compact torus, since a zero of the first term makes the last term one.
The coefficient sum bound follows by the three square expansions, and the augmentation is the value at \((1,1)\).
For the lower logarithm bound compare with \(2-2\cos u=|1-e^{iu}|^2\), of logarithmic integral zero by the [circle identity](Yin_C_A1519_v1.md#circular-means).

Split the first circle into the closest-point cells of the \(2n\) roots
\[
                   t_j=(2\pi l\pm\pi/3)/n\pmod {2\pi}.
\]
Use distance \(d\) on this circle in radians, and set \(s=n(t-t_j)\) on that cell, taking the short displacement.
Write \(d_j=d(t_j,0)\), and take \(-\pi\le u\le\pi\).
The expression for \(a_n\) on the cell is comparable to
\[
                           d_j^2+u^2+s^2 .
\]
Indeed \(|2\cos(nt)-1|\asymp|s|\) because the two roots per period are simple and the cells use the nearest one.
Also \(|d(t,0)-d_j|\le |s|/n\), and \(2-2\cos t\asymp d(t,0)^2\).
The successive root spacings are at least \(2\pi/(3n)\), and the smallest distance from zero is \(\pi/(3n)\).
It follows that \(a_n^{-1}\ll n^2\) and for \(T\ge1\)
\[
                     \tau\mathbf1_{\{a_n^{-1}>T\}}\ll T^{-3/2}.     \tag{4}
\]
Indeed only \(O(n/\sqrt T)\) cells contribute, counting those with \(d_j\ll T^{-1/2}\), and each contributes area \(O(1/(nT))\) by using \(dt=ds/n\).
The bound on the smallest distance absorbs a possible additive one in the count whenever it is nonempty.

Integrating (4) gives the first inverse moment bound and, by the cutoff at \(O(n^2)\), the upper second moment bound in (1).
For a closest cell take \(|s|,|u|\le1/n\), with area comparable to \(n^{-3}\) and \(a_n^{-2}\gg n^4\).
This gives the lower second moment bound.
Also
\[
               \tau\log(1+a_n^{-2})\le2\tau(a_n^{-1})=O(1).
\]
Right coset decomposition gives all these regular estimates after any embedding.

### Coefficients of an integral row

More generally write \(Z=q a_n^{-1}W\), where \(W\) is a row of any finite width in the ambient von Neumann algebra with \(0<\alpha I\le WW^*\le\beta I\).
All constants for this step may depend on \(\alpha,\beta\).
We have
\(\|Z\|_2^2=\tau(ZZ^*)\ge \alpha q^2\tau(a_n^{-2})\).
Split \(Z=Z_0+Z_1\) according as \(a_n^{-1}\) on the left is at most \(T\) or larger.
From (4),
\[
 \begin{split}
 \|Z_0\|_2^2&\le\beta q^2\tau(a_n^{-2}\mathbf1_{\{a_n^{-1}\le T\}})
                       \ll q^2\sqrt T,\\
 \tau((Z_1Z_1^*)^{1/2})&\le\sqrt\beta q\tau(a_n^{-1}\mathbf1_{\{a_n^{-1}>T\}})
                       \ll q/\sqrt T .
 \end{split}
\]
The first integral is bounded by the integral of the tail against \(2s\,ds\) through \(T\), and the second by the integral above \(T\) plus \(T\) times the tail at \(T\).
The second order comparison uses monotonicity of the positive square root.
Take \(T=C_\beta q^2\) sufficiently large that the last bound is at most \(1/2\).
Every Fourier coefficient of every entry of \(Z_1\) has modulus at most \(1/2\), by trace duality against the matching single group unitary in that position.

If \(F\) is an integral row, at each of its nonzero coefficients subtracting the corresponding coefficient of \(Z_1\) leaves modulus at least half the original modulus.
Consequently by Parseval
\[
     \|F\|_2\le2\|F-Z_1\|_2\le2\|F-Z\|_2+2\|Z_0\|_2 .
\]
The triangle inequality now gives
\[
       c q\sqrt n\le\|Z\|_2\le3\|F-Z\|_2+C q^{3/2}.
\]
This proves (2).
For \(q\le c_1 n\) with \(c_1>0\) sufficiently small we get \(\eta\gg q\sqrt n\), and for larger \(q\) the cost of \(q\) itself suffices for \(q+\eta\gg\sqrt n\).
At \(q=1\) the zero approximation gives the scalar upper estimate by (1).

### Adjoining the scalar

Use distinct free generators \(g_i,h_i\), \(1\le i\le k\), of the last free factor.
For \(V=[g_i-h_i]_{i=1}^k\) put
\[
   S=\begin{pmatrix}I_k&0\\V&1\end{pmatrix},\qquad
   R=[V,1],\qquad B_n=S^*(X\oplus a_n)S=(X\oplus0)+R^*a_n R.
\]
The free product is torsion-free by cyclic reduction.
The matrix \(S\) has an integral inverse, augmentation \(I\) and logarithm zero by [triangular factorization](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization).
This gives (3) by multiplicativity and the coefficient bound \(\|R\|_{\ell^1}\le2k+1\).
Set \(g_{k+1}=1\).
For any \(i,j\) the coefficient at \(g_i^{-1}y g_j\) is \(-E_{ij}\), since the coefficient of \(y\) in \(a_n\) is \(-1\), and no other term can give the same reduced word.
Thus the images of every nonzero scalar subspace under all the coefficients span the entire space.

Let \(e\) be the last coordinate column.
Then
\[
                R B_n^{-1}U=a_n^{-1} e^*S^{-*}U .
\]
Indeed \(RS^{-1}=e^*\), and \(S^{-1}=\left(\begin{smallmatrix}I&0\\-V&1\end{smallmatrix}\right)\), so \(e^*S^{-*}=e^*=[0,1]\) in block form.
In particular \(W=e^*S^{-*}U\) satisfies \(WW^*=I\) for a coisometry and retains the given two scalar bounds in general.
Apply the row estimate to the integral row \(RF\) and use
\[
           \|R(qB_n^{-1}U-F)\|_2\le (2k+1)\|qB_n^{-1}U-F\|_2 .
\]
This gives the claimed bounds with no dependence on \(X\).

In particular, given any sequence of positive boundedly invertible inputs of bounded order and coefficient sum, one may take \(n\) as large as desired at each input.
Even if the original logarithms were unbounded below, their losses would change by at most \(\log17\) in (3).
The enlarged inputs would retain bounded complexity while requiring arbitrarily large error in the trace square test at bounded dilation.
This invalidates a general requirement of small rounding error for every such input.
One can still remove the added block by the displayed shear, and (1) shows directly why the logarithmic error does not have the same obstruction.
No unbounded losses at fixed complexity, or individual divergence, are asserted here.

## Current assessment

[Selected decision](#decision-reviewed-rounding)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T14:55 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The scalar moment bounds, uniform rounding obstruction after embeddings and arbitrary right coisometries, and the enlargement of any integral positive boundedly invertible input with all matrix units among the coefficients. |
| argument | [Argument](#argument) | Closest-root cells on the torus, weak inverse tail bound, coefficient integrality on the high part, triangular enlargement and the distinction between the two errors. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | The scalar circle integral of the logarithm. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | The triangular shear has zero logarithm and the determinant is multiplicative. |
| support | [C2541](Yin_C_A2541_v1.md#decision-reviewed-finite-tuples) | The scalar subspace dimension conditions used for comparison. |
| support | [C2559](Yin_C_A2559_v1.md#decision-reviewed-graph-energies) | Rounding in trace square norm and with a logarithmic error, (2)–(3). |

### Decision reviewed-rounding

| Field | Value |
| --- | --- |
| date | 2026-12-30T15:00 |
| status | proved |
| reason | I checked the two nearest-root cells, the uniform weak tail, the Fourier coefficient test for a row of any width and the last row after the shear. I accept R2540 at the stated scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The scalar moment bounds, uniform rounding obstruction after embeddings and arbitrary right coisometries, and the enlargement of any integral positive boundedly invertible input with all matrix units among the coefficients. |
| argument | [Argument](#argument) | Closest-root cells on the torus, weak inverse tail bound, coefficient integrality on the high part, triangular enlargement and the distinction between the two errors. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | The scalar circle integral of the logarithm. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | The triangular shear has zero logarithm and the determinant is multiplicative. |
| support | [C2541](Yin_C_A2541_v1.md#decision-reviewed-finite-tuples) | The scalar subspace dimension conditions used for comparison. |
| support | [C2559](Yin_C_A2559_v1.md#decision-reviewed-graph-energies) | Rounding in trace square norm and with a logarithmic error, (2)–(3). |
| review | [R2540](../audits/reviews/Yin_R_A2540_v1.md#finding) | Independent review through (3), the inverse moment estimates, all right factors and embeddings and the limitation of the rounding consequence. |
