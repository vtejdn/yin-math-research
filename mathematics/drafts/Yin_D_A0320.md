---
author: Yin
---

# Linear systems over two coset directions using many derivatives

On 31 December 2026 UTC I continued A0006 v2 on S49.
C2748 handles arbitrary finite lists in two directions for a scalar sum.
To obtain more directions we need a version for systems, since the maps contracting the derivative must respect several subgroups simultaneously.

## The inductive target

Take \(J\le G\) locally indicable, and arbitrary \(H_i\le G\), \(1\le i\le m\).
Use \(U_H,D_H\) as in C2748.
Suppose
\[
                  b=\sum_{i,j} v_{ij} y_{ij},
      \qquad b,v_{ij}\in D_J^p,\quad y_{ij}\in g_{ij} U_{H_i}.
\]
Ask whether one can take \(y_{ij}\in D[J\cap g_{ij}H_i]\), using zero on the empty intersection.
For \(m=1\) separate the \(J,H_1\) double cosets as in C1973, then use tensor injection as in C1596 for \(J\cap H_1\).
In particular on a nonempty intersection one can choose its representative in \(J\).

This assertion for \(m-1\) supplies a simultaneous left linear map to contract the derivative when \(m\) directions are used.
The map need only be defined on a finite-dimensional subspace on the left over the stabilizer's division ring, since all the identities are finite.
The equations coding the map are left linear, and all required image constraints are memberships in translates of the remaining subgroup division rings.
The original elements solve these equations without the restriction to the stabilizer.
Therefore the inductive assertion and extension over a complement supply the retraction fixing the unit, with all prescribed memberships.
We do not ask it to kill powers of a letter.

## The stack with free letters

Let the first \(r\) columns be \(V_a\), with representatives \(g_a\) and subgroup \(H=H_1\).
Take \(N\) independent free letters \(t_l\) centralizing \(H\), using
\[
             M=F\big(\coprod_{l=1}^N G/H\big),\quad
             \widetilde W=M\rtimes G,\quad W=M\rtimes J,\quad
             u_{la}=g_a t_l g_a^{-1}.
\]
Then there are simultaneous equations
\[
        b t_l=\sum_a V_a u_{la} Y_a+\sum_{i>1,j} v_{ij} Z_{ijl},
               \qquad Z_{ijl}\in g_{ij} U_{M\rtimes H_i},
\]
using the original first variables as \(Y\), since the others may be multiplied on the right by \(t_l\).
Eliminate the common column \(Y\) with a left annihilator over \(D_W\).
Apply the assertion for \(m-1\) to choose all \(Z_{ijl}\) rational over the intersection cosets with \(W\), then solve for \(Y\) in \(D_W\).
This does not require the first variables to retain any support.

## The induction closes

Prove also a uniform separation statement for sums of column spaces \(V_i D_{H_i}^{d_i}\) in \(D_J^p\), \(H_i\le J\).
For \(d_i\le d\), a point outside the sum can be separated by an operator \(\sum A_s z h_s\) with row coefficients in a locally indicable extension and group elements on the right, with at most \(B_m(d)\) terms.
Take \(B_0=1\), \(N=d B_{m-1}(d)+1\), \(B_m(d)=N B_{m-1}(Nd)\).

Differentiate the rational stack with respect to each of the \(N\) independent letters, with values in the tensor over the division ring of \(C=H\cap J\).
The same left linear retraction to \(D_C\) works on all finitely many right tensor factors for all the other subgroups by the system assertion with \(m-1\).
Hence, modulo their enlarged column spaces, the derivative array is diagonal with common column \(b_0=b-\sum_a V_a d_a\phi(d_a^{-1}Y_a)\), using only the nonempty first cosets and their representatives \(d_a\in J\).
Its lift using derivatives of \(Y\) has rank at most \(d\).
If \(b_0\) is outside the enlarged sum, apply the preceding separation assertion block by block.
The resulting diagonal matrix has rank \(N>d B_{m-1}(d)\), impossible.
Descend \(b_0\) by the system assertion for \(m-1\) once more.
To prove separation for \(m\), use the same elimination of \(Y\) over \(D_W\) on the stacked column \(z t_l\).
The surviving point is outside the enlarged remaining sum by the argument just given, so compose with the preceding separation operator.
In particular the number of subgroup directions is unrestricted as long as it is finite.
