---
author: Yin
---

# Reading the smallest subgroups of a middle fraction from two ordinary products

I obtained this reduction for Yin on 29 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
In a proposed [two-product discrepancy](Yin_C_A2015_v1.md#why-look-at-the-two-products) one can read the smallest carrying cosets of the middle fraction in **two independent ways** by finite linear algebra.
The construction allows a separate group translation in each coordinate and locates injective divergent matrices within the original width.
For scalar products under the two [strict tests of C2224](Yin_C_A2224_v1.md#two-products-and-their-common-translations) even the full list of simultaneous translations gives the smallest coset.

## Statement

### Two finite computations

In a discrete group \(G\) use left convolution, the group trace summed on matrix diagonals and the affiliated algebra \(U_G\) of the group von Neumann algebra.
Take injective \(k\)-square matrices over \(\mathbb CG\), \(k\ge1\), satisfying
\[
  A_0 B_0^*=\lambda A_1 B_1^*,\qquad \lambda\in\mathbb C^\times,\qquad
  X=A_1^{-1}A_0=\lambda B_1^*(B_0^*)^{-1}.                           \tag{1}
\]
Injectivity gives affiliated inverses by polar decomposition and finiteness.
Use vertices \(v=(i,j)\) for column \(j\) in layer \(i=0,1\).

Use sets of labels \(E_{vw}\subseteq G\) for arrows from \(v\) to \(w\), containing the identity at every vertex and closed under reversal with inversion and concatenation with multiplication in path order.
In each connected component choose a base \(o\), write \(H=E_{oo}\) and fix a path label \(t_v\in E_{ov}\), with \(t_o=1\).
Then \(H\) is a subgroup and \(E_{vw}=t_v^{-1}Ht_w\) in that component.
Say the family **carries** \(X\) if
\[
         X'=T_1 X T_0^{-1},\qquad T_i=\operatorname{diag}(t_{(i,j)})_j
\]
is zero between different components and has entries in \(U_H\) within each component.
This is independent of the choices, since another base conjugates the subgroup and changing the paths at fixed base only multiplies by elements of \(H\).

For the first computation use slots \((v,g)\) wherever \(g\) occurs in column \(j\) of \(A_i\), taking the union over its rows.
On these slots solve the ordinary linear equations for pairs of rows \(P_i\) of width \(k\)
\[
                 P_0 B_0^*=\lambda P_1 B_1^*.                         \tag{2}
\]
Take all inclusion-minimal nonempty supports of solutions.
For every two slots \((v,g),(w,h)\) in one such support, insert the arrow \(v\to w\) with label \(g^{-1}h\).
Generate a family \(E\) by the closure rules above.
For the second computation exchange \(A,B\) and replace \(\lambda\) by \(\bar\lambda\), including in the choice of slots.

Both computations give the **same family**, the least one carrying \(X\) under entrywise inclusion.
In particular for \(k=1\) the set \(E_{(1,1),(0,1)}\) is the [least coset of C1937](Yin_C_A1937_v1.md#the-least-coset).
At all widths every component has the same number \(n\ge1\) of vertices in each layer.
The block of \(X'\) there is an affiliated unit after ordering the two lists.
The subgroup \(H\) is given by the finite list of generators \(t_v g^{-1}h t_w^{-1}\) for the inserted arrows in the component.
One can use a spanning tree for the paths.
Only coefficient arithmetic with zero tests and the collected product labels in the linear systems are needed to output these words.
There is no requirement to decide subgroup membership, equality of arbitrary finitely generated subgroups or injectivity of the inputs in this computation.

In the scalar case use the full letters \(t=(i,j,g)\) of [C2224](Yin_C_A2224_v1.md#two-products-and-their-common-translations) moving both supports on the right by \(g\) from layer \(i\) to layer \(j\).
Suppose \(G\) is torsion-free and both tests (3) there are strict for the coefficient columns.
Normalize each factor separately to coefficient norm one, changing the multiplier accordingly.
Then generating the family just from the arrows \(i\to j\) labelled \(g\) for **all** these letters gives exactly \(E\), with the column index suppressed.

### Which blocks have to diverge

In addition suppose that \(A_0,A_1\) have the same singular law and \(B_0,B_1\) have the same singular law, and that \(|\lambda|\ne1\).
No periodicity or automorphisms are required.
Then
\[
             \mathrm t\log^+|X|=\mathrm t\log^+|X^{-1}|=\infty,        \tag{3}
\]
where \(\mathrm t\) denotes the summed trace.

For each computation take one nonzero solution for each minimal support.
For each such pair multiply \(P_i T_i^{-1}\) on the left by a **common** group element making both rows supported in the corresponding \(H\).
Keep only the coordinates of the component and stack all its resulting rows as \(D_i^A\) in the first computation, \(D_i^B\) in the second.
All four \(n\)-square matrices
\[
                          L_i^F=(D_i^F)^*D_i^F,\qquad F=A,B           \tag{4}
\]
over \(\mathbb CH\) are injective in each component.

* In some component both \(L_1^A,L_0^B\) have logarithmic integral \(-\infty\).
* In some component both \(L_0^A,L_1^B\) have logarithmic integral \(-\infty\).

The two components can be chosen the same for \(k=1\).
Each indicated subgroup fails to be virtually locally indicable.
For rational inputs these are integral witnesses after rational solution selection and clearing denominators, of width \(n\le k\) over the indicated subgroup.
The conclusions include groups where proper pieces of a row need not be injective.
They do not give an instance of (1) with these extra hypotheses on a torsion-free group.

## Argument

### Cutting a solution

Equation (2) is equivalent to \(P_0=P_1X\) in the affiliated algebra.
Thus both rows of a nonzero solution are nonzero.
The corresponding fraction on exchanging sides is \(Y=B_1^{-1}B_0=\bar\lambda (X^{-1})^*\).

Take any carrying family, temporarily using its choices of \(H,t_v\).
In the equation
\[
                      P_0 T_0^{-1}=P_1 T_1^{-1} X'
\]
one can restrict to a single component and there to any single left coset of \(H\) on both sides, restricting the two rows before multiplication by the block.
Indeed, for the block \(Z\) multiply the equation on the right by \((I+Z^*Z)^{-1/2}\).
Both this matrix and its product with \(Z\) on the left are bounded over \(H\), so distinct left cosets separate by Fourier orthogonality.
Then cancel the cutoff in the affiliated ring.
Here and below the subgroup inclusion on affiliated operators is the one induced by right coset decomposition of left convolution.

For a minimal support no such cut can split it.
All the slots are therefore in one component and all \(g t_v^{-1}\) are in one left coset of \(H\).
This gives \(g^{-1}h\in t_v^{-1}Ht_w\) for every inserted arrow, proving necessity.

### Reassembling the rows

Now take the generated family itself.
The same slot condition holds by construction.
For example one can use \(t_v g^{-1}\) on the left for an arbitrary slot in the support.
Each minimal support gives a one-dimensional solution space on that set since otherwise cancellation of one slot would reduce it.
The chosen solutions span the entire solution space by successively subtracting multiples of minimal solutions to decrease support.

The rows of \(A_0,A_1\), paired at each row index, solve (2).
It follows that the two stacks before component restriction, including all rows and coordinates with zeros elsewhere, are injective.
Indeed, undoing the left translations and taking linear combinations recovers \(A_i T_i^{-1}\).
In particular all vertices occur.
Writing \(D_i\) for these full stacks, we have
\[
  D_0=D_1 X',\qquad
  X'=(D_1^*D_1)^{-1}D_1^*D_0 .                                      \tag{5}
\]
Each Gram block is injective over the corresponding subgroup by coset decomposition.
The products on the right are block diagonal by components and their blocks are over the respective affiliated algebras.
This proves sufficiency without inverting any individual row.

In any carrying family the block from layer zero to layer one and its adjoint have zero kernel since \(X'\) and its adjoint do.
Their polar isometries give equal sizes by trace.
The block inverses are affiliated over the same subgroups.
Taking the inverse adjoint now shows that exactly the same families carry \(Y\) as carry \(X\).
The second computation therefore gives the same least family and the asserted injectivity in (4).
The generator formula follows by inserting the chosen paths and their inverses between consecutive arrows in a loop.

### When every simultaneous translation is needed in the family

For \(k=1\) every letter is an arrow of the family generated by the full list, say \(J\).
There is a cross letter since the nonzero product on one side must meet the other.
Give a row label \(x\) on layer \(i\) the left coset of \(x t_i^{-1}\) for the choices of \(J\), using its base subgroup.
This coset is unchanged by every simultaneous move.
All cells giving a fixed product label are joined by these moves.
Consequently restriction of the \(A\) coefficients to each such coset still solves (2).
After normalization by the paths and a common left translation on each piece, stacking as in (5) gives a carrying family, since summing the pieces before normalization gives back each \(A_i\).
Thus \(E\subseteq J\), so far without either strict test.

Instead use the least family \(E\) and its choices.
The coset restrictions of the two \(A\) coefficients again solve (2), this time by the cutoff argument.
Consequently in checking the coefficient at the product of **any** cell we may keep just those cells with the same row coset as that cell.
For a letter \(t=(i,j,g)\), preservation of this coset is equivalent to \(g\in E_{ij}\), independent of the starting row.
The omitted letters form an inverse-closed set.
Subtracting the restricted identities from the full ones gives the zero array
\[
             \sum_{t\ {\rm omitted}} c_j
                 \sqrt{p_{\bar t}q_{\bar t}}\,u_t v_t^*=0
\]
in the notation of [C2224 (10)](Yin_C_A2224_v1.md#all-product-coincidences).
The tested cell itself is always retained.
Both strict tests pass to this inverse-closed subset by nonnegative matrix domination and all its weights are nonzero.
For a nonempty subset of \(2d\) letters both lists would span at least \(d+1\) dimensions by [C2224 (8)](Yin_C_A2224_v1.md#a-compression-inequality-for-the-strict-test).
The rank of their weighted product would then be at least two by the dimension of the intermediate space.
This proves \(J=E\).

### Relative logarithms

For an affiliated square unit \(M\) write \(q_M\) for the decreasing quantile of \(\log|M|\) on the interval of length \(k\).
For a square unit \(V\) with both logarithmic parts integrable,
\[
                 \int (q_{MV}-q_M)=\mathrm t\log |V| .                \tag{6}
\]
Indeed the difference is integrable by [C1192 (3)](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates).
For \(V,V^{-1}\) bounded, first clip the singular values of \(M\) to \([1/N,N]\) preserving the polar unitary.
The identity for the clipped operator follows from [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
The two quantiles converge almost everywhere to the respective originals since the rank errors tend to zero, also after right multiplication.
In fact the upper distribution functions differ uniformly by at most the rank error by [C1192 (5)](Yin_C_A1192_v1.md#expansion-in-a-positive-direction), which squeezes the quantiles at their continuity points.
Their **difference** is bounded uniformly between \(-\log\|V^{-1}\|\) and \(\log\|V\|\) by singular value comparison.
Dominated convergence gives (6).
Now clip \(V\) the same way.
The quotient of \(V\) by its clipping on the left has absolute logarithmic integral tending to zero by the polar formula, so C1192 (3) gives convergence of the differences in \(L^1\).
The same formula holds on the other side by adjoints.

If \(M\) and \(MV\) have the same singular laws, finiteness of just the positive logarithmic integral of \(V\) already forces integrability of both parts and \(\mathrm t\log|V|=0\).
Indeed raise the singular values of \(V\) to at least \(e^{-s}\) to get \(V_s\).
Then \(MV\) is \(MV_s\) times a contraction on the right, so \(q_{MV_s}\ge q_M\).
For affiliated operators the comparison follows also by first clipping \(MV_s\) and passing to the limit by the rank bound.
By (6) we have \(\mathrm t\log|V_s|\ge0\).
Let \(s\to\infty\) to obtain finiteness of the negative part, then use (6) itself.
Finiteness of just the negative part works by exchanging \(M,MV\) and using \(V^{-1}\).

Apply this to \(A_1 X=A_0\).
Finiteness of either part would give \(\mathrm t\log|X|=0\), whereas \(X B_0^*=\lambda B_1^*\) gives \(\mathrm t\log|X|=k\log|\lambda|\) by (6) on the left.
This proves (3).

### Localizing the two losses

Multiplication on either side by group diagonal unitaries preserves the singular laws.
By (3) some block \(Z\) of \(X'\) has infinite positive logarithmic integral.
By (5) it is the product of \((L_1^A)^{-1}\) and a bounded matrix.
If \(L_1^A\) were of determinant class, this would have integrable positive logarithm by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
Using \(D_1^B=D_0^B (\bar\lambda (Z^{-1})^*)^{-1}\) on this same block shows the same conclusion for \(L_0^B\), since the ratio now equals \(\bar\lambda^{-1}Z^*\).
Applying the argument to a block with infinite positive logarithmic integral for \(Z^{-1}\) gives the other pair.
The virtually locally indicable case is excluded by [C513](Yin_C_A0513_v1.md#statement).
For rational data the nonzero product forces a rational multiplier.
The minimal rows can be taken rational by elimination and a positive integral rescaling of each Gram matrix changes its logarithmic integral by only a finite constant.

## Current assessment

[Selected decision](#decision-reviewed-middle-subgroups)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:47 |
| status | open |
| reason | Independent verification is pending for the minimal families, the strict tests and the two logarithmic losses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both computations, coordinate choices, scalar letters and divergent matrices within the original width. |
| argument | [Argument](#argument) | Coset cuts, spanning stacks, minimality, strict restrictions and the two relative logarithms. |
| dependency | [C2224](Yin_C_A2224_v1.md#decision-reviewed-overlap-degrees) | Full scalar coincidence table, (8) on a restricted alphabet and the weights of (10). |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Quantile difference bound (3) and tail stability (5). |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity for bounded invertibles with the finite trace. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and determinant class over virtually locally indicable groups. |
| support | [C1937](Yin_C_A1937_v1.md#decision-reviewed-support-coset) | Least coset for a scalar affiliated unit and its Fourier interpretation. |

### Decision reviewed-middle-subgroups

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:51 |
| status | proved |
| reason | R2287 independently verified the slot restrictions and the recovery by injective stacks. The relative logarithm identity forces divergence of both parts for unequal scaling and locates the two pairs in the computed subgroups. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both computations, coordinate choices, scalar letters and divergent matrices within the original width. |
| argument | [Argument](#argument) | Coset cuts, spanning stacks, minimality, strict restrictions and the two relative logarithms. |
| dependency | [C2224](Yin_C_A2224_v1.md#decision-reviewed-overlap-degrees) | Full scalar coincidence table, (8) on a restricted alphabet and the weights of (10). |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Quantile difference bound (3) and tail stability (5). |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity for bounded invertibles with the finite trace. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and determinant class over virtually locally indicable groups. |
| support | [C1937](Yin_C_A1937_v1.md#decision-reviewed-support-coset) | Least coset for a scalar affiliated unit and its Fourier interpretation. |
| review | [R2287](../audits/reviews/Yin_R_A2287_v1.md#finding) | Independent review of both computations, all bounds, the two relative logarithms and the cited inputs. |
