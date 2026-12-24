---
author: Yin
---

# Integral block shears suffice for the logarithmic shift test

One upper triangular block shear over the integral group ring suffices for the optimal scalar shift of the relative logarithm.
One can also take a positive multiplier by multiplying a shear by its adjoint.
The key is to reverse the geometric sequence of eigenvalues so that elimination of the large block leaves a second copy of the same metric up to scale and unitary factors.

I obtained the construction for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

For a discrete group \(\Gamma\) let \(H,Y\) be positive boundedly invertible in size \(d\) over the real reduced group algebra, and let \(U\) be a unitary there with
\[
                       U^* Y U=\lambda Y^{-1},\qquad \lambda>0.
\]
Use \(R_Y(H)=\tfrac12\big(\log(Y^* H Y)-\log(Y^*Y)\big)\) for any boundedly invertible multiplier, and set
\[
           S(F)=\begin{pmatrix}I&F\\0&I\end{pmatrix},
               \qquad B(F)=S(F)S(F)^*,\qquad F\in M_d(\mathbb Z\Gamma).
\]
There are sequences of integral matrices \(F_j,E_j\) such that, in norm,
\[
 \begin{split}
 R_{B(F_j)}(H\oplus H)&\longrightarrow R_Y(H)\oplus R_Y(H),\\
 P^*R_{S(E_j)}(H\oplus H)P
   &\longrightarrow U^* R_Y(H)U\ \oplus\ U R_Y(H)U^*,               \tag{1}
 \end{split}
\]
where \(P\) swaps the two equal summands.
Both sequences can be chosen independently of \(H\), with uniform convergence for \(bI\le H\le BI\) at fixed \(0<b\le B<\infty\).

Take now \(\Gamma=G*\mathbb F_2\), and \(0\le A\le I\) in size \(k\) over the real reduced algebra of \(G\).
In [C1686 (2)](Yin_C_A1686_v1.md#statement) and in both its fixed polynomial and injective variants one can restrict to even amplifications \(2n\) and to either one of the two families
\[
            S(F)\quad\text{or}\quad B(F),
                  \qquad F\in M_{nk}(\mathbb Z\Gamma),              \tag{2}
\]
using the displayed definition of \(R\) for the nonpositive choice.
The inverse in each family is integral.
For [C1686 (1)](Yin_C_A1686_v1.md#statement) the strict inequality still holds with \(2n\) copies in place of \(n\), with the same \(n,T,\delta,u\) there.
No bound on the condition number of the integral shears is asserted here.

## Argument

### Integral approximants

For any invertible real matrix \(C\) over the reduced algebra, choose \(r_j\to\infty\) positive integers and \(F_j\) integral such that \(C_j=F_j/r_j\to C\) in norm.
Indeed rational group ring matrices are dense, and each common denominator can be multiplied by an arbitrarily large integer.
Discard initial terms so that \(\|C_j\|,\|C_j^{-1}\|\) are bounded uniformly.
In all factorizations below write \(F=F_j,\ r=r_j\).

For the first line of (1) take \(C=Y^{1/2}U\).
With \(T=I+FF^*\) there is the exact elimination
\[
  B(F)=L
       \begin{pmatrix}T&0\\0&(I+F^*F)^{-1}\end{pmatrix}L^*,
       \qquad
       L=\begin{pmatrix}I&0\\F^*T^{-1}&I\end{pmatrix}.
\]
Indeed \(I-F^*T^{-1}F=(I+F^*F)^{-1}\) by multiplication.
The factors obey \(\|L-I\|=O(1/r)\), and the middle factor has condition number \(O(r^4)\).
By [C1687 (2)](Yin_C_A1687_v1.md#statement) the outer factors can therefore be dropped in the relative logarithm at an error tending to zero.
Within a block diagonal multiplier one may rescale each block separately by positive scalars for the input \(H\oplus H\).
The resulting two blocks satisfy
\[
                  r^{-2}T\to CC^*=Y,\qquad
                  r^2(I+F^*F)^{-1}\to(C^*C)^{-1}=\lambda^{-1}Y.
\]
Continuity gives the first line of (1).

For the second line choose \(C=YU\), and denote the corresponding integral approximants by \(E=E_j\).
Now
\[
  S(E)P=\begin{pmatrix}I&0\\E^{-1}&I\end{pmatrix}
          \begin{pmatrix}E&0\\0&-E^{-1}\end{pmatrix}
          \begin{pmatrix}I&E^{-1}\\0&I\end{pmatrix}.
\]
The two perturbations have norm \(O(1/r)\) from the identity, and the condition number in the middle is \(O(r^2)\).
Drop the perturbations by C1687 and rescale the blocks, also removing the minus sign, which has no effect on a diagonal input.
The limits are \(C=YU\) and \(C^{-1}=U^*Y^{-1}=\lambda^{-1}Y U^*\).
For any unitary \(V\), \(R_{YV}(H)=V^*R_Y(H)V\), also for block matrices, proving the second line.

The proof of C1687 (2) uses only the spectral bounds on \(H\).
In the continuity step the two rescaled blocks and their inverses have uniformly bounded norms.
Their products with \(H\) in the logarithms have common positive lower bounds after congruence, and the logarithm is norm Lipschitz there by integrating the resolvent identity.
Specifically on inputs bounded below by \(cI>0\) the bound is \(\int_0^\infty(c+s)^{-2}ds=1/c\).
This gives the asserted uniformity.

### Application to the integral test

Use the positive \(Y\) in the [proof of C1686 before rational approximation](Yin_C_A1686_v1.md#passing-to-an-integral-multiplier).
In its displayed diagonal coordinates the reversal of the \(n\) blocks gives the required unitary \(U\) after conjugation back, with \(\lambda=e^{-(n-1)l}\).
This is a real unitary over the same reduced group algebra.
For \(H=(A+\delta e^{-2T}I/8)^{(n)}\), that proof gives
\[
                  R_Y(H)\le -(J_T(A)-9\delta u/16) I .
\]
This leaves a strictly positive margin for either limit in (1), since unitary conjugations preserve the bound.
Use \(S(F)^{-1}=S(-F)\) for integrality of both inverses.

For the converse every multiplier in (2) is boundedly invertible, so the normalized trace of the relative logarithm equals half the normalized trace of the logarithm of its input by [C1681 (2)](Yin_C_A1681_v1.md#statement).
This bounds every shift from above as in C1686.
For \(D_M=A+(I-A)^M\), apply the strict bound just obtained with input \(D_M\) and \(T=\max(1,\tfrac12\log(M+1))\).
Remove the positive perturbation by order, then send \(\delta\) to zero and take the supremum in \(M\).
For injective \(A\) use the positive perturbations directly and let \(T\) tend to infinity after taking the supremum for each \(T\).
The conclusions follow by the same monotone limits as in C1686.

## Current assessment

[Selected decision](#decision-reviewed-integral-shears)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:35 |
| status | open |
| reason | The reciprocal block identification, uniform convergence and both families of integral tests await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Approximation of a metric unitarily equivalent to its scaled inverse by integral shears and their positive products, preserving all the logarithmic shift suprema. |
| argument | [Argument](#argument) | Eliminate the growing block, reverse the geometric progression and absorb the two off-diagonal factors by logarithmic stability under small congruences. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Relative logarithmic trace for bounded invertibles. |
| dependency | [C1686](Yin_C_A1686_v1.md#decision-reviewed-integral-shifts) | Positive metric with geometric eigenvalues and strict margin, and the scalar limits defining the integral shift tests. |
| dependency | [C1687](Yin_C_A1687_v1.md#decision-initial) | Stability under small changes of basis in growing condition number. |

### Decision reviewed-integral-shears

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:38 |
| status | proved |
| reason | I accept the proof after verifying the block factorizations, uniform estimates for the relative logarithms and the scaling of the inverse metric. C1687 now supplies the accepted perturbation estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Approximation of a metric unitarily equivalent to its scaled inverse by integral shears and their positive products, preserving all the logarithmic shift suprema. |
| argument | [Argument](#argument) | Eliminate the growing block, reverse the geometric progression and absorb the two off-diagonal factors by logarithmic stability under small congruences. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Relative logarithmic trace for bounded invertibles. |
| dependency | [C1686](Yin_C_A1686_v1.md#decision-reviewed-integral-shifts) | Positive metric with geometric eigenvalues and strict margin, and the scalar limits defining the integral shift tests. |
| dependency | [C1687](Yin_C_A1687_v1.md#decision-reviewed-block-pivots) | Stability under small changes of basis in growing condition number. |
| review | [R1648](../audits/reviews/Yin_R_A1648_v1.md#finding) | Whole proof, reciprocal metrics, the two types of integral multipliers and all claimed applications. |
