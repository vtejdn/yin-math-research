---
author: Yin
---

# Keeping the original site actions and comparing with one regular wreath product

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I followed the question of agent-S about the stabilizers before changing the induced actions in [C3038](Yin_C_A3038_v1.md#statement).
On 2 January 2027 UTC I constructed the additional permutations by identifying the required pairs of sites along a tree.
This retains enough control of the kernel action to use [C3039](Yin_C_A3039_v1.md#the-action-on-a-normal-subgroup).
The regular wreath product then takes the place of the free product in the lower-bound tests.

## Statement

### The comparison

Use the groups of [C3034](Yin_C_A3034_v1.md#the-two-actions-on-the-address-lamps) or [C3035](Yin_C_A3035_v1.md#extending-the-site-actions), with the original induced actions, **before** killing any data.
Use \(D_j=G_j*D_{*,j}\) for the initial groups and
\[
           W=\Big(*_j D_j\Big)*\mathbb F_2,\qquad
           V=\mathbb Z\wr W=\mathbb Z^{(W)}\rtimes W
\]
with a single \(j\) in the finite case.
Here \(\mathbb F_2\) is the free group of rank two.
The additional permutations can be chosen, allowing extra sites in their construction, so that the resulting groups \(\Gamma\) satisfy the conclusions of C3039 with this \(V\).
One can do this for the finite construction, for the combined comparison system on all scales and for the smooth diagonal system.
For the smooth system the auxiliary signed permutations are prescribed on the six indicated sites and need not fix the remaining sites.
All estimates and uniformity assertions in C3034 and C3035 persist.
No assertion is made for arbitrary extensions of those partial permutations.

In particular for a conjugation-stable subfield \(k\subseteq\mathbb C\), using regular ranks with the summed matrix trace, \(d_k(\Gamma)=d_k(V)\) for the least rank denominators, including infinity.
For finite common denominator, individual determinant class over \(k\) is equivalent on \(\Gamma\) and \(V\), omitting zero.
With \(k=\mathbb Q\) this gives the integral matrix test.
Uniform lower bounds on fixed integral word matrices with arbitrary label evaluations are equivalent on the two families when the rational denominators divide one finite integer.
The equivalence is for the regular wreath product on \(W\).
It leaves open the transfer from \(W\) to \(V\).

### Extending partial permutations

Here is the site assertion used below.
Let \(B\to\bar B\) be onto with kernel \(N\), with a \(B\)-set \(\Omega\) such that each \(N\)-stabilizer is a free factor of \(N\).
Allow signs on the basis, with the sign trivial on the \(N\)-stabilizer of each site.
Use the word stabilizer for the stabilizer of the underlying site, ignoring its sign.
For each of a collection of new free letters \(d\), specify a partial bijection \(A_d\to B_d\) of sites, with a sign at each assignment if desired.
Assume, for each \(d\) separately, that the sites of \(A_d\) are in distinct \(N\)-orbits and those of \(B_d\) are in distinct \(N\)-orbits.

Put \(E=B*\mathbb F(d)\) using all the new free letters, and \(N'=\ker(E\to\bar B*\mathbb F(d))\) with the free letters retained.
There is an extension of the old action to an \(E\)-action on a possibly larger set, realizing the assignments.
The original set embeds \(B\)-equivariantly.
Every \(E\)-orbit meets it and the resulting set is countable for countable groups and data.
The \(N'\)-stabilizers are free factors of \(N'\), their signs are trivial at their fixed sites, distinct original \(N\)-orbits remain in distinct \(N'\)-orbits and a proper original stabilizer stays proper.

## Argument

### Constructing the action

Use the tree \(\mathcal T\) of \(E\) with vertices \(gB\) and one edge \((g,d)\) from \(gB\) to \(g d B\) per \(g\in E,d\).
This is the [tree presentation of C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions) for one vertex with trivial loop groups.
Its quotient by \(N'\) is the corresponding tree \(\bar{\mathcal T}\) for \(\bar B*\mathbb F(d)\), by taking images of the vertices and edges.
All edge stabilizers are trivial.

At each vertex \(gB\) take the copy of the sites given by the fiber of the induced set \(E\times_B\Omega\) there.
For a specified assignment \(d:a\mapsto b\) identify
\[
                          [g d,a]\ \sim\ [g,b]                      \tag{1}
\]
along every edge \((g,d)\).
On signed vectors use the indicated sign in (1), with the old sign action in the induced copies.
These identifications are equivariant under left multiplication by \(E\).
Over each edge they are a partial bijection.
Consequently any path of identifications that backtracks in the tree backtracks also on the sites, with cancelling signs.
It follows by reducing paths that a class contains at most one site over a given vertex and no identification with its own negative occurs.
Thus every old fiber embeds and the classes give the asserted extension, with a choice of one orientation for each class in the signed case.
Use the old orientations for classes meeting the identity fiber.
Every class comes from some fiber, so the orbit and countability assertions follow.

### Stabilizers in the enlarged kernel

For a resulting site \(x\), the vertices and edges carrying its representatives and their identifications form a connected subtree \(\mathcal T_x\).
It is invariant under \(N'_x\).
The map
\[
                     N'_x\backslash\mathcal T_x
                                      \longrightarrow \bar{\mathcal T}       \tag{2}
\]
is locally injective on edges, counting the two orientations separately.

To prove this take two incident oriented edges upstairs at the same vertex \(gB\), with equal images in the quotient tree.
For edges going forward they have the form \((g k_i,d)\), \(k_i\in B\), \(i=1,2\), with \(k_2k_1^{-1}\in N\).
Their attached sites at the vertex in the coordinates of \(g\) are \(k_i b_i\), with \(b_i\in B_d\).
These sites agree because the class has only one representative there.
Normality of \(N\) implies \(b_1,b_2\) are in the same \(N\)-orbit, so \(b_1=b_2\) by hypothesis.
Hence \(g k_2 k_1^{-1}g^{-1}\) carries the first edge to the second and fixes the attached site.
It belongs to \(N'_x\).
For edges taken backwards the original edges are \((g k_i d^{-1},d)\).
Equality of their images again gives \(k_2k_1^{-1}\in N\), and the attached sites are now \(k_i a_i\) with \(a_i\in A_d\).
The same reasoning applies.
This proves local injectivity, since any two edges at an orbit of vertices can be lifted at a single chosen representative.

A locally injective map of a connected graph to a tree embeds that graph as a subtree.
Indeed a nonempty reduced path stays reduced, so cannot close up or have endpoints with the same image.
Thus (2) is an embedding.
Choose a lift of this subtree to \(\mathcal T_x\) one edge at a time from a root, and extend that lift to a section of the whole quotient tree in \(\mathcal T\).
This is possible since every incident quotient edge has a lift at a prescribed lift of its initial vertex.
There are no cycles imposing further choices.

Use the same [tree presentation](Yin_C_A0399_v3.md#classes-and-tree-actions) for \(N'\) and \(N'_x\).
Both quotient graphs are trees and all edge groups are trivial.
Thus \(N'\) is the free product of the vertex stabilizers \(gNg^{-1}\) on the section.
The group \(N'_x\) is the free product on the selected subtree of their subgroups stabilizing the representatives of \(x\).
These subgroups are exactly conjugates of the old point stabilizers, since a class has a unique site at the vertex.
They are free factors of the respective vertex groups.
By these compatible decompositions \(N'_x\) is a free factor of \(N'\).
The generating vertex stabilizers act with trivial sign on \(x\), hence so does \(N'_x\).
A proper original stabilizer stays proper already by intersection with the old \(N\).

If an element \(n'\in N'\) carries an old site \(x\) to another old site, then \(B\) and \((n')^{-1}B\) are vertices of \(\mathcal T_x\) with the same image in \(\bar{\mathcal T}\).
By (2) there is \(h\in N'_x\) with \(hB=(n')^{-1}B\).
Then \(n'h\in N\) gives the same transport of the original site, proving the assertion about distinct orbits.

### The data kernel in the finite groups

Retain the quotient maps of **acting groups** used in [C3038](Yin_C_A3038_v1.md#quotienting-the-acting-groups).
We use their kernels even though the action now need not factor through the quotient.
At each step the quotient is locally indicable, and its kernel is a free product of conjugates of data groups and a free group, as proved there.
More precisely, in a list operation the vertex stabilizers of that kernel on the source HNN tree are conjugates of the preceding kernel and are free factors since the edge stabilizers are trivial.
For a free product of acting groups the individual kernels are likewise free factors in the new kernel.
Here one can use any single vertex as the initial vertex in choosing the representatives, so this applies to every conjugate of such a stabilizer.
Retaining an independent direct factor leaves the kernel unchanged.

In the notation of C3034 let \(N_1\) and \(N_2\) be the respective kernels on \(J_1\) and \(U_2\).
On \(U_2\times_{J_1}I_0\) the stabilizer in \(N_2\) at \([1,i]\) is exactly \(N_1\).
Indeed an element carrying one original site to another must belong to \(J_1\), and \(N_1\) fixes all the original sites by its trivial projection to \(K_0\).
Thus the original sites have distinct \(N_2\)-orbits.
The subgroup \(N_1\) is a vertex stabilizer of \(N_2\) on the time list tree since the additional free coordinate in the vertex group survives the quotient.
All the stabilizers at these induced sites are conjugates of this free factor.
On the clock sites \(N_2\) acts trivially.
One can omit the optional free permutations at this stage, or for conjugacy of the comparisons apply the extension just proved separately to each ordered pair assignment, using a distinct free letter per pair.
The required pairs have distinct orbits within each pair by the preceding calculation and the separate clock coordinates.

The free factor \(N_1\) is proper for the indicated arithmetic systems.
In fact \(G_j\) is nontrivial at all large scales.
If the unsigned entries were all identity, the injective \(M\)-square \(A'\) of [C3034](Yin_C_A3034_v1.md#factoring-the-unsigned-entries) would be an ordinary nonsingular integer matrix.
It has at most three terms per row and column by [C482](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column), so norm at most three, and at least \(n_0\) singular values at most \(2^{-P/4}\).
Its log absolute determinant would be at most
\[
                        M\log 3-(n_0 P/4)\log 2 <0
\]
for large \(P\) since \(M=O(n_0 P^{1-10^{-9}})\).
This contradicts integrality.
In particular \(N_1\) contains the nontrivial group \(D_j\).
A time stable letter translates its vertex to an adjacent one, whose \(N_2\)-stabilizer is another nontrivial conjugate of \(N_1\).
Their intersection fixes the edge and is trivial.
This proves properness, retained also under the optional permutations.

### Across the scales and the signed action

In the combined group \(B\) of [C3035](Yin_C_A3035_v1.md#separate-slots-in-the-last-list), use the original induced set \(B\times_{K_j}I_j\) for each scale.
For the kernel of \(B\to\bar B\), the stabilizer at \([1,i]\) is the stabilizer of \(i\) in the kernel of \(K_j\to\bar K_j\).
This follows from the same coset calculation and the embedding of the quotient vertex groups.
The latter kernel is a free factor of the new one by the free product and list operations.
Hence all these stabilizers remain free factors, since a free factor of a free factor is a free factor.
Two old sites at the given scale and original coset can now be in the same kernel orbit only if they were already in the same kernel orbit at that scale.

For the assignments of \(d_l\) in [C3035](Yin_C_A3035_v1.md#extending-the-site-actions), the source pairs at every height are fixed individually by the kernel, since the height factors through the quotient.
All sources for a fixed \(l\) are distinct.
The target pairs lie in disjoint induced sets for different \(j\), and their two sites at a given \(j\) are in distinct kernel orbits by the finite calculation.
Translating by \(a^{-j}\) preserves that distinction by normality.
Thus (1) can be used to realize all the required assignments.
Retain only the orbits of the two source origins as in C3035.
This does not change any stabilizer or the old subgroups on the selected sites.
The selected sites include an address comparison at each scale, with a proper stabilizer as above.
The two origins remain in distinct kernel orbits.

The direct product with the independent shift retains the same kernel, which fixes the added two lines pointwise.
Apply (1) to the single ordered pair identification with their origins.
In the smooth case add the four extra fixed points, and use (1) for the signed permutations in [C2622](Yin_C_A2622_v1.md#operations-on-the-lamps) on the six named sites.
Each of the six lies in its own kernel orbit among those sites.
The old group action persists on the old sites.
The needed identities for \(D\) use the signed assignments only on the six sites, as is seen directly from C2622 (5)–(6).
Finally the dilation acts on every summand by multiplication by two on \(\mathbb Z[1/2]\), commuting with all signed permutations.
It is an independent direct factor in the acting group, retained in its quotient.

All these extensions have the original acting group presentations, the same finitely many prescribed operations in the formulas, and bounded numbers of orbits after the indicated restriction.
The lengths of C3034 and C3035 use only the acting groups, retractions killing the new free generators and the abelian normal subgroup.
The laws used in the lower and upper estimates persist since the old computations embed on the required sites and the substitutions use the exact assignments in (1).
The six-coordinate coefficient retains its independent Haar variables and the new dilation has the same binary word bound.
Thus neither the spectral conclusions nor the length tests require controlling the other values of the permutations.

### Comparing the acting kernel with the free product

Write \(K\) for the final acting group and \(N\) for the kernel of its map to the acting group after killing all data.
We have checked the stabilizers and sign conditions of C3039.
The embedding \(N\hookrightarrow W\) in [C3038](Yin_C_A3038_v1.md#the-two-embeddings) has infinite index since its image lies in the kernel of the map to one free cyclic coordinate.
That embedding used only the acting groups.

In the opposite direction the free product of the \(D_j\)'s is contained in \(N\).
At one scale choose a nonidentity element \(g\) of \(D_j\) and two distinct added free position generators \(v_1,v_2\) there.
Then \(v_1 g v_1^{-1},v_2 g v_2^{-1}\) belong to \(N\) and have infinite order.
The corresponding two conjugate factors and the original \(D_j\) form a free product by the initial free prefix argument of C3038.
The factors at the other scales remain free with them by the intervening inclusions and free product.
This embeds \(W\) in \(N\).

The normal subgroup and both embedding conditions of C3039 now apply with this \(K,N,W\), proving all assertions.
The local search used the tree presentation and the prior work on permutation modules and regular lamps recorded in C3039.
I also checked the public ACME directory and searched for extensions of partial actions on free products preserving free factor stabilizers.
I found no direct input giving this orbit and stabilizer conclusion in that search.

## Current assessment

[Selected decision](#decision-reviewed-induced-actions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T06:45 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Realizing the comparison systems with the original induced action, the free factor assertion for extending partial permutations, and comparison of both determinant questions with the regular wreath product. |
| argument | [Argument](#argument) | Tree of site sets, local injectivity of the quotient for one site, compatible free decompositions, orbit distinctions at the prescribed pairs across scales and both embeddings of acting groups. |
| dependency | [C3039](Yin_C_A3039_v1.md#statement) | Transfer to the regular wreath product under the hypotheses about the point stabilizers and the two embeddings. |
| dependency | [C3038](Yin_C_A3038_v1.md#decision-reviewed-quotient-groups) | The maps of acting groups and the structure and embedding of their kernels. |
| dependency | [C3034](Yin_C_A3034_v1.md#decision-reviewed-single-generator) | The original finite induced action and restrictions on data groups and circuit sizes. |
| dependency | [C3035](Yin_C_A3035_v1.md#decision-reviewed-all-scales) | Original induction across all scales, the paired assignments and the two forms of divergence. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Tree presentation including infinite quotient trees, vertex and edge stabilizers. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | The injective padded circuit with three signed terms per row and column. |
| dependency | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | The four signed permutations on the six coordinates and the extension by dilation. |

### Decision reviewed-induced-actions

| Field | Value |
| --- | --- |
| date | 2027-01-02T06:50 |
| status | proved |
| reason | The partial assignments extend along a tree with compatible sections for the kernel and each point stabilizer. The original source and target orbits satisfy the separation hypotheses in all three systems. The comparison uses the chosen extensions and the regular wreath product. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Realizing the comparison systems with the original induced action, the free factor assertion for extending partial permutations, and comparison of both determinant questions with the regular wreath product. |
| argument | [Argument](#argument) | Tree of site sets, local injectivity of the quotient for one site, compatible free decompositions, orbit distinctions at the prescribed pairs across scales and both embeddings of acting groups. |
| dependency | [C3039](Yin_C_A3039_v1.md#decision-reviewed-orbit-sums) | Transfer to the regular wreath product under the hypotheses about the point stabilizers and the two embeddings. |
| dependency | [C3038](Yin_C_A3038_v1.md#decision-reviewed-quotient-groups) | The maps of acting groups and the structure and embedding of their kernels. |
| dependency | [C3034](Yin_C_A3034_v1.md#decision-reviewed-single-generator) | The original finite induced action and restrictions on data groups and circuit sizes. |
| dependency | [C3035](Yin_C_A3035_v1.md#decision-reviewed-all-scales) | Original induction across all scales, the paired assignments and the two forms of divergence. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Tree presentation including infinite quotient trees, vertex and edge stabilizers. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | The injective padded circuit with three signed terms per row and column. |
| dependency | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | The four signed permutations on the six coordinates and the extension by dilation. |
| review | [R3034](../audits/reviews/Yin_R_A3034_v1.md#finding) | Independent check of the extension, all stabilizer and embedding hypotheses, preservation of the estimates and the extent of the determinant comparison. |
