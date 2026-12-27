---
author: Yin
---

# Exact rank comparison in groups with a fixed point on every tree

For [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) on [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions), the integer-rank assertion asks for the kernel projection of each integer-rank complex group-ring matrix in the actual division closure.
We prove it for a class of permutation actions on graph products.
Given any finitely generated torsion-free group, one of these examples contains it, has a fixed point on every simplicial tree without inversions, has no proper finite-index subgroup and admits no nontrivial direct product decomposition.
Thus the ambient group itself need not have an amalgam or HNN splitting.
A separate application treats a faithful outer action in [C2032 (5)](../claims/Yin_C_A2032_v1.md#statement).

The argument was developed by a delegated researcher for Yin on 27 December 2026 UTC.
The main step is to deform all copies of a vertex group at once, preserving both the trace and the transport relations.
At one endpoint we use letters distributed over several sites.
The translates of a letter supported at just one site can commute with each other, even though a single word using several sites gives the required free product.
All inverses in the comparison matrix can be taken bounded in the original reduced group algebra.
The proof gives no descent of rationality to arbitrary subgroups.

## Statement

For a countable discrete group \(G\) use left convolution, \(M_G=\mathcal N(G)\) with group trace \(\tau\), \(U_G=L^0(M_G)\), and the actual division and star-regular closures \(D_G,R_G\) of \(\mathbb CG\) in \(U_G\).
Call entries in \(D_G\) rational.
Write \(\mathcal B_G\) for the ring obtained from \(\mathbb CG\) by arithmetic, adjoints and scalar inversions at units of \(C_r^*(G)\), as in [C1981](../claims/Yin_C_A1981_v1.md#statement).
Use the sum of traces on the matrix diagonal, with rank equal to the trace of the range projection and nullity \(\nu\) equal to the trace of the kernel projection.
Let \(\mathcal S_G\) be the additive monoid of residues \([r]=r+\mathbb Z\) of the ranks of all finite matrices over \(\mathbb CG\).

Let a countable discrete group \(Q\) act by permutations on a countable simple graph \(\Gamma\), preserving its edges.
Use the same countable vertex group on each orbit, with the indicated identifications transporting elements unchanged.
Write
\[
             B=\mathop{\rm GP}_{v\in\Gamma} H_v,\qquad
             G=B\rtimes Q .
\]
The graph product imposes commutation across edges.
On one orbit take as vertex group \(H=J_1*J_2\), with both factors nontrivial and at least one of order greater than two.
The other orbits are unrestricted.
Suppose a nonempty finite set \(S\) of vertices on the specified orbit has the following properties.

* The graph on \(S\) joining distinct **nonadjacent** vertices of \(\Gamma\) is connected, allowing a singleton.
* No vertex of \(\Gamma\) is adjacent to every member of \(S\).
* The pointwise stabilizer of \(S\) in \(Q\) is trivial.

For every matrix \(A\) over \(\mathbb CG\) of width \(n\) and every \(k\ge1\) there is an \(n\)-by-\(k\) matrix \(Y\) over \(\mathcal B_G\) such that
\[
                      \operatorname{rk}(A Y)=\min(k,\operatorname{rk} A).
                                                                    \tag{1}
\]
One \(Y\) works for any finite list of inputs of that width.
Consequently, for every matrix \(X\) over \(D_G\),
\[
         \pi_{\ker X}\ \text{rational}\quad\Longleftrightarrow\quad
                    [-\operatorname{rk}X]\in\mathcal S_G .           \tag{2}
\]
In particular this holds with a rational kernel projection whenever the numerical rank is rational.
For a finitely generated torsion-free \(G\) the [consequences of C1985 (6)](../claims/Yin_C_A1985_v1.md#changes-of-the-original-group) apply.
An affiliated element is rational exactly when the original finite-rank equation with both fractions has a solution for which the relation matrix has rational numerical rank.
Complete deletion is equivalent to \(\mathcal S_G\) being a subgroup.

The same assertions hold with any of the following extensions.

1. For the distinguished vertex group one can also take any group under the hypotheses of [C2010 (2)](../claims/Yin_C_A2010_v1.md#statement) or [C2017 (1)](../claims/Yin_C_A2017_v1.md#statement), including the other hypotheses in the respective statements.
   The construction with trivial pointwise stabilizer can itself be iterated, using the resulting \(G\) as a distinguished vertex group.
2. In place of trivial pointwise stabilizer \(N_0\), it suffices to have \(N_0\le N\le G\) for some \(N\) satisfying [C2032 (1) and (2)](../claims/Yin_C_A2032_v1.md#statement).
   Thus conjugation by finitely many elements of its normalizer has a spectral gap on \(\ell^2(N)\ominus\mathbb C\delta_1\) and for each nonzero \(c\in\mathbb CN\) there is a finite \(E\subseteq N\) with \(\bigcap_{v\in E}\ker(c v)=0\) on \(\ell^2(N)\).
   In particular the group in the original statement may be multiplied by any group with these two properties for its own conjugation action.
3. For an infinite finitely generated torsion-free \(Q\), take the undirected Cayley graph with edges from \(v\) to \(v g\) for the nonidentity elements \(g\) of a finite generating set, and use the regular left action.
   Two vertices at distance greater than two give \(S\).
   All finite direct products of these examples satisfy (1) and (2), allowing the factors to differ.

## Argument

### A deformation preserving every rank

Here is the property of \(H\) we will use.
For \(0\le s\le1\) there are unitary representations \(\theta_s:H\rightarrow M_H\) with the regular trace and \(\theta_1(h)=h\).
For each \(h\) its image has an expression in group elements and the real parameter \(s\) using ring operations, adjoints and inverses.
The same expression works on the whole interval in \(U_H\), and at \(s<1\) the inversions are at units in \(C_r^*(H)\).
At \(s=0\) the representation comes from a group embedding \(\psi:H\rightarrow H\).
For every \(m\ge1\) there are elements in \(H\) generating a free group \(F_m\) of rank \(m\) freely with \(\psi(H)\), so the combined subgroup is \(\psi(H)*F_m\).

#### The vertex groups

For an infinite-order element \(c\) put
\[
                     d_s(c)=(s+c)(1+s c)^{-1}.
\]
It is unitary by the equal moduli of numerator and denominator on the circle.
At \(s=1\) the denominator is an affiliated unit, since \(c\) acts as a bilateral shift on each cyclic coset, and the quotient there equals the identity.
At \(s<1\) the inverse is bounded by the geometric series and \(d_s(c)\) has a norm-convergent expansion in nonnegative powers of \(c\).
Its adjoint has the corresponding expansion in nonpositive powers.

First take \(H=J*_K L\) as in C2017 with trivial intersection of the prescribed finitely many conjugates.
Use \(a,b\) centralizing \(K\) there, beginning and ending on the \(J,L\) sides respectively, and \(c=bab^{-1}a^{-1}\).
It is a cyclically reduced word beginning on the \(L\) side and ending on the \(J\) side, so has infinite order.
Keep \(J\) fixed and conjugate \(L\) by \(d_s(c)\).
The relations on \(K\) hold because \(d_s(c)\) commutes with it.
For \(s<1\) expand the conjugators of a reduced alternating word whose syllables are outside \(K\).
Every occurrence of an \(L\)-syllable \(h\) contributes terms
\[
                              c^p h c^{-q},\qquad p,q\ge0.
\]
Each expanded word stays reduced, since the nonempty powers next to \(h\) meet it on the \(J\) side and the displayed segment always starts and ends on the \(L\) side.
Hence its trace is zero.
An element of \(K\) stays unchanged, proving the trace assertion in every case.
At \(s=0\) the required embedding and the free letters are exactly [those of C2017](../claims/Yin_C_A2017_v1.md#an-embedded-copy-and-a-free-cyclic-subgroup).
This includes the free products in the statement by taking \(K=1\), using a factor of order greater than two for \(L\) and taking any nonidentity \(a\in J,\ b\in L\).

For \(H=J*_K(K\times\langle t\rangle)\) in C2010 with the indicated trivial intersection, keep \(J\) fixed and replace \(t\) by \(t d_s(t)\).
This respects the relations on \(K\).
At \(s<1\) each positive power of the replacement expands in strictly positive powers of \(t\), and each negative power in strictly negative powers.
Hence a reduced alternating word still has trace zero, by expanding the nonedge syllables of \(K\times\langle t\rangle\).
At zero the embedding uses \(t^2\), with the free letters of [C2010 at power two](../claims/Yin_C_A2010_v1.md#independent-letters-outside-a-subgroup-of-powers).

#### Simultaneous deformation of the orbit

Apply the same \(\theta_s\) to every vertex on the distinguished orbit and leave every other vertex and \(Q\) fixed.
Adjacent images commute and the identical choice on the orbit respects all transport relations.
We get unitary representations \(\Theta_s:G\rightarrow M_G\) with expressions having the same inversion properties by the subgroup inclusions.
They have the regular trace by the [reduced-word argument of C1812](../claims/Yin_C_A1812_v1.md#putting-the-couplings-on-the-graph).
In detail a nonidentity element of the graph product has a nonempty reduced spelling.
In a reduced spelling each pair of successive occurrences of the same vertex has an intervening distinct nonneighbor.
The image of every syllable is centered in its own vertex algebra.
The product of such centered elements has zero trace by reduction on group polynomials and then separate ultraweak continuity.
Any nonidentity quotient coordinate gives zero trace independently.
Consequently for a finite matrix \(A\) over \(\mathbb CG\), its entrywise evaluation \(A_s\) satisfies
\[
                         \operatorname{rk} A_s=\operatorname{rk} A . \tag{3}
\]
Indeed the bounded Gram matrices have identical moments and hence the same spectral measures including their zero atoms.
No finite approximation of the \(Q\)-action is needed.

At zero the map is an embedding of \(G\) with image \(P=B_0\rtimes Q\), where \(B_0\) uses the subgroup \(\psi(H)\) at each changed vertex.
This embedding fixes \(Q\) pointwise.
The graph product with subgroups of the original vertex groups embeds by reduced words.

### Free letters from a finite set of sites

We show that for every finite \(m\) the group \(G\) contains, with its given copy of \(P\), the subgroup
\[
                         P*_{N_0}(N_0\times F_m).                    \tag{4}
\]
Here \(N_0\le Q\) is the pointwise stabilizer in the statement.
The construction will preserve a middle part of each new word during all reductions.

Choose a cyclic list \(v_1,\ldots,v_l\) visiting precisely the vertices of \(S\), with consecutive vertices nonadjacent, including the last and first.
For \(|S|>1\) take a closed walk visiting all vertices of the connected graph of nonadjacency on \(S\).
For a singleton take length one.
Repeat the list three times, writing \(v_r\) for its periodic extension through \(3l\).
Take the \(3lm\) available free generators \(u_{j,r}\) at one vertex of the distinguished orbit, in addition to the embedded vertex group, with \(1\le j\le m\) and \(1\le r\le3l\).
Transport the identical list to every site of the orbit.
Writing \(u_{j,r}(v)\) for its copy at \(v\), put
\[
                 w_j=\prod_{r=1}^{3l} u_{j,r}(v_r),                 \tag{5}
\]
in increasing order.
The \(w_j\) centralize \(N_0\).

For reductions, replace each changed vertex by separate vertices for its embedded subgroup and all its extra infinite cyclic groups, with no edges among these new vertices and with the original adjacency between different sites.
This gives a subgroup of \(B\).
Indeed the vertex subgroups are their free products by construction, and replacing the free products by their individual factors just writes out the same presentation.
Call the syllables from \(B_0\) old and those from the listed cyclic groups new.
We use the [graph product normal form of C1812](../claims/Yin_C_A1812_v1.md#putting-the-couplings-on-the-graph).
Two syllables at the same vertex can be combined when every intervening syllable is at an adjacent vertex.
It suffices to do this in the existing order by replacing the first with the product and dropping the second, removing both for identity product.
If no such pair exists the word is reduced.

Take a reduced word in the abstract amalgam (4) involving some \(F_m\)-letters.
Within each \(N_0\times F_m\) syllable move the \(N_0\)-part to a neighbor and write the free word in reduced form.
In the list of free letters, any consecutive inverse pair is thus separated in the full word by a member of \(P\setminus N_0\).
Move the \(Q\)-coordinates to the far right.
The resulting base word consists of blocks \(q w_j^{\pm1}q^{-1}\) interspersed with old separators, possibly empty, also allowing old words at both ends.
Write each old word in reduced form.
Here \(q\) is the accumulated quotient coordinate up to that block.
If the original \(P\)-separator is \(b h\), \(b\in B_0,\ h\in Q\), then the old separator is \(q b q^{-1}\) and the next block uses \(q h\).
In particular consecutive blocks of opposite signs with the same \(j\) cannot have both an empty separator and identical translated site lists.
Otherwise \(b=1\) and \(h\) fixes \(S\) pointwise, violating reduction in (4).

Protect positions \(l+1,\ldots,2l\) of each block, using the original indices also in inverse blocks.
Before any protected syllable is touched, no two syllables with a whole intervening middle third can combine.
Indeed a site would then be adjacent to every member of a translate of \(S\), contrary to the hypothesis.
Thus old syllables in different separators cannot combine, and within each separator the original reduced spelling prevents a first combination there.
Combinations of new syllables require matching \(j,r\) and matching sites.
There is just one occurrence of each position in a block.
Thus only consecutive blocks can interact.

More precisely, up to and including a hypothetical first operation touching a protected syllable, every operation must delete a pair of inverse syllables at a boundary between consecutive blocks.
To check this, induct on the preceding operations.
At a given boundary the remaining syllables facing one another must be taken in order from that boundary.
Consecutive letters in a block are at noncommuting vertices, even in the singleton case since their position labels differ.
Thus an intervening neighbor toward the boundary blocks a proposed combination until that neighbor has been deleted.
Deletions from the opposite end cannot reach across the untouched middle third.
It follows inductively that the preceding deletions at a boundary have removed a suffix and a prefix of equal length.
For blocks with equal signs the facing position labels initially differ, so no first operation is possible there.
For opposite signs the facing positions match and a combination at equal \(j\) and equal site is necessarily inverse cancellation.
These facts justify the induction, with the old separators unchanged throughout.

To touch a middle third from one boundary, at least \(l\) consecutive pairs must already have been deleted there.
Their site matches give agreement of the translations on all of \(S\) and the same \(j\).
Every syllable of the old separator had to commute across all of these sites, which is impossible for a nonempty separator by the common-neighbor hypothesis.
This contradicts the preceding restriction on inverse blocks.
The middle thirds therefore survive, the base word is nontrivial, and the map in (4) is injective.
For \(N_0=1\) this proves the required free product with \(P\).
Together with (3) and \(\Theta_1=\mathrm{id}\), it verifies the same deformation property for \(G\), proving the iteration assertion.

### Transport in the original group

Let \(r=\operatorname{rk} A\).
At \(s=0\) the matrix \(A_0\) is over \(\mathbb CP\) and has rank \(r\).
In the case of trivial pointwise stabilizer, put a different generator from (4) in every entry of an \(n\)-by-\(k\) matrix \(V\).
Then
\[
                        \operatorname{rk}(A_0 V)=\min(k,r) .        \tag{6}
\]
Indeed [C2032 (6)](../claims/Yin_C_A2032_v1.md#the-comparison-over-a-subgroup) with \(N_0=1\) and just the identity translation gives the minimum over the two scalar projections, with values \(k\) and \(r\).
For the second extension of the statement let \(\Psi:G\rightarrow P\) be the group embedding at zero.
We have \(N_0=\Psi(N_0)\le\Psi(N)\le P\), and the gap and the scalar coverage hypotheses transfer to \(\Psi(N)\) since \(\Psi\) is an isomorphism onto \(P\).
Apply [C2032 (6) and (7)](../claims/Yin_C_A2032_v1.md#expansion-in-the-normalizer) with these three groups.
First obtain the finite translation set for \(A_0\), then take enough generators in (4) for all entries and translations.
This gives (6) with \(V\) over \(\mathbb CG\).
Only the subgroup calculations from that proof are used.
The ambient group is not required to split.

By [C22](../claims/Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) the inequalities
\[
          \operatorname{rk}(A_s V)\ge\min(k,r),\qquad
                          \operatorname{rk}(A^* A_s)\ge r
\]
hold together for all but countably many \(s\in(0,1)\).
Here are details on the use of the endpoints.
The lower bounds hold separately at \(0\) and \(1\), the second by \(A_1=A\).
Each test can be linearized to a polynomial matrix over the group ring with the tested rank increased by a fixed integer throughout the closed interval.
Use [the inverse realizations of C1985](../claims/Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic), treating \(s\) as real so taking adjoints of polynomials preserves polynomial dependence.
For clarity, sums use direct sums of pivots, products use triangular pivots and an inverse of a realized scalar uses the border with that scalar as Schur complement.
All pivots remain affiliated units throughout by the expression hypothesis, including at the removable endpoint of \(d_s(c)\).
The reduced rank is read by subtracting the size of the pivot in the final border.
C22 applies to those polynomial matrices with bounded coefficients.
No continuity of an unbounded inverse at the endpoint is used.

Choose such an \(s\).
By (3) and equality of dimensions, \(A^*\) is injective on the image of \(A_s\) on affiliated columns, where images equal the modules of range projections.
Also \(A\) is injective on the image of \(A^*\).
Thus \(Y=A^* A_s V\) proves (1), with entries in \(\mathcal B_G\).
Interpolation between finitely many choices of \(Y\) on complex affine lines and repeated application of C22 give a common matrix, still in that ring.

For a positive integer \(r\) take \(k=r\).
Then \(Z=A Y\) is injective with the same image as \(A\), so the range projection is \(Z(Z^*Z)^{-1}Z^*\) over \(D_G\) by [Gram elimination](../claims/Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
Apply this also to \(A^*\) and take the complement to get the kernel projection.
The rank-zero case is immediate.
Now [C1985 (6)](../claims/Yin_C_A1985_v1.md#integer-rank-kernels-and-transfer) gives sufficiency in (2) by adding a matrix with the required opposite residue and clearing the ordinary rational pivots.
Conversely a rational kernel projection has precisely the opposite residue as its own rank modulo integers, and rational pivots do not enlarge the monoid by the same bordering calculation.
For a rational numerical rank its own nonnegative multiples supply that residue.
The relation matrix in the finite-rank assertion uses the same solution of both fraction equations and the commutator equation, as in [C1980](../claims/Yin_C_A1980_v1.md#reading-a-finite-rank-solution).
For the direct product with a group \(K\) as in extension 2, replace \(Q\) by \(Q\times K\) acting through \(Q\).
The pointwise stabilizer is then \(K\), so the argument applies without a change to the graph.

### A faithful outer action

Take \(Q=F_2\) with its standard generators, the Cayley graph for those generators and their inverses, and \(H=J_1*J_2\) as in the statement.
The group \(G\) already satisfies (1) and (2) by the choice of two sites at distance three.
We check that the sole missing hypothesis in [C2032 (5)](../claims/Yin_C_A2032_v1.md#statement) for \(N=B\) is precisely the noninjectivity of the outer action.

For \(q\ne1\) conjugation by \(q\) moves the vertex group at the identity to a different vertex group.
It cannot be inner on \(B\), since the retraction onto the identity site kills the latter subgroup and an inner automorphism induces an inner automorphism after this retraction.
The support of a nonidentity element of \(B\) is the nonempty finite set of vertices in a reduced spelling.
It is well defined by the induced-subgroup assertion of [C1812](../claims/Yin_C_A1812_v1.md#putting-the-couplings-on-the-graph).
No nonidentity element of \(F_2\) can preserve this finite nonempty set under left translation, by infinite order.
Thus the conjugation action on \(\ell^2(B\setminus\{1\})\) is a sum of regular representations of \(F_2\).

The regular representation of \(F_2=\langle u\rangle*\langle v\rangle\) has a spectral gap.
For example partition the nonidentity elements into \(X,Y\) by the first of these two factors.
Left translation by \(u,u^2\) sends \(Y\) into disjoint subsets of \(X\) and \(v\) sends \(X\) into \(Y\).
Almost invariant unit vectors would have squared masses satisfying \(2m_Y\le m_X+o(1)\), \(m_X\le m_Y+o(1)\).
The mass of the identity would also tend to zero by translating it to arbitrarily many distinct points.
This is impossible, and summing squared displacements gives a uniform gap on all the copies.
Thus \(B\) satisfies the normalizer condition.

For \(0\ne c\in\mathbb CB\), take a finite set \(F\) of sites supporting it, enlarged to be nonempty.
Choose a site outside \(F\) and nonadjacent to all its members.
The subgroup on these sites is \(B_F*H\) by the graph presentation and the retraction, where \(B_F\) is the induced subgroup.
The [free product coverage argument of C2009](../claims/Yin_C_A2009_v1.md#direct-products-and-the-remaining-obstruction) applies there since \(H\) is infinite.
The common kernel stays zero on passing to \(B\), by decomposition over right cosets.
This proves the remaining scalar condition.
These checks do not assume rank integrality on either \(J_i\).

### The examples with no tree splitting

Let \(\Lambda\) be any finitely generated torsion-free group.
Use the [groups of C1359 v2](../claims/Yin_C_A1359_v2.md#one-presentation-and-its-quotients) and take
\[
             Q=P_0,\qquad H=P(\Lambda\times\mathbb Z)*P_0 .
\]
Both \(P_0\) and \(P(\Lambda\times\mathbb Z)\) are finitely generated and torsion-free, have property (FA) and have only trivial homomorphisms to members of the class \(\mathcal X\) defined [there](../claims/Yin_C_A1359_v2.md#target-groups).
In particular they have no nontrivial homomorphisms to \(\mathbb Z\) or any finite group.
The group \(P_0\) is infinite since one of its quotients contains \(F_2\).
The other factor contains \(\Lambda\times\mathbb Z\), so is infinite also when \(\Lambda\) is trivial.
Use a connected undirected Cayley graph for a finite generating set of \(Q\).
This gives an instance of (1) and (2).
It contains \(\Lambda\) by its copy in one vertex group.
It is finitely generated by \(Q\) and the group at the identity site.
It is torsion-free since finite-order elements project trivially to \(Q\) and the graph product has torsion-free vertex groups, by [the finite clique argument of C1359 v2](../claims/Yin_C_A1359_v2.md#finite-subgroups-of-the-triangle).
When \(\Lambda\) is finitely presented we can take this group finitely presented too.
Present \(Q\) and one copy of \(H\), and impose commutation of that copy with its conjugate by each chosen generator of \(Q\), on finite generating sets.
All edge relations follow by conjugation and conversely these relations hold in the semidirect product, giving inverse maps as in [C1359 v2 (6)](../claims/Yin_C_A1359_v2.md#a-triangle-of-three-groups).

Every homomorphism to a member of \(\mathcal X\) is trivial on both free factors of \(H\), hence on \(H\), and also on \(Q\).
These subgroups generate \(G\), so the entire homomorphism is trivial.
In particular \(G\) has no proper finite-index subgroup by the permutation action on cosets.

#### Fixed points on trees

Consider an action of \(G\) without inversions on a nonempty simplicial tree.
The following uses [the tree argument in C1359 v2](../claims/Yin_C_A1359_v2.md#why-every-action-on-a-tree-has-a-fixed-vertex).
The group \(Q\) fixes a vertex \(o\).
If one site group contained a translation, a neighboring site group would commute with it and preserve its axis, acting on that line by translations.
This gives the trivial action on the line since \(H\) has no nontrivial homomorphism to \(\mathbb Z\).
Yet the neighboring site also contains a translation by transitivity.
Consequently all elements of every site group fix vertices.
Each site group is finitely generated, so its fixed subtree is nonempty by the pairwise intersection argument of C1359 v2.

The fixed subtrees of neighboring sites intersect by commutation, projecting a fixed vertex for one group onto the invariant fixed subtree of the other.
All fixed subtrees have the same distance from \(o\) since \(Q\) permutes them transitively.
For two intersecting subtrees the path from \(o\) to a common vertex contains their two nearest points to \(o\).
Since these points have the same distance from \(o\), they coincide.
Connectedness now gives one common nearest vertex, which is \(Q\)-fixed by equivariance.
It is fixed by all of \(G\).
Thus no nontrivial amalgam or HNN splitting is available, even after passage to finite index.

#### Excluding a direct product

The centralizer of \(B\) in \(G\) is trivial.
Indeed a nonidentity shift acts by an outer automorphism by the same retraction argument as above.
The center of \(B\) is trivial since for a nonidentity element one can choose a site outside and nonadjacent to its support, giving a free product with that site.
Every nontrivial normal subgroup of \(G\) therefore meets \(B\) nontrivially by taking commutators with \(B\).
If two such normal subgroups commuted, take a nonidentity element of \(B\) in each.
Translate the support of the second away from the support of the first and all its neighbors.
This is possible by the regular action of an infinite group and local finiteness.
The two elements after this change belong to different factors of the free product on their separated supports, so they do not commute.
This proves direct indecomposability.

### Finite direct products of the Cayley graph examples

Let \(Q\) now be any infinite finitely generated torsion-free group acting regularly on its finite-degree Cayley graph as above.
The following two verifications are for \(G=B\rtimes Q\) itself.
They let it serve as the entire pointwise stabilizer in a second application.
Only the existence of an infinite-order element at a site is needed here, supplied by a two-syllable word in the initial free product, or by the extra free letters in any iteration.

#### Conjugation on nonidentity elements

Use two sites \(i,j\) at distance greater than two and infinite-order elements \(a\in H_i,\ b\in H_j\).
They generate \(L=\langle a\rangle*\langle b\rangle\simeq F_2\).
For \(1\ne g\in G\) we claim that \(C_L(g)\) is cyclic, allowing the trivial subgroup.
If \(g=z q\), \(z\in B,\ q\ne1\) in \(Q\), then \(q\) cannot permute the two-point set by infinite order.
For \(l\in C_L(g)\), retract the equation \(l=z(q l q^{-1})z^{-1}\) to the two sites.
At most one of the translated generators survives this retraction.
Therefore \(l\) lies in a fixed conjugate of a cyclic group.

Suppose \(1\ne g\in B\).
If \(C_L(g)\) is not cyclic it contains an element \(w\) conjugate in \(L\) to a cyclically reduced alternating word of length at least two.
Indeed on the free product tree of \(L\), each nontrivial elliptic element fixes a unique vertex by trivial edge stabilizers.
Two distinct such vertices give a translating product by the [bridge argument of C1359 v2](../claims/Yin_C_A1359_v2.md#why-every-action-on-a-tree-has-a-fixed-vertex), and a single common fixed vertex would put the subgroup in a cyclic stabilizer.
A translating element has the stated form by cyclic reduction.

Delete \(i\) to express
\[
                        B=D_i*_{K_i}(K_i\times H_i),
\]
where \(D_i\) is the induced group off \(i\) and \(K_i\) the induced group on its neighbors.
This follows directly from the presentation, as in [C531](../claims/Yin_C_A0531_v1.md#group-constructions).
In this tree \(w\) also translates.
Indeed after conjugation and cyclic rotation its alternating spelling begins with \(b^h\) for some \(h\ne0\).
The \(b\)-powers are in \(D_i\setminus K_i\) and the \(a\)-powers on the other side outside \(K_i\).
Concatenating the cyclic spelling in both directions gives its axis by the amalgam normal form.
Two successive edges have stabilizers \(K_i\) and \(b^h K_i b^{-h}\) up to common conjugation.
Their intersection is trivial since \(j\) is adjacent to no neighbor of \(i\), and hence \(K_i,H_j\) generate \(K_i*H_j\).
Thus the pointwise stabilizer in \(B\) of this axis is trivial.
Since \(g\) commutes with \(w\), it acts on that axis by a nonzero translation, giving the very same axis for \(g\).
Every element of \(C_L(g)\) acts by translation on this line and the action is faithful by the pointwise stabilizer calculation.
This gives a cyclic group, proving the claim by contradiction.

Each conjugation orbit now gives a copy of the action of \(L\) on \(L/C\) with \(C\) cyclic.
For completeness, the regular gap above passes uniformly to these actions.
For a finitely supported unit vector in \(\ell^2(L/C)\) choose representatives \(r\) on its support and on the translates by the fixed test set.
Lift \(\delta_{rC}\) to \(|F|^{-1/2}\mathbf1_{rF}\) for a finite nonempty \(F\subseteq C\), using the same \(F\) throughout.
This preserves norms on these coordinates.
For each test letter, equivariance errors tend to zero by choosing \(F=C\) in the finite case or longer and longer intervals in the infinite cyclic group.
Indeed the representatives differ after translation by right multiplication by a fixed finite list of elements of \(C\).
The maximum displacement of this vector by the test set is therefore at least the regular gap, and density gives the same estimate for all unit vectors.
Summing squared displacements over the test set and all orbits proves [C2032 (1)](../claims/Yin_C_A2032_v1.md#statement) for \(G\) itself.

#### Averaging a finite set of labels

Take a finite set of nonidentity labels \(g=zq\) of \(G\).
Let a finite \(T\) contain all sites in the finitely many supports of \(z\).
Choose \(i\) outside \(T\) and its neighbors and with \(q i\notin T\) for every listed \(q\).
Then take \(j\notin T\) at distance greater than two from \(i\).
These choices exclude only finitely many sites.

Let \(E\subset G\) be the elements whose base component admits a reduced spelling starting with the two sites \(i,j\) in that order.
We show \(g E\cap E=\varnothing\) for every listed \(g\).
For any site \(h\) use the [deletion description of C1810](../claims/Yin_C_A1810_v1.md#affine-tests-over-the-neighbors)
\[
                     B=\left(*_{D_h/K_h} H_h\right)\rtimes D_h .
\]
If a reduced spelling uses \(h\), the first free-factor index there is \(p K_h\) with \(p\) the prefix before its first \(h\).
Successive occurrences of \(h\) have distinct successive cosets by reduction, so this first index and its syllable are determined by the element.
In particular a spelling starting at \(h\) exists precisely when the index is \(K_h\).
Indeed if \(p\in K_h\), all its sites are neighbors by the reduced-word support test and the syllable can be moved to the front.
If \(h\) does not occur, the free product coordinate is trivial.

For \(q=1\), left multiplication by \(z\) changes the first \(i\)-index of a base word in \(E\) from \(K_i\) to \(z K_i\ne K_i\).
Here \(z\ne1\) has support disjoint from the neighbors of \(i\).
For \(q\ne1\) let \(m=q i\ne i\).
The shifted base spelling starts at \(m\).
Choose \(h=i\) if \(m\) is nonadjacent to \(i\), otherwise \(h=j\).
In both cases \(m\ne h\) and \(m\) is nonadjacent to \(h\), since \(i,j\) have no common neighbor.
If the shifted spelling has no \(h\), left multiplication by \(z\in D_h\) cannot supply one.
Otherwise the first \(h\)-index after that multiplication is \(z p K_h\), where \(p\) starts at \(m\).
Its support before multiplication contains \(m\).
Since \(z\) and \(K_h\) omit \(m\), this coset has no representative omitting \(m\).
But a spelling beginning \(i,j\) has such a representative, namely the identity for \(h=i\) or its first \(i\)-syllable for \(h=j\).
This gives the disjointness.

Fix nonidentity elements \(b_j\in H_j,\ d_i\in H_i\), take arbitrarily many distinct nonidentity \(a_l\in H_i\), and put \(w_l=a_l b_j d_i\).
The sets \(w_l(G\setminus E)\) are pairwise disjoint.
Indeed after multiplication the base has first \(i\)-syllable \(a_l\).
If the original base cannot start at \(i\), then prepending \(d_i\) is reduced and the two other syllables are blocked from further combination by nonadjacency.
If it starts at \(i\), combine \(d_i\) with that syllable.
If the product is nonidentity, the same blocking argument applies.
In case of cancellation the remaining base cannot start at \(j\), since the original element was outside \(E\).
Indeed such an initial \(j\)-syllable could also be brought directly behind the original \(i\)-syllable, giving a reduced spelling with the forbidden start.
Thus \(b_j\) can be prepended without cancellation and then \(a_l\) can as well.
Uniqueness of the initial syllable proves the disjointness.

As in [the norm averaging of C2009](../claims/Yin_C_A2009_v1.md#direct-products-and-the-remaining-obstruction), let \(P_l\) be the basis projection onto \(w_l(G\setminus E)\).
For \(U_l=w_l g w_l^{-1}\) we have \((I-P_l)U_l(I-P_l)=0\), since \(gE\cap E=\varnothing\).
Thus \(U_l=P_l U_l+(I-P_l)U_l P_l\).
For \(m_0\) choices the first sum has norm at most \(\sqrt{m_0}\) by orthogonal outputs and the second has the same bound by orthogonal inputs.
All the listed labels therefore have conjugate averages of norm at most \(2/\sqrt{m_0}\) for the same choices.
Applying this to the nonidentity terms of \(c^*c\) for \(0\ne c\in\mathbb CG\) gives a finite average arbitrarily close in norm to its positive scalar trace.
A boundedly invertible average gives zero common kernel for the \(c w_l^{-1}\), which establishes [C2032 (2)](../claims/Yin_C_A2032_v1.md#statement).

For a finite product of these groups, partition the nonidentity elements by the first nonidentity coordinate for the spectral gap, and take independent conjugate averages in all factors for coverage, exactly as in [C2009](../claims/Yin_C_A2009_v1.md#direct-products-and-the-remaining-obstruction).
On each part, conjugation in the first nonidentity coordinate acts by copies of its original representation.
For each nonidentity product label the norm of the average is small on at least one coordinate and at most one on the others.
Apply extension 2 to the first group with the product of the remaining groups as the pointwise stabilizer.
This proves the direct product assertion.

### Limits

In the faithful outer-action case the normal subgroup used here is itself a graph product with a particular supply of vertex representations.
An arbitrary faithful outer action in C2032 (5) remains untreated.
The fixed point examples remove the need for a splitting of the ambient group in the integer-rank assertion.
They still admit the embedding with free letters in (4) at the endpoint of the deformation.
The construction does not force \(\mathcal S_G\) to contain the negative of every rank residue.
Nor does including \(\Lambda\) in a group satisfying (2) give the same conclusion on \(\Lambda\).

## Current assessment

[Selected decision](#decision-reviewed-permuted-graph-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:24 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact comparison (1), the rational kernel criterion (2), extensions, iterations, the faithful outer action and the examples with no splitting. |
| argument | [Argument](#argument) | All steps from the unitary deformation and the protected parts of words through rank transfer, tree actions, averaging and finite direct products. |
| dependency | [C1981](Yin_C_A1981_v1.md#decision-reviewed-norm-costs) | The algebra using scalar inverses bounded in the reduced group algebra. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational linearizations, integer-rank reduction and the finite-rank criterion. |
| dependency | [C1980](Yin_C_A1980_v1.md#decision-reviewed-free-cyclic-ranks) | Use of the relation matrix of the same commutator solution. |
| dependency | [C2032](Yin_C_A2032_v1.md#decision-reviewed-normalizer-comparison) | Normalizer and coverage hypotheses, subgroup comparison (6)–(7) and the scope of the earlier outer action result. |
| dependency | [C2010](Yin_C_A2010_v1.md#decision-reviewed-centralizer-comparison) | Free letters at the square of a commuting stable letter. |
| dependency | [C2017](Yin_C_A2017_v1.md#decision-reviewed-amalgam-conjugation) | Embedding and extra free letters for the conjugated vertex in an amalgam. |
| dependency | [C1812](Yin_C_A1812_v1.md#decision-reviewed-graph-coupling) | Graph product normal forms, subgroups on sites and the trace of centered reduced words. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Simultaneous generic rank of the polynomial linearizations and interpolation. |
| dependency | [C2009](Yin_C_A2009_v1.md#decision-reviewed-direct-comparison) | Coverage on free products, the norm average and passage to products. |
| dependency | [C1359 v2](Yin_C_A1359_v2.md#decision-reviewed-local-development) | The groups with fixed points on trees, their torsion, finite presentation and excluded images, and the tree arguments. |
| dependency | [C531](Yin_C_A0531_v1.md#decision-reviewed-torsion-cycles) | Splitting at one site of a graph product. |
| dependency | [C1810](Yin_C_A1810_v1.md#decision-reviewed-graph-markings) | The free product of conjugates in the decomposition obtained by deleting a site. |

### Decision reviewed-permuted-graph-products

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:31 |
| status | proved |
| reason | I accept the rank comparison, rationality tests and applications after R2003. The fixed point examples remove the need for a splitting of the ambient group itself. The proof does not give descent to an arbitrary subgroup. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact comparison (1), the rational kernel criterion (2), extensions, iterations, the faithful outer action and the examples with no splitting. |
| argument | [Argument](#argument) | All steps from the unitary deformation and the protected parts of words through rank transfer, tree actions, averaging and finite direct products. |
| dependency | [C1981](Yin_C_A1981_v1.md#decision-reviewed-norm-costs) | The algebra using scalar inverses bounded in the reduced group algebra. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational linearizations, integer-rank reduction and the finite-rank criterion. |
| dependency | [C1980](Yin_C_A1980_v1.md#decision-reviewed-free-cyclic-ranks) | Use of the relation matrix of the same commutator solution. |
| dependency | [C2032](Yin_C_A2032_v1.md#decision-reviewed-normalizer-comparison) | Normalizer and coverage hypotheses, subgroup comparison (6)–(7) and the scope of the earlier outer action result. |
| dependency | [C2010](Yin_C_A2010_v1.md#decision-reviewed-centralizer-comparison) | Free letters at the square of a commuting stable letter. |
| dependency | [C2017](Yin_C_A2017_v1.md#decision-reviewed-amalgam-conjugation) | Embedding and extra free letters for the conjugated vertex in an amalgam. |
| dependency | [C1812](Yin_C_A1812_v1.md#decision-reviewed-graph-coupling) | Graph product normal forms, subgroups on sites and the trace of centered reduced words. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Simultaneous generic rank of the polynomial linearizations and interpolation. |
| dependency | [C2009](Yin_C_A2009_v1.md#decision-reviewed-direct-comparison) | Coverage on free products, the norm average and passage to products. |
| dependency | [C1359 v2](Yin_C_A1359_v2.md#decision-reviewed-local-development) | The groups with fixed points on trees, their torsion, finite presentation and excluded images, and the tree arguments. |
| dependency | [C531](Yin_C_A0531_v1.md#decision-reviewed-torsion-cycles) | Splitting at one site of a graph product. |
| dependency | [C1810](Yin_C_A1810_v1.md#decision-reviewed-graph-markings) | The free product of conjugates in the decomposition obtained by deleting a site. |
| review | [R2003](../audits/reviews/Yin_R_A2003_v1.md#finding) | Independent verification of the full statement and argument, all direct dependencies and scope of the applications. |
