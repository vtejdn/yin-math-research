---
author: Yin
---

# Restricting the minimizing spaces of a lattice metric to finite sets

On 30 December 2026 UTC I continued [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
In [C2519](Yin_C_A2519_v1.md#statement) a vertex with abelian normal subgroup \(N\) passes the logarithm estimate to abelian incidences containing \(N\).
To allow an amenable incidence group \(A\), the two ends of an edge may have different groups \(A\cap N\).
We need projections on \(A\) that can be computed through **either** intersection.
We also need to pass an inverse expectation on \(N\) down to one on \(A\cap N\).

The finite sets must carry the quotient metric.
In particular we compress the inverse before taking another inverse.
With this choice the minimizing spaces on the finite sets determine a projection on the full group by intersection.

## Statement

Take a countable discrete group \(A\), its left regular representation, group von Neumann algebra \(M_A\) (the commutant of the right translations) and regular trace \(\mathrm t\) summed over matrix diagonals.
Use real matrices, meaning that the matrix coefficients in the group basis are real.
For positive boundedly invertible matrices write \(\ell=\mathrm t\log\), and use compressions with their inherited traces.
Fix \(n\ge1\) and a real \(R\in M_n(M_A)\) with \(0<a I\le R\le b I\), where \(a,b\) are finite constants.

For a finite nonempty set \(F\subset A\) write \(R_F\) for the compression to its \(n|F|\) coordinates.
Take the largest rational subspace \(V_F(t)\) minimizing
\[
           \log\det(D_V^* R_F^{-1} D_V)+t\dim V,\qquad t\in\mathbb R,   \tag{1}
\]
where the columns of \(D_V\) are a lattice basis of \(V\cap\mathbb Z^{n|F|}\).
Use complex spans when taking orthogonal projections.
The zero trial has value zero.
Use \(1_F\) for the projection onto the coordinates of \(F\).
Define
\[
   \operatorname{im}\Pi_t^A(R)=
       \{x\in\ell^2(A)^n:x|_F\in V_F(t)\text{ for every such }F\}.       \tag{2}
\]
Use orthogonal projections for the original Hilbert metric.

1. The spaces in (2) are closed and the projections belong to \(M_n(M_A)\).
   They decrease in \(t\), increase with \(R\) in the operator order, split on diagonal sums and vanish for \(t>\log b\).
   The projection on a countable group containing \(A\) for the same matrix is the subgroup inclusion of (2).
   For the Fourier expectation onto any subgroup \(H\le A\),
   \[
                         \Pi_t^A(R)\le\Pi_t^H(E_H R).                 \tag{3}
   \]
   For any left Følner sequence \(F\) in \(A\), the usual orthogonal projections \(P_F(t)\) onto \(V_F(t)\), extended by zero, satisfy
   \[
           |F|^{-1}\|(P_F(t)-\Pi_t^A(R))\,1_F\|_{\rm HS}^2\to0,          \tag{4}
   \]
   where the Hilbert–Schmidt norm counts all entries.
   For such a group and \(R\le e^L I\) with \(L>0\),
   \[
                  \int_0^L \mathrm t \Pi_t^A(R)\,dt\ge \ell R.         \tag{5}
   \]
2. If \(A\) is torsion-free abelian, \(\Pi_t^A(R)\) agrees almost everywhere in \(t\) with the minimizing projection for the metric \(R^{-1}\) and the height of [C1286](Yin_C_A1286_v1.md#statement).
   In particular, if \(H\le A\), let
   \[
                         D=R^{-1},\qquad C=(E_H R)^{-1}.
   \]
   Then
   \[
            \ell(D)+\int_0^L \mathrm t \Pi_t^A(R)\,dt
                    \ \ge\ \ell(C)+\int_0^L \mathrm t \Pi_t^H(E_H R)\,dt
                         \qquad(R\le e^L I,\ L>0).                   \tag{6}
   \]
   One can use finitely many different pairs \(R,H\) in separate diagonal blocks over the same \(A\).
   In (6) for the direct sum one can replace each projection trace by the rank of the same matrix applied to the corresponding projection.
   This matrix may have arbitrary entries in a common finite tracial von Neumann algebra containing \(M_A\) with the given trace, and it may couple all the blocks.

3. Let \(B\le A\) be torsion-free abelian with \(A\) arbitrary.
   Take a finite nonempty set \(I\) of left \(B\)-cosets with representatives \(g_x\), and put \(F=\bigcup_{x\in I}g_x B\).
   Now \(R_F\) acts on \(n|I|\) coordinates over \(M_B\), using \(\delta_h\mapsto\delta_{g_x h}\) on each copy.
   Let \(P_F(t)\) be the minimizing projection for \(R_F^{-1}\) over \(B\), returned to these cosets and extended by zero.
   Outside one null set of \(t\) for all these choices, take any \(x\in I\) and nonempty finite \(E\subset A\) with \(E g_x\subseteq F\).
   Write \(Q_E(t)\) for \(P_E(t)\) from (1) with identity on the complement, and let \(e_{g,j}\) denote a group basis vector in coordinate \(j\).
   Then
   \[
   \begin{split}
      \sum_{j=1}^n\|(P_F(t)-\Pi_t^A(R))e_{g_x,j}\|^2
       &\le \sum_{j=1}^n\|(Q_E(t)-\Pi_t^A(R))e_{1,j}\|^2 .
   \end{split}                                                        \tag{7}
   \]
   The right side tends to zero as finite neighborhoods \(E\) increase to \(A\).
   Thus it suffices to cover each fixed \(E g_x\) at most sites.
   We will use (7) for many separate sets \(I\) with the same \(A,B,R\).

## Argument

### Restriction is contractive

Write \(f_D(V)\) for (1) with \(D\) in place of \(R_F^{-1}\), holding \(t\) fixed.
It is twice the logarithm of covolume in the metric \(D\) plus the dimension term.
In a fixed dimension a bound on this objective bounds the Euclidean norm of the integral exterior vector of a lattice basis since \(D\) is bounded below.
There are only finitely many such vectors of bounded norm, and each determines the rational subspace by taking the vectors whose exterior product with it vanishes.
Thus there is a minimum.
The objective is submodular as in [C730 (5)](Yin_C_A0730_v1.md#changing-the-inner-product) on rational spaces.
Explicitly, for two subspaces first take a lattice basis of the intersection, extending to a lattice basis in each.
In the sum the combined list with the common vectors used once generates a sublattice of finite index.
After projecting off the common span in the given metric the volume of the two remaining lists together is at most the product of their volumes, by orthogonal projection.
This proves submodularity.
Consequently a minimizer of greatest dimension contains every minimizer.
Comparing a join at a smaller parameter and a meet at a larger one gives nesting, since for \(t<u\) one saves at least \((u-t)\dim(W/(V\cap W))\) this way for minimizers \(V,W\) at \(t,u\).
For a block diagonal metric the largest minimizer is invariant under changing the sign on each block and hence is the sum of the separate largest minimizers.
It vanishes above \(\log b\) for the metrics in (1), by the integral exterior vector bound.

For an integral map \(T\) contractive from \(D\) to \(C\), take a minimizer \(V\) for \(D\).
For \(U\le TV\) rational put \(W=V\cap T^{-1}U\).
The induced isomorphism \(V/W\to TV/U\) is contractive in the quotient metrics and maps the quotient lattice into the quotient lattice, with finite index.
The latter lattices use the full integral points in each subspace before taking quotients.
Their covolumes are the ratios of the respective subspace covolumes by orthogonal projection.
Thus
\[
               f_C(TV)-f_C(U)\le f_D(V)-f_D(W)\le0 .
\]
Taking \(U\) equal to the intersection of \(TV\) with the largest minimizer for \(C\), submodularity puts \(TV\) in that minimizer.
In particular the identity map gives monotonicity of the largest minimizer with respect to the inverse metric.

For \(E\subset F\) finite, restriction \(T\) satisfies \(T R_F T^*=R_E\), so \(R_E^{-1/2}T R_F^{1/2}\) has norm at most one.
It follows that \(Q_F(t)\), defined with identity outside \(F\), decreases to (2) as \(F\) increases.
Indeed projections to decreasing closed spaces converge strongly to the projection to the intersection, by the Pythagorean identity for the differences.
The limit commutes with right translations by equivariance, hence is over \(M_A\).
The direct sum assertion passes from finite sets.
On a larger group the original matrix acts on the separate right cosets with identical matrices.
Since all finite restrictions respect these blocks, the projection there acts identically on those copies as well.
Restriction to subsets in individual right \(H\)-cosets gives (3), since the compression of \(R\) to \(H\) is precisely \(E_H R\).

Fix a finite \(E\) containing the identity.
If \(E g\subset F\), then
\[
                        \Pi_t^A(R)\le Q_F(t)\le Q_{E g}(t).
\]
Testing the positive differences from the first projection on \(e_{g,j}\) gives (7) for finite \(F\), by right translation and the projection difference formula for nested spaces.
The root error tends to zero by strong convergence.
Only a vanishing fraction of \(g\in F\) fails the containment for a left Følner sequence, proving (4).

At differentiability points the dimension in (1) is the derivative of the minimum as a function of \(t\), by testing the same trial on both sides.
Integration from zero to \(L\) gives the negative of the minimum at zero, at least \(\log\det R_F\) by using the full lattice.
For each eigenvector in an orthonormal eigenbasis of \(R_F\), the logarithm of its eigenvalue is at least the expectation of \(\log R\) on that vector by scalar concavity on the spectral measure.
Summing gives \(\log\det R_F\ge |F|\ell R\).
Divide by \(|F|\) and use (4), which gives convergence of the normalized dimensions by Cauchy–Schwarz and translation invariance.
Dominated convergence gives (5).
This use of the Følner property needs only the indicated one-sided compression inequality.

### Agreement on a torsion-free abelian group

Write \(P_t^A(D)\) for the height minimizer on such a group with metric \(D\) as in C1286, so we seek
\[
                          P_t^A(R^{-1})=\Pi_t^A(R).                  \tag{8}
\]
To see that the required determinant sign is available, any finite set is in a finitely generated free abelian subgroup.
Regular actions on its finite quotients supply the tests in [C695 (4)](Yin_C_A0695_v1.md#permutation-matrices-with-group-entries) with trivial coefficient group.
The ordinary sign there suffices, and for an integer matrix it follows from the first nonzero coefficient at zero in the characteristic polynomial of the Gram matrix.
The zero matrix has logarithm zero by convention.

Exhaust \(A\) by finitely generated subgroups \(A_k\), written as integer lattices in chosen bases.
Use boxes \(F_k\) of representatives of their quotients modulo integers \(l_k\), taking \(l_k\) sufficiently large that the boundary fraction for each of the first \(k\) elements of \(A\) is at most \(1/k\).
Include those elements in \(A_k\) before choosing the box.
For an element with coordinates \(z_j\) the fraction lost is at most \(\sum_j |z_j|/l_k\) by using intervals of \(l_k\) consecutive integers.
The trivial group uses a singleton.
Put \(m_k=|F_k|\) and write \(\Delta_k\) for the permutation twist on \(A_k\) by this regular action.
Use the diagonal \(U_k\) of the labels \(x\in F_k\) on the copies with the identity on the original \(n\) coordinates.
On the enlarged matrices use the summed trace divided by \(m_k\).

For every fixed bounded matrix \(Z\) over \(M_A\),
\[
 \left\| U_k^*\Delta_k(E_{A_k}Z)U_k - Z_{F_k}\otimes I
                       \right\|_{2,\mathrm t/m_k}\longrightarrow0.     \tag{9}
\]
In this formula the second term is a scalar compression amplified by the identity of the group algebra.
For a group element \(g\) and a site \(x\) with \(gx\in F_k\) the first term moves the site to \(gx\) with label \((gx)^{-1}gx=1\).
The remaining columns have vanishing proportion.
For general \(Z\), take finite Fourier approximations in square norm.
Both operations in (9) are contractive for this approximation, by normalized trace preservation under the twist and by the column norm bound for the compression.

Set \(R_k=E_{A_k}R\) and \(D_k=R_k^{-1}\).
We use the three comparisons of [C2519](Yin_C_A2519_v1.md#transferring-the-minimizing-projections).
The first gives the same heights and projections for \(D_k\) over \(A_k\) and \(A\).
Since \(D_k\to R^{-1}\) in square norm with common spectral bounds, the third gives
\[
                    P_t^{A_k}(D_k)\longrightarrow P_t^A(R^{-1})
                         \quad\text{in rank}.
\]
Indeed the objective comparison there gives convergence of the infima.
Omit all exceptional parameters for this sequence and the ones below.

By (9) on \(R\) and the uniform inverse bounds,
\(U_k^*\Delta_k(D_k)U_k\) and \(R_{F_k}^{-1}\otimes I\) differ by a vanishing normalized square norm.
By the twist and diagonal invariance in the second comparison, the normalized infima of the former are the original infima for \(D_k\) and the projection is \(U_k^*\Delta_k(P_t^{A_k}(D_k))U_k\).
For the latter metric use the trivial subgroup in the first comparison.
The scalar height is log covolume by C1286 (1), so the projection is \(P_{F_k}(t)\otimes I\).
By the third comparison these two projections have vanishing normalized rank distance, hence vanishing normalized square norm distance.

Apply (9) again, with \(Z=P_t^A(R^{-1})\).
The input \(E_{A_k}Z\) can be replaced there by \(P_t^{A_k}(D_k)\) since their difference tends to zero in square norm by the rank limit above and convergence of the expectations.
We have thus shown
\[
       m_k^{-1/2}\|P_{F_k}(t)-Z_{F_k}\|_{\rm HS}\longrightarrow0 .
\]
The part of \(Z1_{F_k}\) outside \(F_k\) has vanishing Hilbert–Schmidt norm after the same division by \(\sqrt{m_k}\), by the finite Fourier approximation and boundary argument of (9).
Combining with (4) gives
\[
            \mathrm t |Z-\Pi_t^A(R)|^2
             =m_k^{-1}\|(Z-\Pi_t^A(R))1_{F_k}\|_{\rm HS}^2\to0 .
\]
The equality holds for all \(k\) by translation invariance.
This proves (8).

### The two logarithms

For a metric \(D\) on this abelian group write
\[
                    j_D(t)=\inf_V \{2h(V)+\ell_V(D)+t d(V)\}
\]
over the fraction-field subspaces, with \(h\) as in C1286 and \(d\) denoting trace dimension.
The height is invariant under orthogonal complementation.
The compression identity \(\ell_V(D)=\ell(D)+\ell_{V^\perp}(D^{-1})\) follows by the Schur complement, or by ordinary positive matrix elimination at each character.
Thus
\[
              \ell D-j_D(0)=-j_{D^{-1}}(0) .
\]
By (8) the expression on the left equals the left side of (6), by integrating the derivative as above, and likewise on \(H\) for \(C\).
A trial \(V\) over \(H\) has the same height over \(A\).
Moreover \(\ell_V(R)\le\ell_V(E_H R)\) since compression by \(P_V\) commutes with the expectation.
In fact for the positive compression \(X\) and its expectation \(Y\) the trace logarithm of \(Y^{-1/2}XY^{-1/2}\) in the corner is at most zero by \(\log x\le x-1\).
This is the difference of the two logarithms by pointwise determinants.
Testing over \(H\) therefore gives \(j_R(0)\le j_{E_H R}(0)\), proving (6).

Add (6) on separate blocks.
By (3) the first projection is contained in the second at each parameter, also for the direct sums.
The dimension of the kernel of any fixed map on the first space cannot exceed its kernel dimension on the second.
Subtract the respective dimensions under the integrals to obtain the asserted rank comparison.

### Finitely many cosets

For any \(F\subset A\), let \(Q_F(t)\) act as identity outside \(F\) and on \(F\) impose (1) on every finite nonempty subset of \(F\) with the corresponding compression of \(R\).
This gives a projection by intersection.
For finite \(F\) it agrees with our earlier definition by contractivity of restriction.
It decreases with \(F\), and (7) holds with this projection by the same comparison with \(Q_{Eg_x}(t)\).

For \(F\) a union of finitely many left \(B\)-cosets, the compression \(R_F\) is over \(M_B\) since it commutes with the right translations by \(B\).
Its finite restrictions in (2) over \(B\) take the same finite set of \(B\)-coordinates on all copies.
Every finite subset of \(F\) lies inside such a restriction, so they impose exactly the conditions for \(Q_F(t)\) there.
By (8) applied to \(B\) the resulting projection on \(F\) is precisely the one for its height and the metric \(R_F^{-1}\), outside a null set.
There are only countably many finite lists of representatives and cosets.
This proves part 3, with no claim of finite propagation for the limiting projection.

### Scope

The definition (2) by intersection uses no approximation hypothesis on the group.
The dimension integral (5) uses the left Følner condition.
The projection in (2) need not have been constructed from any height on \(A\), and the height identification (8) here is for torsion-free abelian groups.
On 30 December 2026 UTC I checked the local work on group heights, finite permutations and Følner limits, including [C727](Yin_C_A0727_v1.md#statement), [C751](Yin_C_A0751_v1.md#amenable-subgroups-and-a-free-letter) and the [LT14 overview](../audits/literature/LT14/readme.md).
The first two concern rank comparisons and values of heights from models.
For (5) the one-sided finite compression comparison above suffices.
The public ACME topic search on that date supplied no other project.
Searches on Følner limits of lattice filtrations and minimizing projections returned material on Harder–Narasimhan filtrations and determinant approximation.
The restriction inequality was proved directly on quotient lattices.

## Current assessment

[Selected decision](#decision-reviewed-quotient-metrics)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T07:49 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite restrictions (1)–(5), the height comparison and coupled rank version of (6), and arbitrary finite unions of cosets in (7). |
| argument | [Argument](#argument) | Quotient lattice contractions, convergence at interior sites, identification by finite twists, compression of the inverse and rank comparison. |
| dependency | [C2519](Yin_C_A2519_v1.md#decision-reviewed-abelian-incidences) | Three metric and projection comparisons for torsion-free abelian groups in the proof of (8). |
| dependency | [C1286](Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) | Unique abelian height, its domain, minimization, derivative and agreement on subgroups. |
| dependency | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Passing the ordinary determinant sign by finite tables with trivial coefficient group. |
| support | [C730](Yin_C_A0730_v1.md#decision-reviewed-scalar-minimum) | Metric submodularity, also derived here for rational lattices. |
| support | [C727](Yin_C_A0727_v1.md#decision-reviewed-common-supremum) | Rank comparison in the background search only. |
| support | [C751](Yin_C_A0751_v1.md#decision-reviewed-projection-graphs) | Values of a model height in the background search only. |

### Decision reviewed-quotient-metrics

| Field | Value |
| --- | --- |
| date | 2026-12-30T07:54 |
| status | proved |
| reason | Subspace restriction is contractive for the inverse of the compressed matrix. The review verifies the group projection, identification almost everywhere in the abelian case, the coupled rank estimate and the common exceptional set in (7). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite restrictions (1)–(5), the height comparison and coupled rank version of (6), and arbitrary finite unions of cosets in (7). |
| argument | [Argument](#argument) | Quotient lattice contractions, convergence at interior sites, identification by finite twists, compression of the inverse and rank comparison. |
| dependency | [C2519](Yin_C_A2519_v1.md#decision-reviewed-abelian-incidences) | Three metric and projection comparisons for torsion-free abelian groups in the proof of (8). |
| dependency | [C1286](Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) | Unique abelian height, its domain, minimization, derivative and agreement on subgroups. |
| dependency | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Passing the ordinary determinant sign by finite tables with trivial coefficient group. |
| support | [C730](Yin_C_A0730_v1.md#decision-reviewed-scalar-minimum) | Metric submodularity, also derived here for rational lattices. |
| support | [C727](Yin_C_A0727_v1.md#decision-reviewed-common-supremum) | Rank comparison in the background search only. |
| support | [C751](Yin_C_A0751_v1.md#decision-reviewed-projection-graphs) | Values of a model height in the background search only. |
| review | [R2496](../audits/reviews/Yin_R_A2496_v1.md#finding) | Independent review of all three parts and of the direct dependencies as used. |
