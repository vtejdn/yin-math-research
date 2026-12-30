---
author: Yin
---

# The cost of the opposite product in a modular factorization of a central difference

I developed this test for Yin on 30 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
For \(UV=(1-\zeta)I\) with \(\zeta\) central the opposite product \(VU\), divided by \(1-\zeta\), is an idempotent after central localization.
One might try to work directly with that smaller matrix or its complementary idempotent.
[C2488](Yin_C_A2488_v1.md#fixed-supports-and-increasing-widths) charges the factors themselves.
The two costs need not survive multiplication, as the original order of multiplication already shows.
Here I test what can be recovered in the opposite order, including after changes of basis.

## Statement

### Uncollected products

Use left convolution, regular trace \(\mathrm t\) summed on matrix diagonals, trace rank \(r_G\) and
\[
             \Phi_G(B)=\mathrm t\log(I+B^*B).
\]
For ordinary complex matrices use \(\Phi\) with the ordinary trace.
Fix a positive integer \(l\) and a real \(0<\delta<1\).
Over any group \(G\) let \(x\in\mathbb ZG\) have absolute coefficient sum at most \(l\), with at least one coefficient equal to \(1\) or \(-1\).
Suppose that, modulo an integer \(d\ge2\),
\[
 \begin{split}
          &U=\sum_{i=1}^{s} U_i g_i,\qquad
          V=\sum_{j=1}^{t} V_j h_j,\qquad
          UV=x I_n,\\
          &U_i\in M_{n,b}(\mathbb Z/d),\qquad
          V_j\in M_{b,n}(\mathbb Z/d),\quad
          s,t\le l,\qquad
          1\le b\le (r_G(x)-\delta)n .                              \tag{1}
 \end{split}
\]
Repeated labels are allowed.
Write \(M=(V_jU_i)_{j,i}\) as a single scalar matrix, retaining all pairs separately.
There are \(c>0,d_0\) depending only on \(l,\delta\) such that
\[
            \Phi(B)\ \ge\ c n\log d
             \qquad(d\ge d_0,\ B\text{ any integral lift of }M).    \tag{2}
\]
In particular this charges the products even if they are computed directly.

### Collected products

Use the construction of [C2484](Yin_C_A2484_v1.md#statement) with the chosen prime power \(q=p^e\) fixed large enough for \(b<n\), the edge presentation **without** tree relations and \(d=p^m\).
Use \(U,V\) exactly as constructed there, after the scalar restriction, allowing any factorization of the stipulated width at each point.
For **any** \(S\in{\rm GL}_b(\mathbb Z/d)\) put
\[
                         F=S(VU)S^{-1}.
\]
Fix a bound on the number of labels.
For all large \(m\), every integral group matrix \(Z\) lifting either \(F\) or \((1-\zeta)I_b-F\), with that support bound, satisfies
\[
                         \Phi_G(Z)\ge c m n.                          \tag{3}
\]
One may even prescribe just the coefficients from the products between marked and unmarked points specified in the proof, with either common sign.
These group elements are distinct from \(1,\zeta\).
The constant can depend on the fixed construction and support bound, but not on \(S,m\) or the lift.
One can also take lifts in arbitrary overgroups.

The same estimate holds in the [construction of C2487](Yin_C_A2487_v1.md#the-fixed-supports-at-every-precision), with \(n,b\) denoting the actual outer and intermediate widths and the ratio fixed below one.
Here take either its diffuse word-hyperbolic group \(J\) or its central extension \(H\).
Use **block diagonal** changes \(S\) by intermediate point, allowing arbitrary invertible scalar matrices in each block.
For (3) on \(J\) use the opposite product itself.
The complementary numerator assertion applies on \(H\).

In all these examples an integral lift as in (3) takes at least \(c' mn\) signed binary additions, even allowing copying, zero and left multiplication by arbitrary unitaries for free in a trace preserving finite von Neumann over-algebra.
The same order of cost holds for a scalar circuit over \(\mathbb Z/d\) computing the list of coefficient maps of the indicated opposite product or complementary numerator on its fixed supports.
In C2484 the lower bound is of order at least \(m^6\).
These conclusions do not estimate a modular group-ring circuit with unboundedly many extra labels before reduction or the cost of the **divided** residual in the other order.
They do not give a determinant-class counterexample.

## Argument

### Recovering a factorization over the complex numbers

For scalar matrices we use
\[
 \Phi(B_1 B_2)\le\Phi(B_1)+\Phi(B_2),\qquad
 \Phi(B_1+B_2)\le\Phi(B_1)+\Phi(B_2)+a\log3                          \tag{4}
\]
where \(a\) is the common number of rows in the sum.
Indeed \(I+B_2^*B_1^*B_1 B_2\le I+B_2^*B_2+B_2^*B_1^*B_1 B_2\).
Divide on both sides of the latter matrix by the positive square root of \(I+B_2^*B_2\).
The remaining determinant is at most \(\det(I+B_1 B_1^*)\) by moving the factors around the determinant and using \(B_2(I+B_2^*B_2)^{-1}B_2^*\le I\).
This gives the first assertion by monotonicity on positive definite matrices.
For the second stack the two matrices vertically and multiply by \([I,I]\).
The stack costs at most the sum, by the same division with \(I+B_1^*B_1\) and use of \((I+B_1^*B_1)^{-1}\le I\).
Taking a submatrix does not increase \(\Phi\), by the two contraction inequalities on the Gram matrices.

Write \(\mathsf U=[U_1,\ldots,U_s]\) and stack the \(V_j\) vertically into \(\mathsf V\).
For \(a\) in the set of products \(g_i h_j\) or the support of \(x\), let
\[
                  C_a=({\bf1}_{g_i h_j=a}I_b)_{i,j}.
\]
The following identities hold modulo \(d\).
\[
      \mathsf U C_a\mathsf V=x_a I_n,\qquad
      M=\mathsf V\mathsf U,\qquad M C_a M=x_a M .
\]
In particular \(M\) has rank \(n\) after reduction to any prime dividing \(d\), by the coefficient of absolute value one.
Thus \(\operatorname{rank}_{\mathbb C} B\ge n\).
For \(L_a=B C_a B-x_a B\) we have
\[
       2\operatorname{rank}_{\mathbb C}(L_a)\log d
                \le \Phi(L_a)\le 3\Phi(B)+O_l(n).                   \tag{5}
\]
For the lower bound a nonzero maximal minor has absolute value at least \(d^{\operatorname{rank}(L_a)}\) by divisibility and is bounded above by the product of the positive singular values.
For the upper bound apply (4), using the bounded norms of the \(C_a\) and the bounded coefficients of \(x\).

Choose ordinary complex matrices \(P,Q\) with \(PBQ=I_n\).
Put \(\widetilde U_i=(PB)_i\) in column blocks of width \(b\) and \(\widetilde V_j=(BQ)_j\) in row blocks of height \(b\).
For the corresponding group matrices,
\[
               \widetilde U\widetilde V-xI_n
                                      =\sum_a P L_a Q\,a.
\]
By subadditivity of regular rank and invariance under group translation,
\[
          \delta n\le n r_G(x)-b
                         \le \sum_a \operatorname{rank}_{\mathbb C}(L_a).
\]
Here each ordinary coefficient has regular rank equal to ordinary rank.
With at most \(l^2+l\) labels, (5) proves (2).

### Restoring the missing products

The following observation applies after any scalar change of basis \(U_i\mapsto U_i S^{-1},\ V_j\mapsto S V_j\).
Suppose the two lists of indices each have a partition into two parts, denoted by \(+\) and \(-\).
Suppose for each sign \(\sigma\) there is a scalar block matrix \(C^\sigma\) of identities, negatives of identities and zeros satisfying
\[
        \mathsf U C^\sigma\mathsf V=I_n,\qquad
        C^\sigma_{ij}=0\quad\text{unless both indices have sign }\sigma .
\]
The same equalities hold after the basis change because the blocks commute with \(S\).
Then \(M=M C^\sigma M\) recovers each block between two indices of sign \(-\sigma\) from the blocks between opposite signs.
All of this takes place modulo \(d\).
At bounded list lengths the recovery uses a bounded number of sums and products of blocks.
Thus if all the opposite-sign blocks have integral lifts of volume at most \(v\), an integral lift of \(M\) has volume at most \(C_l(v+n)\) by (4), using zero padding to assemble the blocks.
By (2) we must have \(v\ge c_1 n\log d\) at sufficiently large \(d\).
This is a requirement on the largest cost among the blocks.

### Two identity decompositions in the incidence constructions

In the two constructions use \(u,v\) for the block colors, \(y,z,w\) for points and \(i\) for a line.
Suppress the last two color indices of a line label when they are understood.
Write \(\mathcal D\) for the set of marks, \(b_z={\bf1}_{z\in\mathcal D}\), and use sign \(+\) on the marks, \(-\) off them.
The two matrices have coefficient lists on the following labels, retained separately:
\[
          U_{u,i,w}:\ \xi_{i,u,u}^{-1}\lambda_{w,u}^{-1},
       \qquad
          V_{z,v}:\ \rho_{z,v} .                                    \tag{6}
\]
Here \(i\) ranges over the lines of the diagonal pair \(u,u\).
Assign signs by \(w,z\), respectively.
For each fixed construction the list lengths are bounded independently of \(m\).

Before the basis change the intermediate coordinates are grouped by point.
The left coefficient in (6) uses only columns at \(w\) and outer rows of color \(u\).
The right coefficient uses only rows at \(z\) and outer columns of color \(v\).
Indeed the original factors are concatenated over the points, and the normalization is on the outside separately for each color.
This follows from [C2484 (9) and the last normalization](Yin_C_A2484_v1.md#a-nonsingular-contribution-from-the-marked-grid) and [C2487 (7)](Yin_C_A2487_v1.md#the-fixed-supports-at-every-precision).

For a diagonal color \(u\) write \(i(y)\) for its line at \(y\).
Then in the outer \(u,u\) block
\[
  \sum_{y\in\mathcal D} U_{u,i(y),y}\,V_{y,u}=-I,\qquad
  \sum_{y\notin\mathcal D} U_{u,i(y),y}\,V_{y,u}=I .                   \tag{7}
\]
To see this before restriction of scalars, write \(K_y=K_{y,u,u}\) for the scalar pairing matrix at \(y\).
The products summed here are \(L_{u,i(y)}K_y R_u\), with \(L_{u,i}\) the coefficient of \(\xi_i^{-1}\) in the left normalization and \(R_u\) the right normalization, the latter the identity in C2484.
For C2484 the sum on the marks before normalization with a label \(\xi_{i(y)}\) is \(E_u^{\mathsf T}\operatorname{diag}(\xi_{i(y)}J_t)E_u\).
For C2487 it has the same form by the definition of the evaluation at the marks.
The inverse diagonal line label acts exactly on its own coordinates after the change by \(E_u^{\mathsf T}\).
Thus summing \(L_{u,i(y)}K_y R_u\) over the marks cancels the three factors, with a minus sign, including when several marks have the same line.
Their sum over **all** points is zero by \(\sum_{y\in i} K_y=0\) on every diagonal line with \(L_{u,i}\) fixed.
The calculation survives restriction to the free coefficient module.
These are the two block masks needed above, using just the indicated pairs, changing the sign on the marks and summing over \(u\).

Take (1) with \(x=1-\zeta\), of regular rank one by infinite order.
In the case of \(J\) apply (1) after projecting onto \(H\), retaining all coefficient indices as in (6).
The outer diagonal becomes \(xI_n\) by [C2487 (1)](Yin_C_A2487_v1.md#statement).
This argument uses projection only on the group labels in the modular identities.
No rank comparison under this projection is needed.

### Distinct labels in the opposite order

Only \(V_{z,u}U_{u,i,w}\) with a common color can be nonzero, even after the scalar change.
Their labels are
\[
                 \rho_{z,u}\xi_{i,u,u}^{-1}\lambda_{w,u}^{-1}.        \tag{8}
\]
We show that for fixed \(z,w\) of opposite signs these labels are distinct as \(u,i\) vary.

First work on the central extension in either construction, then on its quotient by \(\zeta\).
In the quotient use the full triangle complex with every face present.
For the group without tree relations pass to based loops as in [C787](Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations).
In the complex with tree relations each edge is already read with respect to the chosen tree.
An equality of (8) therefore implies that the two paths starting at the same lift of the point vertex for \(z\) end at the same lift of the point vertex for \(w\).
Indeed the tree changes at the ends are the same for the two paths.
In C2484 the point vertex is common to all the points, whereas in C2487 the two vertices are distinct.

Use the Euclidean right isosceles metric of C787 in both cases.
In C2484 the link hypotheses were checked in [the construction of the lines](Yin_C_A2484_v1.md#two-independent-parts-of-a-line-direction), and in C2487 the [two projections of the links](Yin_C_A2487_v1.md#two-trees-and-a-length-bound) give girth greater than \(100\) at the tips.
Thus the universal cover is \(\mathrm{CAT}(0)\).
Every edge is a geodesic, and a pair of different edges at a vertex makes angle the link distance capped at \(\pi\).
Here the links give the angular metric in the small Euclidean cones.
In particular two line labels of the same pair cannot give different edges with identical lifted endpoints, by uniqueness of the geodesic.
This already handles equality at the same color, by cancelling the common outside labels.
The endpoints of a lifted path in (8) are distinct also in C2484.
In that complex assign a potential value \(e_y\) to each leg out of the common point vertex indexed by \(y\), and zero to the line edges, with \(e_y\) independent ordinary basis vectors.
These values sum to zero around every triangle and give \(e_z-e_w\ne0\) on the path, precluding a closed lift.

For two different colors the two paths would constitute a geodesic hexagon in the sense of six geodesic sides.
The six vertices are distinct by their types, colors and the endpoint observation.
At each endpoint both incident legs have tips of the same type and different colors, hence angle \(\pi\) by bipartiteness at the point vertex and edge length \(\pi/2\) in its link.
At a tip the angle is at least \(\pi/4\), and is at least \(3\pi/4\) if the corresponding endpoint label is not on the indicated diagonal line.
Indeed one direction is a leg and the other a line edge in the bipartite incidence link.
Call membership in that line an incidence.
The angle sum is at most \(4\pi\), by drawing the diagonals from one vertex and applying triangle comparison and the triangle inequality for angles.
This bound does not require simplicity of the boundary.
Hence there must be at least two incidences.

We can shorten a path at an incidence by using the triangle.
At \(z\) this gives the two legs through \(V_u\) and at \(w\) the two legs through \(W_u\).
If just one path has incidences, it has both, and shortening at \(z\) gives a pentagon.
At the two endpoints the angles are now at least \(\pi/2\) and \(\pi\), at the new common tip of the two legs at least \(\pi/2\) since \(z\ne w\), and at the two remaining tips at least \(3\pi/4\) each.
This exceeds \(3\pi\), impossible.
Thus shorten once on each path.
If the resulting two tips have the same type, the quadrilateral already has two angles \(\pi\) at the endpoints and two positive angles at the tips, also impossible.

In the remaining case let the tips be \(V_u,W_v\) with \(u\ne v\).
At each endpoint its two legs are part of the mixed face of the pair \(u,v\) there.
The two line edges of those faces join the same lifted tips and must coincide.
Thus \(z,w\) belong to the same mixed line.
Returning to the central extension, the two expressions in (8) are now
\[
       \zeta^{b_z}\lambda_{z,u}\lambda_{w,u}^{-1},
             \qquad
       \zeta^{b_w}\rho_{z,v}\rho_{w,v}^{-1}.
\]
This follows from the diagonal faces at the incidences used for shortening, with the convention \(\lambda\xi\rho^{-1}=\zeta^{-b_y}\) on a diagonal face at \(y\).
The two leg products here are equal by the common mixed line, whose faces have no central correction.
Since \(\zeta\) has infinite order and \(b_z\ne b_w\), the two expressions differ, proving separation.
For \(J\) any equality would survive in \(H\), so separation holds there as well.

### From group coefficients to cost

In C2484 even the ordered pair \(z,w\) for opposite signs is determined by the label.
The assignment of the independent \(e_y\)'s above defines a homomorphism on the group with no tree relations, sending \(\zeta\) to zero.
The value \(e_z-e_w\) separates this pair from every other pair as well as from \(1,\zeta\).
Hence all opposite-sign products in (6) are individual coefficients of \(F\), including after arbitrary scalar conjugation.
For C2487 extract the block of rows at \(z\) and columns at \(w\) first, which is why we use block diagonal changes there.
Separation at fixed \(z,w\) suffices in these blocks, and the identity matrix has no entry in these positions.

Finally if \(Z\) has support size at most \(h\), then for every coefficient \(Z_g\)
\[
                           \Phi(Z_g)\le h\Phi_G(Z).
\]
Indeed use the stack of all coefficients at one input site as in [C2488 (2)](Yin_C_A2488_v1.md#two-lower-bounds-on-coset-sets), with trivial subgroup.
Explicitly, \(B=Z^*Z\le h B_0\) for its identity coefficient \(B_0\) by Cauchy–Schwarz.
Thus \(\mathrm t(B(I+tB)^{-1})\ge\mathrm t(B_0(I+thB_0)^{-1})\) by inverse order and the formula for the trace against a constant matrix.
Integration for \(0\le t\le1\) gives \(h\Phi_G(Z)\ge\operatorname{Tr}\log(I+hB_0)\), and \(B_0\ge Z_g^* Z_g\).
Applying (4) and the recovery after (5) now proves (3).

For the signed additions use [C2488 (9)](Yin_C_A2488_v1.md#size-of-the-two-factors), which bounds \(\Phi_G(Z)\) by the number of additions times \(\log5\) plus \(b\log2\).
A modular scalar circuit on the listed coefficients lifts over the integers gate by gate, with at most a constant times \(b\) extra additions to assemble the group output.
The same reasoning applies to a fixed list consisting just of the required opposite-sign coefficients in C2484.
This proves the claimed costs and leaves the fixed-order determinant questions open.

## Current assessment

[Selected decision](#decision-reviewed-opposite-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T17:01 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uncollected products, the two opposite products after collection, complementary numerators, changes of basis and circuit costs. |
| argument | [Argument](#argument) | Sandwich identities, two decompositions, Euclidean triangle geometry and coefficient extraction. |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | The two factor lists, point structure, diagonal normalization (9), links and the central extension. |
| dependency | [C2487](Yin_C_A2487_v1.md#decision-reviewed-diffuse-rank) | Full and punctured complexes, link girths, central quotient and normalization of (7). |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Euclidean metric and CAT(0) universal cover under the given link assumptions, central presentation and tree change. |
| dependency | [C2488](Yin_C_A2488_v1.md#decision-reviewed-factor-cost) | Comparison with individual costs, coefficient inequality in (2) and gate count (9). |

### Decision reviewed-opposite-products

| Field | Value |
| --- | --- |
| date | 2026-12-30T17:06 |
| status | proved |
| reason | The unit coefficient yields the rank estimate for the uncollected products. The opposite signs distinguish lifts of the two shortened paths, and the two masks recover the missing blocks. The scalar modular circuit count uses signed binary additions, copying and zero. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uncollected products, the two opposite products after collection, complementary numerators, changes of basis and circuit costs. |
| argument | [Argument](#argument) | Sandwich identities, two decompositions, Euclidean triangle geometry and coefficient extraction. |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | The two factor lists, point structure, diagonal normalization (9), links and the central extension. |
| dependency | [C2487](Yin_C_A2487_v1.md#decision-reviewed-diffuse-rank) | Full and punctured complexes, link girths, central quotient and normalization of (7). |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Euclidean metric and CAT(0) universal cover under the given link assumptions, central presentation and tree change. |
| dependency | [C2488](Yin_C_A2488_v1.md#decision-reviewed-factor-cost) | Comparison with individual costs, coefficient inequality in (2) and gate count (9). |
| review | [R2556](../audits/reviews/Yin_R_A2556_v1.md#finding) | Independent check of both cost bounds including the label separation, allowed basis changes and gate models. |
