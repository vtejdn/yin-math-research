---
author: Yin
---

# Rank distance between regular representations of marked abelian groups

For a fixed number of generators the least rank distance of two tracial realizations is comparable to the reciprocal of the length of the shortest word distinguishing the markings.
Both realizations can be made in matrices over a single abelian algebra.
The construction also bounds the increase of a logarithmic determinant at specialization, even with arbitrary operator coefficients.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
Here the abelian groups may also have torsion.
The argument uses a cyclic boundary as in [C1514](Yin_C_A1514_v1.md#scaling-the-sections) and [the root average of C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison).
The coupling will use noncommuting matrices across the two realizations.

## Statement

Let \(r\ge1\) and let \(L\le\mathbb Z^r\) be the relation lattice of the standard marking of \(\mathbb Z^r/L\).
Use the torus \(\mathbb T^r=\mathbb R^r/\mathbb Z^r\), write \(e(t)=\exp(2\pi i t)\), and let \(H_L\) be the annihilator of \(L\) in this torus.
The marked regular unitaries have the law of \(e(y_j)\) on \(H_L\) with Haar probability, since both traces are the indicators of membership in \(L\) on the characters.

For two such lattices \(L_0,L_1\) put
\[
       D=\min\{\|a\|_1:a\in L_0\mathbin{\triangle}L_1\}
\]
with value infinity for identical lattices.
In a finite von Neumann algebra with faithful normal tracial state, write \(\operatorname{rk}\) for trace of the range projection.
For tuples \(U_i\) of commuting unitaries with the two regular laws set
\(d(U_0,U_1)=\max_j\operatorname{rk}(U_{0,j}-U_{1,j})\).
Then
\[
               \frac1{2D}\ \le\ \inf d(U_0,U_1)\ \le\ \frac{C_r}{D} .      \tag{1}
\]
The infimum uses all common finite tracial realizations.
The upper bound is realized as an inequality with some tuples in a finite matrix algebra over a probability space.
If both groups are torsion-free the lower bound is \(1/D\).

### Comparison with a common group

For \(R\ge1\) suppose membership in the two lattices agrees through \(\ell^1\) length \(R\).
There is a common subgroup \(L_*\subseteq L_0\cap L_1\) such that, writing \(E=\operatorname{span}_{\mathbb R} L_*\),
\[
    L_*=L_i\cap E,\qquad
    \|\operatorname{proj}_{E^\perp}a\|_2\ge c_r R
                 \quad(a\in L_i\setminus L_*,\ i=0,1) .                \tag{2}
\]
In particular the common group \(\mathbb Z^r/L_*\) is torsion-free if either of the two groups is.
One can couple all three tuples at once with \(d(U_i,U_*)\le C_r/R\).
More generally, for any single inclusion \(L_*\subseteq L_i\) satisfying (2) with \(c_r R\) replaced by \(a_0>0\), the same construction gives \(d(U_i,U_*)\le C'_r/a_0\).

For an \(m\)-by-\(n\) Laurent matrix \(P\) in these \(r\) variables, take coefficients in any finite von Neumann algebra with a faithful normal tracial state in an independent tensor factor.
Use \(\mathrm t\) for the trace summed on matrix diagonals.
Let \(A\) bound the \(\ell^1\) lengths of the exponents and put
\[
      J_s(P)=\tfrac12\mathrm t\log(P^*P+sI),\qquad s>0.
\]
At the same single inclusion with parameter \(a_0\), uniformly for all coefficients and \(s\),
\[
        J_s(P(U_i))\ \le\ J_s(P(U_*))+2m A (\log 2)\, C'_r/a_0 .       \tag{3}
\]
In particular the rank after specialization is at most that for \(U_*\).
At equal ranks (3) also holds for the logarithmic integrals omitting zero, allowing \(-\infty\).

The one-sided order \(1/a_0\) in (3) is optimal.
Even for torsion-free markings and scalar-sized Laurent expressions with matrix coefficients, a reverse bound independent of those coefficients and their matrix dimension fails at equal full ranks.

## Argument

### Projecting the long relations

Set \(c_r=1/(\sqrt r (4r)^{r+1})\).
For \(j=0,\ldots,r+1\) take the spans of the vectors of either lattice of Euclidean length at most \(R/(\sqrt r(4r)^j)\).
The two lists agree at each cutoff.
At two consecutive cutoffs the spans agree, by dimension.
Write the smaller cutoff as \(a\ge c_r R\), so the larger one is \(4ra\).
Let \(E\) be this common span and choose a basis for it of common lattice vectors of length at most \(a\).

For any vector in either lattice subtract integral combinations of the basis to move its \(E\)-projection to norm at most \(ra/2\), by rounding coordinates.
If its perpendicular component has norm less than \(a\), the reduced vector has norm less than \(4ra\), hence belongs to both lattices and to \(E\).
This gives (2) with \(L_*=L_i\cap E\) independent of \(i\).
If \(L_i\) is saturated in \(\mathbb Z^r\), so is its intersection with \(E\), giving the torsion assertion.

### Short directions in the dual lattice

Fix one inclusion from the statement and put \(\Lambda=\operatorname{proj}_{E^\perp}L_i\).
This is a lattice in its span, with rational coordinates since the projection is rational.
Each nonzero vector has norm at least \(a_0\).
There is a basis with dual vectors \(v_1,\ldots,v_b\) in its span satisfying
\[
                            \sum_{l=1}^b\|v_l\|_2\le C'_r/a_0 .       \tag{4}
\]
Here the dual uses the Euclidean inner product and \(b\le r\).
For a proof induct on the dimension, with empty list at zero.
Choose a shortest nonzero vector \(w\) of length \(d\).
It generates the entire intersection of the lattice with its real line.
The projection perpendicular to \(w\) has minimum nonzero length at least \(\sqrt3 d/2\), since a lift can be adjusted along \(w\) to have parallel part of length at most \(d/2\).
Use the basis obtained there by induction and lift its members with parallel coefficients \(\alpha_j\) in \([-1/2,1/2]\) times \(w\).
Together with \(w\) these form a basis.
The previous dual vectors \(v'_j\) still serve, with the additional dual \(w/d^2-\sum_j\alpha_j v'_j\).
This proves (4), for example with \(C'_r=3^r\) by induction.
The dual vectors are rational.

Lift the chosen basis of \(\Lambda\) to \(\lambda_l\in L_i\).
Thus \(\lambda_l\cdot v_j=\mathbf1_{l=j}\) and \(L_i\) is generated by \(L_*\) and the \(\lambda_l\).
Each \(v_l\) modulo \(\mathbb Z^r\) lies in \(H_{L_i}\), and every real multiple lies in \(H_{L_*}\).
For \(y\in H_{L_*}\) let \(t_l(y)\in[0,1)\) represent \(\lambda_l\cdot y\) modulo one.
Then
\[
              y^\circ=y-\sum_l t_l(y)v_l\in H_{L_i}.
\]
For \(y\) Haar on \(H_{L_*}\), this \(y^\circ\) is Haar on \(H_{L_i}\) and the \(t_l(y)\) are independent uniform on \([0,1)\), independent of \(y^\circ\).
Indeed adding arbitrary real multiples of the \(v_l\) shows that the coordinates modulo one have joint Haar law.
Adding an element of \(H_{L_i}\) fixes the coordinates and translates \(y^\circ\), proving the independence by averaging such translations.

### A simultaneous realization

Choose integers \(q_l\ge1\) clearing the denominators of \(v_l\).
On \(q\) coordinates let \(S_q(t)\) send each basis vector to the next cyclically, with multiplier \(e(t)\) at the wrap and one elsewhere.
Its eigenvalues are \(e((j+t)/q)\) for \(0\le j<q\).
The difference \(S_q(t)^d-S_q(0)^d\) has ordinary rank at most \(|d|\) by telescoping, also for negative powers by inversion.

Use one separate matrix tensor position for each \(v_l\) from each inclusion and normalized matrix traces.
Start with Haar \(y\) in \(H_{L_*}\).
In coordinate \(k\) let \(U_{*,k}\) be \(e(y_k)\) times the product of the shifts \(S_{q_l}(0)^{q_l v_{l,k}}\) over **all** the positions.
This tuple has the desired law because joint diagonalization adds to \(y\) a sum of integral multiples of the \(v_l\), hence translates within \(H_{L_*}\).

To define \(U_i\), diagonalize just the positions from the other inclusion.
Absorb their eigenvalues into \(y\), giving a translated point \(y'\) still Haar for each fixed choice of their indices.
On this block use \(e(y'_k)\) times the product over the positions of inclusion \(i\) of
\[
                       S_{q_l}(-t_l(y'))^{q_l v_{l,k}} .
\]
This construction is measurable and uses commuting unitaries within each tuple.
The joint eigenvalue parameters are \((y')^\circ+\sum_l j_l v_l\) for the corresponding indices in the remaining positions.
Thus \(U_i\) has the prescribed law.
The normalized rank of each coordinate difference from \(U_*\) is at most \(\sum_l |v_{l,k}|\) for the positions in that inclusion, by telescoping the product on each block.
This gives the asserted bounds by (4), including the case of one inclusion alone.

For finite \(D>1\) take \(R=D-1\) in (2) and use the triangle inequality for rank.
For \(D=1\) the upper bound follows from rank at most one, and identical laws allow identical realizations.
For the lower bound choose \(a\) attaining \(D\).
One tuple has \(U^a=I\) and on the other the spectral mass of one for \(U^a\) is at most \(1/2\).
Indeed the latter is the law of a nonidentity group element, uniform on a finite cyclic subgroup of order at least two or Haar on the circle, by the character moments.
In a torsion-free group this mass is zero.
Telescoping the word of length \(D\) proves the lower bounds.

### Averaging the boundary phase

For the single inclusion start with \(y\) Haar in \(H_{L_i}\) and add \(t_l v_l\) successively with independent \(t_l\) uniform on \([0,1)\).
The resulting law is Haar in \(H_{L_*}\) by the decomposition above.
Before each addition the current law is invariant under translation by \(v_l\).
Thus the integral before this step can be computed by first averaging over the \(q_l\) integer translates \(jv_l\), \(0\le j<q_l\).
The integral after it is computed by averaging over \((j+t_l)v_l\) with the same \(j\) and a uniform \(t_l\).

For each starting point the two averages are the root and circle averages in a variable \(z\) replacing the \(k\)-th phase by \(e(y_k)z^{q_l v_{l,k}}\).
Here \(y\) denotes the current point.
The Laurent exponents in \(z\) are in \([-q_l A\|v_l\|_2,q_l A\|v_l\|_2]\).
By [C468 (6)](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) the root average of \(J_s\) exceeds its circle average by at most
\[
                            2m A\|v_l\|_2\log 2 .
\]
Indeed factor out \(s\) and use the opposite Gram to write the nonconstant part as \(\tfrac12\mathrm t\log(I+YY^*)\) with \(Y=P/\sqrt s\).
Removing the minimum exponent in each row preserves this value on the circle, and the sum of the resulting row degrees is at most \(2mq_l A\|v_l\|_2\).
The calculation of C468 uses only a finite trace on the rows, here one per row, and bounded rectangular coefficients.
Summation proves (3).
The limit after dividing by \(\tfrac12\log s\) as \(s\downarrow0\) gives the kernel comparison by bounded convergence.
At equal kernels in trace, subtract the common term first and use decreasing convergence on the positive spectrum.

For sharpness take \(r=2,\ L_*=0,\ L_i=\mathbb Z(N,-1)\), so \(a_0=\sqrt{N^2+1}\).
In the coefficient algebra \(M_N(\mathbb C)\) with normalized trace let \(T_N(b)\) be the cyclic shift with wrap coefficient \(b\).
For \(P(z,w)=z I-T_N(cw)\), \(0<|c|\le1,\ c\ne1\), the ordinary determinant is \(z^N-cw\).
With independent unit phases the logarithmic integral is zero by the circle mean of the scalar logarithm.
After \(w=z^N\) it is \(\log|1-c|/N\).
Both have full rank.
Taking \(c=-1\) gives the stated order, while \(c\uparrow1\) on the real axis gives arbitrarily large losses at each fixed \(N\).
These examples also apply to any proposed bounds uniform in \(s\) by taking \(s\downarrow0\).

## Current assessment

[Selected decision](#decision-reviewed-rank-coupling)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T00:30 |
| status | open |
| reason | The lattice bounds, joint realization, phase averages and dimension-dependent examples await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided rank distance in (1), the common lattice, simultaneous couplings and the one-sided logarithmic comparison (3) with sharpness and failure of a reverse estimate. |
| argument | [Argument](#argument) | Choose a gap between successive spans of short relations, dualize after projection, couple cyclic matrices by modifying only the wrap and average the same phases for the logarithmic comparison. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Local inequality (6) for the regularized logarithm of rectangular polynomial matrices, including the circle mean calculation. |
| support | [C1514](Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Earlier use of rank cost at a cyclic boundary for a one-variable polynomial. |

### Decision reviewed-rank-coupling

| Field | Value |
| --- | --- |
| date | 2026-12-25T00:32 |
| status | proved |
| reason | I accept the proof. The dimension gap controls both projected lattices at once, the cyclic twists modify only a bounded proportion of each matrix and the root comparison has the required sign. The examples distinguish the two directions of the logarithmic estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided rank distance in (1), the common lattice, simultaneous couplings and the one-sided logarithmic comparison (3) with sharpness and failure of a reverse estimate. |
| argument | [Argument](#argument) | Choose a gap between successive spans of short relations, dualize after projection, couple cyclic matrices by modifying only the wrap and average the same phases for the logarithmic comparison. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Local inequality (6) for the regularized logarithm of rectangular polynomial matrices, including the circle mean calculation. |
| support | [C1514](Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Earlier use of rank cost at a cyclic boundary for a one-variable polynomial. |
| review | [R1774](../audits/reviews/Yin_R_A1774_v1.md#finding) | Independent review of the entire comparison, both couplings, lattice constants, analytic inputs at use, sharpness and failure of the reverse bound. |
