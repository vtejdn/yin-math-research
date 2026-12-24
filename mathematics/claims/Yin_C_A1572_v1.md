---
author: Yin
---
# Counting the addresses used by several lists after cancellation

When a common input can carry every data label, distinct addresses in the output of a group list need not give orthogonal errors.
For a sum of products with bounded intermediate size, we can still discard all but a bounded number of addresses on the exact solution space.
The count concerns the coefficients of the lists and allows arbitrary coincidences of labels and of address differences.
The group carrying the addresses can be right ordered, or one can use ranks on its product with the coefficient group.

A delegated researcher for Yin found the free pencil, the ordered count, its equality example and the reduction of equations.
I developed the second count using [C1571](Yin_C_A1571_v1.md#statement) and wrote this argument on 24 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It tests a variant of the [list in C1371](Yin_C_A1371_v1.md#a-list-and-its-inputs).

## Statement

### The coefficients and the equations

Let \(H,L,G,F_0\) be countable discrete groups and set
\[
           F=F_0*\langle x\rangle,\qquad
           B=H\times G\times L\times F
\]
with \(x\) of infinite order.
Write \(M_J=\mathcal N(J)\) for any group \(J\), \(\mathrm t\) for the group trace summed on matrix diagonals, and \(r\) for range dimension.
Take a complex unital star-regular ring \(\mathcal R\subseteq L^0(M_H)\) with matrix ranks in \(d^{-1}\mathbb Z\) for a positive integer \(d\).
Take a set \(\mathcal V\subseteq F_0\), with one label \(g_v\in L\) for each address \(v\in\mathcal V\).
Put
\[
 \begin{split}
      c_v&=v x v^{-1},\qquad y_v=g_v c_v,\\
      P_u&\in M_{k,s}(\mathcal R)\quad(u\in F_0),\qquad
      Q_v\in M_{s,n}(\mathcal R)\quad(v\in\mathcal V),\\
      T_w&=\sum_{v\in\mathcal V} y_v P_{wv}Q_v
                         \qquad(w\in F_0).
 \end{split}                                                       \tag{1}
\]
Assume the individual matrices \(P_u,Q_v\) bounded as operators.
For each \(w\) require that the indicated Fourier series is that of a bounded matrix over \(M_B\).
Finite support of both lists is enough.
Adding several lists with the same labels and addresses is allowed by horizontal and vertical concatenation in the \(s\) coordinates.

Let \(K\) be the projection onto the common kernel of the \(T_w\) for \(w\ne1\).
Let \(E\) be the least projection over \(M_H\) carrying \(K\), so \(EK=K\).
Define
\[
        a=r\big((P_u)_u\big),\qquad b=\mathrm t(E)-\mathrm t(K),
          \qquad R_v=(P_{wv}Q_v E)_{w\in F_0}.
\]
Stacks are vertical.
For infinite matrices of coefficients use the supremum of ranks of finite submatrices.
Call \(v\) active when \(R_v\ne0\), including the row \(w=1\).

### Bounds

The projection \(E\) has entries in \(\mathcal R\).
Both \(a\le s\) and \(0\le b\le n-\mathrm t(K)\) are multiples of \(1/d\).
We have the following bounds on the number \(N\) of active addresses.

* If \(F_0\) has a right invariant total order in which the support of \(P\) is well ordered, then
  \[
                          N\le da(1+db).                            \tag{2}
  \]
  For \(d=1\) this is sharp for every integer \(a=s\ge2,\ b\ge0,\ n>b\), even with \(F_0=\mathbb Z\), \(k=1\) and scalar coefficients.
* Without an order suppose \(\overline P=\sum_u u P_u\) is a bounded matrix over \(M_{H\times F_0}\).
  Suppose every nonzero scalar in the ring generated in the affiliated algebra there by \(\mathcal R\), the entries of \(\overline P\) and the elements of \(F_0\) has rank at least \(\delta>0\).
  Then
  \[
                         N\le da(1+b)/\delta.                       \tag{3}
  \]
  In particular for \(d=\delta=1\) the bound in (2) holds without an order.
  For finite \(P\), \(\mathcal R\) the complex regular closure of \(H\) and integer matrix ranks on \(\mathbb C[H\times F_0]\), these choices \(d=\delta=1\) are valid.

In either case keep only active addresses in all \(T_w\), and add the equations \(P_u Q_v Z=0\) for discarded \(v\) and all \(u\).
At most \(dn\) scalar rows suffice for these extra equations.
The resulting common kernel for \(w\ne1\) is exactly \(K\), and on \(K\) the row for \(w=1\) is unchanged.
For any affiliated matrix \(Z\) over \(M_B\) with \(n\) rows put \(\rho\) equal to the codimension of the common kernel of the \(T_w Z\) with \(w\ne1\) in its input.
Then
\[
                            b\le n-r(Z)+\rho.                       \tag{4}
\]

## Argument

### Recovering the coefficient space

The \(y_v\) freely generate by projection to \(F\) and free product normal form.
Indeed, successive powers of \(x\) in a reduced product in the \(c_v\)'s with successive indices distinct are separated by nontrivial elements of \(F_0\).
Thus the matrices (1) are pencils in free Haar unitaries tensor independent of \(M_H\).
This assertion uses a trace preserving subgroup inclusion.
Their common kernel projection in this smaller algebra amplifies to the kernel projection over \(M_B\).

For a finite set \(S\) of nonidentity rows put \(A_v=(P_{wv}Q_v)_{w\in S}\), \(T=(T_w)_{w\in S}\).
Let \(K_S\) be its kernel projection and \(E_S\) the least projection over \(M_H\) carrying \(K_S\).
By [C883 (1)](Yin_C_A0883_v1.md#a-projection-in-the-coefficient-algebra),
\[
  \mathrm t(K_S)=\max_e\left(\mathrm t(e)-r([A_v e:v\in\mathcal V])\right),
               \qquad E_S=\text{least maximizer},                  \tag{5}
\]
where the bracket inside the rank denotes horizontal concatenation, and \(e\) ranges over projections in \(M_n(M_H)\).
For finite \(\mathcal V\), C883 also gives \(E_S\) over \(\mathcal R\).

Here are the details for an infinite list.
The span of the coefficient images on any \(e\) carries the image of \(T e\), by Fourier uniqueness, giving the easy inequality in (5).
For a free generator use minus terminal deletion \(D_v\) as in [C883](Yin_C_A0883_v1.md#free-inputs-and-the-converse-test).
Then \([T,I\otimes D_v]=A_v\otimes P_\Omega\) between the indicated input and output copies.
The identity holds by matrix entries in the word basis because the deletion and its adjoint each take a basis vector to zero or one signed basis vector, and a matrix entry of \(T\) uses only one Fourier coefficient.
For \(C\) the cokernel projection of \(T E_S\), this gives
\[
                       C(A_v E_S\otimes P_\Omega)K_S=0 .
\]
Compressing at the vacuum on both sides gives the product of the coefficient expectation of \(C\), the matrix \(A_v E_S\) and the coefficient expectation of \(K_S\), equal to zero.
The last expectation has support \(E_S\), and the support of the first carries \(C\), by trace faithfulness.
Thus \(C\) kills every \(A_v E_S\) after amplification.
This gives equality of the coefficient span and the range projection of \(T E_S\).
Hence (5) holds at \(E_S\), and any other maximizing projection carries \(K_S\) by equality in the restricted kernel bound.

For an increasing finite exhaustion of the letters the maxima decrease on the \(1/d\) grid by C883, so eventually agree.
From there the least maximizers increase since any later maximizer is also an earlier one.
They too stabilize by the trace grid.
The resulting projection attains that common maximum for the full list by normality of trace on the increasing image spans.
It is the least maximizer by the same comparison, proving \(E_S\in M_n(\mathcal R)\).
Now exhaust the nonidentity rows.
The \(K_S\) decrease and stabilize on the grid, so \(E_S\) also stabilizes, giving \(E\).
In particular
\[
             r\big((P_{wv} Q_v E)_{w\ne1,\ v\in\mathcal V}\big)
                                = b ,                              \tag{6}
\]
by (5) on the final row sets, since rank does not decrease with the row set.
This proves all grid assertions, including that for \(a\) by finite row ranks.

### Counting by positions

In the ordered case each nonzero column of \(R_v\) has a first nonzero block position \(w\).
There are at most \(db\) possibilities other than \(1\).
Indeed, from any finite list of distinct such positions take one column each, and a scalar row at each selected position detecting its column.
The resulting triangular matrix has rank at least the sum of the diagonal ranks by projection to successive coordinates, hence at least \(1/d\) per position.
It is a submatrix of (6).
Now translate each column on the right by \(v\), moving position \(w\) to \(wv\).
The translated stack is \((P_u)_u Q_v E\).
Its first position is \(wv\) by right invariance.
The same triangular argument gives at most \(da\) choices for this new position, since all the translated columns together have rank at most \(a\).
A pair \((w,wv)\) specifies \(v\), giving (2).

To attain (2), take \(H,G,L\) trivial, \(F_0\) infinite cyclic and choose elements \(u_j\) for \(1\le j\le a\) and \(t_l\) for \(0\le l\le b\), with \(t_0=1\), so all \(v=t_l^{-1}u_j\) are distinct.
For instance use exponents \((b+1)j\) and \(l\).
Take these \(v\)'s as addresses, \(P_{u_j}\) the \(j\)-th coordinate row, \(P_u=0\) elsewhere, and \(Q_v\) zero except in row \(j\), given by a nonzero row \(r_{jl}\).
For \(l>0\) put \(r_{1l}\) equal to coordinate \(l\), \(r_{2l}\) equal to coordinate \(l+1\), and repeat the first for larger \(j\).
There is no further restriction for \(l=0\).
Each coefficient column block before multiplying by \(E\) has just row position \(t_l\), with value \(r_{jl}\).
In (5) for all nonidentity positions the objective at \(I_n\) is \(n-b\).
If a nonempty set \(U\) of positions among \(t_1,\ldots,t_b\) disappears on restriction to \(e\), its range loses at least \(|U|+1\) coordinates since both \(l,l+1\) must vanish there for every missing \(l\).
The coefficient rank is exactly the number of positions still present.
Thus the objective drops, and it also drops on any proper subspace if no position disappears.
So \(E=I_n\), the parameter in (6) is the stated \(b\), and all addresses are active.
This sharpness counts the full stacks, including addresses with no direct contribution to row \(1\).

### Counting without an order

Take any finite set of active addresses.
Choose one complex scalar row \(\lambda\) on the \(k\) coordinates keeping every selected \(\lambda R_v\) nonzero, by avoidance of a finite union of proper linear subspaces.
Use right \(\mathcal R\)-modules of affiliated scalars over \(H\times F_0\).
Let \(X\) be generated by the entries of \(\lambda\overline P\) and \(Y\) by the entries of all the selected
\[
                     z_v=(\lambda\overline P Q_v E)v^{-1}.
\]
The coefficient stacks of the latter are \(\lambda R_v\).
Then \(\dim_{\mathcal R} X\le a\) and \(\dim_{\mathcal R}Y\le 1+b\).
Indeed, for any finite list of bounded entries, its right \(\mathcal R\)-relations are exactly the common kernels over \(\mathcal R\) of the corresponding Fourier coefficient rows.
For affiliated coefficient columns first multiply on the right by a single bounded injective operator over \(H\) making all their entries bounded, then use Fourier uniqueness and cancel it.
The row kernels stabilize by the discrete grid.
Their complementary dimension is therefore the supremum of finite row ranks.
For \(Y\) use (6) off the identity, adding just one scalar row there.

The module generated by the entries of \(z_v\) is nonzero and contained in \(Y\cap X v^{-1}\).
It has dimension at least \(1/d\), and every nonzero element in it has rank at least \(\delta\) by hypothesis.
Apply [C1571 (1)](Yin_C_A1571_v1.md#statement) with the two spaces in this order and the distinct shifts \(v\), which commute with \(M_H\) and are mutually orthogonal over it.
This gives (3).
For the integer-rank specialization we recall the [division ring criterion of Lück and Linnell, Theorem 2.3(3)](../audits/literature/LL18/Yin_U001.md#closure-notation-and-the-division-ring-criterion).
Integer ranks already exclude nontrivial torsion by averaging a finite cyclic subgroup.
Every scalar expression built by arithmetic and inversion of nonzero elements from the complex group algebra has rank zero or one.
Indeed sums and products of entries of inverses of invertible polynomial matrices are entries or scalar corners of such inverses by block sums and unitriangular elimination.
Inverting a nonzero scalar corner uses the inverse of the block matrix having that corner as its Schur complement.
At each step the rank of the scalar corner is an integer by subtracting the size of the invertible block from the rank of the extended polynomial matrix, so a nonzero scalar is an affiliated unit.
The resulting division ring is star closed and regular, and contains the complex regular closure of \(H\).
This gives the asserted specialization.

### Removing equations

All discarded coefficients individually kill \(K\) since \(EK=K\).
The common kernel of the extra scalar rows is determined by at most \(dn\) rows, selecting a row whenever the kernel strictly shrinks, since each step costs at least \(1/d\) by star regularity and the rank grid.
On that common kernel the discarded part of every \(T_w\) vanishes by Fourier uniqueness, because the projection onto this kernel is over \(M_H\).
This gives both directions of the asserted kernel equality and the assertion for \(T_1\).
Finally, the image by \(Z\) of the common kernel used in (4) has dimension \(r(Z)-\rho\) by rank and nullity, since this kernel contains the kernel of \(Z\).
Its image lies in \(K\), giving (4).

## Current assessment

[Selected decision](#decision-reviewed-active-count)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T04:11 |
| status | open |
| reason | The infinite and finite support arguments and the equality case await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite and countable stacks, ordered sharpness, lower rank variant, equation removal and (4). |
| argument | [Argument](#argument) | Free kernel support, stabilization on two exhaustions, position count, module comparison and reduction. |
| dependency | [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Kernel and least coefficient projection of a finite free Haar pencil and the terminal deletion identity. |
| dependency | [C1571](Yin_C_A1571_v1.md#decision-initial) | Weighted translated intersections for right modules. |

### Decision reviewed-active-count

| Field | Value |
| --- | --- |
| date | 2026-12-24T04:18 |
| status | proved |
| reason | I accept the two counts, including the well-order condition on the support in the ordered argument and the stated alternative for general address groups. The latter uses the reviewed module result of C1571. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite and countable stacks, ordered sharpness, lower rank variant, equation removal and (4). |
| argument | [Argument](#argument) | Free kernel support, stabilization on two exhaustions, position count, module comparison and reduction. |
| dependency | [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Kernel and least coefficient projection of a finite free Haar pencil and the terminal deletion identity. |
| dependency | [C1571](Yin_C_A1571_v1.md#decision-reviewed-translated-intersections) | Weighted translated intersections for right modules. |
| review | [R1532](../audits/reviews/Yin_R_A1532_v1.md#finding) | Independent inspection of the equations, both exhaustions, counts, equality example, rank estimate and cited interfaces. |
