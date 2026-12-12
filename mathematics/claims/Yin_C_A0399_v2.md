---
author: Yin
---

# Integral ranks and subgroup filtrations for iterated graphs of groups

The [graph theorem](Yin_C_A0399_v1.md#statement) transfers agreement of filtrations from the incidences to the vertex and edge groups in the fundamental group.
To iterate this result with arbitrary new edge maps, we need agreement for **every** subgroup of the new group, including those that do not fix a vertex in the given tree.
The argument below uses two tree actions on an amalgam of copies and extends a derivation first on stabilizers and then on the whole amalgam.

## Statement

### Ranks and filtrations

For a discrete group \(G\) write \(M_G:=\mathcal N(G)\) in the left regular representation, \(U_G:=L^0(M_G)\) and \(D_G\) for the division closure of \(\mathbb CG\) in \(U_G\).
Write \(\operatorname{tr}\) for the canonical group trace with the unnormalized matrix trace, so \(\operatorname{tr}(I_n)=n\).
Complex strong Atiyah means that for all \(m,n\ge 1\) and every \(A\in M_{m,n}(\mathbb CG)\) the trace of the kernel projection of \(A\) is an integer, as in [A0001](../tasks/Yin_T_A0001_v1.md#contract).

Let \(P(G)\) denote the conjunction of torsion-freeness, complex strong Atiyah and the following [agreement of filtrations](Yin_C_A0399_v1.md#the-condition-on-a-single-incidence) for every \(K\le G\).
For each \(n\ge1\) and projection \(p\in M_n(M_K)\), maximize
\[
           \operatorname{tr}(W\wedge p)-t\operatorname{tr}(W)       \tag{1}
\]
over projections \(W\in M_n(D_K)\) and over projections \(W\in M_n(D_G)\).
Here \(W\wedge p\) projects onto the intersection of their ranges.
For \(0<t<1\) outside a finite set depending on these data, the two maximizers are unique and agree.

### The classes of groups

A group is locally indicable if every nontrivial finitely generated subgroup maps onto \(\mathbb Z\).
Define increasing classes of groups, closed under isomorphism, by the following ordinal recursion.

* Let \(\mathcal T_0\) consist of all torsion-free virtually locally indicable groups satisfying complex strong Atiyah.
  This includes all locally indicable groups.
* At \(\alpha+1\) take all groups given by any of the following constructions.
  1. Take the fundamental group of a connected graph of groups with injective edge homomorphisms and all vertex groups in \(\mathcal T_\alpha\).
  2. Take a directed union of subgroups in \(\mathcal T_\alpha\).
  3. Take a group \(G\) with \(N\lhd G\), \(N\in\mathcal T_\alpha\) and \(G/N\) locally indicable.
  4. Take a torsion-free group \(G\) **satisfying complex strong Atiyah** with a normal subgroup \(N\in\mathcal T_\alpha\) of finite index.
* At a nonzero limit ordinal take the union of the earlier classes.

A graph with one vertex and no edges ensures monotonicity.
Write \(\mathcal T\) for the class of groups belonging to some \(\mathcal T_\alpha\).
There is no countability assumption on groups or graphs.
Let \(\mathcal Q\) be the class given by the same recursion starting from locally indicable groups and using only constructions 1 and 2.
In each recursion, any set of groups already in the resulting class has a common ordinal bound on their stages.
Thus each indicated construction can use any such set of inputs.

**Conclusions.**

1. Every \(G\in\mathcal T\) satisfies \(P(G)\).
   For every \(K\le G\) this gives
   \[
        D_G\cap U_K=D_K,\qquad
        s(\mathbb E_K(W))\in M_n(D_K)
        \quad\text{for every projection } W\in M_n(D_G),            \tag{2}
   \]
   where \(\mathbb E_K\) is the entrywise trace-preserving conditional expectation onto \(M_K\) and \(s\) is support.
   Multiplication induces an injection of left \(D_G\)-modules
   \[
                       D_G\otimes_{D_K}U_K\longrightarrow U_G.     \tag{3}
   \]
   Also \(\mathbb CG\) is a domain as in [A0002](../tasks/Yin_T_A0002_v1.md#contract).
   For finitely generated \(G\), [equation (1) of A0003](../tasks/Yin_T_A0003_v3.md#contract) with its stated existential witnesses detects \(u\in D_G\) for every \(u\in U_G\) on any finite marking.
2. Suppose \(G\in\mathcal T_\alpha\) and \(W\) acts without inversions on a tree \(Y\).
   If a homomorphism \(f:W\rightarrow G\) is injective on each vertex stabilizer, then \(W\in\mathcal T_\alpha\).
   In particular every stage is closed under subgroups.
3. Given an exact sequence \(1\rightarrow N\rightarrow G\rightarrow Q\rightarrow1\) with \(N\in\mathcal T\) and \(Q\in\mathcal Q\), one has \(G\in\mathcal T\).
4. Suppose \(G\) acts on a product of finitely many simplicial trees by an action on each factor.
   If the actions have no edge inversions and all vertex tuple stabilizers lie in \(\mathcal T\), then \(G\in\mathcal T\).
   The same implication holds with \(\mathcal Q\) in place of \(\mathcal T\).
   In particular a torsion-free \(G\) acting factor by factor with finite vertex tuple stabilizers belongs to \(\mathcal Q\), even allowing edge inversions.

## Argument

### Inputs and the induction

We use the [subgroup inclusions](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Right cosets give copies of the subgroup representation, preserving supports, meets and traces and reflecting affiliated units.
Consequently \(D_K\subseteq D_G\) for \(K\le G\), and complex strong Atiyah passes to subgroups.
For a torsion-free group this rank property is equivalent to \(D_G\) being a division ring by the [division-ring criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface).
The [locally indicable case](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) gives the inclusion in \(\mathcal T_0\) stated above.

We use the following parts of [C399 v1](Yin_C_A0399_v1.md#argument) for the actual division rings.

* \(P\) passes to subgroups.
  Indeed for \(K\le H\le G\) the maximum over \(D_H\) is intermediate between the other two maxima on inputs from \(M_K\).
  The [existence and uniqueness argument](Yin_C_A0399_v1.md#subspace-filtrations-and-a-comparison-inequality) and agreement for \(K\le G\) give agreement for \(K\le H\).
  Agreement for one inclusion gives (2) for that pair by [the support argument](Yin_C_A0399_v1.md#equivalent-forms-of-agreement).
* For a graph as in construction 1 with all vertex groups satisfying \(P\), every incidence satisfies the hypothesis of [the graph theorem](Yin_C_A0399_v1.md#the-condition-on-a-single-incidence).
  Its fundamental group \(A\) is torsion-free with complex strong Atiyah, and filtrations agree for the edges in \(A\).
  Moreover \(D_A\) is the [universal localization of the graph of vertex and edge division rings](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) at the square matrices invertible over \(U_A\).
  These conclusions use no agreement for arbitrary subgroups of \(A\).
* For \(K\le G\) let
  \[
               \Omega:=*_{K,\,i\ge1}G_i,\qquad f:\Omega\rightarrow G
  \]
  be the amalgam of countably many identical copies of \(G\) identifying their copies of \(K\), with the fold \(f\) identical on every copy.
  To prove agreement for \(K\le G\), it suffices that
  \[
     \Omega\ \text{is torsion-free with complex strong Atiyah},
      \qquad D_\Omega\cap U_K=D_K.                                \tag{4}
  \]
  In fact [permuting the copies](Yin_C_A0399_v1.md#permuting-copies-and-locally-indicable-vertex-groups) fixes the unique maximizer over \(D_\Omega\) for an input from \(M_K\).
  Its entries lie in \(M_K\) by the infinite orbits outside \(K\), hence in \(D_K\) by (4).
  The maximum for a single copy is intermediate.
  Conversely once \(P(G)\) holds, (4) follows for each \(K\le G\) by the graph theorem on the tree of copies and (2) for the common edge subgroup.
* Every group in \(\mathcal T_0\) has \(P\).
  Also, if \(N\lhd G\) has finite index and \(G\) is torsion-free with complex strong Atiyah, \(P(N)\) implies \(P(G)\) by the [finite-index transfer](Yin_C_A0399_v1.md#transfer-from-a-normal-subgroup-of-finite-index), applied to \(K\cap N\le N\) for each \(K\le G\).

For actions on trees we use [Diekert and Weiß, arXiv v3, pp. 25–31](../literature/pdf/DW13--arxiv-v3.pdf#page=25), in particular the coset description, Theorem 3.19 and Corollary 3.20.
Unless stated otherwise all actions on trees are without inversions.
The Bass–Serre tree of a graph of groups has conjugates of the vertex groups as stabilizers.
Conversely an action on a tree presents the acting group by the graph of stabilizers over the quotient graph.
One can lift a spanning tree of the quotient, choose representatives along this lift, and use translators for the other edges.
The presentation maps onto the acting group by following paths from a chosen vertex to its translates.
A reduced nonempty edge path lifts without backtracking, since an immediate reversal in the tree would put the intervening vertex element in the incident edge subgroup.
Such a path cannot close, and the vertex groups map injectively.
This also gives the free action criterion by taking trivial vertex stabilizers.
These facts allow infinite quotient graphs and apply to the restrictions of an action to arbitrary subgroups.

We prove \(P\) and conclusion 2 simultaneously by transfinite induction.
At stage zero consider a map \(f:W\to G\) as in conclusion 2.
Each vertex stabilizer embeds in \(G\), hence has \(P\).
The graph theorem gives torsion-freeness and complex strong Atiyah for \(W\).
The kernel of \(f\) acts freely on \(Y\) and is free.
For a locally indicable subgroup \(L\le G\) of finite index, \(f^{-1}(L)\) has finite index and is locally indicable.
Indeed each nontrivial finitely generated subgroup of this preimage either has nontrivial image in \(L\), which maps onto \(\mathbb Z\), or is a nontrivial free group.
Thus \(W\in\mathcal T_0\).
At a limit stage use the assertion at a stage containing \(G\).
In the next four steps assume the two assertions through \(\alpha\) and prove them for \(\mathcal T_{\alpha+1}\).
We may use subgroup closure at level \(\alpha\) by applying conclusion 2 to the one-point tree.

### Construction 1 and two tree actions

Suppose \(G\) acts on a tree \(X\) with all \(G_x\) in \(\mathcal T_\alpha\), where \(x\) ranges over the vertices.
It is torsion-free with complex strong Atiyah by the graph theorem.
For conclusion 2 let \(f:W\rightarrow G\) be as stated and let \(W\) act on \(X\) via \(f\).
For each \(x\), the subgroup \(W_x=f^{-1}(G_x)\) acts on \(Y\) with stabilizers \(W_x\cap W_y\) for vertices \(y\in Y\).
The map \(W_x\rightarrow G_x\) is injective on each of them, so \(W_x\in\mathcal T_\alpha\) by induction.
The action on \(X\) now gives \(W\in\mathcal T_{\alpha+1}\).

For \(K\le G\) take \(\Omega,f\) as in (4), and let \(Y\) be the Bass–Serre tree for its presentation as a tree of copies joined over \(K\).
The fold \(f\) is injective on every conjugate of a copy.
Thus the preceding stabilizer argument applies to \(W=\Omega\) and gives \(\Omega_x\in\mathcal T_\alpha\) for each \(x\in X\).
By induction every \(\Omega_x\) has \(P\).
The graph theorem applied to \(\Omega\) acting on \(X\) gives the first assertion of (4).
We will use the localization for this action.
Applying the graph theorem directly to \(\Omega\) acting on \(Y\) would require the agreement for \(K\le G\) that we are trying to prove.

**Derivations on a graph of division rings.**
Let \(A\) act on a tree with all vertex stabilizers satisfying \(P\), and let \(B\) be a unital \(D_A\)-bimodule with identical complex scalar actions.
If a complex derivation \(d:\mathbb CA\rightarrow B\) extends on every vertex stabilizer \(V\) to \(D_V\), then it extends uniquely to \(D_A\).

Indeed use the triangular homomorphism
\[
             a\longmapsto
             \begin{pmatrix}a&d(a)\\0&a\end{pmatrix}              \tag{5}
\]
with both diagonal rings \(D_A\) and off-diagonal bimodule \(B\).
Use the proposed extensions on vertex division rings and (5) on stable letters.
On an edge group the two homomorphisms agree after the prescribed conjugation, since both come from (5) on group elements.
They therefore agree after conjugation on the entire edge division ring by generation using sums, products and inverses.
This gives a homomorphism from the graph of division rings.
Every square matrix inverted in the localization has invertible diagonal images, since elimination over \(D_A\) detects invertibility over \(U_A\) for matrices over \(D_A\).
Its triangular image is then invertible.
The universal localization gives an extension of (5) to \(D_A\), with both diagonal maps still the identity by generation.
The off-diagonal entry is the desired extension.
Uniqueness follows from \(d(a^{-1})=-a^{-1}d(a)a^{-1}\).
This is the [Bergman–Dicks argument](../audits/literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012) used in [C398](Yin_C_A0398_v1.md#from-derivations-to-injectivity-of-the-graph-ring).

**The intersection in (4).**
Set \(D:=D_\Omega\) and \(B:=D\otimes_{D_K}D\) with its outer bimodule actions.
For a finite set \(I\) of indices define a complex derivation on \(\mathbb C\Omega\) by
\[
             d(a)=
             \begin{cases}
                a\otimes 1-1\otimes a,&a\in\mathbb CG_i,\ i\in I,\\
                0,&a\in\mathbb CG_i,\ i\notin I.
             \end{cases}                                        \tag{6}
\]
The two rules agree on \(\mathbb CK\) by balancing and yield a derivation by the amalgam presentation, using (5).
It is inner on every conjugate of a copy.
In fact if \(d(a)=ab-ba\) on \(G_i\), then for \(u\in\Omega\) the product and inverse rules give
\[
  d(uau^{-1})=(uau^{-1})b_u-b_u(uau^{-1}),\qquad
  b_u:=ubu^{-1}-d(u)u^{-1}.
\]
Here \(b\) is \(1\otimes 1\) or zero.

For every vertex \(x\) of \(X\) consider the action of \(\Omega_x\) on \(Y\).
Its vertex stabilizers are intersections of \(\Omega_x\) with conjugates of copies.
They have \(P\) as subgroups of \(\Omega_x\).
On each such stabilizer the inner formula extends the restriction of \(d\) to its division ring.
Viewing \(B\) as a \(D_{\Omega_x}\)-bimodule by restriction, apply the derivation argument on \(Y\) to extend \(d|_{\mathbb C\Omega_x}\) to \(D_{\Omega_x}\).
The same argument on \(X\) now extends \(d\) to \(D\).

Let \(z\in D\cap U_K\).
Take \(I\) to contain the finitely many indices occurring in a rational expression for \(z\).
The rule (6) and the inverse rule imply \(d(z)=z\otimes 1-1\otimes z\).
A finite permutation moving \(I\) off itself fixes \(z\), since it induces the identity on the affiliated algebra \(U_K\).
It gives another expression for \(z\) on which \(d\) vanishes.
Hence \(z\otimes 1=1\otimes z\).
If \(z\notin D_K\), the elements \(1,z\) are right linearly independent over \(D_K\).
Apply to the first tensor factor a right \(D_K\)-linear map \(D\to D_K\) taking these two elements to \(0,1\), respectively, obtained by extending them to a basis.
The resulting equality \(1=0\) is impossible.
Thus \(D\cap U_K=D_K\), proving (4) and \(P(G)\).

### Construction 2 and directed unions

Let \(G=\bigcup_j A_j\) be a directed union with \(A_j\in\mathcal T_\alpha\).
For a map \(f:W\rightarrow G\) as in conclusion 2, each \(f^{-1}(A_j)\) acts on \(Y\) with stabilizers on which the restriction into \(A_j\) is injective.
Apply induction and take their directed union to obtain \(W\in\mathcal T_{\alpha+1}\).

Torsion-freeness and complex strong Atiyah pass to the union by finite support.
For \(K\le G\) set \(K_j:=K\cap A_j\), and take \(\Omega_j\) to be the amalgam of copies of \(A_j\) over \(K_j\) with the same indices as for \(\Omega\).
The map \(\Omega_j\rightarrow\Omega\) is injective and \(\Omega_j\cap K=K_j\), since a reduced word with a syllable outside \(K_j\) remains reduced with that syllable outside \(K\).
The subgroups \(\Omega_j\) have directed union \(\Omega\).
By \(P(A_j)\) the graph theorem on the tree of copies gives torsion-freeness and complex strong Atiyah for \(\Omega_j\) and agreement for \(K_j\le\Omega_j\).
Hence \(D_{\Omega_j}\cap U_{K_j}=D_{K_j}\) by (2) for this pair.

Thus \(\Omega\) is torsion-free with complex strong Atiyah.
Any \(z\in D_\Omega\cap U_K\) lies in \(D_{\Omega_j}\) for some \(j\) by a finite rational expression and reflection of units.
By [the affiliated intersection formula](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates),
\[
                U_{\Omega_j}\cap U_K=U_{K_j}.
\]
Indeed the bounded transform \(z(1+z^*z)^{-1/2}\) has Fourier support in \(\Omega_j\cap K\), and \(z\) is recovered from this transform in the same affiliated algebra.
Consequently \(z\in D_{K_j}\subseteq D_K\), proving (4).
This proves \(P(G)\) without approximating an arbitrary projection over \(M_K\) by projections supported in the individual \(K_j\).

### Construction 3 and locally indicable quotients

Suppose \(N\lhd G\), \(N\in\mathcal T_\alpha\) and \(G/N\) is locally indicable.
For \(f:W\rightarrow G\) as in conclusion 2, the group \(f^{-1}(N)\) belongs to \(\mathcal T_\alpha\) by the induction hypothesis on its action on \(Y\).
The quotient \(W/f^{-1}(N)\) embeds in \(G/N\) and hence is locally indicable.
This proves \(W\in\mathcal T_{\alpha+1}\).

For \(K\le G\) again take the fold \(f:\Omega\to G\) of (4).
Write \(V:=f^{-1}(N)\).
The same restriction argument on the tree of copies gives \(V\in\mathcal T_\alpha\).
Thus \(P(V)\) holds and in particular \(D_V\cap U_{K\cap V}=D_{K\cap V}\).
The quotient \(\Omega/V\cong G/N\) is locally indicable.
By [Jaikin-Zapirain and López-Álvarez, Proposition 6.5](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof), \(\Omega\) is torsion-free with complex strong Atiyah.
For arbitrary cardinality one may first apply this to each finitely generated subgroup, intersecting \(V\) with that subgroup and using its image in the quotient.
By [C158 v3, equation (1)](Yin_C_A0158_v3.md#statement) for \(V\lhd\Omega\) and \(K\le\Omega\), the intersection just obtained gives \(D_\Omega\cap U_K=D_K\).
We have (4), so the agreement holds for \(K\le G\).
The rank and torsion conditions for \(G\) follow by its inclusion as a copy, proving \(P(G)\).

### Construction 4 and finite quotients

Let \(N\lhd G\) have finite index with \(N\in\mathcal T_\alpha\), and assume \(G\) is torsion-free with complex strong Atiyah.
Induction gives \(P(N)\), hence the finite-index transfer gives \(P(G)\).
Now for \(f:W\rightarrow G\) as in conclusion 2, every vertex stabilizer on \(Y\) has \(P\) by its embedding into \(G\).
The graph theorem applied on \(Y\) gives torsion-freeness and complex strong Atiyah for \(W\).
Also \(f^{-1}(N)\) has finite index in \(W\), is normal and belongs to \(\mathcal T_\alpha\) by induction.
This gives \(W\in\mathcal T_{\alpha+1}\).
The order of the argument matters here.
The rank property of \(W\) comes from its tree action, while that of \(G\) was assumed independently.

### Consequences for all subgroups

This completes the induction for \(P\) and conclusion 2.
In particular (2) holds for every subgroup of every \(G\in\mathcal T\).
For (3) use the [multiplication argument of C158 v2](Yin_C_A0158_v2.md#the-multiplication-map), which in this direction works directly without countability.
Suppose \(\sum_i x_i y_i=0\) for a finite row \(X=(x_i)\) over \(D_G\) and column \(y=(y_i)\) over \(U_K\).
The kernel projection \(\pi:=\pi_{\ker X}\) of the row belongs to the matrix ring over \(D_G\) by [division-ring linear algebra with the actual supports](Yin_C_A0399_v1.md#subspace-filtrations-and-a-comparison-inequality).
The projection
\[
                        q:=1-s(\mathbb E_K(1-\pi))
\]
is the greatest projection over \(M_K\) below \(\pi\), since the support of the expectation is the least subgroup projection above \(1-\pi\).
It is over \(D_K\) by (2).
The left support of \(y\) is over \(M_K\) and below \(\pi\) because \(Xy=0\), so \(qy=y\).
Balancing gives
\[
           \sum_i x_i\otimes y_i
                 =\sum_{i,j} x_i q_{ij}\otimes y_j=0
\]
since \(Xq=0\).
This proves (3).

The group algebra embeds in the actual division ring \(D_G\), proving the domain assertion.
Each scalar in \(D_G\) has kernel projection zero or the identity, so the [unrestricted finite-rank criterion](Yin_C_A0131_v1.md#decision-group-algebra-criterion) applies for every finite marking of a finitely generated \(G\).

### Extensions and actions on products of trees

For conclusion 3, induct on the stage of \(Q\) in the definition of \(\mathcal Q\).
If \(Q\) is locally indicable, use construction 3 for \(G\) at any stage containing \(N\).
If \(Q\) acts on a tree with earlier vertex stabilizers, let \(G\) act via the quotient map.
Every vertex stabilizer of \(G\) is an extension with kernel \(N\) and quotient the corresponding vertex stabilizer of \(Q\), hence belongs to \(\mathcal T\) by induction.
The tree presentation and construction 1 give \(G\in\mathcal T\).
If \(Q\) is a directed union of earlier subgroups, take the directed union of their preimages and use construction 2.
The limit step follows from the definition.
No splitting of the extension is needed.

For conclusion 4, first suppose there are no inversions.
Use induction on the number of factors, starting with the empty tuple whose stabilizer is the entire group.
For a first tree \(X\), every vertex stabilizer \(G_x\) acts on the remaining factors.
Its stabilizer of a tuple there is the original stabilizer of the tuple with \(x\) inserted.
Thus all \(G_x\) lie in the stated class by induction, and the graph construction on \(X\) gives the result.
This works for both \(\mathcal T\) and \(\mathcal Q\).

Finally suppose \(G\) is torsion-free and all original vertex tuple stabilizers are finite.
Subdivide each edge in each tree at its midpoint.
The new actions have no inversions since original vertices and midpoints are preserved separately.
The stabilizer of a new vertex tuple permutes the finite nonempty set of original tuples obtained by replacing each midpoint by either endpoint.
The kernel fixes each such original tuple, hence is finite.
The whole stabilizer is therefore finite, so it is trivial by torsion-freeness.
The result for \(\mathcal Q\) now applies.

### Comparison and limits

This project deduction by Yin’s research agents on 2026-12-12 UTC extends the [graph argument in v1](Yin_C_A0399_v1.md#passing-to-the-division-ring-and-the-whole-graph) by proving (4) for arbitrary subgroups at each stage.
The derivation on the amalgam uses the localization theorem twice on different actions.
The proof of (4) for locally indicable quotients instead needs the [intersection theorem for arbitrary subgroups](Yin_C_A0158_v3.md#the-intersection).
Neither argument requires a fixed point for \(K\) on the original tree.

A search on that date for strong Atiyah, graph hierarchies, products of trees and free kernels led back to the [graph results compared in C398](Yin_C_A0398_v1.md#comparison-and-limits) and the [known-results synthesis](../ledger/Yin_L_A0001_v1.md#known-positive-results).
No priority conclusion is drawn.
The tree-action results of Diekert and Weiß are used as established inputs at the cited scope, checked on pp. 25–31 of arXiv v3 without a full source-proof audit.
The triangular argument was given explicitly, with the indicated attribution.

Construction 4 does not prove strong Atiyah for a general torsion-free finite extension.
Conclusion 2 uses an action of the entire source group on a tree with the stated injectivity condition.
Freeness of the kernel alone would only provide a free action of the kernel.
No reduction of all torsion-free groups to these classes is assumed.

## Assessment history

### Decision iterated-graph-filtrations

| Field | Value |
| --- | --- |
| date | 2026-12-12T21:18 |
| status | open |
| reason | The two tree actions, derivation extension, transfinite induction and consequences await independent review, including the graph filtration input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four conclusions, including agreement for every subgroup, multiplication, the stabilizer implication at the same ordinal, extensions and products of trees. |
| argument | [Candidate proof](#argument) | The four constructions, the two uses of derivation extension, the intersection in (4), the subgroup consequences and both inductions for conclusions 3 and 4. |
| dependency | [Graph filtrations](Yin_C_A0399_v1.md#decision-graph-filtrations) | Agreement and support, permutation of copies, the graph criterion at the canonical division rings, the virtually locally indicable case and transfer for a normal subgroup of finite index. |
| dependency | [Graph localization](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Conclusion (1) with actual vertex and edge division rings after the graph criterion verifies the support hypothesis for each of the two actions. |
| dependency | [Subgroup intersections](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Equation (1) for the preimage of the normal subgroup under the fold in construction 3 and equation (3) on affiliated algebras in construction 2. |
| dependency | [Affiliated subgroups](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusions preserve ranks, projections and inverses and reflect units. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Lück and Linnell, Theorem 2.3(3), for the torsion-free groups with complex strong Atiyah. |
| dependency | [Locally indicable case and extensions](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollary 6.2 and Proposition 6.5 for complex coefficients and torsion-free kernels with integer ranks. |
| dependency | [Diekert and Weiß](../literature/pdf/DW13--arxiv-v3.pdf#page=25) | arXiv v3, Remark 3.13(ii), the tree and stabilizer descriptions on pp. 25–29, Theorem 3.19 and Corollary 3.20 for actions without inversions. |
| dependency | [Unrestricted equation](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The equivalence for all affiliated inputs under the scalar kernel-projection condition for each finite marking. |
| support | [Bergman and Dicks](../audits/literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012) | Attribution for the triangular extension argument proved here for (5). |
| support | [Multiplication over the subgroup](Yin_C_A0158_v2.md#the-multiplication-map) | The argument from expected supports to tensor injectivity is repeated at (3) for arbitrary cardinality. |

### Decision reviewed-iterated-graph-filtrations

| Field | Value |
| --- | --- |
| date | 2026-12-12T21:27 |
| status | proved |
| reason | The independent review verifies the induction at the same ordinal, both localizations on the amalgam, the intersection argument and the consequences for all subgroups, extensions and actions on products of trees. It covers the accepted graph theorem used here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four conclusions, including agreement for every subgroup, multiplication, the stabilizer implication at the same ordinal, extensions and products of trees. |
| argument | [Proof](#argument) | The four constructions, the two uses of derivation extension, the intersection in (4), the subgroup consequences and both inductions for conclusions 3 and 4. |
| dependency | [Graph filtrations](Yin_C_A0399_v1.md#decision-reviewed-graph-filtrations) | Agreement and support, permutation of copies, the graph criterion at the canonical division rings, the virtually locally indicable case and transfer for a normal subgroup of finite index. |
| dependency | [Graph localization](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Conclusion (1) with actual vertex and edge division rings after the graph criterion verifies the support hypothesis for each of the two actions. |
| dependency | [Subgroup intersections](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Equation (1) for the preimage of the normal subgroup under the fold in construction 3 and equation (3) on affiliated algebras in construction 2. |
| dependency | [Affiliated subgroups](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusions preserve ranks, projections and inverses and reflect units. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Lück and Linnell, Theorem 2.3(3), for the torsion-free groups with complex strong Atiyah. |
| dependency | [Locally indicable case and extensions](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollary 6.2 and Proposition 6.5 for complex coefficients and torsion-free kernels with integer ranks. |
| dependency | [Diekert and Weiß](../literature/pdf/DW13--arxiv-v3.pdf#page=25) | arXiv v3, Remark 3.13(ii), the tree and stabilizer descriptions on pp. 25–29, Theorem 3.19 and Corollary 3.20 for actions without inversions. |
| dependency | [Unrestricted equation](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The equivalence for all affiliated inputs under the scalar kernel-projection condition for each finite marking. |
| support | [Bergman and Dicks](../audits/literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012) | Attribution for the triangular extension argument proved here for (5). |
| support | [Multiplication over the subgroup](Yin_C_A0158_v2.md#the-multiplication-map) | The argument from expected supports to tensor injectivity is repeated at (3) for arbitrary cardinality. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0341_v2.md#whole-finding) | All statements, the whole proof, both graph actions, sources and limitations, including the independent rank assumption in construction 4. |

## Current assessment

[Selected decision](#decision-reviewed-iterated-graph-filtrations)
