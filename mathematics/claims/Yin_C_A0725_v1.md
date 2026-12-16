---
author: Yin
---

# Changing the coefficient field of the projection comparison

On 16 December 2026 UTC I investigated the coefficient hypothesis in the [complex comparison of C724](Yin_C_A0724_v1.md#statement).
For an arbitrary subgroup the input projection can be measurable and need not admit any transport of its scalar coefficients.
The point is that the two lattices in the comparison can be interchanged.
After that interchange the input is defined over the smaller field.
The argument uses the [two reductions of C714](Yin_C_A0714_v1.md#two-reductions-of-finite-equations) and the [rank strata of C128](Yin_C_A0128_v1.md#statement).

This serves [A0005](../tasks/Yin_T_A0005_v1.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract), [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract) along [S45](../strategies/Yin_S_A0045.md#route) and [S24](../strategies/Yin_S_A0024.md#route).

## Statement

Let \(H\le G\) be any discrete groups and \(K\subseteq\mathbb C\) a subfield stable under complex conjugation.
Use left convolution, canonical trace and its sum \(\operatorname{tr}\) on matrix diagonals, the group von Neumann algebra \(M_G\) and its affiliated algebra \(U_G\).
Write \(R_K(G)\) and \(E_K(G)\) for the actual regular closure of \(KG\) in \(U_G\) and its rank closure.
Subspaces in a fixed number of coordinates are given by projections over \(M_G\).
Use \(d(V)=\operatorname{tr}P_V\), and \(\rho(V,W)=\operatorname{rk}(P_V-P_W)=d(V)+d(W)-2d(V\cap W)\).
A subspace over a ring means its orthogonal projection has entries there.
Use the filtration comparison in [C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices) with \(E_K(H)\), \(E_K(G)\) as the two rings of trials, still allowing every input over \(M_H\).

Let \(\mathscr S=\operatorname{Aut}(\mathbb C/K)\).
Suppose
\[
           \operatorname{rk}_G(\sigma B)=\operatorname{rk}_G B
                     \quad(\sigma\in\mathscr S,\ B\text{ any finite
                      rectangular matrix over }\mathbb CG).        \tag{1}
\]
Here \(\sigma\) acts on the displayed group coefficients.
This holds for every such \(K\) under \(D(G)\), the determinant bound of [C476, part 2](Yin_C_A0476_v1.md#statement).
It also holds for \(K\) containing the [common field in C497](Yin_C_A0497_v1.md#statement) for either class containing \(G\).
No denominator assumption is imposed.

1. The action by transport of finite equations and rank limits on \(E_{\mathbb C}(G)\) and its subspaces has fixed ring and fixed subspaces precisely \(E_K(G)\) and the subspaces over \(E_K(G)\), respectively.
   The action on subspaces means taking the transported range, not applying a map presumed to preserve the adjoint to an orthogonal projection.
   For a subspace \(V\) over \(E_{\mathbb C}(G)\) one has
   \[
     \inf_{W\ {\rm over}\ E_K(G)}\rho(V,W)
       \le \sup_{\sigma\in\mathscr S}\rho(V,\sigma V)
       \le 2\inf_{W\ {\rm over}\ E_K(G)}\rho(V,W).                   \tag{2}
   \]
   In particular
   \[
                    E_K(G)\cap E_{\mathbb C}(H)=E_K(H).
                                                                    \tag{3}
   \]
2. If the complex filtrations agree for \(H\le G\), then the filtrations over \(K\) agree there and
   \[
      \begin{split}
         E_K(G)\cap U_H&=E_K(H),\\
         s(\mathbb E_H P)&\text{ is over }E_K(H)
                      \qquad(P\text{ any matrix projection over }E_K(G)),\\
         E_K(G)\otimes_{E_K(H)}U_H&\longrightarrow U_G
                            \quad\text{is injective by multiplication}.
      \end{split}                                                    \tag{4}
   \]
   The subgroup expectation is applied entrywise and \(s\) denotes support.
   In particular if \(D(G)\) holds then (4) and equality of filtrations hold for **all** such fields at every virtually abelian subgroup by [C716](Yin_C_A0716_v1.md#statement).
   For torsion-free abelian \(H\) the smaller ring \(E_K(H)\) is \(\operatorname{Frac}(KH)\).
3. Even without (1), the symmetric criterion in (6) below holds for the filtrations over any such \(K\), and the approximation estimate (7) holds directly for a family of finite equations.

## Interchanging the lattices

In one fixed size take complete sublattices \(\mathcal A,\mathcal B\) of the projection lattice and a common complete sublattice \(\mathcal C\subseteq\mathcal A\cap\mathcal B\), all containing zero and the identity.
Use
\[
       \phi_{\mathcal L}(p,t)=
          \max_{W\in\mathcal L}\{d(W\cap p)-t d(W)\},
                         \qquad 0<t<1 .
\]
Identify \(p\) with its range.
Use the largest optimizer \(p_t^{\mathcal L}\).
The [maximization argument of C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) uses just completeness with ambient meets and joins, the dimension formula and continuity on monotone nets.
In particular
\[
  \int_0^1 d(p_t^{\mathcal L})\,dt=d(p),\qquad
  d(p\cap W)\le\int_0^1 d(p_t^{\mathcal L}\cap W)\,dt
                                               \quad(W\in\mathcal L). \tag{5}
\]
For \(\mathcal C\subseteq\mathcal A\), equality of the two value functions for all parameters at \(p\) is equivalent to equality of the optimizers almost everywhere, by continuity of the values and uniqueness outside a countable set.

We have the equivalence
\[
  \left(\phi_{\mathcal A}(p,t)=\phi_{\mathcal C}(p,t)
                     \quad(p\in\mathcal B,\ 0<t<1)\right)
     \quad\Longleftrightarrow\quad
  \left(\phi_{\mathcal B}(W,t)=\phi_{\mathcal C}(W,t)
                     \quad(W\in\mathcal A,\ 0<t<1)\right).         \tag{6}
\]
Indeed under the left assertion apply (5) with \(\mathcal L=\mathcal A\), \(W\in\mathcal A,\ p\in\mathcal B\).
Then
\[
   d(W\cap p)-t d(p)
       \le\int_0^1\!\big(d(W\cap p_s^{\mathcal C})
                                  -t d(p_s^{\mathcal C})\big)\,ds
       \le\phi_{\mathcal C}(W,t).
\]
Maximize over \(p\) and use inclusion for the reverse inequality.
Interchange \(\mathcal A,\mathcal B\) to prove the converse.
In the intended application take the subspaces over \(E_K(G), M_H,E_K(H)\), respectively.
These are complete in the required sense by [C417](Yin_C_A0417_v1.md#operations-and-limits), since the relative inverse identity, closedness under matrix operations and the passage to monotone rank limits work over every conjugation-stable field.

## An estimate for a finite system

For a fixed matrix \(B\) over \(\mathbb CH\) and a coordinate selector \(D\) write \(W_\sigma\) for the closed coordinate image \(D\ker(\sigma B)\), viewed in the ambient group.
Closed coordinate images correspond to actual images on affiliated columns by relative inversion.
No rank invariance is required in this section.
For **any** input projection \(P\) over \(M_G\) in the selected size,
\[
    \inf_{V\ {\rm over}\ R_K(H)}\rho(P,V)
                    \le\sup_{\sigma\in\mathscr S}\rho(P,W_\sigma).  \tag{7}
\]
Use the finitely generated extension \(L/K\) generated by the coefficients of \(B\).
Take a finite transcendence basis \(t=(t_1,\ldots,t_b)\) and a power basis for the finite separable extension \(L/K(t)\) of degree \(s\).
Write the coefficients of \(B\) as multiplication matrices in this basis and clear a common denominator.
This gives a matrix \(C(x)\) over \(KH\) polynomial in \(b\) scalar variables, using \(s\) copies of the coordinates, as in the [product basis calculation of C714](Yin_C_A0714_v1.md#rational-approximation-on-the-fixed-group).
Use block selector \(D_s\) on these copies.

At \(x=t+c\) with \(c\in\mathbb Q^b\) the substitution is an automorphism of \(K(t)\) fixing \(K\).
It has \(s\) extensions from \(L\) into \(\mathbb C\), all extending to automorphisms of \(\mathbb C\) fixing \(K\).
Indeed choose roots of the transformed primitive polynomial.
Each image field and \(L\) have the same residual transcendence degree in \(\mathbb C\), that over \(K(t)\), since both fields are algebraic over \(K(t)\).
Match bases and extend to the algebraic closures as in [C717](Yin_C_A0717_v1.md#extension-of-embeddings-and-the-rational-matrix), or [Hungerford, V.3.8](../literature/pdf/Hun74.pdf#page=286).
This also applies to an uncountable \(K\).
No denominator used in clearing vanishes here because \(t+c\) remains independent over \(K\).

At each of these points the scalar evaluation matrix on the power basis carries the space \(W(x)=D_s\ker C(x)\) to the direct sum of the \(W_\sigma\) for the \(s\) extensions.
It preserves the range of \(P^{\oplus s}\) by mixing identical copies.
It preserves dimensions of images and intersections since it is invertible.
Consequently
\[
        \rho(P^{\oplus s},W(x))\le s\sup_\sigma\rho(P,W_\sigma)
                                              \qquad(x\in t+\mathbb Q^b).
\]
Use the distance formula of [C714 (7)](Yin_C_A0714_v1.md#discarding-extra-circle-variables), which here reads
\[
 \rho(P^{\oplus s},W(x))
   =s d(P)+\nu(C(x))+\nu\binom{C(x)}{D_s}
                 -2\nu\binom{C(x)}{(1-P^{\oplus s})D_s},           \tag{8}
\]
with \(\nu\) nullity.
For each of the three terms one can approach its minimum simultaneously on any Zariski dense set by [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring).
Indeed keeping each term below its minimum plus any fixed positive error requires avoiding just three proper closed sets, by applying the rank assertion to its matrix with bounded coefficients in \(M_G\).
Thus the expression using all three minima satisfies the preceding upper bound since the translates \(t+\mathbb Q^b\) are dense in this topology.
Approach the same number on \(\mathbb Q^b\), also Zariski dense.
For \(b=0\) the single specialization suffices throughout.
The original cleared system over \(KH\) makes sense at every rational tuple, even if a denominator vanishes there.

At a rational tuple the projection onto \(W(x)\) is over \(R_K(H)\).
By [C714 (6)](Yin_C_A0714_v1.md#discarding-repeated-coordinates) one of the \(s\) successive coordinate images has distance from \(P\) at most \(s^{-1}\rho(P^{\oplus s},W(x))\).
Indeed one takes the image on each block after requiring all preceding blocks to be zero.
The dimensions sum to \(d(W(x))\), while the sum of the dimensions of intersections with \(P\) is at least \(d(W(x)\cap P^{\oplus s})\).
These images are over \(R_K(H)\) by finite lattice operations.
Sending the errors to zero proves (7).

## Fixed subspaces and fixed elements

Now assume (1).
For a subspace over the actual regular closure of \(\mathbb CG\), use any finite system realizing it as a coordinate image, by [C516 (3)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
Transporting the equations gives a subspace over the same ring.
Dimensions of the selected images and their pairwise intersections are preserved, by writing them as differences of nullities and equating selected outputs in the two systems.
Here use the affiliated image interpretation as in [C714](Yin_C_A0714_v1.md#convergence-and-independence-of-the-equations).
Thus the transport is independent of the equations, preserves order and distance, and extends to the subspaces over \(E_{\mathbb C}(G)\).
The latter form a complete metric space by the tail join and meet argument of C714.
All actions have inverses and preserve intersections and dimensions.
The subspaces over \(E_{\mathbb C}(H)\) are carried to themselves as a family since equations over the subgroup have unchanged ranks on inclusion and the transported equations are again supported there.
Subspaces over \(E_K(G)\) are fixed since the finite systems for their approximants may be taken over \(KG\).

Take \(V\) over \(E_{\mathbb C}(G)\) and an approximation \(W\) over \(R_{\mathbb C}(G)\) within \(\epsilon\) in \(\rho\).
Use (7) for the group \(G\) itself and a system for \(W\).
The resulting infimum for input \(V\) is at most
\[
           \sup_\sigma\rho(V,\sigma W)
                    \le\sup_\sigma\rho(V,\sigma V)+\epsilon .
\]
This proves the first inequality in (2), and the reverse estimate follows from the triangle inequality and the isometry fixing subspaces over \(E_K(G)\).
By rank closedness the fixed subspaces are exactly those over \(E_K(G)\).
In particular on a subgroup the same conclusion holds, by (1) there.

Transport on elements is defined by transporting their graphs.
Having zero intersection with the vertical subspace and full projection to the inputs is preserved by the same rank conditions on finite equations.
The operators so obtained are over the actual regular closure for the finite systems, by graph recovery.
Sums, products, identities and all matrix ranks are transported by using the corresponding combined equations, as in C714 before its use of a field assumption on an intersection.
For rank limits the graph distance is twice the rank distance of operators and the operations are continuous.
This proves the asserted ring action with the transported graphs.
The fixed graphs are precisely those over \(E_K(G)\), and a graph is over this ring exactly when its operator is, by recovery by relative inversion.
This proves the fixed ring assertion.
Restriction to \(H\) immediately gives (3).
The action used on ranges agrees with transport on subspaces by using the graph with selected output, then continuity of taking ranges in rank distance.
There is no requirement that the image of a self-adjoint idempotent be self-adjoint.

## Subgroup comparison

Assume equality of complex filtrations for \(H\le G\).
For \(W\) over \(E_K(G)\), the right side of (6) at the complex field gives
\[
                     \phi_{M_H}(W,t)=\phi_{E_{\mathbb C}(H)}(W,t),
\]
where a ring in the subscript denotes its lattice of subspaces.
The largest maximizing subspace on the right is fixed under \(\mathscr S\).
In fact the input \(W\) is fixed, and on this trial set the action preserves dimensions, intersections with \(W\) and order.
It is unnecessary to act on the full lattice over \(M_H\).
The fixed subspace assertion puts this maximizer over \(E_K(H)\).
So we can replace the right side by \(\phi_{E_K(H)}(W,t)\).
Use (6) in reverse at the field \(K\) to obtain equality of the filtrations.

For (4) repeat the consequence of [C417 (10)](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) over \(K\).
In detail the least subgroup subspace above \(W\) is \(p=s(\mathbb E_H P_W)\) by faithfulness of the expectation.
By (5) with trials over \(E_K(G)\), the integral of the dimensions of \(W\cap p_t^{E_K(H)}\) equals \(d(W)\).
Hence \(W\) and therefore \(p\) lie under these subgroup optimizers almost everywhere.
Their dimensions integrate to \(d(p)\), so they equal \(p\) almost everywhere.
This proves the support assertion.
Applying it to graphs gives the intersection.
For a row \(X\) over \(E_K(G)\), the largest subgroup projection below its kernel is the complement of the expected support of the orthogonal complement of that kernel.
Call it \(q\), over \(E_K(H)\) by the support assertion.
If \(Xy=0\) for a column over \(U_H\), its range lies under \(q\).
Thus \(qy=y\) and \(Xq=0\), making the tensor represented by the row and column zero by balancing.
This proves injectivity.
The assertion for a torsion-free abelian subgroup uses full support of any nonzero Laurent polynomial and distance one between distinct elements of \(\operatorname{Frac}(KH)\), as in [C552](Yin_C_A0552_v1.md#intersections-and-countable-groups).

The argument extends the comparison under the input (1).
It does not prove (1) over arbitrary fields without a hypothesis on the ranks.
The specialization in (7) lets the error tend to zero.
It need not produce one specialization with zero error, so the fixed ring assertion is for the rank closure.

## Current assessment

[Selected decision](#decision-reviewed-changes-of-field)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:07 |
| status | open |
| reason | Check the dual lattice criterion without coefficient transport, the approximation using translates of a transcendence basis and the distinction between transported ranges and projected operators. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank invariance hypothesis, subgroup and fixed-ring formulas, coefficient comparison, distance and hypotheses of the two unconditional assertions. |
| argument | [Lattices](#interchanging-the-lattices) | Symmetric comparison (6) by integration on the two trial sets. |
| argument | [Systems](#an-estimate-for-a-finite-system) | Estimate (7) for arbitrary measurable input, extension of embeddings, (8) and rational specialization. |
| argument | [Fixed points](#fixed-subspaces-and-fixed-elements) | Transport on subspaces, rings and rank limits, (2) and (3). |
| argument | [Subgroup](#subgroup-comparison) | Changing only the fixed input, then applying (6) in reverse to get (4). |
| dependency | [C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Existence, uniqueness and integration of optimizing projections, operations and consequences in (4). |
| dependency | [C714](Yin_C_A0714_v1.md#two-reductions-of-finite-equations) | Successive subspaces, scalar basis, distance by three nullities, transport and completeness of the rank metric. |
| dependency | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Zariski closed sublevels of rank with arbitrary bounded coefficients. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite equations of regular graphs over the indicated fields. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Part 2 for the determinant hypothesis on one group. |
| dependency | [C497](Yin_C_A0497_v1.md#statement) | The common field sufficient for (1) without a determinant bound. |
| dependency | [C716](Yin_C_A0716_v1.md#statement) | Application to virtually abelian subgroups. |
| dependency | [C552](Yin_C_A0552_v1.md#intersections-and-countable-groups) | Torsion-free abelian coefficient field. |
| support | [C717](Yin_C_A0717_v1.md#extension-of-embeddings-and-the-rational-matrix) | Extension by matching transcendence bases. |
| support | [Hungerford](../literature/pdf/Hun74.pdf#page=286) | V.3.8 on splitting fields. |

### Decision reviewed-changes-of-field

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:15 |
| status | proved |
| reason | Interchanging the lattices allows the projection over the smaller field to remain fixed in the one use of transport. The approximation estimate on systems uses rational translates and two dense sets without any assumption of preservation of adjoints. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank invariance hypothesis, subgroup and fixed-ring formulas, coefficient comparison, distance and hypotheses of the two unconditional assertions. |
| argument | [Lattices](#interchanging-the-lattices) | Symmetric comparison (6) by integration on the two trial sets. |
| argument | [Systems](#an-estimate-for-a-finite-system) | Estimate (7) for arbitrary measurable input, extension of embeddings, (8) and rational specialization. |
| argument | [Fixed points](#fixed-subspaces-and-fixed-elements) | Transport on subspaces, rings and rank limits, (2) and (3). |
| argument | [Subgroup](#subgroup-comparison) | Changing only the fixed input, then applying (6) in reverse to get (4). |
| dependency | [C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Existence, uniqueness and integration of optimizing projections, operations and consequences in (4). |
| dependency | [C714](Yin_C_A0714_v1.md#two-reductions-of-finite-equations) | Successive subspaces, scalar basis, distance by three nullities, transport and completeness of the rank metric. |
| dependency | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Zariski closed sublevels of rank with arbitrary bounded coefficients. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite equations of regular graphs over the indicated fields. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Part 2 for the determinant hypothesis on one group. |
| dependency | [C497](Yin_C_A0497_v1.md#statement) | The common field sufficient for (1) without a determinant bound. |
| dependency | [C716](Yin_C_A0716_v1.md#statement) | Application to virtually abelian subgroups. |
| dependency | [C552](Yin_C_A0552_v1.md#intersections-and-countable-groups) | Torsion-free abelian coefficient field. |
| support | [C717](Yin_C_A0717_v1.md#extension-of-embeddings-and-the-rational-matrix) | Extension by matching transcendence bases. |
| support | [Hungerford](../literature/pdf/Hun74.pdf#page=286) | V.3.8 on splitting fields. |
| support | [Hungerford on primitive elements](../literature/pdf/Hun74.pdf#page=313) | Proposition V.6.15(i) and VI.1.3–7 for the power basis and independence arguments. |
| support | [Anantharaman and Popa](../literature/pdf/AP18.pdf#page=43) | Proposition 2.4.5 on dimensions, supports in §7.2 and expectations in §9.1. |
| support | [Jaikin-Zapirain](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular matrix rings and relative inverses. |
| review | [R676](../audits/reviews/Yin_R_A0676_v1.md#finding) | All three parts with the separate hypotheses of (1), (3), (4) and the unconditional statements (6) and (7). |
