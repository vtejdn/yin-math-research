---
author: Yin
---

# Integral ranks in extensions and agreement of filtrations relative to the kernel

In [C399 v2, conclusion 3](Yin_C_A0399_v2.md#statement), the normal subgroup belongs to a class on which filtrations agree for every subgroup.
Here the rank conclusion only requires integer ranks on the torsion-free kernel.
We also compare filtrations for a subgroup of the extension with those for its intersection with the kernel.

## Statement

### Ranks and agreement

Let \(J\) be a discrete group, \(M_J:=\mathcal N(J)\) in the left regular representation, \(U_J:=L^0(M_J)\) and \(D_J\) the division closure of \(\mathbb CJ\) in \(U_J\).
Write \(\operatorname{tr}\) for the canonical trace with the unnormalized matrix trace, so \(\operatorname{tr}(I_n)=n\).
For a torsion-free \(J\), complex strong Atiyah is the assertion
\[
            \operatorname{tr}(\pi_{\ker A})\in\mathbb Z
            \qquad(m,n\ge1,\ A\in M_{m,n}(\mathbb CJ))            \tag{1}
\]
of [A0001](../tasks/Yin_T_A0001_v1.md#contract).

For such a \(J\) satisfying (1) and \(L\le J\), use [agreement of filtrations in C399 v1](Yin_C_A0399_v1.md#the-condition-on-a-single-incidence) with the actual division rings.
Explicitly, for each \(n\ge1\) and projection \(p\in M_n(M_L)\) consider
\[
                \operatorname{tr}(W\wedge p)-t\operatorname{tr}(W)
                                                                  \tag{2}
\]
on projections \(W\in M_n(D_L)\) and on projections \(W\in M_n(D_J)\).
The meet projects onto the intersection of the ranges.
Agreement for \(L\le J\) means that the two unique maximizers coincide for all \(0<t<1\) outside a finite set depending on the data.

### Two classes of quotients

A group is locally indicable if each of its nontrivial finitely generated subgroups maps onto \(\mathbb Z\).
Use [Linnell's description of elementary amenable groups](../audits/literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) as the smallest class containing finite and abelian groups and closed under extensions and directed unions.

Define two increasing hierarchies of groups up to isomorphism by their initial stages
\[
\begin{aligned}
 \mathcal Q^+_0
    &:=\{\text{locally indicable groups}\}
        \cup\{\text{torsion-free elementary amenable groups}\},\\
 \mathcal R_0
    &:=\{\text{locally indicable groups}\}
        \cup\{\text{finite groups}\}.
\end{aligned}
\]
In each hierarchy take all groups given by the following constructions at the successor of an ordinal \(\alpha\).

1. Take a fundamental group of a connected graph of groups with injective edge maps and all vertex groups at stage \(\alpha\).
2. Take a directed union of subgroups at stage \(\alpha\).
3. Take a group \(Q\) with a normal subgroup \(Q_1\) such that **both** \(Q_1\) and \(Q/Q_1\) are at stage \(\alpha\).

Use the union of the earlier classes at each nonzero limit ordinal.
Write \(\mathcal Q^+\) and \(\mathcal R\) for the groups occurring at some stage of the respective hierarchies.
An individual construction can use groups with different stage indices, by choosing a common bound for the set of indices.
There is no countability restriction on the groups or graphs.

The class \(\mathcal Q\) of [C399 v2](Yin_C_A0399_v2.md#the-classes-of-groups) uses locally indicable groups and only constructions 1 and 2.
We have
\[
               \mathcal Q\subseteq\mathcal Q^+\subseteq\mathcal R.
\]
Every member of \(\mathcal Q^+\) is torsion-free.
The class \(\mathcal R\) allows finite quotients in the recursion and also contains the class \(\mathcal T\) of v2.

### Conclusions

Let
\[
                   1\longrightarrow N\longrightarrow G
                    \xrightarrow{\ \pi\ } Q\longrightarrow1        \tag{3}
\]
be an exact sequence of discrete groups.
No splitting is assumed.

1. **Integer ranks.**
   If \(Q\in\mathcal Q^+\) and \(N\) is torsion-free with complex strong Atiyah, then \(G\) is torsion-free with complex strong Atiyah.
   In particular the conclusion holds for \(N\times Q\).
2. **Relative agreement.**
   Suppose \(Q\in\mathcal R\) and \(G\) is torsion-free with complex strong Atiyah.
   For every \(H\le G\), put \(B:=H\cap N\).
   Then
   \[
     \text{filtrations agree for }H\le G
        \quad\Longleftrightarrow\quad
     \text{filtrations agree for }B\le N.                         \tag{4}
   \]
   In particular agreement holds if \(H\) contains \(N\) or if \(H\cap N=\{1\}\).
   The property \(P\) of v2, which includes agreement for all subgroups, holds for \(G\) exactly when it holds for \(N\).

Under the hypotheses of conclusion 1 the hypotheses of conclusion 2 follow.
In either case \(\mathbb CG\) is a domain as in [A0002](../tasks/Yin_T_A0002_v1.md#contract), and for finitely generated \(G\) the [unrestricted equation of A0003](../tasks/Yin_T_A0003_v3.md#contract) detects membership in \(D_G\) on every finite marking, for all affiliated inputs.
Whenever the equivalent assertions of (4) hold, we have
\[
 \begin{aligned}
     D_G\cap U_H&=D_H,\\
     s(\mathbb E_H(W))&\in M_n(D_H)
                      &&(W\in M_n(D_G)\text{ a projection}),\\
     D_G\otimes_{D_H}U_H&\longrightarrow U_G,\qquad
                  x\otimes y\longmapsto xy
                      &&\text{is injective}.
 \end{aligned}                                                    \tag{5}
\]
Here \(s\) denotes support, \(\mathbb E_H\) is the entrywise trace-preserving conditional expectation onto \(M_H\), and the tensor product is algebraic.

## Argument

We first prove conclusion 2 **under its ambient rank hypothesis**.
In the proof of conclusion 1 we will only use conclusion 2 inside groups already known to have integer ranks.
In particular no step assumes integer ranks for an extension in order to prove those same ranks.

### Classes and tree actions

We use the [tree presentation in C399 v2](Yin_C_A0399_v2.md#inputs-and-the-induction), with [Diekert and Weiß, arXiv v3, pp. 25–31](../literature/pdf/DW13--arxiv-v3.pdf#page=25), in particular Remark 3.13(ii) and Theorem 3.19.
All actions on trees below are without edge inversions.
The Bass–Serre tree has vertex and edge stabilizers conjugate to the respective groups.
Conversely an acting group has the graph presentation with these stabilizers over the quotient graph.
An incidence in that presentation is the inclusion of an edge stabilizer into a stabilizer at an endpoint, transported by conjugation to the chosen representatives.
Thus it suffices to check a condition invariant under isomorphisms of pairs at each actual incidence on the tree.
The statements apply to infinite quotient graphs and to actions through a possibly noninjective homomorphism.

In each hierarchy a one-vertex graph gives monotonicity.
The supremum of the least stages of a set of input groups therefore suffices as a common bound.
The first inclusion \(\mathcal Q\subseteq\mathcal Q^+\) follows immediately.
Every abelian group lies in \(\mathcal R\).
Its torsion subgroup is a directed union of finite subgroups and its torsion-free quotient is locally indicable, since a nontrivial finitely generated torsion-free abelian group is free abelian of positive rank.
Construction 3 gives the assertion for the group itself.
Consequently \(\mathcal R\) contains all elementary amenable groups, giving the second inclusion by the common recursion.
A virtually locally indicable group has a normal locally indicable subgroup of finite index by taking a core.
Thus the initial groups and all four operations defining \(\mathcal T\) in v2 are included in \(\mathcal R\).
Torsion-freeness in \(\mathcal Q^+\) follows by induction.
For the graph operation a finite cyclic subgroup preserves the finite subtree spanned by one of its orbits, hence fixes a vertex by removing leaves until a vertex or an edge remains and using absence of inversions.
The other operations preserve torsion-freeness directly.

Each stage \(\mathcal R_\alpha\) is closed under subgroups.
This holds at stage zero.
For a subgroup of a graph group restrict the action to that subgroup, so that vertex stabilizers are subgroups of earlier vertex stabilizers.
For a directed union intersect its members with the subgroup.
In construction 3 use the intersection with \(Q_1\) as kernel and the image in \(Q/Q_1\) as quotient.
These observations give the successor step, and the limit step is immediate.

### The filtration criterion and the graph theorem

By the [subgroup inclusions](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) right cosets give copies of the smaller regular representation.
They preserve the trace, meets and affiliated inverses and reflect units.
In particular (1) passes to subgroups, and for torsion-free groups it is equivalent to \(D_J\) being a division ring by the [division-ring criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface).
We use the following results at the level of individual inclusions.

* Agreement is invariant under isomorphisms of pairs, by the induced trace-preserving isomorphisms.
  It is transitive, and agreement for \(L\le J\) implies agreement for \(L\le I\) whenever \(L\le I\le J\).
  Indeed [the value functions of C399 v1](Yin_C_A0399_v1.md#equivalent-forms-of-agreement) on an input over \(M_L\) are ordered by inclusion, and the unique maximizers exist outside finitely many parameters per input and ring.
  Agreement for a single pair gives the intersection and support assertions of (5) for that pair.
* Suppose a group \(A\) acts on a tree with torsion-free vertex stabilizers satisfying (1).
  If filtrations agree at every incidence, the [graph theorem of C399 v1](Yin_C_A0399_v1.md#the-condition-on-a-single-incidence) gives torsion-freeness and (1) for \(A\), and agreement for every vertex and edge stabilizer in \(A\).
  Here the canonical division rings match under the edge identifications since the group isomorphisms preserve the actual affiliated inverses.
  The theorem also gives the support hypothesis for [C398, conclusion (1)](Yin_C_A0398_v1.md#decision-reviewed-graph-localization).
  Thus \(D_A\) is the universal localization of the graph of the actual vertex and edge division rings at the square matrices invertible over \(U_A\).
  This use does not require the vertex groups to have agreement for every subgroup.

For \(H\le G\) let
\[
           \Omega:=*_{H,\,i\ge1}G_i,\qquad
           f:\Omega\longrightarrow G
\]
be the amalgam of copies \(G_i\cong G\) with the common subgroup \(H\) and the fold identical on every copy.
The [permutation argument of C399 v1](Yin_C_A0399_v1.md#permuting-copies-and-locally-indicable-vertex-groups) gives agreement for \(H\le G\) provided that
\[
            \Omega\text{ is torsion-free and satisfies (1)},
            \qquad D_\Omega\cap U_H=D_H.                        \tag{6}
\]
For a projection over \(M_H\), uniqueness forces the maximizer over \(D_\Omega\) to be fixed by all finite permutations of the copies.
The entries then lie in \(M_H\) by square summability and the infinite orbits outside \(H\), so (6) puts them in \(D_H\).
A single copy gives the intermediate maximization over \(D_G\).
Conversely, agreement for just \(H\le G\) with \(G\) torsion-free satisfying (1) gives (6) by the graph theorem on the tree of copies and its intersection conclusion for the common edge.

### From agreement in the kernel to agreement in the group

Throughout this step assume that \(G\) is torsion-free with (1) and that filtrations agree for \(B\le N\), where \(B=H\cap N\).
We prove the right-to-left implication of (4) simultaneously for all such data by induction on the stage of \(Q\) in \(\mathcal R\).

**Finite and locally indicable quotients.**
For \(Q\) finite we have \(N\lhd G\) of finite index.
The [transfer in C399 v1](Yin_C_A0399_v1.md#transfer-from-a-normal-subgroup-of-finite-index) gives agreement for \(H\le G\) from precisely the assumed agreement for \(B\le N\).
The ambient division ring required there is supplied by (1) for \(G\).

Suppose \(Q\) is locally indicable.
Write \(\iota_j:G\rightarrow G_j\) for the copy isomorphisms, with \(\iota_j|_H\) the common inclusion of \(H\) into \(\Omega\).
Let \(Y\) denote the Bass–Serre tree for the presentation of \(\Omega\) as a tree of copies joined over \(H\), and set
\[
           \rho:=\pi f:\Omega\longrightarrow Q,\qquad
           V:=\ker\rho=f^{-1}(N).
\]
Choose the copies indexed by the vertices of a ray with edge group \(H\) on each edge.
In \(Y\) each lift of the edge from \(i\) to \(i+1\) is a coset \(uH\) with endpoints \(uG_i,uG_{i+1}\) for the same \(u\in\Omega\).
Thus at either endpoint, with index \(j\), the incidence for the action of \(V\) is
\[
       V\cap uHu^{-1}=uBu^{-1}
                  \ \le\ V\cap uG_j u^{-1}=uN_j u^{-1},          \tag{7}
\]
where \(N_j\) is the copy of \(N\).
This follows from normality of \(V\) and \(\rho\iota_j=\pi\).
Every vertex stabilizer has (1) by subgroup inheritance from \(G\), and every incidence has the required agreement by (7).
The graph theorem gives torsion-freeness and (1) for \(V\).
In particular \(B=H\cap V\) is an edge stabilizer in \(V\) at the identity coset, so
\[
                         D_V\cap U_B=D_B.
\]

Now \(\Omega/V\cong Q\).
[Jaikin-Zapirain and López-Álvarez, Proposition 6.5](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) gives (1) for \(\Omega\) over \(\mathbb C\).
Both \(V\) and \(Q\) are torsion-free, hence so is \(\Omega\).
For arbitrary cardinality one may apply the theorem to any finitely generated subgroup with kernel its intersection with \(V\) and quotient its image in \(Q\).
Each matrix in (1) has finite support.
By [C158 v3, equation (1)](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) with normal subgroup \(V\lhd\Omega\) and subgroup \(H\le\Omega\), the preceding intersection gives \(D_\Omega\cap U_H=D_H\).
This proves (6).

**Graph quotients.**
Suppose the implication holds at stage \(\alpha\) of \(\mathcal R\), and \(Q\) acts on a tree \(X\) with vertex stabilizers \(Q_x\in\mathcal R_\alpha\).
Use the same \(\Omega,Y,f,\rho,V\) as above, and let \(\Omega\) act on \(X\) through \(\rho\).
For a vertex \(x\) and an incident edge \(e\) of \(X\) we have
\[
         \Omega_x=\rho^{-1}(Q_x),\qquad
         \Omega_e=\rho^{-1}(Q_e),\qquad
         V\le\Omega_e\le\Omega_x.                               \tag{8}
\]
We first obtain (1) for \(\Omega_x\) from its action on \(Y\), before applying the induction hypothesis to (8).

Fix \(x\) and take an edge \(uH\) of \(Y\) with endpoint \(uG_j\) as in (7).
Put \(a:=\rho(u)\) and \(L:=a^{-1}Q_x a\).
The isomorphism \(uG_j u^{-1}\to G\) given by \(u\iota_j(g)u^{-1}\mapsto g\) identifies the incidence
\[
                 \Omega_x\cap uHu^{-1}
                         \le \Omega_x\cap uG_j u^{-1}
\]
with
\[
                    H\cap\pi^{-1}(L)\ \le\ \pi^{-1}(L).         \tag{9}
\]
Indeed \(u\iota_j(g)u^{-1}\) fixes \(x\) exactly when \(a\pi(g)a^{-1}\in Q_x\).
Under \(\pi\) the two groups in (9) have images \(\pi(H)\cap L\) and \(L\), respectively, with kernels \(B\) and \(N\).
This computation uses the same \(u\) at either endpoint and does not require \(H\) to be normal.

The ambient group \(\pi^{-1}(L)\) in (9) is a subgroup of \(G\), hence is torsion-free with (1).
Its quotient by \(N\) is \(L\in\mathcal R_\alpha\).
Induction for this extension and \(H\cap\pi^{-1}(L)\), using agreement for \(B\le N\), gives agreement in (9).
All vertex stabilizers of \(\Omega_x\) on \(Y\) are of this form up to isomorphism, and every incidence is covered.
The graph theorem for \(\Omega_x\) acting on \(Y\) therefore gives torsion-freeness, (1) and the localization for \(D_{\Omega_x}\).

Next \(\Omega_x/V\cong Q_x\) since \(\rho\) is surjective, and \(\Omega_e\cap V=V\).
Induction for \(V\lhd\Omega_x\) and \(\Omega_e\le\Omega_x\) applies using the just proved rank assertion for \(\Omega_x\) and the identity inclusion \(V\le V\).
This gives agreement at (8) at each endpoint.
The graph theorem for \(\Omega\) acting on \(X\) gives the first assertion of (6) and the localization for \(D_\Omega\).
We have used the action on \(Y\) for the individual \(\Omega_x\).
Using it for the whole \(\Omega\) at the outset would require agreement for \(H\le G\), the desired conclusion.

**The intersection for graph quotients.**
We use [the derivation argument of C399 v2](Yin_C_A0399_v2.md#construction-1-and-two-tree-actions) with the two specific localizations just established.
We detail why the weaker incidence hypotheses suffice.

For a tree action of \(A\) having the localization above, let \(M\) be a unital \(D_A\)-bimodule with identical complex scalar actions.
A complex derivation \(d:\mathbb CA\to M\) extends to \(D_A\) if its restrictions to the vertex group algebras extend to their division rings.
Indeed use the triangular homomorphism
\[
                  b\longmapsto
                    \begin{pmatrix}b&d(b)\\0&b\end{pmatrix}
\]
with diagonal rings \(D_A\) and off-diagonal bimodule \(M\).
The vertex extensions together with the triangular images of the stable letters respect the edge relations on the group algebras.
They respect them on the edge division rings by generation under sums, products and inverses, including conjugation by the prescribed triangular unit.
Thus they define a homomorphism from the graph of division rings.
Each square matrix inverted in the localization has triangular image with invertible diagonal blocks, since elimination over \(D_A\) detects invertibility over \(U_A\) for matrices over \(D_A\).
For a block \(C\) above two identical diagonal units \(T\), the inverse has off-diagonal block \(-T^{-1}CT^{-1}\).
The universal property gives the extension with both diagonal maps still the identity by generation.
The off-diagonal entry is the extended derivation, unique by \(d(b^{-1})=-b^{-1}d(b)b^{-1}\).
This is the [Bergman–Dicks method](../audits/literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012).

Take \(D:=D_\Omega\), \(M:=D\otimes_{D_H}D\) with outer actions, and a finite set \(I\) of copy indices.
Define \(d:\mathbb C\Omega\to M\) by
\[
           d(b)=
             \begin{cases}
              b\otimes1-1\otimes b,& b\in\mathbb CG_i,\ i\in I,\\
              0,& b\in\mathbb CG_i,\ i\notin I .
             \end{cases}
\]
Balancing makes the two prescriptions agree on \(\mathbb CH\), so the triangular maps glue by the group presentation.
The derivation is inner on every conjugate of a copy.
If \(d(b)=bm-mb\) on a copy, then on its conjugate by \(u\) the corresponding element of \(M\) is \(umu^{-1}-d(u)u^{-1}\) by the product and inverse rules.
Consequently \(d\) extends by that inner formula on the division ring of each vertex stabilizer of \(\Omega_x\) on \(Y\).
First use the localization for each \(\Omega_x\) on \(Y\), restricting the bimodule actions to \(D_{\Omega_x}\).
Then use the localization for \(\Omega\) on \(X\).
The result is a derivation on \(D\) extending \(d\).

For \(z\in D\cap U_H\), choose \(I\) containing all indices used in one rational expression for \(z\).
The extended derivation satisfies \(d(z)=z\otimes1-1\otimes z\) on this expression.
Permuting \(I\) to a disjoint set fixes \(U_H\) pointwise, so the moved expression still represents \(z\) and has derivative zero.
Therefore \(z\otimes1=1\otimes z\).
If \(z\notin D_H\), then \(1,z\) are right linearly independent over \(D_H\).
Extend them to a right \(D_H\)-basis of \(D\) and take a right linear map \(\ell:D\to D_H\) with \(\ell(1)=0,\ \ell(z)=1\).
The balanced map \(b\otimes c\mapsto\ell(b)c\) then yields \(1=0\).
Thus \(D\cap U_H=D_H\), which finishes (6) in the graph step.

**Directed unions.**
Let \(Q=\bigcup_j Q_j\) be directed with \(Q_j\in\mathcal R_\alpha\).
Set \(G_j':=\pi^{-1}(Q_j)\) and \(H_j':=H\cap G_j'\).
These groups contain \(N\) and \(B\), respectively, and \(H_j'\cap N=B\).
Since \(G_j'\) inherits (1) from \(G\), induction gives agreement for \(H_j'\le G_j'\).
The converse part of the criterion (6) gives both assertions there for \(\Omega_j'\) formed from copies of \(G_j'\) amalgamated over \(H_j'\).

As in [the directed-union argument of v2](Yin_C_A0399_v2.md#construction-2-and-directed-unions), the normal form gives embeddings \(\Omega_j'\le\Omega\) with \(\Omega_j'\cap H=H_j'\).
Indeed a syllable outside \(H_j'\) in a copy of \(G_j'\) remains outside \(H\).
Finite words give the directed union \(\Omega=\bigcup_j\Omega_j'\), so torsion-freeness and (1) pass by finite support.
Any \(z\in D_\Omega\cap U_H\) lies in some \(D_{\Omega_j'}\) by a finite rational expression and reflection of units.
The [affiliated intersection formula](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) gives \(U_{\Omega_j'}\cap U_H=U_{H_j'}\) by Fourier support of the bounded transform.
It follows that \(z\in D_{H_j'}\subseteq D_H\).
This proves (6) without requiring an arbitrary projection over \(M_H\) to occur at one stage.

**Extensions of quotient groups.**
Suppose \(Q_1\lhd Q\) with \(Q_1,Q/Q_1\in\mathcal R_\alpha\) and set \(J:=\pi^{-1}(Q_1)\).
Apply induction first to \(N\lhd J\) with quotient \(Q_1\) and subgroup \(H\cap J\).
The rank hypothesis is inherited from \(G\), and the intersection with \(N\) is \(B\).
Thus \(H\cap J\le J\) has agreement.
Now apply induction to \(J\lhd G\) with quotient \(Q/Q_1\) and subgroup \(H\).
This gives agreement for \(H\le G\).
At a limit ordinal use a stage containing the quotient.
This completes the proof of the right-to-left implication of (4).

### The converse and the special inclusions

Suppose \(H\le G\) has agreement.
By subgroup closure of \(\mathcal R\), the quotient \(H/B\cong\pi(H)\) belongs to \(\mathcal R\).
Use the implication just proved for the extension with kernel \(B\) and ambient group \(H\), taking \(B\) itself as the tested subgroup.
The group \(H\) inherits (1), and the starting inclusion is \(B\le B\).
We obtain agreement for \(B\le H\).
Transitivity gives agreement for \(B\le G\), and the intermediate group \(N\) gives agreement for \(B\le N\).

If \(H\) contains \(N\), then \(B=N\).
If \(B=\{1\}\), every input projection over the trivial group has complex entries and is its own maximizer in either ring for \(0<t<1\), by [the maximization for a projection already over the division ring](Yin_C_A0399_v1.md#subspace-filtrations-and-a-comparison-inequality).
This proves both special cases.
If \(P(N)\) holds, (4) gives \(P(G)\).
Conversely \(P(G)\) passes to subgroups by the intermediate inclusion argument.
This completes conclusion 2.

### Integer ranks from a hypothesis on the kernel

Assume only that \(N\) is torsion-free with (1), and that \(Q\in\mathcal Q^+\).
Since \(Q\) is torsion-free, an element of finite order in \(G\) belongs to \(N\) and is trivial.
We prove (1) for \(G\) by induction on the stage of \(Q\) in \(\mathcal Q^+\), simultaneously for all such extensions.

For a locally indicable quotient apply [Proposition 6.5](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) with kernel \(N\) and coefficient field \(\mathbb C\), using finite support as before.
For a torsion-free elementary amenable quotient use [Schick, corrected arXiv v4, Corollary 3.2](../audits/literature/Sch00/Yin_U001.md#normal-torsion-free-elementary-amenable-extensions).
The coefficient field \(\mathbb C\) is closed under conjugation, the kernel is normal and torsion-free with (1), and the only finite subgroup of the quotient has preimage \(N\).
The trace convention is precisely (1).

In the graph step let \(Q\) act on \(X\) with all \(Q_x\) at the preceding stage, and let \(G\) act via \(\pi\).
For a vertex \(x\) and incident edge \(e\),
\[
                 N\le G_e=\pi^{-1}(Q_e)
                      \le G_x=\pi^{-1}(Q_x).
\]
Since \(G_x/N\cong Q_x\), the rank induction gives (1) for \(G_x\).
Now \(Q_x\in\mathcal R\).
Apply conclusion 2 to \(N\lhd G_x\) and the subgroup \(G_e\), using \(G_e\cap N=N\).
We obtain agreement at the incidence without using any rank assumption on \(G\).
The graph theorem on \(X\) gives (1) for \(G\).

If \(Q\) is a directed union of groups at the preceding stage, take their preimages in \(G\).
Each has (1) by induction with kernel \(N\), so (1) passes to their union by finite support.
If \(Q_1\lhd Q\) with both \(Q_1\) and \(Q/Q_1\) at the preceding stage, first use induction with kernel \(N\) and quotient \(Q_1\) to prove (1) for \(\pi^{-1}(Q_1)\).
This is a torsion-free normal subgroup of \(G\), so the second use of induction, with this kernel and quotient \(Q/Q_1\), gives (1) for \(G\).
Both uses have smaller quotient stages.
At a limit ordinal the assertion is already available.
This proves conclusion 1, including the direct product by taking the projection onto \(Q\).

### Further consequences and limits

The intersection and support assertions of (5) follow from agreement for \(H\le G\).
The [tensor argument of C399 v2](Yin_C_A0399_v2.md#consequences-for-all-subgroups) only uses the support assertion for this pair.
Indeed for a row \(X=(x_i)\) over \(D_G\) and a column \(y=(y_i)\) over \(U_H\) with \(Xy=0\), the largest subgroup projection below \(\pi_{\ker X}\) is
\[
                   q:=1-s(\mathbb E_H(1-\pi_{\ker X})).
\]
It lies over \(D_H\) because the kernel projection lies over \(D_G\) and the support assertion applies to its complement.
The left support of \(y\) lies below \(q\), so \(qy=y\) and balancing gives
\[
          \sum_i x_i\otimes y_i=\sum_{i,j}x_i q_{ij}\otimes y_j=0
\]
since \(Xq=0\).
This gives (5) in arbitrary cardinality.
The group algebra lies in the actual division ring \(D_G\), proving the domain assertion.
The [unrestricted criterion](Yin_C_A0131_v1.md#decision-group-algebra-criterion) applies for every finite marking of a finitely generated \(G\), since every scalar kernel projection in the division ring is zero or the identity.

This project deduction by Yin’s research agents on 2026-12-12 UTC replaces the all-subgroup hypothesis on the kernel in [the extension argument of v2](Yin_C_A0399_v2.md#extensions-and-actions-on-products-of-trees) by (1).
The two uses of induction for (9) and (8) justify the two localizations with only the required incidences.
The broader assertion (4) deliberately assumes (1) for the ambient group.
For a nontrivial finite quotient we obtain no general ascent of (1) from the kernel.
No reduction of all torsion-free groups to these classes is assumed.

A search on that date for strong Atiyah under extensions, graph quotients and subgroup intersections led back to the above quotient theorems and the [graph comparison in C398](Yin_C_A0398_v1.md#comparison-and-limits).
No priority finding is made.
We use the checked source results at the scopes of the cited inspections.
In particular we checked [Jaikin-Zapirain and López-Álvarez, arXiv v4, pp. 31–32](../literature/pdf/JZLA20--arxiv-v4.pdf#page=31), and [Schick, arXiv v4](../literature/pdf/Sch00--arxiv-v4.pdf#page=8), Definition 1.2 and coefficient convention on p. 2, Corollary 3.2 on p. 8 and the normality restriction in the appended errata, PDF pp. 25–26.
We accept the stated results with those hypotheses, without claiming a fresh full audit of either source.

## Assessment history

### Decision relative-graph-quotients

| Field | Value |
| --- | --- |
| date | 2026-12-12T21:36 |
| status | open |
| reason | The relative equivalence, the two localizations under individual incidence hypotheses and the separate induction for integer ranks await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes, conclusions 1 and 2, the special inclusions, (5), the direct product and the domain and unrestricted-equation assertions. |
| argument | [Candidate proof](#argument) | Relative transfer through (7)–(9), the two derivation extensions, the converse, the separate rank induction and all consequences. |
| dependency | [Graph filtrations](Yin_C_A0399_v1.md#decision-reviewed-graph-filtrations) | Individual incidence hypothesis, integer ranks, localization applicability, support, permuted copies and finite-index transfer for the specified pair. |
| dependency | [Iterated graphs](Yin_C_A0399_v2.md#decision-reviewed-iterated-graph-filtrations) | Tree and normal form arguments, two-step derivation and directed union methods, tensor argument and conventions for the earlier classes, with the reduced hypotheses verified here. |
| dependency | [Graph localization](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Conclusion (1) for the actual vertex and edge division rings on the two actions after the required incidence agreement is established. |
| dependency | [Subgroup intersections](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Equation (1) with normal subgroup V and subgroup H in the amalgam for a locally indicable quotient, and equation (3) at the directed union. |
| dependency | [Affiliated subgroups](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, rank inheritance, preservation of affiliated inverses and reflection of units. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Lück and Linnell, Theorem 2.3(3), for the torsion-free groups with complex strong Atiyah. |
| dependency | [Locally indicable quotient](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5 over the complex numbers for the normal subgroups V and N in the two inductions. |
| dependency | [Elementary amenable quotient](../audits/literature/Sch00/Yin_U001.md#normal-torsion-free-elementary-amenable-extensions) | Corrected v4, Corollary 3.2 with normal torsion-free kernel satisfying (1), torsion-free elementary amenable quotient and the full complex coefficient field. |
| dependency | [Diekert and Weiß](../literature/pdf/DW13--arxiv-v3.pdf#page=25) | Remark 3.13(ii) and the tree and stabilizer descriptions through Theorem 3.19, including infinite graphs and actions without inversions. |
| dependency | [Unrestricted equation](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | All affiliated inputs on any fixed finite marking under the scalar kernel-projection condition. |
| support | [Elementary amenable groups](../audits/literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) | Definition using finite and abelian groups, extensions and directed unions. |
| support | [Bergman and Dicks](../audits/literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012) | Attribution for the triangular extension argument verified for the needed localizations. |

### Decision reviewed-relative-graph-quotients

| Field | Value |
| --- | --- |
| date | 2026-12-12T21:42 |
| status | proved |
| reason | The independent review verifies the two separate inductions, including the successive localizations with individual edge hypotheses, the arbitrary subgroup comparison and the stated complex coefficient field for the extension inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes, conclusions 1 and 2, the special inclusions, (5), the direct product and the domain and unrestricted-equation assertions. |
| argument | [Proof](#argument) | Relative transfer through (7)–(9), the two derivation extensions, the converse, the separate rank induction and all consequences. |
| dependency | [Graph filtrations](Yin_C_A0399_v1.md#decision-reviewed-graph-filtrations) | Individual incidence hypothesis, integer ranks, localization applicability, support, permuted copies and finite-index transfer for the specified pair. |
| dependency | [Iterated graphs](Yin_C_A0399_v2.md#decision-reviewed-iterated-graph-filtrations) | Tree and normal form arguments, two-step derivation and directed union methods, tensor argument and conventions for the earlier classes, with the reduced hypotheses verified here. |
| dependency | [Graph localization](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Conclusion (1) for the actual vertex and edge division rings on the two actions after the required incidence agreement is established. |
| dependency | [Subgroup intersections](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Equation (1) with normal subgroup V and subgroup H in the amalgam for a locally indicable quotient, and equation (3) at the directed union. |
| dependency | [Affiliated subgroups](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, rank inheritance, preservation of affiliated inverses and reflection of units. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Lück and Linnell, Theorem 2.3(3), for the torsion-free groups with complex strong Atiyah. |
| dependency | [Locally indicable quotient](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5 over the complex numbers for the normal subgroups V and N in the two inductions. |
| dependency | [Elementary amenable quotient](../audits/literature/Sch00/Yin_U001.md#normal-torsion-free-elementary-amenable-extensions) | Corrected v4, Corollary 3.2 with normal torsion-free kernel satisfying (1), torsion-free elementary amenable quotient and the full complex coefficient field. |
| dependency | [Diekert and Weiß](../literature/pdf/DW13--arxiv-v3.pdf#page=25) | Remark 3.13(ii) and the tree and stabilizer descriptions through Theorem 3.19, including infinite graphs and actions without inversions. |
| dependency | [Unrestricted equation](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | All affiliated inputs on any fixed finite marking under the scalar kernel-projection condition. |
| support | [Elementary amenable groups](../audits/literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) | Definition using finite and abelian groups, extensions and directed unions. |
| support | [Bergman and Dicks](../audits/literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012) | Attribution for the triangular extension argument verified for the needed localizations. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0341_v3.md#whole-finding) | Both classes, the full proof, all consequences, and direct source and project interfaces. |

## Current assessment

[Selected decision](#decision-reviewed-relative-graph-quotients)
