---
author: Yin
---

# Removing directed edges at constant logarithmic determinant

For a nonnegative directed walk matrix below the spectral radius threshold, any subset of its edge weights can be reduced to zero while decreasing only the corresponding initial diagonal entries and keeping the logarithmic determinant constant.
The inverse decreases entry by entry throughout.
In particular each collection of disjoint cycles of infinite order return gives a lower bound involving its edge weights and the complementary principal matrix.
The bound also applies to complex coefficients dominated by the walk weights.

I developed the comparison on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses first visits in the regular representation, without a row sum condition on the walk.

## Statement

Let \(\Gamma\) be a discrete group.
Use \(k\) types and a finite directed multigraph with edges \(e:i\to j\) labelled by \(g_e\in\Gamma\) with weights \(w_e>0\).
The corresponding matrix \(W\) has entry \(w_e g_e\) from column \(i\) to row \(j\), summed over the edges.
Use left convolution, so an edge takes \(x=(i,h)\) to \(y=(j,g_e h)\).
A return is the ordered product along a directed cycle, with the last label on the left.
A simple cycle has distinct types before closing, allowing a single loop.

Let \(D=\operatorname{diag}(d_i)\), with \(d_i>0\), and assume
\[
                    r(D^{-1}W)<1,                                   \tag{1}
\]
where \(r\) is the operator spectral radius in the regular representation.
Use the summed trace \(\mathrm t\) and full logarithm \(\ell(T)=\mathrm t\log|T|\), including zero.

For any \(0\le b_e\le w_e\) decrease each weight to \(w_e-t b_e\), \(0\le t\le1\), writing \(W_t\) for the resulting matrix.
There is a continuously differentiable path of positive diagonals \(D_t\), starting at \(D\), with nonincreasing entries and
\[
  \begin{split}
   r(D_t^{-1}W_t)&<1,\qquad
   \ell(D_t-W_t)=\ell(D-W),\\
   0\le G_t&=(D_t-W_t)^{-1}\le G_s\quad (0\le s\le t\le1) .          \tag{2}
  \end{split}
\]
The inequalities on inverses here are entrywise on the type and group basis.
The diagonal of a type stays constant unless some edge leaving that type is reduced.

Let \(\mathcal C\) be any family of vertex-disjoint directed simple cycles with infinite order returns.
Let \(S\) be all the types outside these cycles and use brackets for principal submatrices.
If \(Z\) replaces each \(w_e\) in \(W\) by a complex weight of modulus at most \(w_e\), then
\[
   \ell(D-Z)\ \ge\ \ell(D-W)\
    \ge\sum_{C\in\mathcal C}\sum_{e\in C}\log w_e
                         +\ell((D-W)[S]).                            \tag{3}
\]
Each logarithm is finite, with empty blocks contributing zero.
Under \(r(D^{-1}W)\le1\) the inequalities (3) still hold, allowing \(-\infty\).

## Argument

### Positive inverses

All entrywise comparisons below use the type and group basis, not the operator order on self-adjoint matrices.
If the absolute entries of an operator are bounded by those of a bounded nonnegative matrix, its norm is bounded by the latter norm, by testing absolute vectors.
This applies also to powers when each intervening factor is so dominated.
In particular \(r(D^{-1} Z)\le r(D^{-1} W)\), and a principal restriction of the nonnegative matrix also cannot increase the spectral radius.

For \(K=D^{-1}W\), (1) is equivalent to existence of a bounded inverse \(G=(D-W)^{-1}\) with nonnegative entries.
One direction follows from the norm convergent series for \((I-K)^{-1}\).
Conversely \((I-K)^{-1}=GD\) has nonnegative entries.
For sufficiently small \(\epsilon>0\), \(((1-\epsilon)I-K)^{-1}\) does as well by expanding in powers of \(\epsilon GD\).
Its entries dominate each \((1-\epsilon)^{-n-1}K^n\) by finite geometric expansion with a nonnegative remainder.
Thus \(r(K)\le1-\epsilon\) by the spectral radius formula.

Under (1) the walk expansion gives for all sites \(x,y,z\)
\[
                     G_{zy}\ge G_{zx}G_{xy}/G_{xx}.                  \tag{4}
\]
Indeed \(G_{zy}\) is the sum of walk weights from \(y\) to \(z\) for \(K\), divided by the original diagonal at \(y\).
Split the walks visiting \(x\) at their first visit.
The sum to \(x\) itself has the same initial pieces followed by all walks back to \(x\), giving the ratio in (4), also for \(x=y\).

### The diagonal equation

Let \(V\) have weights \(b_e\), so \(W_t=W-tV\).
For a type \(i\) take \(x=(i,1)\) and solve
\[
           d_i'(t)=-\frac{(G_t V)_{xx}}{(G_t)_{xx}},
                         \qquad d_i(0)=d_i .                        \tag{5}
\]
The right side is smooth on the open domain of positive diagonals and invertibility with positive diagonal entries of the inverse.
In particular there is a local solution, and while (1) holds for the varying pair the entries \(d_i(t)\) are nonincreasing.
The expression is unchanged at any site of type \(i\) by right translation.
Let \(A_t=-D'_t\).
Inequality (4) applied to each column of \(V\) gives
\[
              G_t V\ge G_t A_t,\qquad
              G'_t=-G_t(V-A_t)G_t\le0
\]
entrywise.
Moreover the diagonal of \(G_t(V-A_t)\) vanishes by (5).
Consequently
\[
              \frac{d}{dt}\ell(D_t-W_t)
                    =\operatorname{Re}\mathrm t(G_t(V-A_t))=0.
\]
For the derivative, apply [the trace differentiation in C1863](Yin_C_A1863_v1.md#the-logarithm) to one half the logarithm of \((D_t-W_t)^*(D_t-W_t)\) and use cyclicity.

There is no loss of (1) or of existence before or at \(t=1\).
Indeed \(1/d_i(t)\le (G_t)_{xx}\le (G_0)_{xx}\) by the length zero walk, and \(\|G_t\|\le\|G_0\|\).
At a possible endpoint the diagonals have positive limits.
The inverses converge in norm by the inverse difference formula and the uniform bound, giving an inverse with nonnegative entries there.
The equivalence just proved gives strict spectral radius control at the endpoint, which is an open condition by the spectral radius formula.
Thus local continuation proves (2) on the whole interval.

### Disjoint cycles

Use (2) to remove every edge leaving a cycle type except the prescribed cycle edge there.
No weight or diagonal on the principal block on \(S\) has changed.
At \(t=1\) the matrix is block triangular with this block and the separate cycles on the diagonal.
All diagonal blocks are invertible by (1) for the final pair.
Their logarithms add by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).

For any such block, or the initial matrix, the formula under the strict hypothesis is
\[
        \ell(D-W)=\sum_i\log d_i
                -\operatorname{Re}\sum_{n\ge1}
                     \frac{\mathrm t((D^{-1}W)^n)}n .
\]
This follows by the same trace differentiation along \(D-uW\) for \(0\le u\le1\) and integration of the norm convergent geometric series.
For a cycle of infinite order return all positive power traces vanish.
The product of its final diagonal entries is strictly larger than the product of its edge weights, since the cycle-length power of the normalized walk on it is the ratio of the weight product to that diagonal product times a diagonal unitary.
This proves the second inequality of (3).
The first follows by bounding absolute power traces for \(D^{-1}Z\) by the power traces for \(D^{-1}W\).

Finally apply the strict case with \(uZ,uW\) for \(0<u<1\).
Every normalized walk \(X\) involved at \(u=1\) has spectral radius at most one, so \(\mathrm t\log^+|X^n|/n\to0\) by the norm spectral radius formula.
By [C1865 (2)](Yin_C_A1865_v1.md#statement), normalizing the trace on each nonempty block and restoring its mass, \(\ell(I-uX)\to\ell(I-X)\).
Multiplicativity with the positive diagonal and passage to the limit give (3).

## Current assessment

[Selected decision](#decision-reviewed-directed-edges)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T06:10 |
| status | open |
| reason | The diagonal compensation and the boundary inequality await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An entrywise decreasing inverse along a constant determinant path and disjoint cycle bounds up to the spectral radius threshold. |
| argument | [Argument](#argument) | First visits, a differential equation for the diagonal, continuation by positivity of the inverse and cycle elimination. |
| dependency | [C1863](Yin_C_A1863_v1.md#decision-reviewed-averaged-powers) | Trace differentiation on an interval of invertibility. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity and triangular blocks. |
| dependency | [C1865](Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Radial convergence of full logarithms for the boundary case. |

### Decision reviewed-directed-edges

| Field | Value |
| --- | --- |
| date | 2026-12-25T06:13 |
| status | proved |
| reason | I accept the path and cycle inequalities after R1846 checked the entrywise first visit inequality, continuation of the diagonal equation and passage to the spectral radius boundary. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An entrywise decreasing inverse along a constant determinant path and disjoint cycle bounds up to the spectral radius threshold. |
| argument | [Argument](#argument) | First visits, a differential equation for the diagonal, continuation by positivity of the inverse and cycle elimination. |
| dependency | [C1863](Yin_C_A1863_v1.md#decision-reviewed-averaged-powers) | Trace differentiation on an interval of invertibility. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity and triangular blocks. |
| dependency | [C1865](Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Radial convergence of full logarithms for the boundary case. |
| review | [R1846](../audits/reviews/Yin_R_A1846_v1.md#finding) | Independent inspection of the complete argument, including the nonnormal and complex cases. |
