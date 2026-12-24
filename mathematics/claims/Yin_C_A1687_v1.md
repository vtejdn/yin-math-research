---
author: Yin
---

# Separating block pivots in a relative logarithm

For a fixed positive boundedly invertible matrix over a unital \(C^*\)-algebra, scale the blocks on the right and left by a geometric diagonal.
The difference of the logarithm and the logarithm for the identity input converges in norm to the block diagonal of logarithms of successive Schur complements.
The estimate below also controls a change of basis tending to the identity when the condition numbers grow.

I obtained the estimates for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

In a unital \(C^*\)-algebra let \(0<bI\le H\le BI\) and \(\|K\|\le1/2\).
Then
\[
   \left\|\tfrac12\log((I+K)^*H(I+K))-\tfrac12\log H\right\|
             \le 2\|K\|(1+\log(1+9B/b)).                            \tag{1}
\]
For an invertible \(Y\) put
\[
             R_Y(H)=\tfrac12\big(\log(Y^* H Y)-\log(Y^*Y)\big).
\]
If \(Y_j\) are invertible, \(L_j,U_j\to I\) in norm, and
\[
          \|U_j-I\|\log\big(\|Y_j\|\|Y_j^{-1}\|\big)\longrightarrow0,
\]
then
\[
               R_{L_j Y_j U_j}(H)-R_{Y_j}(H)\longrightarrow0        \tag{2}
\]
in norm, discarding any initial terms where an inverse does not exist.

Now use a decomposition of the identity into \(n\ge1\) nonzero orthogonal block projections.
Let \(S_i\) be the Schur complement at the last block of the leading \(i\) blocks of \(H\), with \(S_1=H_{11}\).
Write \(D_l\) for the corresponding block scalar diagonal with entries \(e^{-(i-1)l}\).
For \(l>0\), if
\(\theta=\sqrt{B/b}/(e^l-1)\le1/2\), then
\[
   \left\|R_{D_l}(H)-\tfrac12\operatorname{diag}_i\log S_i\right\|
          \le 2\theta(1+\log(1+9(B/b)e^{2(n-1)l})).                 \tag{3}
\]
In particular the error tends to zero as \(l\to\infty\) for fixed \(n,b,B\).

## Argument

### Congruence by a small perturbation

Set \(V=I+tK\), \(A=V^* H V\), \(Z=V^{-1}K\) for \(0\le t\le1\).
Then
\[
                (b/4)I\le A\le(9B/4)I,\qquad
                \dot A=Z^* A+A Z,\qquad\|Z\|\le2\|K\|.
\]
Differentiate \(\tfrac12\log A\) using the [resolvent integral in C1681](Yin_C_A1681_v1.md#bounded-positive-logarithm).
This step only requires continuous functional calculus on bounded invertibles.
The two terms are adjoints after conjugating by \((A+uI)^{-1}\), so the norm of the derivative is bounded by
\[
      2\|K\|\int_0^\infty
                \frac{\min(1,(9B/4)/u)}{b/4+u}\,du .
\]
Up to \(9B/4\) the integral is \(\log(1+9B/b)\).
The rest is bounded by one using \(u\) in the denominator.
Integration in \(t\) proves (1).

If \(L_j\to I\), there are \(\epsilon_j\downarrow0\) such that
\[
                  e^{-\epsilon_j} H\le L_j^* H L_j\le e^{\epsilon_j} H
\]
for large \(j\), also with \(I\) in place of \(H\), by the common lower bound.
After congruence by any invertible and taking logarithms the change of each half logarithm is at most \(\epsilon_j/2\) by operator monotonicity.
Thus one can remove \(L_j\) in (2).
For the remaining change use (1) on \(Y_j^* H Y_j\) and \(Y_j^*Y_j\).
Their condition numbers are at most \((B/b)(\|Y_j\|\|Y_j^{-1}\|)^2\), giving (2).

### Pivots

In a faithful Hilbert space representation each \(S_i\) has quadratic form at \(v\) equal to the infimum of the form of the leading matrix at \((w,v)\) over the earlier coordinates \(w\).
Indeed the leading matrix has the form
\(\left(\begin{smallmatrix}A&C\\ C^*&F\end{smallmatrix}\right)\), and completing the square gives \(w=-A^{-1}Cv\) and \(S_i=F-C^*A^{-1}C\).
In particular \(bI\le S_i\le BI\) in its corner.
Block elimination gives
\[
            H=U^* S U,\qquad S=\operatorname{diag}_i S_i,
\]
with \(U\) upper triangular and identity diagonal.
To adjoin the last block to a factorization of \(A\), first take the direct sum with the identity in the triangular factor and then multiply on the right by the unit upper triangular matrix with upper right block \(A^{-1}C\).
This gives the displayed factorization by induction.
The bounds on \(S,H\) give \(\|U\|\le\sqrt{B/b}\).

Set \(I+K=D_l^{-1} U D_l\).
Each strict superdiagonal of \(U\) has norm at most \(\|U\|\) because its blocks have mutually orthogonal input spaces and mutually orthogonal output spaces.
The \(r\)-th such diagonal is multiplied by \(e^{-rl}\), so \(\|K\|\le\theta\).
Apply (1) to
\[
            D_l H D_l=(I+K)^* S D_l^2(I+K).
\]
Since \(S\) commutes with \(D_l\), the logarithm of \(S D_l^2\) is the sum of their logarithms with coefficient two on \(\log D_l\).
Its argument has condition number at most \((B/b)e^{2(n-1)l}\).
This proves (3).

## Current assessment

[Selected decision](#decision-reviewed-block-pivots)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:34 |
| status | open |
| reason | The uniformity under changing condition numbers and the Schur complement estimate await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Effect of small left and right changes of a multiplier and quantitative norm convergence to the logarithms of block Schur complements. |
| argument | [Argument](#argument) | Estimate the resolvent derivative by splitting the integral at the upper spectral bound and suppress strict superdiagonals after triangular elimination. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Resolvent differentiation and logarithmic order on bounded positive invertibles, independent of the trace. |

### Decision reviewed-block-pivots

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:35 |
| status | proved |
| reason | I accept the proof after checking the integration at both ends, the two distinct perturbation bounds and the geometric suppression of each strict superdiagonal. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Effect of small left and right changes of a multiplier and quantitative norm convergence to the logarithms of block Schur complements. |
| argument | [Argument](#argument) | Estimate the resolvent derivative by splitting the integral at the upper spectral bound and suppress strict superdiagonals after triangular elimination. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Resolvent differentiation and logarithmic order on bounded positive invertibles, independent of the trace. |
| review | [R1647](../audits/reviews/Yin_R_A1647_v1.md#finding) | Full inspection of all estimates, the Schur pivots and the bounded resolvent input. |
