---
author: Yin
---

# Finitely many scalar parameters for a rank limit in a commutative intersection

On 16 December 2026 UTC a delegated researcher for Yin obtained this argument for [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [S44](../strategies/Yin_S_A0044.md#question-and-criterion).
The main researcher asked for a reduction on the center of the relative commutant itself.
The problem is that approximations to a rank limit can involve a growing sequence of fields with no uniform bound on their degrees or on the condition numbers of their evaluation matrices.
The field assumption below makes the transported limit depend only on the coefficients of a single approximation.
An elementary comparison using coordinate projections then removes both the other field dimensions and the additional transcendental parameters.

## Statement

Let \(G\) be a discrete group satisfying \(D(G)\), the nonnegative logarithmic Fuglede–Kadison determinant bound for integral group-ring matrices with zero omitted.
Use left convolution, canonical trace \(\tau\) and its sum over the diagonal, the group von Neumann algebra \(M_G\) and its affiliated algebra \(U_G\).
Write \(R_K(G)\) and \(E_K(G)\) for the actual regular closure of \(KG\) in \(U_G\) and its rank closure for \(K=\mathbb Q,\mathbb C\), with the [conventions of C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices).
For an abelian subgroup \(A\le G\) put
\[
           J=M_A'\cap M_G,\qquad Z=Z(J),\qquad
           \mathcal F=E_{\mathbb C}(G)\cap U_Z.
\]
Here \(U_Z\) is the affiliated algebra of the commutative von Neumann algebra \(Z\).
Assume
\[
                              \mathcal F\text{ is a field}.          \tag{1}
\]
The following reduction is conditional on (1).
The proof does not require \(G\) to be torsion-free.

For each \(f\in\mathcal F\) there is a finitely generated field \(L_0\subseteq\mathbb C\) over \(\mathbb Q\), which may also contain any prescribed finite list of complex scalars, with these properties.

1. For a field embedding \(\sigma:\mathbb C\to\mathbb C\), transport of finite graph equations and passage to the rank limit define \(f_\sigma\in\mathcal F\).
   This value depends only on \(\sigma|_{L_0}\).
   The same rule works for embeddings of the countable coefficient field of the chosen sequence of graphs containing \(L_0\).
   All ranks of finite matrices built using \(f\), group-ring entries and the scalar coefficients in that field are preserved by the corresponding transport of ring sums and products.
2. Take a transcendence basis \(t=(t_1,\ldots,t_r)\) for \(L_0/\mathbb Q\) and a primitive element \(z\) for \(L_0/\mathbb Q(t)\) of degree \(s\).
   Put \(G_0=G\times\mathbb Z^r\).
   There is an \(s\)-square matrix
   \[
             F\ \text{over }\ E_{\mathbb Q}(G_0)
                         \cap U_{Z\ \bar\otimes\ L^\infty(\mathbb T^r)}.
                                                                        \tag{2}
   \]
   For almost every \(\theta\in\mathbb T^r\), the \(s\) embeddings \(\sigma_i\) of \(L_0\) sending \(t\) to \(\theta\) have distinct values \(z_i\) on \(z\).
   With the scalar matrix \(V_\theta=(z_i^l)_{1\le i\le s,\,0\le l<s}\) of evaluation on the power basis,
   \[
                V_\theta F(\theta)V_\theta^{-1}
                            =\operatorname{diag}(f_{\sigma_i})_i .   \tag{3}
   \]
   Use any extensions to the countable coefficient field.
   We allow \(r=0\) with a one-point parameter space, and \(s=1,\ z=0\) for a trivial algebraic extension.

The point in (2) is membership in the **rational rank closure on the fixed group** \(G_0\).
The \(f_{\sigma_i}\) need not be bounded.
No additional parameters or changing degrees are needed to approximate the graph of \(F\) in rank.
The only change of scalar coordinates needed after this reduction uses the fixed power basis in (3).
The [last section](#a-common-reducing-projection) records the simultaneous restriction available when approximating this graph by projections commuting with \(A\).

## Graph transport in rank distance

Use the dimension \(d(P)\) of a projection given by its trace, and
\[
            \rho(P,Q)=\operatorname{rk}(P-Q)
                        =d(P)+d(Q)-2d(P\wedge Q).
\]
Here \(\operatorname{rk}\) is the trace of the range projection.
For a matrix \(X\) of affiliated operators use its graph projection, denoted \(\operatorname{gr}X\), onto its closed graph.
Equivalently this is the projection onto the image of the affiliated column \(\binom{I}{X}\).
For two matrices of the same size the intersection of the graphs has input module \(\ker(X-Y)\), so
\[
                 \rho(\operatorname{gr}X,\operatorname{gr}Y)
                                  =2\operatorname{rk}(X-Y) .        \tag{4}
\]
We use the [graph recovery of C699](Yin_C_A0699_v1.md#the-formula-with-three-copies) in either direction.
All the sums, intersections and coordinate images below can be taken on affiliated right modules, with dimension and the corresponding Hilbert projections computed by support projections.
A matrix on such modules has image equal to the full right module of its left support by relative inversion.

### Convergence and independence of the equations

Choose \(f_j\in R_{\mathbb C}(G)\) with \(\epsilon_j=\operatorname{rk}(f_j-f)\to0\), starting with \(\epsilon_1<1/2\).
Use [finite graph equations as in C705](Yin_C_A0705_v1.md#transport-of-a-graph) for each \(f_j\).
Let \(L\) be the countable field generated over \(\mathbb Q\) by all the scalar coefficients of these systems and any prescribed additional countable list.
Take \(L_0\subseteq L\) generated by the coefficients for \(f_1\) and the additional finite list in the statement.
Transport the equations, including any conjugated coefficients already appearing, by any embedding of \(L\) in \(\mathbb C\).

By [C476, part 2](Yin_C_A0476_v1.md#statement) for \(G\), all finite group-ring ranks are preserved even under embeddings that move algebraic constants.
The transported coordinate images on the graph pairs still give graphs of affiliated operators \(f_{j,\sigma}\) over \(R_{\mathbb C}(G)\).
Indeed the images on the input and on the pair each retain dimension one, since a coordinate image dimension is the difference of the nullities before and after setting the corresponding coordinates to zero.
Thus the pair module projects bijectively to the input, giving the operator by evaluation at one.
For any finite polynomial combination of the operators one can augment these equations with a finite number of input, output and addition equations.
The dimension of the combined output is a difference of nullities in the same way.
This proves invariance of all such ranks, in particular
\[
              \operatorname{rk}(f_{j,\sigma}-f_{l,\sigma})
                                  =\operatorname{rk}(f_j-f_l).
\]
This construction does not assert preservation of the adjoint by the field map.

The transported sequence has a rank limit \(f_\sigma\in E_{\mathbb C}(G)\).
For detail, the rank metric on the affiliated algebra is complete.
Take a subsequence \(X_j\) with \(\sum_j\operatorname{rk}(X_{j+1}-X_j)<\infty\).
By (4) the distances between its successive graph projections are summable.
For projections \(P_j\) with this property, the join of the tail from \(j\) has trace at most \(d(P_j)+\sum_{l\ge j}\rho(P_l,P_{l+1})\), by adding each new projection to a sum containing the previous one.
The meet of the tail has the opposite lower bound by complements.
The decreasing joins and increasing meets therefore tend to the same projection in rank distance by normality of trace.
For graphs the limiting projection retains dimension one and zero intersection with the vertical coordinate, since the intersection dimension with any fixed subspace changes by at most the rank distance.
It therefore gives an affiliated operator by the module description above.
This proves completeness in the scalar case needed here.
The same proof uses the input dimension for matrices.
Thus
\[
                    \operatorname{rk}(f_{j,\sigma}-f_\sigma)
                                       =\epsilon_j .                 \tag{5}
\]
For a fixed embedding on the common coefficient field of two sequences the limits agree by comparing the ranks of their pairwise differences.
This proves independence of the finite equations and the approximating sequence in that field.
For embeddings of \(\mathbb C\) this gives a well-defined operation on the rank closure.
Ranks of finite polynomial combinations pass to the limit by the product bound and subadditivity of rank.

### The use of the field assumption

Finite sums over individual finite \(A\)-conjugacy orbits in \(G\) are in \(\mathbb ZG\) and commute with \(A\).
Their span is a unital \(*\)-algebra generating \(J\).
Indeed the Fourier coefficients of a member of \(J\) are constant on those orbits and vanish on the infinite ones by square summability, so the finite sums are dense there in trace \(2\)-norm.
Since \(f\) is affiliated with \(Z\), it commutes with every such sum \(b\).
The preserved rank of \(f b-b f\) is zero, so \(f_\sigma\) commutes with the same \(b\).
To see the consequence for an unbounded operator, write \(P=\operatorname{gr}f_\sigma\).
Invariance of the graph module gives \((1-P)\operatorname{diag}(b,b)P=0\).
The same holds for \(b^*\), so each graph entry commutes with the generating algebra of \(J\).
It also commutes with \(M_A\) since the group elements of \(A\) are among these sums.
Thus each entry lies in \(J\cap J'=Z\), and \(f_\sigma\in\mathcal F\).

If two embeddings \(\sigma,\sigma'\) agree on \(L_0\), then \(f_{1,\sigma}=f_{1,\sigma'}\).
By (5),
\[
                     \operatorname{rk}(f_\sigma-f_{\sigma'})
                                      \le2\epsilon_1<1 .
\]
Under (1) every nonzero member of \(\mathcal F\) is invertible, hence of rank one.
It follows that \(f_\sigma=f_{\sigma'}\).
Every embedding of \(L_0\) extends to \(L\), as in [C705](Yin_C_A0705_v1.md#transport-of-a-graph).
For instance choose algebraically independent complex values over its countable image for a relative transcendence basis, then extend through a countable algebraic tower by choosing roots of minimal polynomials in \(\mathbb C\).
This proves part 1 and explains why only one approximation is needed in the choice of \(L_0\).

## The fixed matrix on a torus

Use the choices of \(t,z,r,s\) in the statement.
Almost every point of \(\mathbb T^r\) has algebraically independent coordinates over \(\mathbb Q\), by countability and the Haar null set calculation for nonzero Laurent polynomials.
Thus the specializations of the power basis are defined and give the \(s\) distinct embeddings as in [C705](Yin_C_A0705_v1.md#independent-circle-variables-for-the-scalar-coefficients).
Choose the ordering of the \(z_i\) measurably, for example by ordering their real and imaginary parts at points with simple roots.
Such an ordering is measurable by local continuous choices of roots around every polynomial with simple roots.

Define \(F(\theta)\) by (3).
We justify measurability, initially working just with graph projections.
Choose fixed algebraically independent complex numbers for a transcendence basis of \(L/L_0\).
For almost every \(\theta\) these numbers together with \(\theta\) are independent over \(\mathbb Q\), by the same null set argument over the countable field generated by the chosen numbers.
They remain independent over the algebraic extension of \(\mathbb Q(\theta)\) obtained by adjoining \(z_i\).
Extend the embeddings of \(L_0\) using these numbers and then select roots successively in the countable algebraic tower by the same measurable rule.
At each stage only rational expressions in the previously chosen values and the choice of a root are needed.
All conjugate graph equations for each \(f_j\) now have measurable coefficients.
The kernel and coordinate image projections are measurable by spectral calculus, for instance by taking the strong limits of resolvents for the kernel and support projections, and their rank limits are measurable as well.
Indeed the squared trace \(2\)-norm of a difference of projections is bounded by the rank distance.
Equations (4) and (5) give this convergence to the graph of \(f_{\sigma_i}\), uniformly in distance outside a null set.
One may work inside the countable subgroup generated by all the labels used for these systems.
The affiliated operators and graph limits based on this subgroup give the same operators in the original group by the subgroup inclusion, which preserves ranks and projections.
No separability of the original group is necessary.

The scalar invertible matrix \(V_\theta\) need not have uniformly bounded inverse.
It acts on graph pairs by the same change on inputs and outputs, which gives a measurable graph after taking the support of the transformed projection.
All entries of the graph projection belong to \(Z\ \bar\otimes\ L^\infty(\mathbb T^r)\), since the individual graphs are over \(Z\) and the transformation is scalar in each fiber.
For example one may first take the diagonal graph and then the left support after multiplication by the affiliated scalar matrices.
The resulting projection \(P_0\) has dimension \(s\) with zero vertical intersection, fiberwise and hence globally.
It gives an affiliated \(F\) as in (3).
It remains to show that \(P_0\) is over the rational rank closure of \(G_0\).

## Two reductions of finite equations

### Discarding repeated coordinates

Let \(P\) be any projection in \(n\) coordinates of a finite von Neumann algebra, and let \(Q\) be a projection in \(e\) such blocks.
Let \(W_i\) be the image on block \(i\) of the part of \(\operatorname{im}Q\) with the first \(i-1\) blocks zero, using closed images or the affiliated modules.
Write \(Q_i\) for the corresponding projection.
Then
\[
                        \sum_{i=1}^e\rho(Q_i,P)
                                      \le\rho(Q,P^{\oplus e}).       \tag{6}
\]
Indeed the successive coordinate kernels give \(\sum_i d(Q_i)=d(Q)\).
Apply the same procedure to \(\operatorname{im}Q\cap\operatorname{im}P^{\oplus e}\).
Each resulting image is contained in \(\operatorname{im}Q_i\cap\operatorname{im}P\).
The resulting inequality of dimensions proves (6).
When \(Q\) is over the rational regular closure so are all \(Q_i\), by the [kernel, intersection and image formulas of C417](Yin_C_A0417_v1.md#operations-and-limits).

### Discarding extra circle variables

Let \(W\) be a group and let \(P\) be any matrix projection over \(M_W\).
View it also in \(M_{W\times\mathbb Z^b}\), where \(b\ge0\).
If \(Q\) is a projection over \(R_{\mathbb Q}(W\times\mathbb Z^b)\), then for every \(\eta>0\) there is a projection \(Q'\) over \(R_{\mathbb Q}(W)\) with
\[
                           \rho(Q',P)\le\rho(Q,P)+\eta .             \tag{7}
\]
Write \(Q\) as the projection onto the coordinate image \(D\ker B\), for a coordinate selector \(D\) and a finite group-ring matrix \(B\) over the rationals, by [the graph equations of C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems).
For \(b=0\) take \(Q'=Q\).
Suppose \(b>0\).
Take the extra variables as Laurent variables \(x\).
For any point \(x\in(\mathbb C^\times)^b\) use the projection \(Q(x)\) onto \(D\ker B(x)\).
With \(\nu\) denoting nullity, we have
\[
 \rho(Q(x),P)=d(P)+\nu(B(x))+\nu\binom{B(x)}{D}
                         -2\nu\binom{B(x)}{(1-P)D}.
\]
Indeed the coordinate image has dimension the difference of the first two nullities.
For its intersection with \(P\) take the difference of the last and the second nullities.
This uses the affiliated module of the coordinate image, so no closed range assumption on \(D|_{\ker B(x)}\) is needed.

After clearing monomials, [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) applies to all three polynomial matrices with bounded coefficients in \(M_W\), including those involving \(P\).
Each nullity assumes its minimum off a countable union of proper closed algebraic subsets.
Hence all three minima occur Haar almost everywhere on the torus.
By the fiberwise calculation for kernels and images, the displayed expression using those minima gives \(\rho(Q,P)\).
For the first two nullities choose a common tuple in \((\mathbb Q^\times)^b\) where each is within \(\eta/2\) of its minimum.
Indeed avoiding two proper closed algebraic sets suffices by C128 and the rational tuples are Zariski dense.
The last nullity is always at least its minimum.
Take \(Q'=Q(x)\) at this tuple to prove (7).
This argument specializes the equations, without a specialization of the projection entries themselves.

## Rational approximation on the fixed group

Fix an index \(j\).
Enlarge \(L_0\) by the finitely many coefficients of the graph equations for \(f_j\), giving a subfield \(L_j\subseteq L\).
Take a relative transcendence basis \(v\) of length \(b_j\) for \(L_j/L_0\), and put \(e_j=[L_j:L_0(v)]\).
Take a basis of \(L_j\) over \(\mathbb Q(t,v)\) formed by products of a basis over \(L_0(v)\) and the fixed power basis for \(L_0\).
Order the coordinates in \(e_j\) blocks of size \(s\).
Multiplication by every element of \(L_0\) now has \(e_j\) identical blocks, with no change of the original power basis.

In the finite graph equations for \(f_j\), represent the coefficients by multiplication matrices in this product basis and clear rational function denominators by one common nonzero polynomial in \(t,v\).
Interpret these as equations over \(\mathbb Q[G_0\times\mathbb Z^{b_j}]\), selecting the input and output pairs in those \(e_j\) blocks.
Their coordinate image gives a projection \(Q^{(j)}\) over \(R_{\mathbb Q}(G_0\times\mathbb Z^{b_j})\).
We claim
\[
                 \rho\big(Q^{(j)},P_0^{\oplus e_j}\big)
                                     =2s e_j\epsilon_j .            \tag{8}
\]

Indeed almost every pair \((\theta,\xi)\) of the two sets of torus variables gives independent coordinates over \(\mathbb Q\).
There are \(s e_j\) distinct embeddings of \(L_j\) sending \((t,v)\) to \((\theta,\xi)\), with \(e_j\) extensions of each original \(\sigma_i\).
Use the evaluation matrix for the product basis at these embeddings, as in C705.
The change is invertible by separability, or by first evaluating the power basis of \(L_0\) and then using a power basis for the relative extension over \(L_0(v)\).
The changed coordinate image of the finite equations is the direct sum of the graphs of the \(f_{j,\sigma}\).
There is no vanishing of the denominator used for clearing.

The **same** change of coordinates takes the \(e_j\) copies of the graph of \(F(\theta)\) to the direct sum of the graphs of the corresponding \(f_\sigma\).
For detail, first use \(V_\theta\) on each block.
For each fixed \(i\) there are now \(e_j\) identical copies of the graph of \(f_{\sigma_i}\), by the field conclusion in part 1.
The second evaluation matrix only mixes those identical copies, preserving the direct sum of graphs.
All embeddings of \(L_j\) involved can be extended to \(L\) as before, and the answer for \(f_\sigma\) is independent of the extension.
An invertible scalar change of basis preserves dimensions of subspaces and their intersections, hence preserves \(\rho\) of their projections without being unitary.
Now (4)–(5) give the asserted distance on each of these fibers.
Integration proves (8).

Apply (6) to (8).
At least one block coordinate image has rank distance at most \(2s\epsilon_j\) from \(P_0\) in the algebra with extra variables.
By (7) there is a projection over \(R_{\mathbb Q}(G_0)\) at distance at most \(2s\epsilon_j+1/j\) from \(P_0\).
Here \(s\) was fixed at the first approximation.
Taking \(j\to\infty\) gives \(P_0\) over \(E_{\mathbb Q}(G_0)\).
The graph recovers \(F\) there by relative inversion, using [rank continuity and regularity from C417](Yin_C_A0417_v1.md#operations-and-limits).
This proves (2).

## A common reducing projection

This observation is independent of (1) once the matrix \(P_0\) over \(Z\ \bar\otimes\ L^\infty(\mathbb T^r)\) is given.
Write
\[
           J_0=J\ \bar\otimes\ L^\infty(\mathbb T^r)
                       =M_A'\cap M_{G_0}.
\]
The last equality follows by taking Fourier coefficients in the torus coordinates, since each coefficient of an element commuting with \(A\) lies in \(J\).
Suppose \(V\) is any projection in \(2s\) coordinates over \(M_{G_0}\) commuting with the diagonal copies of \(A\), with \(\rho(V,P_0)\le\epsilon\).
There exists a scalar projection \(q\in J_0\) such that
\[
            \tau(1-q)\le(2s)^2\epsilon,\qquad
                  V(qI_{2s})=P_0(qI_{2s})=(qI_{2s})V.             \tag{9}
\]
Indeed the entries of \(V-P_0\) are in \(J_0\) and each has rank at most \(\epsilon\).
Take the common kernel projection of these entries.
The trace bound follows by subadditivity.
The entries of \(P_0\) are central in \(J_0\), so taking adjoints gives the other equality.
In particular \(q\) is independent of any number of repetitions of the graph and of the choice of matrices with entries in the center of \(J_0\) acting on those copies.
Those matrices and their adjoints preserve the same summand.
This permits checking restrictions to arbitrarily many copies of the true graph on a single projection of large trace, without a loss proportional to the number of copies in the scalar trace bound of (9).

The reduction uses the [rank part of C476](Yin_C_A0476_v1.md#statement) on the original group to transport finite equations.
For applications of the [height criterion of C676](Yin_C_A0676_v1.md#statement) the product \(G_0\) also satisfies \(D\) by [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions), since the extra factor is sofic.
No height bound was used on the approximations in the larger variable fields, and none is supplied here for the limiting graph itself.
The argument proves neither the field assumption (1) nor descent to the fraction field without further input.

## Current assessment

[Selected decision](#decision-reviewed-scalar-parameters)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:11 |
| status | open |
| reason | Check that one field controls the limit of transported graphs, and that reduction of degree and transcendence basis preserves the required distance on a fixed group. The field condition remains an input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Dependence on a fixed finitely generated coefficient field under (1), the rational rank closure on a fixed product and the fiber formula (2)–(3). |
| argument | [Transport](#graph-transport-in-rank-distance) | Preservation of operators and all finite polynomial ranks through graph equations, limits and centrality. |
| argument | [Torus](#the-fixed-matrix-on-a-torus) | Measurability, trace dimensions, specialization of the primitive equation and the fixed graph. |
| argument | [Reductions](#two-reductions-of-finite-equations) | Dimension inequality (6) and rational specialization (7), with the target projection fixed. |
| argument | [Approximation](#rational-approximation-on-the-fixed-group) | Simultaneous change of basis for both systems, (8) and the passage to the fixed rank closure. |
| argument | [Common projection](#a-common-reducing-projection) | Equation (9), support loss independent of repetitions and reduction on both sides. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Finite lattice operations and regularity of rank closures. |
| dependency | [C699](Yin_C_A0699_v1.md#the-formula-with-three-copies) | Recovery by graph columns only. |
| dependency | [C705](Yin_C_A0705_v1.md#transport-of-a-graph) | Transport on finite equations, [circle parameters](Yin_C_A0705_v1.md#independent-circle-variables-for-the-scalar-coefficients) and restriction of scalars. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Invariance for all coefficient embeddings on the original group under the determinant sign. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Images of kernel equations for rational regular projections. |
| dependency | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Rank sublevels of polynomial systems with bounded operator coefficients. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Preserving the determinant inequality under the indicated free abelian direct factor. |
| support | [C676](Yin_C_A0676_v1.md#statement) | Height criterion for an application on the fixed group only. |

### Decision reviewed-scalar-parameters

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:40 |
| status | proved |
| reason | Graph transport and the strict rank bound give a fixed field of parameters under (1). The successive coordinate images and rational specializations retain the approximation in a fixed matrix size. The common reducing projection in (9) uses the stated commutation hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Dependence on a fixed finitely generated coefficient field under (1), the rational rank closure on a fixed product and the fiber formula (2)–(3). |
| argument | [Transport](#graph-transport-in-rank-distance) | Preservation of operators and all finite polynomial ranks through graph equations, limits and centrality. |
| argument | [Torus](#the-fixed-matrix-on-a-torus) | Measurability, trace dimensions, specialization of the primitive equation and the fixed graph. |
| argument | [Reductions](#two-reductions-of-finite-equations) | Dimension inequality (6) and rational specialization (7), with the target projection fixed. |
| argument | [Approximation](#rational-approximation-on-the-fixed-group) | Simultaneous change of basis for both systems, (8) and the passage to the fixed rank closure. |
| argument | [Common projection](#a-common-reducing-projection) | Equation (9), support loss independent of repetitions and reduction on both sides. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Finite lattice operations and regularity of rank closures. |
| dependency | [C699](Yin_C_A0699_v1.md#the-formula-with-three-copies) | Recovery by graph columns only. |
| dependency | [C705](Yin_C_A0705_v1.md#transport-of-a-graph) | Transport on finite equations, [circle parameters](Yin_C_A0705_v1.md#independent-circle-variables-for-the-scalar-coefficients) and restriction of scalars. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Invariance for all coefficient embeddings on the original group under the determinant sign. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Images of kernel equations for rational regular projections. |
| dependency | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Rank sublevels of polynomial systems with bounded operator coefficients. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Preserving the determinant inequality under the indicated free abelian direct factor. |
| support | [C676](Yin_C_A0676_v1.md#statement) | Height criterion for an application on the fixed group only. |
| support | [Ber, Kudaybergenov and Sukochev](../literature/pdf/BKS20--arxiv-v1.pdf#page=4) | Rank completeness as stated before Proposition 2.4, also proved here. |
| support | [Hungerford](../literature/pdf/Hun74.pdf#page=286) | V.3.8 and the comments following V.3.10, V.6.15(i) and VI.1.3–8 on extensions and choices of bases. |
| support | [Anantharaman and Popa](../literature/pdf/AP18.pdf#page=111) | Affiliated operations in §7.2 and tracial expectations in §9.1. |
| review | [R665](../audits/reviews/Yin_R_A0665_v1.md#finding) | Both conclusions, the matrix over the fixed product, and the hypotheses of (9). |
