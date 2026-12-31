---
author: Yin
---

# Exact transfer of ranks along changing edge isomorphisms

For A0006 v2 on S49, [C2738](Yin_C_A2738_v1.md#transferring-the-factorization) uses the division rings generated inside the edge groups.
We allow arbitrary edges by using coefficients from torsion-free overgroups as in [C2740](Yin_C_A2740_v1.md#two-choices-of-scalars).
For fixed vertices the only additional identities that must persist are scalar identifications along individual edges.

## Statement

### Limit data

Assume complex strong Atiyah on all torsion-free groups.
Thus ranks of complex group-ring matrices on those groups are integers for left convolution and the regular probability trace summed over the matrix diagonals.
Use countable torsion-free groups, \(U_G\) the affiliated algebra of \(\mathcal N(G)\), and \(D_G\) the division closure of \(\mathbb C G\) there.
Write
\[
           E_G=\{f\in U_G:\ f\in D_L\text{ for some countable
                             torsion-free overgroup }L\ge G\}.
\]
All subgroup embeddings use the associated embeddings of affiliated algebras.

Fix a finite connected graph, one orientation per edge, a spanning tree and vertex groups \(A_v\).
At an edge \(e\) from \(w\) to \(v\), including a possible loop, use an isomorphism
\[
                \theta_e:C_e\le A_w\ \longrightarrow\ B_e\le A_v .
\]
In the fundamental group \(\Gamma\) write \(t_e c t_e^{-1}=\theta_e(c)\), with \(t_e=1\) for tree edges.
Consider varying data indexed by \(i\), with these vertices fixed and the indicated data as limit.
Require eventual agreement on membership of each fixed vertex element in each incident subgroup.
For each element in the limiting domain require eventual equality of its images under the varying maps with its image at the limit, and likewise for inverse maps.
This implies convergence on all words in fixed vertex elements and the edge letters.

### Scalar tests

The following two assertions are equivalent.

1. For every fixed finite rectangular matrix of finite sums of products of coefficients in the vertex rings \(E_{A_v}\) and edge letters and their inverses, its actual ranks in \(U_{\Gamma_i}\) eventually equal its rank in \(U_\Gamma\).
2. For every \(e\) and each \(f\in E_{C_e}\) one has eventually
   \[
        f\in U_{C_{e,i}}\quad\text{and}\quad
                           \theta_{e,i}(f)=\theta_e(f)               \tag{1}
   \]
   using the fixed vertex algebras and the induced isomorphisms of affiliated algebras.

A sufficient condition for 2 is that each coefficient in \(E_{C_e}\) be supported on some finitely generated subgroup of \(C_e\), in the sense of affiliation over that subgroup.
Here only the **limiting** edge groups are tested.
For an edge identifying the same subgroup on both sides by the identity, with only that subgroup varying, (1) just requires eventual containment of the smallest supporting subgroup for each coefficient in the limit edge ring.

### A consequence for integral matrices

Suppose also the equivalent conditions of [C2733](Yin_C_A2733_v1.md#marked-groups-and-low-mass) on uniformity below one unit of small spectral mass.
Then on any such sequence satisfying 2, the omitted-zero logarithmic integrals of every fixed integral word matrix in fixed vertex elements and edge letters have a common finite lower bound, including the limit.
The assertion holds over a compact family of such data if the sufficient support condition above holds at every point.
Use the topology of the indicated membership and image tests.
No numerical estimate follows just from this compactness argument.

## Argument

### Coefficients and supports over an arbitrary edge

By [C2740](Yin_C_A2740_v1.md#the-rings-and-the-smallest-subgroup), all \(E_G\) are division rings, closed under adjoints, and \(E_G\cap U_H=E_H\) whenever \(H\le G\).
They are preserved by group isomorphisms, by transporting the realizing embeddings.
Any finite set of elements of \(E_G\) can be realized together by taking an amalgam of the realizing groups over \(G\).
For the resulting group \(L\), finite matrices over \(D_L\) have their relative inverses over \(D_L\) and have integer ranks.
By restriction to \(U_G\) this gives closure under matrix relative inverses and integer ranks over \(E_G\).
Subgroup inclusions preserve the affiliated operations and ranks by the decomposition on right cosets.

For any projection \(p\in M_n(E_G)\) with \(n\ge1\) and any \(H\le G\), we have
\[
                     s(\mathbb E_H p)\in M_n(E_H),                  \tag{2}
\]
where \(s\) denotes support and \(\mathbb E_H\) is the entrywise trace preserving expectation.
Choose a torsion-free realizing group \(L\) with \(p\in M_n(D_L)\) and form \(n+1\) copies of \(L\) amalgamated over \(H\).
The expectation on \(p\) is unchanged by Fourier restriction.
The ranks of the joins of the first \(j\) copies of \(p\) are integers because each join is the support of a sum of the copies and hence over the division ring in the amalgam.
Starting at zero, two consecutive joins must agree, since the rank cannot exceed \(n\).
As in [C2740](Yin_C_A2740_v1.md#carrying-the-rank-to-a-smaller-edge), permutations then put the common join over \(H\).
It is the least projection over \(H\) dominating \(p\), namely \(s(\mathbb E_H p)\) by faithfulness, proving (2).

The graph groups here are torsion-free since finite-order elements are conjugate into vertices by the [normal form](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop).
For the limiting graph take the vertex rings \(E_{A_v}\) and edge rings \(E_{C_e}\) in [C398](Yin_C_A0398_v1.md#coefficients-and-edge-supports).
The induced identification of the two edge rings is realized by conjugation by \(t_e\), since this holds on the groups and hence on the von Neumann and affiliated algebras.
These rings contain the corresponding regular closures by C2740.
In \(U_\Gamma\) their images and the edge letters lie in \(E_\Gamma\), so the entire regular closure used in C398 lies there too.
Therefore (2) gives exactly hypothesis (H) of C398.
By its [part 4](Yin_C_A0398_v1.md#conclusions), actual rank is inner rank over the algebraic graph of the indicated division rings.

### Factoring at the limit

Assume 2.
Map each fixed vertex ring by its inclusions to the quotient of \(\prod_i U_{\Gamma_i}\) by the ideal of eventually zero sequences.
Map each edge letter by the sequence of corresponding letters.
By (1) the two maps from every edge ring agree after the indicated conjugation in this quotient.
The unit relations on the tree also hold.
Thus these assignments give a homomorphism on the algebraic graph of rings, as in the transfer argument of C2738.
A factorization of our matrix at the limit through size \(r\), its rank there, therefore gives an actual factorization through size \(r\) at every sufficiently large index.
Indeed each of the finitely many entry identities holds eventually.
This gives the upper bound on the ranks, including for \(r=0\).

For the lower bound first take just group-ring matrices.
To reduce one fixed loop in the graph by normal form requires finitely many membership tests and transfers of specified elements across edges, including any needed in identifying whether the reduced loop is trivial.
They all agree eventually under our convergence hypothesis, and the same applies to the corresponding words in the spanning tree presentation.
This proves the asserted word convergence.
The trace moments of the Gram matrices therefore converge, and all their operator norms are uniformly bounded by the fixed template.
Upper semicontinuity of the mass at zero gives the required lower limit of ranks.

For the allowed vertex coefficients choose one fixed countable torsion-free overgroup of each vertex realizing all its coefficients used in the matrix.
Attach that group as a new leaf at the vertex, identifying the whole old vertex group with its indicated copy in the new group.
These new tree incidences are fixed and thus the enlarged markings still converge on every word.
The original groups embed by normal form, preserving the ranks under consideration.
In the enlarged groups each tested coefficient is a fixed rational expression with all inverses taken in its own realizing group.
As in [C2740](Yin_C_A2740_v1.md#one-inverse-comparison-on-the-double), sums and products give an expression \(w A^{-1}v\) for each entry, with \(A\) a group-ring matrix injective at all indices including the limit.
For the matrix as a whole take the diagonal sum \(D\) of these blocks and put the rows and columns in their indicated positions, giving \(W D^{-1}V\).
Eliminating \(D\) gives
\[
        \operatorname{rk}(W D^{-1} V)
         =\operatorname{rk}
            \begin{pmatrix}D&V\\W&0\end{pmatrix}
                    -\operatorname{size}(D).
\]
Thus the lower limit inequality holds for the original matrix.
All the ranks are integral, proving 1.

### Detecting each identification

Conversely apply 1 to \(t_e f t_e^{-1}-\theta_e(f)\) for any \(f\in E_{C_e}\).
It has rank zero at the limit and hence vanishes eventually.
The subgroup \(t_{e,i}A_wt_{e,i}^{-1}\) meets \(A_v\) exactly in \(B_{e,i}\), since these are the two adjacent vertex stabilizers at the indicated lift of the edge in the tree.
Equivalently in the path presentation the path across the edge and back reduces to a vertex element only when the intervening letter belongs to \(C_{e,i}\).
The intersection of the two affiliated algebras is accordingly \(U_{B_{e,i}}\), by taking the bounded graph entries and intersecting their Fourier supports as in C2740.
Thus \(f\) is over \(C_{e,i}\) and its transport equals \(\theta_e(f)\), giving (1).

If \(f\) is supported on a finitely generated part of \(C_e\), its generators eventually belong to \(C_{e,i}\) with the prescribed images.
The maps then coincide on the entire subgroup they generate, hence on its affiliated algebra, giving (1).
The assertion about identity maps follows directly from the definition of the smallest supporting subgroup.

Finally restrict to the finite labels of a fixed integral template.
Their markings converge by word convergence and their groups are torsion-free.
Part 1 and C2733 give bounded negative logarithmic integrals on this sequence, including the limit.
The nonnegative part can be discarded for a lower bound.
The topology of the data has a countable base, by countability of the vertex groups and finiteness of the graph.
Equivalently record on each vertex element either the image or a symbol for nonmembership, for each map and its inverse, with discrete values.
In a compact family any sequence violating a uniform lower bound by tending to \(-\infty\) would therefore have a converging subsequence, contradicting the sequence conclusion.

## Current assessment

[Selected decision](#decision-reviewed-edge-transport)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T12:41 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank continuity for all fixed matrices with the stated vertex coefficients exactly under the scalar edge tests, and the conditional logarithm bound. |
| argument | [Argument](#argument) | Joint realizations, inner rank transfer, lower semicontinuity on enlarged graphs, adjacent stabilizers and local logarithm control. |
| dependency | [C2740](Yin_C_A2740_v1.md#decision-reviewed-nested-doubles) | Division rings from larger groups, support by joins, intersections via graph entries and block inverses. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Normal forms for graphs, injections, convergence and torsion control. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | The setup and part 4 under hypothesis (H) giving the required inner rank. |
| support | [C2738](Yin_C_A2738_v1.md#decision-reviewed-changing-commutations) | Factorizations in the quotient by eventual zero and the earlier special application. |
| dependency | [C2733](Yin_C_A2733_v1.md#decision-reviewed-local-low-mass) | Local uniformity when the ranks agree eventually. |

### Decision reviewed-edge-transport

| Field | Value |
| --- | --- |
| date | 2026-12-31T12:45 |
| status | proved |
| reason | The scalar edge criterion follows in both directions. The review confirms the common coefficient realizations, the support hypothesis for the graph rank formula and the lower limit inequality for affiliated coefficients. The logarithm conclusion uses C2733 beyond the integer rank assumption. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank continuity for all fixed matrices with the stated vertex coefficients exactly under the scalar edge tests, and the conditional logarithm bound. |
| argument | [Argument](#argument) | Joint realizations, inner rank transfer, lower semicontinuity on enlarged graphs, adjacent stabilizers and local logarithm control. |
| dependency | [C2740](Yin_C_A2740_v1.md#decision-reviewed-nested-doubles) | Division rings from larger groups, support by joins, intersections via graph entries and block inverses. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Normal forms for graphs, injections, convergence and torsion control. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | The setup and part 4 under hypothesis (H) giving the required inner rank. |
| support | [C2738](Yin_C_A2738_v1.md#decision-reviewed-changing-commutations) | Factorizations in the quotient by eventual zero and the earlier special application. |
| dependency | [C2733](Yin_C_A2733_v1.md#decision-reviewed-local-low-mass) | Local uniformity when the ranks agree eventually. |
| review | [R2726](../audits/reviews/Yin_R_A2726_v1.md#finding) | Full independent review of the transfer, support test and additional hypotheses for the logarithmic assertion. |
