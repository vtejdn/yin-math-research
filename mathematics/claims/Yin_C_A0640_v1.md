---
author: Yin
---

# Projective induction and sharp rank denominators for finite extensions through one or two trees

The question from [A0005](../tasks/Yin_T_A0005_v1.md#contract) is how to recover the finite-subgroup denominator when finite-index transfer gives a larger bound.
We lift projective classes from the actual division closure to the ordinary complex group algebra.
For products of two trees the assembly step can be proved without assuming cocompactness.

## Statement

### Rings and trace groups

Use the [conventions of C399 v4](Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations) for discrete groups \(J\).
Write
\[
 U_J=L^0(\mathcal N(J)),\qquad
 D_J=\text{division closure of }\mathbb CJ\text{ in }U_J,\qquad
 R_J={*}\text{-regular closure of }\mathbb CJ\text{ in }U_J .
 \tag{1}
\]
For \(K_0\) use the Grothendieck group of finitely generated projective modules, with extension of scalars as the map on classes.
We identify left and right versions by finite projective duality.
Use the group trace and unnormalized matrix trace, taking the range projection for the trace of an idempotent.
Set
\[
 \ell(J)=\operatorname{lcm}\{|F|: F\le J,\ |F|<\infty\},\qquad
 \Lambda(J)=\big\langle \operatorname{tr}\pi_{\ker X}:
      X\in M_{a,b}(\mathbb CJ),\ a,b\ge1\big\rangle_{\mathbb Z}.
 \tag{2}
\]
Write \(d(J)=d\) if \(\Lambda(J)=d^{-1}\mathbb Z\) with \(d\) a positive integer, and \(d(J)=\infty\) otherwise.
The [center-valued conclusion](../audits/literature/KLS17/Yin_U001.md#the-permitted-trace-lattice-and-the-conjecture) means that for every such \(X\) the unnormalized center-valued trace satisfies
\[
 \operatorname{Tr}^{u}_J(\pi_{\ker X})\in
   \big\langle \operatorname{Tr}^{u}_J(e):
    e=e^*=e^2\in\mathbb CF,\ F\le J,\ |F|<\infty\big\rangle_{\mathbb Z}.
 \tag{3}
\]

### Lifting through trees

Let \(K\trianglelefteq G\) have finite index \(m\), with no torsion-freeness assumption on either group.
Set \(Q=G/K\), \(D=D_K\) and \(T=D_G\).
Choose lifts \(t_q\in G\) for \(q\in Q\) with \(t_1=1\).
Under either of the hypotheses below the crossed product is the actual subring of \(U_G\) given by
\[
                    T=\bigoplus_{q\in Q}Dt_q .                     \tag{4}
\]
Assume one of the following two hypotheses, using simplicial actions throughout.

* The group \(K\) acts without inversions on a nonempty tree, with vertex stabilizers all commensurable with one of them \(H\), and \(G\) commensurates \(H\).
  Each vertex stabilizer itself acts without inversions on a tree with finite vertex stabilizers, with a common bound for these finite orders over all the auxiliary actions.
* The group \(K\) acts componentwise on two nonempty locally finite trees with uniformly bounded finite vertex pair stabilizers.
  After subdivision to remove inversions let \(H,V\) be vertex stabilizers in the respective factors.
  Conjugation by \(G\) preserves the unordered pair of commensurability classes \(\{[H],[V]\}\).

Then \(D=R_K\) and \(T=R_G\) are semisimple Artinian and
\[
           K_0(\mathbb CG)\longrightarrow K_0(T)
                   \quad\text{is surjective}.                 \tag{5}
\]
Neither hypothesis requires an action of \(G\) on the trees.

### Finite-subgroup induction

Under either hypothesis, suppose in addition that \(G\) satisfies ordinary algebraic \(K\)-theory Farrell–Jones assembly over \(\mathbb C\) for the virtually cyclic family, as in the [trivial-action specialization](../audits/literature/BR07/Yin_U001.md#br07-u001).
Then (3) holds for \(G\) and extension of scalars gives
\[
       \bigoplus_{F\le G,\ |F|<\infty}K_0(\mathbb CF)
             \longrightarrow K_0(T)
       \quad\text{surjective},\qquad d(G)=\ell(G).
       \tag{12}
\]

Assembly holds for every group acting componentwise on two nonempty trees with finite vertex pair stabilizers and for every finite-index overgroup, even without local finiteness or any uniform bound on the stabilizer orders.
Consequently (3) and (12) hold in the second case of (5), including the variant with just one stabilizer class preserved by \(G\).
In particular they hold when \(G\) itself acts on two locally finite trees by individual isomorphisms and permutations of the factors with uniformly bounded finite vertex pair stabilizers.

Further, (5), (12) and (3) hold if \(G\) has any finite-index subgroup acting componentwise on two nonempty trees with uniformly bounded finite vertex pair stabilizers under any of the following additional conditions.

* The trees are locally finite and the action on the product is cocompact.
* The trees are locally finite and some vertex stabilizer in one tree is finitely generated.
* An infinite finitely generated subgroup of the acting subgroup is commensurated by that subgroup and fixes a vertex in one tree.

The same three conclusions hold for every finitely generated group quasi-isometric to a product of two bounded valence bushy trees.
In these cases \(T=R_G\) is semisimple Artinian.
None of the conclusions for two trees assumes virtual torsion-freeness or residual finiteness.

## Argument

In the second case of (5) each new pair stabilizer acts on the endpoint sets, with kernel contained in an old pair stabilizer, so the bound remains finite.
Each class is independent of the vertex by local finiteness.
If some factor is a singleton, it may be replaced by an edge on which \(K\) acts trivially.
The first hypothesis also covers the case of two such trees when \(G\) fixes just one class.

This extends the [lifting argument of C440](Yin_C_A0440_v1.md#statement) and the [two-tree argument of C439](Yin_C_A0439_v1.md#statement).
Those statements assume \(G\) torsion-free.
The changes include the weights of the coefficient spaces, the treatment of the simultaneous localization and the replacement of free relation modules by projective summands.

### Coefficients at a vertex

Put \(R=\mathbb CK\), \(\Gamma=\mathbb CG\).
Every vertex stabilizer \(J\) of the first tree, or of the second when present, acts without inversions on a tree with uniformly bounded finite vertex stabilizers.
For the two-tree case use the opposite tree.
The same is true for every subgroup of \(J\).
Such groups have a free normal subgroup of finite index.
Indeed use their [graph presentation](Yin_C_A0399_v2.md#inputs-and-the-induction), with finite vertex and edge groups.
Choose a positive common multiple \(b\) of the vertex group orders and let each vertex group act freely on \(b\) letters by copies of its regular action.
Restrictions to the two copies of each edge group are conjugate permutation actions, as both actions are free on \(b\) letters.
Fix the identifications along a spanning tree by working outwards from a root, and choose a conjugating permutation for each remaining stable letter.
This gives a homomorphism to the symmetric group on \(b\) letters injective on the vertex groups, as in the [finite permutation construction of C377 v9](Yin_C_A0377_v9.md#separating-the-vertices).
Its kernel acts freely on the tree and hence is free.
This also works for an infinite graph.

By [C399 v4](Yin_C_A0399_v4.md#an-iteration-and-its-consequences), applied first on the auxiliary trees and then on the first tree, \(d(K)=\ell(K)<\infty\), \(D=R_K\) is semisimple Artinian and subgroup filtrations agree in \(K\).
In fact the stabilizers at each step are in the hierarchy of that result, finite subgroups fix a vertex and all the local denominators have a common bound.
The [finite-index calculation](Yin_C_A0399_v4.md#coset-matrices-and-finite-index) gives \(T=R_G=\bigoplus_q Dt_q\) semisimple Artinian, with \(d(G)\mid m d(K)\).
From here on \(D\) need not be a division ring.

For any of the stabilizers or subgroups \(J\) just described, \(\mathbb CJ\) is hereditary.
In the augmented tree sequence tensored over \(\mathbb C\) with any module with diagonal action, the edge and vertex terms are induced from modules over finite group algebras and hence projective.
Similarly \(R\) has global dimension at most two, by the first tree sequence with stabilizer group rings hereditary.
By [C398, (1) and (4)](Yin_C_A0398_v1.md#conclusions) on the graph of finite groups, \(\mathbb CJ\rightarrow D_J\) is the universal localization at its square matrices invertible in \(D_J\), and \(K_0(D_J)\) is generated from finite stabilizers.
Indeed all finite coefficient rings here equal their own regular closures.

Let \(A\subseteq D\) be generated by \(R\) and \(D_H\).
This is the graph ring of the stabilizer regular closures by finite-index expansion over the intersections and [C398](Yin_C_A0398_v1.md#conclusions).
Its support hypothesis holds by C399 v4.
The [split tree resolution of C398](Yin_C_A0398_v1.md#a-flat-resolution-for-graph-rings) gives heredity, since all its vertex and edge rings are semisimple Artinian.
That result also gives the universal localization \(A\rightarrow D\), the surjection \(K_0(R)\rightarrow K_0(A)\) by generation from the vertex rings, and the [composite universal localization](Yin_C_A0398_v1.md#applications) from \(R\) to \(D\).
The map \(R\rightarrow A\) is itself the universal localization at the indicated square vertex matrices.
Indeed their inverses give all vertex rings and the resulting maps agree on each edge ring by uniqueness of the edge localization, after conjugation by the relevant stable letter.
The edge matrices inverted in the edge closure become invertible in either vertex closure by the actual subgroup inclusions.
We also write \(B\) for the corresponding ring for \(V\) in the two-tree case.
All these statements hold in both directions.

For any subgroup \(H_0\) commensurable with \(H\) in \(K\), multiplication identifies
\[
          A=D_{H_0}\otimes_{\mathbb CH_0}R=R\otimes_{\mathbb CH_0}D_{H_0}
\]
on the corresponding sides.
For the first equality expand over finite-index intersections to see that \(D_{H_0}R\) is a ring and contains all stabilizer rings.
A common bounded left multiplier invertible in \(U_{H_0}\) on the finitely many coefficients leaves disjoint coset supports, proving injection as in [C436, (2)](Yin_C_A0436_v1.md#the-two-rings-as-modules).
The opposite equality follows by adjoints.
Thus tensor and Tor with \(A\) over \(R\) can be computed by restriction and extension to \(D_{H_0}\).
In particular Tor vanishes in degrees above one when \(H_0\le H\) has finite index.
In the two-tree case choose free finite-index subgroups \(H_0\le H\), \(V_0\le V\).
They meet every opposite conjugate trivially by the finite pair stabilizers and torsion-freeness.
The proof of [C436, (3)](Yin_C_A0436_v1.md#the-two-rings-as-modules) now gives injective multiplication on \(A\otimes_R B\) and \(B\otimes_R A\).
Indeed the double coset summands are tensors over \(\mathbb C\) of the two free subgroup division rings, and clearing by bounded multipliers on opposite sides identifies their products with the ordinary Hilbert tensor of Fourier vectors on each double coset.

### Finiteness for a commensurated stabilizer

For a stabilizer \(J\) or any subgroup of one, use the two vanishing conditions
\[
     M\otimes_{\mathbb CJ}D_J=0,\qquad
                  \operatorname{Tor}^{\mathbb CJ}_1(M,D_J)=0 .
 \tag{V}
\]
Denote the finitely presented right modules satisfying them by \(\mathcal E_J\).
Use the analogous left-module convention when needed.
The [proof of C436 for induced modules](Yin_C_A0436_v1.md#finite-presentation-inside-an-induced-module) works as follows in this setting.

First, the class in (V) is closed under extensions and kernels, images and cokernels of maps within it by heredity and the Tor sequence.
For \(J_0\le J\) of finite index its membership is equivalent to membership on restriction, by \(D_J=\mathbb CJ\otimes_{\mathbb CJ_0}D_{J_0}\) and restriction of free resolutions.
Induction preserves it since \(D_J\) is free over \(D_{J_0}\).
Finite presentation is preserved in both operations and descends from restriction, by adjoining relations for the finitely many coset actions on a generating set.
Kernels and cokernels remain finitely presented by heredity, since finitely generated submodules of finite projectives are finitely generated projective.
The category \(\mathcal E_J\) has finite length by restricting to a free subgroup of finite index, using [the finite length result of C436](Yin_C_A0436_v1.md#finite-presentation-inside-an-induced-module) there.
All inequalities between subobjects remain strict on restriction.
Restriction and induction preserve finite semisimple objects by the normal-core argument of C436.
For a normal subgroup of finite index take a simple subobject of the restriction and sum its finitely many translates.
Simplicity upstairs forces that sum to be the entire restriction.
Conversely splittings downstairs can be averaged upstairs, and an induced object restricts to a sum of transports on the normal core.

We will use the following observation also for \(A,B\).
For a hereditary ring \(P\) embedded in any unital ring \(L\), let \(Z\) be a submodule of a finitely presented right \(P\)-module and suppose \(Z\otimes_P L=0\).
Then \(Z\) is finitely presented.
Write the ambient module as \(P^a/N\) with \(N\) finitely generated and take the preimage \(N'\) of \(Z\).
Split the projective \(N'\) off a free module.
Outside a finite support for \(N\), the coordinates on \(N'\) factor through \(Z\) and vanish by \(P\subseteq L\) and tensor adjunction.
Hence \(N'\) is finitely generated projective.
In particular a subobject satisfying (V) inside any sum of simple objects of \(\mathcal E_J\) splits as a sum of simples.
Its intersections with finite partial sums satisfy (V) as kernels of projections and are finitely presented by this observation.
Extend a maximal independent family of simples in the subobject to one in the whole sum.

Let \(H_0\le H\) be free of finite index.
If \(I=N\otimes_{\mathbb CH_0}R\) with \(N\in\mathcal E_{H_0}\) simple, a submodule \(Z\subseteq I\) satisfying (V) over \(H_0\) is a direct summand in a sum of modules induced from finite semisimple coefficients on first-tree stabilizers or \(H_0\).
Indeed on each vertex or edge stabilizer the double-coset decomposition of \(I\) uses only transport, finite-index restriction and induction, because all these stabilizers are commensurable.
The inclusion of \(Z\) splits on restriction by the preceding observation.
In the augmented first-tree sequence \(0\rightarrow T_1\rightarrow T_0\rightarrow I/Z\rightarrow0\), pull back the last map along \(I\rightarrow I/Z\).
The projection onto \(T_0\) splits by the restricted splittings at vertices, and the projection onto \(I\) splits by induction from the section supported at a vertex fixed by \(H_0\).
Thus \(Z\) is a summand of \(I\oplus T_1\).
Every indicated summand has a finite projective resolution of length at most one by heredity on the stabilizers and freeness of \(R\) there.

It follows that any finitely generated \(Z\subseteq A^r/R^r\) satisfying (V) over \(H_0\) has a finite projective resolution of length at most one.
To see this cover its generators by an induced \(I\) as above with \(N\) of finite length, using the [finite inverse systems over the free subgroup in C436](Yin_C_A0436_v1.md#the-module-preserved-by-the-exchange).
In the simple case the split inclusion of \(Z\) uses finitely many summands.
In general intersect \(Z\) with an induced composition series of \(I\).
These intersections and successive quotients satisfy (V) by the double-coset calculation and kernel property.
Working down from \(Z\), the top quotient is finitely generated and hence finitely presented by the simple case.
The next intersection is therefore finitely generated by lifting the relations of this quotient to a finite free cover.
Repeat and use closure under extensions.
This proves the [single-tree criterion of C440](Yin_C_A0440_v1.md#finite-generation-inside-the-first-localization) in the present setting.

### The first hypothesis

Commensuration makes \(A\) invariant under \(G\).
Write \(\Gamma=\mathbb CG\) and \(\Lambda=\bigoplus_{q\in Q}t_qA\subseteq T\).
Then multiplication gives \(\Gamma\otimes_R A=\Lambda\) with independent coset summands.
To see that \(K_0(\Gamma)\rightarrow K_0(\Lambda)\) is onto, take an idempotent \(e\in M_l(\Lambda)\).
In the right \(A\)-coordinates \(\Lambda^l=A^{lm}\) put \(U_0=\Gamma^l=R^{lm}\).
By the [finite inverse systems used in C440](Yin_C_A0440_v1.md#a-finite-module-preserved-by-an-idempotent), choose a finitely generated right \(R\)-submodule \(P'\) containing \(U_0+eU_0\) such that \(P'/U_0\) satisfies (V) on restriction to \(H\).
Indeed the finitely many required coordinates modulo \(R^{lm}\) lie in a module induced from the free subgroup \(H_0\), with coefficient in \(\mathcal E_{H_0}\).
Restriction to \(H\) is a sum of transports, finite-index restrictions and inductions preserving both vanishings.

Form \(P=\sum_q P't_q\) and \(E=P+eP\).
Both are finitely generated over \(R\) and stable under right multiplication by \(G\).
The quotient \(P/U_0\) has zero tensor with \(D_H\) by commensuration, transport and right exactness.
So does \(E/P\), an image of \(P/U_0\) because \(eU_0\subseteq P\).
Thus \(E/U_0\) has zero tensor too.
Its first Tor vanishes by heredity over \(\mathbb CH\) and its embedding into \(A^{lm}/R^{lm}\), whose first Tor vanishes by the tensor identities above and the first self-Tor vanishing for the stabilizer localization, as in C440.
This gives \(E\otimes_R A=A^{lm}\) by multiplication and \(\operatorname{Tor}_1^R(E,A)=0\).
The single-tree criterion applies to \(E/U_0\), so \(E\) and its summand \(eE\) have finite projective resolutions of length at most one over \(R\).

Choose a finite free right \(\Gamma\)-cover of \(eE\).
Its kernel is finitely generated projective over \(R\), hence finitely generated projective over \(\Gamma\) by averaging a splitting over \(Q\).
In this averaging the elements of \(K\) do not change an \(R\)-linear splitting, so the coset representatives need not form a subgroup.
Restriction to \(R\) and extension to \(A\) compute extension from \(\Gamma\) to \(\Lambda\) by the displayed coset isomorphism.
They preserve the exactness of this resolution and send its final module to \(e\Lambda^l\) by the multiplication map for \(E\), restricted by the idempotent.
The Euler class gives the desired lift.

Finally \(\Lambda\) is hereditary by restriction to \(A\) and the same averaging argument.
Any homomorphism on \(\Lambda\) inverting the square matrices of \(A\) invertible in \(D\) extends uniquely on \(A\) to \(D\).
The extension respects conjugation by \(t_q\) by uniqueness, and the products \(t_qt_s t_{qs}^{-1}\in K\) are already respected.
Thus \(T\) is this injective universal localization of \(\Lambda\).
[Hereditary lifting in C407](Yin_C_A0407_v1.md#hereditary-rings-and-the-two-maps-on-projective-classes) gives surjectivity from \(K_0(\Lambda)\), proving (5).
No integral trace theorem for projectives has entered the argument.

### Two further finiteness tests

We work from now on under the second hypothesis with free finite-index \(H_0\le H\), \(V_0\le V\).
If \(N\in\mathcal E_{H_0}\), \(I=N\otimes_{\mathbb CH_0}R\) and \(Z\subseteq I\) satisfies (V) on restriction to \(H_0\), we have the implication
\[
           Z\otimes_R B\text{ finitely presented over }B
                \quad\Longrightarrow\quad
           Z\text{ finitely presented over }R .
 \tag{I}
\]
For simple \(N\), each of the summands in the split inclusion above restricts to a free module over \(\mathbb CV_0\) since \(V_0\) intersects all the conjugate first-tree stabilizers trivially.
Thus each embeds after extension to \(B\).
Use finitely many elements of \(Z\) generating \(Z\otimes_R B\).
The projections of \(Z\) onto summands outside their finite support vanish after extension, hence already vanish before extension.
This gives a finite split inclusion.
For general \(N\), let \(Z_i=Z\cap I_i\) for the induced composition series of \(I\).
The module \(Z/Z_i\) embeds in \(I/I_i\), free on restriction to \(V_0\), so its first Tor with \(B\) vanishes by heredity over \(\mathbb CV_0\).
Thus \(Z_i\otimes_R B\) embeds in \(Z\otimes_R B\).
It has zero tensor with \(D\) through \(A\), by (V) over \(H_0\).
The hereditary finiteness observation gives its finite presentation.
By right exactness the successive quotients after extension are finitely presented, and the simple case applied to \(Z_i/Z_{i-1}\) proves (I).

We also need [C436, (9)](Yin_C_A0436_v1.md#when-finite-generation-suffices) with nonfree projectives.
Suppose \(Y\) embeds into \(Y\otimes_R A\), has zero first Tor with \(A\), extends to a finitely generated projective over \(A\), and extends to a finitely presented module over \(B\).
Then \(Y\) is finitely presented over \(R\).
Indeed surjectivity \(K_0(R)\rightarrow K_0(A)\) lets us add a finitely generated projective over \(R\) making the extension to \(A\) free.
To verify this, write the desired class in \(K_0(A)\) as the difference of two classes extended from \(R\).
Add the subtracted projective, then a complement from \(R\) to the positive projective, and finally a finite free summand to realize the stable isomorphism as an actual one.
All four hypotheses are preserved.
Now apply the basis construction of C436 on the right.
Explicitly choose columns of \(Y\) in \(A^a\) generating it over \(A\), giving a matrix \(U\) with \(UC=I_a\) over \(A\).
Write \(C=J_1 F^{-1}J_2\) by block linearization over \(R\), since \(A\) is generated by entries of inverses of square vertex matrices.
For \(s\) the size of \(F\), the columns of
\[
                  \begin{pmatrix}F&J_2\\ UJ_1&0\end{pmatrix}
\]
belong to \(R^s\oplus Y\) and form a basis over \(A\) by the Schur complement.
Change coordinates and write \(R^b\subseteq Y\subseteq A^b\), allowing this stabilization.
Cover finitely many generators after extension to \(B\) by an induced \(F'\subseteq A^b\) with \(F'/R^b\) induced from \(\mathcal E_{H_0}\), using the free subgroup inverse systems.
The map \(Y\rightarrow A^b/F'\) is zero since it is zero after extension to \(B\) and the target restricts to a free module over \(\mathbb CV_0\).
Now \(Y/R^b\) satisfies (V) over \(H_0\) by the basis choice and has finitely presented extension to \(B\) by right exactness.
Apply (I) to \(Y/R^b\subseteq F'/R^b\) and remove the summands to prove the assertion.

### Reduction to a semilinear action

In the second hypothesis only the case of two distinct classes exchanged by some element of \(G\) remains.
Write \(G_1\) for the stabilizer of \([H]\), so \(K\le G_1\) and \([G:G_1]=2\).
Use \(S\subseteq D\) for the ring generated by \(A,B\).
Put \(\Lambda=\bigoplus_{q\in Q}St_q\).
Conjugation \(\alpha_g=\operatorname{Ad}_g\) on \(D\) preserves the two rings separately for \(g\in G_1\) and exchanges them otherwise.

We first show that \(S\) is hereditary.
In the [factorization of C407, (6)](Yin_C_A0407_v1.md#passing-to-the-actual-simultaneous-ring) the inner-rank equality over a division ring is no longer available.
Instead let \(aF^{-1}b\) over \(A\), with \(F\) square invertible over \(S\), be a zero expression in \(S\).
By [C398, (3)](Yin_C_A0398_v1.md#projective-factorizations-and-the-two-grothendieck-groups), factor the matrix as
\[
     \begin{pmatrix}F&b\\a&0\end{pmatrix}
             =\binom{X}{Y}\begin{pmatrix}Z&W\end{pmatrix}
\]
through a finitely generated projective right \(A\)-module \(L\) of dimension equal to the size of \(F\).
This is the actual rank of the bordered matrix by elimination.
Here \(X\) maps \(L\) to the first free target and \(Z\) maps the first free source into \(L\).
Since \(XZ=F\), \(X\) has section \(ZF^{-1}\) over \(S\).
Its complementary summand in \(L\otimes_A S\) has dimension zero after extension to \(U_K\), hence is zero by faithfulness on idempotents over \(S\subset U_K\).
Thus \(X,Z\) are isomorphisms after extension to \(S\).
Any map on \(A\) inverting the projective maps that become isomorphisms over \(S\) therefore preserves
\[
                  aF^{-1}b=YZF^{-1}XW=YW=0 .
\]
Since \(S\) is generated over \(A\) by entries of inverses of square vertex matrices, all its expressions admit this block linearization, as in C407.
Every such map on \(A\) consequently extends uniquely to \(S\).
This proves that \(A\rightarrow S\) is a universal localization at maps of finitely generated projectives.
[NR01, Corollary 3.27](../audits/literature/NR01/Yin_U001.md#first-tor-vanishing) gives the multiplication isomorphism and first self-Tor vanishing also at projective maps.
As in C407 these imply heredity of \(S\).
For a left \(S\)-module \(Y\), multiplication \(S\otimes_A Y\rightarrow Y\) is an isomorphism, and a free \(S\)-presentation gives \(\operatorname{Tor}_1^A(S,Y)=0\) since the tensor of the relation submodule still injects by this same multiplication identity.
Thus a projective \(A\)-resolution of length one extends to a projective \(S\)-resolution of length one.
The opposite-ring argument gives right heredity.

Averaging over \(Q\) gives heredity of \(\Lambda\) as in the first case.
Any map on \(\Lambda\) inverting the specified matrices over \(R\) extends uniquely on \(R\) to \(D\), agrees on \(S\) by generation and respects the crossed products by uniqueness under conjugation.
Thus \(\Lambda\subseteq T\) is an injective universal localization and \(K_0(\Lambda)\rightarrow K_0(T)\) is onto.
In particular it suffices to lift the classes of left modules \(M=T\otimes_\Lambda M_0\) for finitely generated projective left \(\Lambda\)-modules \(M_0\).
On restriction to \(S\), \(M_0\) is a finitely generated projective left module, say \(S^{1\times n}e\) for an idempotent \(e\in M_n(S)\).
Since \(D\otimes_S\Lambda=T\), the restriction of \(M\) to \(D\) is \(D^{1\times n}e\) with a left \(G\)-action semilinear for \(\alpha_g\), preserving \(M_0\), and with \(K\) acting by ordinary left multiplication.
We need no stable freeness over \(S\).

### The relation module and its dual

We give the reduction of [C439, (2)–(5)](Yin_C_A0439_v1.md#relation-bases-in-a-finite-extension) with the resulting \(T\)-modules specified.
Let \(v_i\) be the rows of \(e\) and let \(v\) be their column, so \(ev=v\).
Choose a finitely generated \(G\)-stable left \(R\)-submodule \(W\subseteq M_0\) containing these rows with \(D\otimes_R W\cong M\) by multiplication.
To do so, express the \(t_qv_i\) as \(S\)-linear combinations of the \(v_j\).
Include intermediate rows needed to compute all these expressions and the equations \(ev=v\) by \(R\)-linear combinations and solutions of square vertex systems invertible over the vertex closures.
Include the translates of this finite list by each representative.
The span is stable by normality and the coset products.
In the tensor product each original system is invertible over \(D\), so the rows \(1\otimes v_i\) generate the original expressions and satisfy the same idempotent relations.
Each translated system starts at already obtained rows and its matrix is conjugated by the representative, hence still invertible over \(D\).
Thus sending \(v_i\) to \(1\otimes v_i\) gives a surjection from \(D^{1\times n}e\) to the tensor product, inverse to multiplication.

Take a finite free \(\Gamma\)-cover of \(W\) and extend its restriction to \(R\) by \(D\).
The resulting map of left \(T\)-modules is the evaluation
\[
            0\longrightarrow U\longrightarrow T^a
                      \longrightarrow M\longrightarrow0.          \tag{6}
\]
Indeed \(D\otimes_R\Gamma=T\), and the map to \(M\) agrees with multiplication on the chosen generators.
Write \(l=ma\), so \(U\subseteq D^l\) is the left relation module.
On \(D^l\), the \(G\)-action in coset coordinates is semilinear with monomial matrices over \(R\).

Set \(L=AW\), \(N=BW\).
We adapt the [calculations for (7)–(8) of C436](Yin_C_A0436_v1.md#intersection-after-two-scalar-extensions).
The surjection \(A\otimes_R W\rightarrow L\) gives \(D\otimes_A L=M\) by right exactness and the multiplication isomorphism for \(W\).
Also \(\operatorname{Tor}_1^A(D,L)=0\) by \(L\subseteq D^n\), heredity and the first self-Tor vanishing of the localization \(A\rightarrow D\).
Thus the presentation kernel \(U_A\) of \(A^l\rightarrow L\) is projective by heredity and extends to \(U\).
It is finitely generated since it splits off a free module, its extension \(U\) is finitely generated over \(D\), and all coordinates outside a finite support for \(U\) must vanish already over \(A\subseteq D\).
The same holds for \(U_B\), so \(L,N\) are finitely presented over \(A,B\) respectively.
Moreover
\[
                    A\otimes_R N\hookrightarrow M,\qquad
                    B\otimes_R L\hookrightarrow M.
\]
Indeed \(AB=A\otimes_R B\) by the multiplication injection above, and \(AB\otimes_B D=D\) by the ring epimorphism property of \(R\rightarrow A\).
Hence \(\operatorname{Tor}_1^B(D/AB,D)=0\) by the exact sequence and first self-Tor vanishing, and the same holds with \(N\) in the second argument by \(N\subseteq D^n\) and heredity of \(B\).
This gives the first injection by identifying \(A\otimes_R N=AB\otimes_B N\) and \(D\otimes_B N=M\).
Interchange \(A,B\) for the other.

Enlarge the cover by free \(\Gamma\)-summands mapping to zero so that \(U_A\) is induced from a finite projective over \(R\).
Indeed \(K_0(R)\rightarrow K_0(A)\) is onto.
Write \([U_A]\) as the difference of two classes induced from \(R\).
Adding a complement over \(R\) to the subtracted projective shows that \([U_A]\) plus a finite free class is induced from an actual projective.
Add a common projective summand to realize the equality, then complement it by another projective to make the added summand free.
Further free stabilization can make the number of added free summands a multiple of \(m\).

Choose \(p\in M_r(R)\) idempotent and an isomorphism \(A^{1\times r}p\rightarrow U_A\).
Let \(J\in M_{r,l}(A)\) have rows the images of the rows of \(p\), so \(pJ=J\).
Multiplication by \(J\) gives an isomorphism \(D^{1\times r}p\rightarrow U\).
For \(g\in G\) write \(gJ=C_gJ\) with the unique \(C_g=C_gp\).
Then \(C_g=\alpha_g(p)C_g\).
For \(g\in G_1\) these coefficients lie in \(A\), since \(g\) preserves the presentation kernel over \(A\).
For \(g\notin G_1\) the rows \(gJ\) belong to \(U_B\), so their images in \(B\otimes_R L\) vanish by the second multiplication injection.
Applying \(B\otimes_R-\) to the \(A\)-presentation by \(J\) writes these relations with coefficients in the span \(BA\).
Multiplication on the right by \(p\) retains those coefficients in \(BA\) and proves \(C_g\in M_r(BA)\) by uniqueness.

Use \(U^\vee=\operatorname{Hom}_D(U,D)\) with the right \(D\)-action on values and
\[
 (\varphi\cdot g)(u)=\alpha_g^{-1}(\varphi(gu)).
 \tag{7}
\]
The column \(w\) of values on the rows of \(J\) identifies the dual with \(pD^r\) on the right over \(D\), since the row relations are exactly those imposed by \(p\).
We obtain \(w\cdot g=X_g\alpha_g^{-1}(w)\), with \(X_g=\alpha_g^{-1}(C_g)=pX_g\alpha_g^{-1}(p)\).
Hence \(X_g\in M_r(A)\) for \(g\in G_1\) and \(X_g\in M_r(AB)\) otherwise.
In particular \(pA^r\) is stable under \(G_1\) by using \(g\) and \(g^{-1}\).
The formula for \(k\in K\) gives \(w\cdot k=wk\).

In fact \(U^\vee\) with (7) is the right \(T\)-module \(\operatorname{Hom}_T(U,T)\).
Let \(\pi_D:T\rightarrow D\) take the identity component in the finite-index expansion \(T=\bigoplus_q Dt_q\).
The mutually inverse maps are
\[
 f\longmapsto\pi_D\circ f,\qquad
 \varphi\longmapsto
      \left[u\longmapsto\sum_{q\in Q} t_q\,\varphi(t_q^{-1}u)\right].
 \tag{8}
\]
The second expression is independent of the representatives by \(D\)-linearity.
It is left \(D\)-linear since \(t_q^{-1}Dt_q=D\), and is left \(G\)-equivariant by replacing the representatives by their translates.
Hence it is left \(T\)-linear.
Its identity component is \(\varphi\), and for \(f(u)=\sum_q t_q d_q\) with \(d_q\in D\) we have \(d_q=\pi_D f(t_q^{-1}u)\).
Finally \(\pi_D(f(u)g)=\alpha_g^{-1}(\pi_D f(gu))\) by left \(T\)-linearity and invariance of the decomposition under conjugation.
This proves the assertion including the right \(T\)-action.

### Finite resolution after retaining the group action

The calculation now takes place in \(pD^r\).
The group \(G\) enters through (7), the subgroup \(G_1\) and its finite index over \(K\).

For each representative of \(G/K\) write the columns of \(X_g\) as finite sums of products of columns in \(pA^r\) with elements of \(B\), projecting the left factors by \(p\).
Use the columns themselves with right factor \(1\) when \(g\in G_1\).
Let \(\mathcal F\) be the finite list of all the left factors, including the columns of \(p\) for the identity.
Take
\[
 R^r\subseteq F=F_0\otimes_{\mathbb CH_0}R\subseteq A^r,\qquad
                  F_0/(\mathbb CH_0)^r\in\mathcal E_{H_0},
\]
containing all translates of \(\mathcal F\) by representatives of \(G_1/K\).
Such \(F_0\subseteq D_{H_0}^r\) exists by the [inverse systems of C436](Yin_C_A0436_v1.md#the-module-preserved-by-the-exchange), since these translates lie in \(A^r\) and \(A=D_{H_0}\otimes_{\mathbb CH_0}R\).
In particular \(F_0\) is finitely presented.
Put \(F'=F\cap pA^r\).
The intersection \(P=\bigcap_{g\in G_1/K}F'\cdot g\) is well defined and stable under \(G_1\), by the ordinary right action of \(K\).
It contains \(\mathcal F\) since all inverse translates are included in \(F'\).
Consequently
\[
              pR^r\subseteq P,\qquad pR^r\cdot g\subseteq PB
                                   \quad(g\in G).
 \tag{9}
\]
The second inclusion follows from the expressions for the chosen columns, semilinearity on \(pR^r\) and the coset decomposition, since \(X_g\) records the images of the columns of \(p\).
Indeed \(X_g\alpha_g^{-1}(p)=X_g\), so the formula on the projected standard columns gives all these images.

Here is the modification of [C439, (7)](Yin_C_A0439_v1.md#choosing-one-finite-module-for-the-subgroup-preserving-a-class) giving
\[
 P\text{ finitely presented over }R,\qquad
             P\otimes_R A=pA^r,\qquad P\otimes_R B=PB\subseteq pD^r .
 \tag{10}
\]
The quotient \(pA^r/F'\) embeds in \(A^r/F\), which is induced from \(H_0\).
For \(g\in G_1\), transport gives an embedding of \(pA^r/(F'\cdot g)\) in a module induced from \(g^{-1}H_0g\).
That subgroup is commensurable with \(H\), so its conjugates by \(K\) meet \(V_0\) in finite groups and therefore trivially.
Thus each transported ambient module restricts to a free module over \(\mathbb CV_0\).
The module \(pA^r/P\) embeds in their finite direct sum.
Since \((1-p)A^r\) is a summand of a free \(\mathbb CV_0\)-module by the opposite intersection test, \(A^r/P\) and \(F/P\) restrict to projective \(\mathbb CV_0\)-modules by heredity.
This gives the injection on extension of \(P\) to \(B\), using the multiplication injection for \(A\otimes_R B\).

The modules \(F/R^r\) and \(A^r/R^r\) satisfy (V) over \(H_0\) by the induced-module construction and the localization identities.
The kernel of \(1-p:F/R^r\rightarrow A^r/R^r\) equals \(F'/pR^r\) via the natural inclusion.
Indeed if \((1-p)f\in R^r\) then \(pf=f-(1-p)f\in F'\).
Thus \(F'/pR^r\) satisfies (V), and \(F'\otimes_R A=pA^r\) by multiplication.
Transport gives the same multiplication isomorphism for \(F'\cdot g\) since \(g\in G_1\).
Each quotient \((F'\cdot g)/pR^r\) satisfies (V) over \(H_0\), since both endpoints extend isomorphically to \(pA^r\) and the middle module lies in \(D^r\) and thus has zero first Tor with \(A\).
The vanishings pass to \(P/pR^r\) by taking intersections inside \(pA^r/pR^r\), a summand of \(A^r/R^r\).
This proves the extension to \(A\).
Now \((P/pR^r)\otimes_R B\) embeds into \((F/R^r)\otimes_R B\).
In fact \(P\cap R^r=pR^r\) by (9) and the inclusion in \(pA^r\), so the quotient of \(F/R^r\) by \(P/pR^r\) is \(F/(P+R^r)\).
The ambient quotient \(A^r/(P+R^r)\) is the direct sum of \(pA^r/P\) and \((1-p)A^r/(1-p)R^r\).
The latter is projective over \(\mathbb CV_0\), as a summand of the module \(A^r/R^r\) induced from \(H_0\).
Both summands therefore restrict to projective modules and so does their submodule \(F/(P+R^r)\).
The extended submodule has zero tensor with \(D\) through \(A\).
The hereditary finiteness observation and (I) give finite presentation first over \(B\) and then of \(P/pR^r\) over \(R\).
This proves (10).

Take \(t\in G\setminus G_1\) and \(E=PB\cap(PB\cdot t)\).
Since \(PB\) is \(G_1\)-stable, \(E\) is \(G\)-stable.
It contains \(P\) and \(P\cdot t\).
Indeed \(P\cdot t^{-1}\subseteq pA^r\cdot t^{-1}\subseteq PB\) by (9) and the exchange of \(A,B\).
By the [intersection calculation in C439, (8)](Yin_C_A0439_v1.md#making-the-module-stable-under-the-whole-group),
\[
             E\otimes_R A=PB\cdot t,\qquad E\otimes_R B=PB .
 \tag{11}
\]
For the first identity \(PB/E\) embeds in the right \(D_{H_0}\)-space \(pD^r/(PB\cdot t)\), so it has zero first Tor with \(A\) by restriction to \(H_0\) and heredity.
The map \(PB\otimes_R A\rightarrow pD^r\) is injective by the same calculation as for the two multiplication injections with \(L,N\), now on the right.
Indeed \(PB\subseteq pD^r\) and \(PB\otimes_B D=pD^r\) by (10), and the first Tor of \(D\) with \(D/BA\) over \(B\) vanishes by \(D\otimes_B BA=D\) and first self-Tor vanishing.
Its image on \(E\otimes_R A\) is contained in \((P\cdot t)A\) and contains the generating set \(P\cdot t\).
Transport by \(t\) gives the second identity.
Both extensions of \(E\) are finitely presented since \(P\) is.
Also \(E\subseteq D^r\) implies vanishing of the first Tor with \(A,B\) by restriction to \(H_0,V_0\) and heredity.

Put \(Z=E/P\).
By (10)–(11) and the Tor sequence, its tensor and first Tor with \(B\) vanish, hence the two vanishings hold on restriction to \(V\) with \(D_V\).
Its tensor with \(A\) is finitely presented by right exactness.
We have
\[
 Z\subseteq PB/P=P\otimes_R(B/R)\hookrightarrow F\otimes_R(B/R).
\]
The last injection uses projectivity of \(F/P\) on restriction to \(V_0\) and \(B/R=R\otimes_{\mathbb CV_0}(D_{V_0}/\mathbb CV_0)\) as left modules.
We apply the [finite generation assertion below](#fraction-layers) with \(F_0\) and \(Z\), extending [C438](Yin_C_A0438_v1.md#statement) to finite pair stabilizers.
This proves finite generation of \(Z\), hence of \(E\).

Take a finite free right \(\Gamma\)-cover of \(E\) with kernel \(Y\).
On restriction to \(R\), \(Y\) extends to finitely generated projectives over \(A,B\) by the first Tor vanishings, finite presentations in (11) and heredity.
The inclusion of \(Y\) in the free source gives the injection \(Y\hookrightarrow Y\otimes_R A\) and zero first Tor with \(A\).
The second of the [two finiteness tests](#two-further-finiteness-tests) gives finite presentation over \(R\).
The global dimension bound two for \(R\) now shows that a finite free \(\Gamma\)-cover of \(Y\) has finitely generated projective kernel over \(R\).
Averaging as before gives projectivity over \(\Gamma\).

Extend this finite projective resolution of \(E\) to \(T\).
Under restriction to \(D\) this is extension from \(R\) to \(D\), by \(\Gamma\otimes_R D=T\).
First extend to \(B\).
The first Tor vanishes as above and higher Tor vanishes by restriction to the hereditary ring \(\mathbb CV_0\).
The resulting projective resolution of \(PB\) extends exactly to \(D\), since \(PB\subseteq D^r\), \(B\) is hereditary and \(D\) has zero first self-Tor over \(B\).
Its final module is \(pD^r\) by (10).
All the degree-zero identifications are multiplication in the right module (7).
Thus the map \(E\otimes_\Gamma T\rightarrow U^\vee\) given by that action is an isomorphism of right \(T\)-modules, since its restriction is the isomorphism just proved.
The vanishing of positive homology after restriction gives its vanishing over \(T\) as well.

The alternating sum of the projective terms therefore lifts \([U^\vee]\) to the right projective class group of \(\Gamma\).
By (8) finite projective duality now lifts the left class \([U]\).
Explicitly, dualizing a finitely generated projective right module over \(\Gamma\) and extending to \(T\) agrees with extending first and dualizing over \(T\), by the natural map on finite free modules and their summands.
Evaluation identifies \(U\) with the double dual since it is projective over the semisimple ring \(T\).
Finally (6) lifts \([M]=a[T]-[U]\).
This proves (5) subject to the fraction assertion established below.

### Neighboring maps with finite pair stabilizers

Here we prove the finite generation input used after (11).
Write \(\mathcal X\) for the first tree and \(\mathcal T\) for the barycentric subdivision of the second, with new vertices black and old ones white.
Take \(H_c=K_c\) for \(c\in\mathcal X\), \(V_z=K_z\) for \(z\in\mathcal T\).
In particular all \(V_z\) are commensurable with \(V\).
We explain the changes to [C437](Yin_C_A0437_v1.md#statement), including the use of free subgroups in its two different counting arguments.

#### Weights and compatible diagrams

Use right modules and \(z\cdot g=g^{-1}z\).
An equivariant assignment at vertices \(z\) of one color has fibers given by direct sums of simple objects of \(\mathcal E_{V_z}\), with the corresponding actions of the stabilizers and compatible transport by \(K\).
Its subassignments are required to satisfy (V) at each vertex.
They are again sums of simples by the preceding splitting argument.
An assignment is finite if it has finitely many nonzero orbits, with finitely presented fibers there.
Along every edge \((y,x)\), with \(y\) black and \(x\) white, maps of coefficients are equivariant over \(V_y\cap V_x\).
For a transported family of such maps put
\[
  C:\bigoplus_y E_y\longrightarrow\bigoplus_x W_x,\qquad
             (Cu)_x=\sum_{y\sim x} C_{xy}u_y.
\]
Let \((\partial S)_x=\sum_{y\sim x} C_{xy}S_y\).
This gives a subassignment because at \(x\) it is the image of the sum of the maps induced from the common stabilizers over representatives of the \(V_x\)-orbits of neighbors.
Finite-index operations preserve (V) and finite semisimple objects, so \(\partial S\) is finite for finite \(S\).

For every \(J\) of finite index in a \(V_z\), choose a free finite-index \(J_0\le J\).
Its action on \(\mathcal X\) is free since each point stabilizer at a vertex is finite.
For \(M\in\mathcal E_J\) use the intrinsic vertex and edge spaces of [C435](Yin_C_A0435_v1.md#statement) for \(M|_{J_0}\) on \(\mathcal X\).
They are independent of \(J_0\) by restriction to the intersection and are transported by \(J\) by the same uniqueness and transport.
They are respected by maps on common finite-index restrictions.
Set
\[
 \nu_J(M)=\frac{\nu_{J_0}(M|_{J_0})}{[J:J_0]}
   =\sum_{c\bmod J}\frac{\dim_{\mathbb C} M_c}{|J\cap H_c|},
 \qquad
 \nu(S)=\sum_{z\bmod K}\nu_{V_z}(S_z).                             \tag{13}
\]
Indeed each \(J\)-orbit of \(c\) splits into \([J:J_0]/|J\cap H_c|\) orbits because the finite stabilizer acts freely on \(J_0\backslash J\).
This also proves that the normalized size scales by the index under restriction.
The weights of finite objects add on split sequences, have values in \(\ell(K)^{-1}\mathbb Z\), and are positive on nonzero objects.
The same is true of the corresponding edge sums by C435.

#### Comparison with the scalar test

We claim that \(C_A=C\otimes_R A\) is injective exactly when
\[
                \nu(\partial S)\ge\nu(S)
                      \qquad (S\text{ finite}).                     \tag{14}
\]
Moreover, if the right hand side is replaced by \((1+\epsilon)\nu(S)\) for some \(\epsilon>0\), then \(C\) is injective and its cokernel \(M\) satisfies
\[
              M\hookrightarrow M\otimes_R A,\qquad
                    \operatorname{Tor}_1^R(M,A)=0.                 \tag{15}
\]
For finite assignments surjectivity of \(C_A\) implies \(\nu(E)\ge\nu(W)\).

For sufficiency let \(\lambda\) equal \(1\) or \(1+\epsilon\), according to the given inequality.
Fix \(c\) and a free finite-index \(L\le H_c\).
Use the labels \(K/L\) above the orbit \(Kc\).
Every \(V_z\) acts freely on these labels because \(V_z\cap kLk^{-1}\) is finite and \(kLk^{-1}\) torsion-free.
Take any \(L\)-equivariant family of ordinary subspaces \(U_y\subseteq E_y\) of finite total dimension over the \(L\)-orbits.
Take their neighboring images \(U_x=(\partial U)_x\).
For \(b=kL\in K/L\) put \(U_{b,z}=U_{k^{-1}z}\cdot k^{-1}\).
Replacing \(k\) by \(kl\) with \(l\in L\) leaves this unchanged since \(U_{l^{-1}k^{-1}z}=U_{k^{-1}z}\cdot l\).
It also gives \(U_{jb,z}=U_{b,z}\cdot j^{-1}\) for \(j\in V_z\).
Nonzero pairs have only finitely many \(K\)-orbits because each pair orbit meets the slice at \(L\) in one \(L\)-orbit, and the trees are locally finite.
As in [C437, comparison with complex spaces](Yin_C_A0437_v1.md#from-subobjects-to-complex-vector-spaces), we can enclose these spaces in finite semisimple coefficient assignments \(T_z\), compatible with the incident maps.
Choose finitely many summands containing the transported generators on the black side, and use their neighboring images on the white side.

For \(J\le V_z\) of finite index maximize over subobjects \(P\subseteq T_z|_J\)
\[
 f_J(P)-s\nu_J(P),\qquad
 f_J(P)=\sum_{b\in (K/L)\bmod J}\dim_{\mathbb C}(U_{b,z}\cap P),
                      \qquad s\ge0 .
\]
The sum has only finitely many nonzero terms.
The function \(f_J\) is increasing and supermodular by intersection, and the size is modular because all relevant sequences split.
Both have finitely many values by (13).
The [maximizer calculation of C437, (6)](Yin_C_A0437_v1.md#maximizing-an-intersection-function) therefore gives a greatest maximizer \(P_J(s)\) and
\[
              f_J(T_z)=\int_0^\infty \nu_J(P_J(s))\,ds .
\]
Indeed maximizers are closed under sums, and the integrand is the negative slope of the piecewise linear maximum except at its finitely many breaks.

When \(J\) is normal in \(V_z\) the greatest maximizer is invariant under \(V_z\), and gives a subobject there by reflection of (V).
On invariant objects both functions scale by \([V_z:J]\), for the size by (13) and for \(f_J\) by freeness on \(K/L\).
Hence the maximizer is exactly the restriction of the full one.
Passing through the normal core proves the same statement for arbitrary \(J\).
For \(a=C_{xy}\) take \(J=V_y\cap V_x\).
If \(P,P'\) are the two maximizers on the respective fibers, replace them by \(P\cap a^{-1}P'\) and \(P'+aP\).
The size lost equals that gained by the induced isomorphism of quotients.
The loss in \(f_J\) is at most the gain, by the induced injection on the corresponding intersection quotients for each label \(b\).
Both replacements must then be maximizing, so \(aP\subseteq P'\) by greatestness on the target.
Thus the full maximizers are compatible under neighboring maps.
Apply the given \(\lambda\)-inequality to the black ones and integrate.
Counting the pair orbits first by \(z\) and then at the label \(L\) gives
\[
       \sum_{x\bmod L}\dim U_x\ \ge\
                         \lambda\sum_{y\bmod L}\dim U_y .
\]
This inequality holds for every finite-dimensional choice on finitely many \(L\)-orbits, without any \(V_y\)-invariance of the chosen subspaces.
Apply [C435, (3)](Yin_C_A0435_v1.md#the-rank-of-a-map-supported-on-incidences) to the free action of \(L\) on \(\mathcal T\).
For every right \(R\)-module \(N\), restriction of \(N\otimes_R A\) to \(D_L\) is naturally \(N|_{\mathbb CL}\otimes_{\mathbb CL}D_L\) by multiplication, taking \(H_0=L\) in the tensor formula.
It identifies the unit maps from \(N\) and identifies the extended maps for \(C\).
Thus we get injectivity over \(A\), and in the strict case the cokernel injection in (15).
The two original modules restrict to free modules over \(\mathbb CL\) by freeness on \(\mathcal T\), so embed on extension and have zero first Tor with \(A\).
This proves injectivity before extension and the Tor assertion of (15).

For necessity use the actual vertices \(c\), with a free subgroup \(L_c\) of finite index in each \(H_c\).
The intrinsic spaces \((S_y)_c\) of a finite subassignment and the corresponding \(((\partial S)_x)_c\) are compatible under the edge maps by C435 and finite-index restriction.
They give free summands on restriction to \(L_c\) by choosing complements at orbit representatives.
Both dimension sums over \(L_c\)-orbits are finite by finite support of the intrinsic diagrams over free subgroups of finite index and the pair count below.
Injectivity after extension to \(D_{L_c}\) bounds the sum of black dimensions over \(L_c\)-orbits by the corresponding white sum, since the free summands over \(\mathbb CL_c\) stay split after tensoring.
Divide by \([H_c:L_c]\) and sum over \(K\)-representatives \(c\).
The black total is
\[
 \sum_{c\bmod K}\sum_{y\bmod H_c}
       \frac{\dim(S_y)_c}{|H_c\cap V_y|}
       =\sum_{y\bmod K}\sum_{c\bmod V_y}
       \frac{\dim(S_y)_c}{|H_c\cap V_y|}=\nu(S).
\]
Each summation counts the same orbits of pairs with the indicated stabilizer weight.
The white total is \(\nu(\partial S)\), which proves (14).

#### Duality and the finite generation step

For a finite object satisfying (V), take its first Ext into the stabilizer ring followed by the complex linear anti-involution \(k\mapsto k^{-1}\).
This anti-involution extends to the actual closures by taking the adjoint followed by coefficient conjugation in the regular representation.
Choose a resolution of length one by finitely generated projectives using finite presentation and heredity.
Its differential becomes invertible over \(D_J\) by (V).
The duality is exact and involutive, since transposing such a resolution gives another such presentation.
In detail, the transpose is injective because it is injective after extension and its source embeds on extension.
The new cokernel again satisfies (V), and dualizing back gives the original presentation by finite projective duality.
The long exact Ext sequence gives exactness because the degree-zero Hom groups vanish by the embedding in \(D_J\) and the higher Ext groups vanish by heredity.
Restriction to finite index commutes with this duality by projecting values of functionals to the subgroup ring, using the dual coset bases as in [C437, reversing an incidence](Yin_C_A0437_v1.md#reversing-an-incidence).
Thus restriction to a free subgroup and C435 show that duality preserves (13).

A finite coefficient assignment induces a finitely presented \(R\)-module.
Its resolution extends exactly to \(A\) by freeness on \(L_c\) and to an exact complex with zero homology over \(B\) by (V) and finite-index transport.
Consequently its extension to \(A\) has zero tensor and first Tor with \(D\), by computing both compositions on that resolution, since the bounded below exact projective complex over \(B\) splits.
The same transpose duality applies over \(A\), with \(D\) in place of \(D_J\).
Duality commutes with induction followed by extension to \(A\) here by the finite-projective tensor and Hom identities, since the coefficient module and its dual both give exact positive-degree extensions.
On an edge the first map from the vertex to the edge restriction is the coset sum \(s\otimes r\mapsto\sum_a sa\otimes a^{-1}r\) over left cosets of the common stabilizer in the source stabilizer.
The last map is the balancing quotient to the target.
The projection pairing just described makes the two operations transposes, so the reversed incidence with dual coefficient map is exactly the dual after extension to \(A\).
This is the same finite-index computation as in C437, with finite projectives in place of free presentations.
A surjection therefore gives an injection of the duals.
Apply (14) to the entire dual source to obtain the asserted weight inequality for surjections.

Under the stronger bound in (14) with a single \(\epsilon>0\) for all finite subassignments, let \(Z\subseteq M\) satisfy (V) on restriction to \(V\) and have \(Z\otimes_R A\) finitely generated.
We claim that \(Z\) is finitely generated over \(R\).
Here the [ball decomposition of C437, (9)–(11)](Yin_C_A0437_v1.md#decomposition-by-support-on-the-second-tree) applies with the present semisimple coefficients.
In its notation \(U\) is the inverse image of \(Z\) in the white sum and \(U_x=U\cap W_x\).
For a ball of radius \(r\) centered at \(v\), white for even \(r\) and black for odd \(r\), intersect \(U\) with the white sum on that ball and choose a complement to the sum of the intersections on the neighboring balls of radius \(r-1\).
For \(r=0\) the sum is zero.
These choices can be equivariant because the ball intersections are kernels in (V) over \(V_v\), and the sums on neighboring balls are images of induced objects by finite-index restriction and induction.
All split by the semisimple calculation above.
The directness argument in C437 uses only the tree, finite support and the coloring.
After absorbing contained balls, a remaining ball maximizing distance to a root plus radius has a boundary away from the root missed by all other balls.
Its term in a zero relation is then supported in a neighboring smaller ball, contradicting the complement choice.
The complements exhaust \(U\) by finite support.
At radius one take first the images of complements to
\[
           E'_y=C_y^{-1}\left(\bigoplus_{x\sim y}U_x\right)
\]
where \(C_y\) is the map from the single black fiber.
Eliminating these terms gives the direct decomposition into the quotient of \(\bigoplus_x U_x\) by \(C(\bigoplus_y E'_y)\) and a sum of induced semisimple coefficients from the other complements.
Only finitely many induced simple summands in this latter part can occur, since each embeds on extension to \(A\) by freeness over \(L_c\), and the extended sum is finitely generated.

For the first part take a finite subassignment \(F_*\) of the \(U_x\) generating the extended quotient.
For any finite \(F\) between \(F_*\) and these fibers, take a finite assignment \(T'\subseteq E'\) whose image after extension hits \(F/F_*\) modulo \(F_*\), by taking witnesses for its finite generating set.
All target assignments in this calculation can be taken inside \(F+\partial T'\) because subassignments split on each vertex and thus after induction and extension.
Choose \(S\subseteq T'\) maximizing
\[
                       \nu(S)-\nu((\partial S+F)/F).
\]
The bounded discrete weights give a maximum.
By (14) the quotient map from \(T'/S\) modulo \(\partial S+F\) becomes injective over \(A\), since a violation would increase the maximum on taking the preimage.
The map from \(S\) to the neighboring target assignment \((\partial S+F)/F\) becomes surjective over \(A\).
Indeed if it failed, (14) on the dual would give a subassignment in the dual target with larger size than its dual neighboring images.
Taking annihilators as in [C437, the generator bound](Yin_C_A0437_v1.md#bounding-the-single-vertex-generators) produces a smaller source whose loss is strictly less than the loss of target size, contradicting maximality.
The duality applies also to the kernel and cokernel after extension, by heredity and the two vanishings for the finite assignments.
By injectivity on the quotient the witnesses for \(F/F_*\) come from \(S\) after extension.
Thus extension gives a surjection from \(S\) to \((\partial S+F)/F_*\).
Applying the weight inequality for surjections and the strict bound gives
\[
 \nu(F)-\nu(F_*)\le
 \nu(S)-\nu((\partial S+F)/F)
 \le\min\{\nu(S),\nu(F)-\epsilon\nu(S)\}\le\frac{\nu(F)}{1+\epsilon}.
\]
It follows that the weights of all such \(F\) are bounded uniformly.
Every nonzero simple contributes at least \(1/\ell(K)\) by (13), so only finitely many orbits of simple summands occur in the \(U_x\).
The quotient part is therefore finitely generated as well.

<a id="fraction-layers"></a>
#### From the layers of the fraction module to its submodules

The precise assertion needed above is as follows.
Let \(F_0\) be a finitely presented right \(\mathbb CH_0\)-module embedded in a \(D_{H_0}\)-space and \(F=F_0\otimes_{\mathbb CH_0}R\).
If \(Z\subseteq F\otimes_R(B/R)\) satisfies (V) on restriction to \(V\) and \(Z\otimes_R A\) is finitely presented, then \(Z\) is finitely generated over \(R\).

We apply the layer argument of [C438](Yin_C_A0438_v1.md#the-filtration-of-the-fraction-module), explaining the finite stabilizers in the construction and transfer.
For any finite-index \(J\le V_z\), filter \(B/R\) on the right over \(\mathbb CJ\) by successive socles relative to \(\mathcal E_J\).
Here a socle is the sum of simple subobjects in this category.
For clarity, \(D_J/\mathbb CJ\) satisfies (V) because multiplication \(D_J\otimes_{\mathbb CJ}D_J\rightarrow D_J\) is an isomorphism and \(\operatorname{Tor}_1^{\mathbb CJ}(D_J,D_J)=0\) by the [universal localization property](../audits/literature/NR01/Yin_U001.md#first-tor-vanishing).
Hence \(B/R\) also satisfies (V) by its right coset decomposition below.
Finite-index restriction preserves socles.
For normal restriction the sum of the finitely many translates of a simple subobject downstairs is finite semisimple there, hence also upstairs by averaging and reflection of (V).
The other inclusion follows by semisimplicity on restriction.
Use the normal core and repeat on quotients.
Sums and intersections in these calculations are taken inside objects satisfying (V), so the kernel and image argument applies to finite sums and filtered unions give arbitrary sums.
Socles commute with direct sums by projection onto each summand.
In particular using
\[
                    B/R=\bigoplus_{kJ\in K/J} k(D_J/\mathbb CJ)
\]
gives the same filtration for all these \(J\), by commensurability.
Left translation is right \(\mathbb CJ\)-linear and right translation transports the filtration to that for a conjugate of \(J\).
The latter filtration agrees by restriction to the common intersection, so the filtration is invariant on both sides.
It is exhaustive by taking a free finite-index \(J\) in this display and applying the finite inverse systems and finite length result of C436 to any finite list of coefficients.

Denote the filtration by \(N_i\), starting with \(N_0=0\), and the layers by \(M_i=N_i/N_{i-1}\).
We have
\[
                  M_i=\bigoplus_{kJ\in K/J} kM_i(J)
\]
where \(M_i(J)\) is the corresponding layer of \(D_J/\mathbb CJ\).
The steps, layers and tails restrict on the left to free \(\mathbb CH_0\)-modules since \(H_0\) acts freely on \(K/J\).
Thus \(L_i=F\otimes_R N_i\) filter \(L=F\otimes_R(B/R)\) with layers \(F\otimes_R M_i\).
These modules and their tails satisfy (V) over \(V\) by tensoring a finite presentation of \(F\) and using closure under cokernels.

The free subgroup \(H_0\) acts freely on the second tree.
Use [C435, (4)](Yin_C_A0435_v1.md#finding-strict-presentations) to present \(F_0\) there with finite complex coefficient spaces \(D_y,G_x\) at representatives of the black and white \(H_0\)-orbits in the barycentric subdivision.
The symbol \(D_y\) here denotes a complex space.
Write each edge representative as \((y,h_a^{-1}x)\), \(h_a\in H_0\), with matrix entry \(C_a h_a\), summed over the edges with the indicated endpoints.
Then for some \(\epsilon>0\) and every family of subspaces \(U_y\subseteq D_y\),
\[
             \sum_x\dim\Big(\sum_{a:y\rightarrow x} C_a U_y\Big)
                       \ge (1+\epsilon)\sum_y\dim U_y .
 \tag{16}
\]
On each layer this presentation becomes a neighboring map as above.
Here are the coordinate details of the [vertex decomposition of C438](Yin_C_A0438_v1.md#decomposition-indexed-by-vertices).
For each \(y\) decompose its copy of \(M_i\) according to \(b=k^{-1}y\), with piece \(kM_i(V_b)\).
Indeed the projection onto \(D_{V_y}k=kD_{V_b}\) agrees in the left and right coset expansions of \(B\), since grouping by double cosets identifies \(D_{V_y}l\mathbb CV_b=\mathbb CV_y lD_{V_b}\) by finite-index expansion over the common intersection.
This identity also works for the semisimple rings here.
The particular double coset of \(k\) is one coset on either side, so its projection preserves the right socle filtration.
Use the identical rule for \(x\).
On an actual edge \((b,w)\), write \(J=V_b\cap V_w\).
The map on restriction to \(J\) uses the bijection
\[
          (y,kJ),\ kb=y
                 \ \longmapsto\ (x,h_a kJ),\ h_a kw=x .
\]
Indeed \(kw\) is a neighbor of \(y\), with a unique element of \(H_0\) carrying it to a white representative.
Conversely for \(lw=x\) the unique element of \(H_0\) taking \(lb\) to a black representative gives the inverse.
The bijection uses freeness of \(H_0\), irrespective of the presence of torsion in \(K\).
The coefficient map on each label is \(C_a\) tensored with the identity on \(M_i(J)\) after matching representatives, with only invertible left translations on the second factor under a change of representatives.

For a finite black subassignment \(S_b\) and its neighboring white images \(S_w\), use [the transfer comparison of C438](Yin_C_A0438_v1.md#transfer-of-the-expansion-estimate) with (13).
More explicitly, on restriction to \(J\le V_b\) of finite index choose subspaces \(T_{y,kJ}\subseteq D_y\) and maximize \(f_J-sd_J\) for \(s\ge0\), where
\[
  d_J=\sum_{y,kJ:\,kb=y}\dim T_{y,kJ},\qquad
  f_J=\nu_J\left(S_b|_J\cap
          \bigoplus_{y,kJ:\,kb=y}T_{y,kJ}\otimes_{\mathbb C} kM_i(J)\right).
\]
There are only finitely many labels with nonzero complex factor since the number of labels for fixed \(y\) is at most \([V_b:J]\).
Use the white version as well.
The intersection is a finite semisimple subobject by projection to a complement.
Its weight is supermodular in the family by the intersection inequality and additivity on subobjects.
The greatest maximizer exists by discreteness and boundedness.
For normal \(J\) it repeats one subspace for each label with fixed \(y\), because \(V_b\) permutes these labels transitively while preserving both functions.
On repeated families both quantities scale by \([V_b:J]\) by (13) and the label count.
For arbitrary \(J\) use the normal core in \(V_b\) to compare first to \(V_b\) and then to \(J\).
Hence these maximizers are restrictions of the ones at full stabilizers.

On an actual edge take the common \(J\) in the label bijection.
The maps \(C_a\) carry the maximizing subspaces into those of the target.
Indeed taking preimage intersections on the black side and sums with the images on the white side gives equal changes in \(d_J\) by ordinary rank and nullity on each matched pair.
The black loss in \(f_J\) is at most the white gain by the induced injection on quotients of intersections, since the maps act by \(C_a\) on the first factor and isomorphisms on the second.
This proves the assertion by greatestness on the white side.
At full stabilizers, the maximizing spaces are transported by \(K\) and give just one subspace per \(H_0\)-representative when summing over \(K\)-representatives.
Apply (16) and integrate in \(s\), using \(\int_0^\infty d_{V_b}(s)\,ds=\nu_{V_b}(S_b)\) and its white analogue from the same maximizer calculation as before.
This gives the strict inequality in (14) with the same \(\epsilon\) for every layer.

Each layer of \(L\) therefore embeds in its extension to \(A\) and has zero first Tor with \(A\) by (15).
The two properties pass to extensions by the Tor sequence and comparison of the two short exact sequences, and to filtered unions by exactness of filtered colimits and a fixed free resolution for \(A\).
They apply in particular to each tail \(L/L_i\).
Put \(Z_i=Z\cap L_i\).
The \(Z_i\) satisfy (V) on restriction to \(V\) as kernels of maps between such modules.
Since \(Z/Z_i\subseteq L/L_i\) and Tor with \(A\) vanishes above degree one, \(Z/Z_i\) has zero first Tor with \(A\).
Hence \(Z_i\otimes_R A\) embeds into the finitely presented \(Z\otimes_R A\).
It has zero tensor with \(D\) through \(B\), so is finitely presented by the hereditary finiteness observation.
Right exactness gives the same conclusion for each \((Z_i/Z_{i-1})\otimes_R A\).
The finite generation step just proved applies on each layer to \(Z_i/Z_{i-1}\), which inherits (V).
Finally some \(Z_i\otimes_R A\) already exhausts \(Z\otimes_R A\), since the latter is finitely generated.
Then \(Z/Z_i\) has zero tensor but embeds in a tail that injects on extension.
Thus \(Z=Z_i\), and the finitely many layers give the required finite generation.
This finishes the proof of (5).

### From ordinary projective induction to the sharp denominator

Under the hypotheses of (5), ordinary algebraic \(K\)-theory Farrell–Jones assembly for \(G\) over \(\mathbb C\) implies (12).
Indeed [BLR08, Theorem 1.5(i)](../audits/literature/BLR08/Yin_U001.md#blr08-u001), with the [induction convention checked in LR05](../audits/literature/LR05/Yin_U001.md#lr05-u001), gives integral surjectivity to \(K_0(\mathbb CG)\), as \(\mathbb C\) is a field of characteristic zero.
Composition with (5) gives the displayed map.
The trace of a finite group algebra idempotent is the complex rank on copies of the finite regular representation divided by \(|F|\).
Induction to the affiliated algebra preserves that value by the coset decomposition of the regular representation, and trace is additive on projective classes.
The [projection trace group calculation of C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) applies since \(T=R_G\), giving the upper bound, and the averaging idempotents give equality.
In fact the [projective implication of KLS17, Theorem 3.7](../audits/literature/KLS17/Yin_U001.md#the-projective-formulation-with-its-full-hypothesis) gives the center-valued conjecture, since \(T\) is semisimple Artinian.
No passage from arbitrary short exact sequences over a group ring to the affiliated algebra is used.

<a id="two-tree-assembly"></a>
#### Assembly without cocompactness

Let \(K\) act componentwise by simplicial automorphisms on two nonempty trees with finite vertex pair stabilizers.
Here neither local finiteness of the trees nor a uniform order bound is needed.
Then \(K\) and every finite-index overgroup satisfy algebraic Farrell–Jones assembly with coefficients in \(\mathbb C\).
In particular (12) and the center-valued conclusion hold in the second case of (5), and also when only one of the classes is invariant under \(G\).
Thus they hold for every action on two locally finite trees by individual isomorphisms and permutations of the factors with uniformly bounded finite vertex pair stabilizers.
Indeed the kernel of the permutation action then has index at most two and its two classes are permuted by the group.

To prove the assembly assertion fix a finitely generated subgroup \(J\le K\), a base vertex pair \(o\) in the product \(X\) and a finite symmetric generating set of \(J\).
Take the union of the \(J\)-translates of \(o\) and of finite edge paths joining \(o\) to \(so\) for each generator \(s\).
This is a connected \(J\)-invariant subcomplex \(Y_0\subseteq X\) with finitely many cell orbits.
Consider the directed system by inclusion of all connected \(J\)-invariant subcomplexes \(Y\) containing \(Y_0\) with finitely many cell orbits.
Their finite unions have these same properties.
Any finite subcomplex of \(X\) can be included by connecting it to \(o\) with finitely many paths and adjoining all translates.

Each \(Y\) is locally finite.
For each oriented edge orbit the edges in the orbit starting at a fixed vertex form either an empty set or a single orbit under the finite vertex stabilizer.
There are finitely many such orbits, and squares are determined by their two incident directions at the vertex.
The links in \(Y\) are subgraphs of the complete bipartite links in \(X\), hence are simple and contain no triangles.
They are therefore flag simplicial complexes.
This is specific to dimension at most two, since removal of higher cells could otherwise leave a clique without its simplex.
By [Lea13, Theorems B.8 and C.9](../audits/literature/Lea13/Yin_U001.md#lea13-u001), the universal cover \(\widetilde Y\) with the lifted piecewise Euclidean metric is CAT(0).
It is a proper space of dimension at most two.
Indeed the combinatorial distance from a fixed vertex, extended linearly on edges and bilinearly on squares, has Lipschitz constant at most \(\sqrt2\) by the unit bound on each partial derivative.
Thus metrically bounded balls meet only finitely many vertices and cells by local finiteness and the uniform diameter bound on cells.

Use the group \(J_Y\) of pairs \((g,[\gamma])\) with \(g\in J\) and \([\gamma]\) a path class in \(Y\) from \(o\) to \(go\) relative to endpoints.
Multiplication is
\[
        (g,[\gamma])(h,[\eta])
                  =(gh,[\gamma*(g\eta)]) .
\]
This is associative by concatenation up to path homotopy, with identity the constant path at \(o\) over \(1\) and inverse given by the reversed path translated by \(g^{-1}\).
It acts on \(\widetilde Y\) in the based-path model by \([\delta]\mapsto[\gamma*(g\delta)]\).
This action is by cubical isometries because its projection on \(Y\) is the given cellular isometry and the covering map is locally isometric.
The projection \(J_Y\rightarrow J\) is onto by connectedness.
Its kernel acts freely and transitively on each vertex fiber by concatenating based loops.
Hence vertex stabilizers inject into the finite stabilizers downstairs, and the quotient has finitely many cell orbits.
Properness follows because only finitely many vertices lie at bounded distance from a given vertex and every vertex stabilizer is finite.
Thus \(J_Y\) acts properly and cocompactly on \(\widetilde Y\).

An inclusion \(Y\subseteq Y'\) sends the same path to its class in \(Y'\), giving compatible homomorphisms \(J_Y\rightarrow J_{Y'}\) over \(J\).
We have
\[
                    \operatorname*{colim}_{Y}J_Y\cong J .
\]
In fact every kernel element is represented by a loop in a locally finite \(Y\), hence lies in a finite subcomplex there by compactness.
This subcomplex lies in the product of two finite subtrees of \(X\), obtained by spanning the coordinate projections.
That product is contractible, so the loop dies upon including this finite product in \(Y'\).
Together with surjectivity this proves the colimit identity.
No injectivity of transition homomorphisms is asserted.

The [CAT(0) assembly input of Weg12](../audits/literature/Weg12/Yin_U001.md#weg12-u001) and [Weg15, Examples 2.14 and 2.16 and Proposition 2.17](../audits/literature/Weg15/Yin_U001.md#weg15-u001) give FJCw for each \(J_Y\), hence for \(J\) by directed colimits with arbitrary structure maps.
Taking the directed union over finitely generated \(J\) gives FJCw for \(K\), and the same proposition gives FJCw for every finite-index overgroup.
Use the trivial finite wreath factor and the [trivial-action specialization of BR07](../audits/literature/BR07/Yin_U001.md#br07-u001) for ordinary assembly over \(\mathbb C\).
These are the established external inputs at the inspection scopes recorded there.
The cover construction supplies only the ordinary assembly step in (12).
In particular the universal covers need not themselves be products of trees, and the calculation makes no assertion about rank approximation along the colimit.

#### Finite extensions of cocompact lattices in products of two trees

Let \(G\) have a finite-index subgroup \(K\) acting componentwise and cocompactly by simplicial automorphisms on two nonempty locally finite trees with finite vertex pair stabilizers.
Then (12) and the center-valued conclusion hold, with no restriction on the finite quotient or on the torsion of \(G\) or \(K\).
Take the normal core of \(K\) in \(G\) first, retaining all the geometric assumptions, and subdivide as needed.
There are finitely many orbits of vertex pairs, so their stabilizer orders are uniformly bounded.
By the preceding assembly result it remains to prove (5).

For (5) adapt the [cocompact geometric argument of C441](Yin_C_A0441_v1.md#the-cocompact-case) to finite stabilizers.
A finite tree gives a stabilizer class of finite index fixed by all automorphisms.
Otherwise every stabilizer of a vertex on one tree acts cocompactly on the opposite tree with finite vertex stabilizers, by intersecting the finitely many pair orbits with the corresponding slice.
Its free finite-index subgroup acts freely there and is infinite because that tree is infinite and the action is cocompact.
Thus each tree contains a line.
The argument in C441 shows that each is either bushy or at bounded distance from its unique line.

For an automorphism \(\theta\) of \(K\), fix a base pair \(x\) and for each point \(z\) choose \(k(z)\in K\) with \(d(k(z)x,z)\le R_0\) for a fixed cocompactness radius \(R_0\).
The map \(f(z)=\theta(k(z))x\) is a quasi-isometry, with \(d(f(gx),\theta(g)x)\) uniformly bounded.
Indeed the set of elements moving \(x\) at most \(2R_0+1\) is finite by properness, giving a uniform bound for the image distance of points at distance at most one by applying \(\theta\) to their increments.
Use geodesic subdivision for the upper estimate.
The same finite-set argument at distance \(R_0\) gives the orbit bound and shows that the construction with \(\theta^{-1}\) is a coarse inverse.
Thus no choice of a unique group element at an orbit point is required.
The [projection comparison of C441 using KKL98](Yin_C_A0441_v1.md#recovering-the-stabilizers-of-the-bushy-factors) applies to these spaces, since its geometric hypotheses use only the locally finite cocompact trees and their bushy or Euclidean types.
For a matched bushy pair of coordinates \(i,j\), the \(j\)-projection of \(f\) stays a bounded distance from a quasi-isometry of the \(i\)-coordinate.
Consequently \(g\) fixing \(x_i\) implies uniformly bounded displacement of \(x_j\) by \(\theta(g)\), and \(\theta(g)\) fixing \(x_j\) implies uniformly bounded displacement of \(x_i\) by \(g\), by the lower quasi-isometry bound.
Each bounded orbit of vertices is finite, proving commensurability in both directions.
Thus one bushy tree gives an invariant class and two bushy trees give an invariant unordered pair.
These alternatives give (5).

For two two-ended trees take the subgroup preserving both orientations, of index at most four as in the [line argument of C441](Yin_C_A0441_v1.md#two-lines).
It acts on the two invariant lines by integral translations with finite kernel \(N\) because fixing both lines pointwise fixes a vertex pair.
Centralizing \(N\) gives a finite-index subgroup whose translation kernel is central and finite.
Lift a basis of its image in \(\mathbb Z^2\).
The \(|N|\)-th powers of the lifts commute with the entire subgroup since all commutators belong to the finite central kernel.
Their projections are independent and generate a finite-index sublattice of the image, so they generate a free abelian subgroup of finite index in \(K\).
Take its normal core \(J\) in \(G\).
For completeness \(K_0(\mathbb CG)\rightarrow K_0(T)\) is also onto here.
Put \(P=\mathbb CJ\), a Laurent polynomial ring, and let \(L\) be its fraction field, which equals \(D_J\).
Indeed a free abelian group has integer ranks by [C399 v3](Yin_C_A0399_v3.md#conclusions), and taking ordinary fractions then gives its division closure.
In a finite right \(T\)-module take the \(\Gamma\)-span of an \(L\)-basis.
It is finite over \(P\) and extends to the original module on localization, since it is contained in the \(L\)-space and contains a basis.
As in [C457, the preserved module](Yin_C_A0457_v1.md#a-preserved-module), \(P\) is Noetherian of global dimension at most \(\operatorname{rank}J\).
Take finite free \(\Gamma\)-covers up to this bound, using Noetherianity on restriction and averaging to obtain a finitely generated projective last kernel.
The resulting resolution extends exactly to \(T\), since on restriction to \(P\) this is localization to \(L\) by \(\Gamma\otimes_P L=T\).
Its Euler class proves (5) and completes (12) in this case.

#### Local consequences

The same conclusion holds if \(K\) acts componentwise on two nonempty locally finite trees with uniformly bounded finite vertex pair stabilizers, without assuming cocompactness, and a vertex stabilizer in one tree is finitely generated.
More generally, for arbitrary simplicial trees with the same bound on pair stabilizers, it suffices that an infinite finitely generated subgroup of \(K\) fixing a vertex of one tree is commensurated by \(K\).
Pass to the normal core first and subdivide as needed, taking intersections with the core for the indicated subgroups.

For the latter assertion use the [subtree construction of C441](Yin_C_A0441_v1.md#arbitrary-simplicial-trees) with the following changes.
Intersect the infinite subgroup with a free finite-index subgroup of its vertex stabilizer obtained from the opposite tree as above.
The resulting subgroup \(B\) remains infinite, finitely generated and commensurated by \(K\).
It fixes a vertex \(x\) in the first tree and acts freely on the second.
Its axis hull \(U\) in the second tree is locally finite, \(B\)-cocompact and \(K\)-invariant by the argument of C441, since passing to a finite-index subgroup preserves the hull.

For a finite set \(F\subset G\), put \(G_0=\langle F,B\rangle\) and \(L=G_0\cap K\).
The finitely generated group \(L\) acts with finite quotient on the hull \(S\) of \(Lx\) by taking generator paths.
For any vertex \(v\) on a path \([lx,rx]\), the stabilizer \(L_v\) contains \(B_v=B\cap lBl^{-1}\cap rBr^{-1}\) of finite index in \(B\).
Then \(B_v\) acts cocompactly on \(U\), whereas \(L_v\) has finite vertex stabilizers there.
For a vertex \(u\in U\), the orbit \(L_v u\) meets only finitely many \(B_v\)-orbits and its orbit map has finite fibers, so \([L_v:B_v]<\infty\).
Thus all \(L_v\) are commensurable, making \(S\) locally finite by the finite edge orbit test of C441.
The action of \(L\) on \(S\times U\) is cocompact by the finitely many first-coordinate orbits and the cocompactness of their stabilizers on \(U\).
Use the preceding theorem on the finite extension \(G_0\).

For locally finite trees an infinite finitely generated vertex stabilizer is already commensurated by \(K\).
If the stabilizer is finite, all the stabilizers on that tree are finite by commensurability.
For each finite set \(F\subset G\), take \(G_0=\langle F\rangle\) and restrict the action of its intersection with the core to the hull of an orbit, which has finite quotient by the same generator paths.
Use a point as second tree to obtain the cocompact case.

In either case (12) passes to \(G\).
Every matrix idempotent over \(D_G\) uses only finitely many group elements in finitely many scalar rational expressions.
For the corresponding \(G_0\), invertibility of each intermediate denominator is reflected by [affiliated subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Thus that idempotent already belongs to the matrix ring over \(D_{G_0}\).
Inducing its projective-class expression from (12) to \(D_G\) proves the asserted surjectivity for \(G\).
In particular (5) follows since every such induction factors through \(K_0(\mathbb CG)\).
The [product application of C399 v4](Yin_C_A0399_v4.md#an-iteration-and-its-consequences) gives finite denominator and semisimplicity for \(K\), and then finite-index transfer gives \(T=R_G\) semisimple as required for the center-valued implication.

A further consequence is (12) with the center-valued conclusion for every finitely generated group quasi-isometric to a product of two bounded valence bushy trees.
The [quasi-action argument of C441](Yin_C_A0441_v1.md#groups-quasi-isometric-to-a-product-of-two-bushy-trees), up to its invocation of C439, gives a discrete cocompact action on a product of locally finite trees by individual isometries and permutations, with finite pair stabilizers.
Its finiteness proof uses only finite word balls, the quasi-isometry lower bound and the quasi-conjugacy estimate, all valid in the presence of torsion.
The preceding cocompact result now applies.

### Provenance and limits

The delegated investigation for Yin on 15 December 2026 UTC derived (5) with finite stabilizers by adapting C436–C440 and derived the geometric applications by adapting C441 and using the assembly inputs above.
The search compared the local arguments with results on finite-subgroup projective induction, Farrell–Jones assembly with coefficients and strong Atiyah for products of trees.
The [integral induction theorem](../audits/literature/BLR08/Yin_U001.md#blr08-u001) concerns ordinary group algebras.
Its use for (12) depends essentially on (5).
The inspection depths for the external inputs are those of the source records and the geometric proof cited above.
This bounded comparison gives no priority conclusion.
Without the stated hypotheses the lifting or assembly step may be unavailable.
The argument leaves [A0005 for arbitrary groups with bounded torsion](../tasks/Yin_T_A0005_v1.md#contract) open.

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:30 |
| status | open |
| reason | The projective lifting, finite-subgroup induction and geometric conclusions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The lifting through one or two trees, conditional induction, assembly with finite pair stabilizers and the unconditional geometric cases of (3), (5) and (12). |
| argument | [Argument](#argument) | All steps including semilinear descent, the two counts in (13)–(16), the path groups, finite-index passage and the geometry of the stabilizers. |
| dependency | [Graph presentations](Yin_C_A0399_v2.md#inputs-and-the-induction) | The descriptions of actions without inversions and their graph presentations for the permutation construction. |
| dependency | [Finite permutation actions](Yin_C_A0377_v9.md#separating-the-vertices) | The regular permutation construction adapted to the bounded finite orders on the auxiliary trees. |
| dependency | [Graphs and finite extensions](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | The bounded hierarchy for the stabilizers and their subgroups, agreement, semisimplicity, finite-index products (4), the dimension group and the two-tree application. |
| dependency | [Graph rings](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Projective factorization over the hereditary graph ring, the graph resolution, generation and the actual universal localizations with semisimple coefficients. |
| dependency | [Hereditary lifting](Yin_C_A0407_v1.md#hereditary-rings-and-the-two-maps-on-projective-classes) | Projective lifting for injective universal localizations, averaging and the simultaneous localization argument as modified above. |
| dependency | [Self-Tor](../audits/literature/NR01/Yin_U001.md#first-tor-vanishing) | Corollary 3.27 for the universal localizations, including maps of finite projectives. |
| dependency | [Free actions](Yin_C_A0435_v1.md#statement) | Intrinsic diagrams, duality, the scalar test after restriction to a free subgroup and the strict presentation for (16). |
| dependency | [Two localizations](Yin_C_A0436_v1.md#decision-reviewed-two-factors) | The free-subgroup inverse systems, finite length, finite-index operations, multiplication and the arguments for induced modules and intersections. |
| dependency | [Neighboring maps](Yin_C_A0437_v1.md#decision-reviewed-neighboring-maps) | The maximizer, duality and support decomposition arguments with the weights and changes of labels in (13)–(15). |
| dependency | [Fraction modules](Yin_C_A0438_v1.md#decision-reviewed-vertex-fractions) | The socle filtration, decomposition by vertices and transfer of the strict inequality, adapted to the finite pair stabilizers. |
| dependency | [Exchange of the classes](Yin_C_A0439_v1.md#decision-reviewed-tree-exchange) | The relation module and finite intersections in (6)–(11), with the projective and dual modifications proved here. |
| dependency | [One preserved class](Yin_C_A0440_v1.md#decision-reviewed-commensurated-vertex) | The descending finite generation argument and module preserved by the idempotent under the first hypothesis. |
| dependency | [Ordinary group rings](../audits/literature/BLR08/Yin_U001.md#blr08-u001) | Theorem 1.5(i) over the characteristic-zero field of complex numbers, giving integral induction before (5). |
| dependency | [Induction convention](../audits/literature/LR05/Yin_U001.md#lr05-u001) | The orbit maps and their common target for extension of scalars on projective classes. |
| dependency | [Center-valued traces](../audits/literature/KLS17/Yin_U001.md#the-projective-formulation-with-its-full-hypothesis) | The projective implication of Theorem 3.7 for the semisimple Artinian actual division closure and the finite-subgroup map in (12). |
| dependency | [Nonpositive curvature](../audits/literature/Lea13/Yin_U001.md#lea13-u001) | Theorems B.8 and C.9 on the locally finite square complexes with flag links and their simply connected covers. |
| dependency | [CAT(0) assembly](../audits/literature/Weg12/Yin_U001.md#weg12-u001) | Theorems 1.1 and 3.4 for the path groups acting properly and cocompactly on the finite-dimensional CAT(0) covers. |
| dependency | [Finite wreath products](../audits/literature/Weg15/Yin_U001.md#weg15-u001) | Examples 2.14 and 2.16 and Proposition 2.17 for CAT(0) groups, directed colimits with arbitrary maps and finite-index overgroups. |
| dependency | [Trivial coefficients](../audits/literature/BR07/Yin_U001.md#br07-u001) | Example 2.4 and Remark 3.3 for ordinary complex group-ring assembly after taking the trivial wreath factor. |
| dependency | [Geometric reductions](Yin_C_A0441_v1.md#decision-reviewed-tree-geometry) | The tree types, product splitting and realization arguments with their stated external inputs, the invariant hull and the local reductions with the changes for finite stabilizers. |
| dependency | [Abelian ranks](Yin_C_A0399_v3.md#conclusions) | Integer ranks of free abelian groups in the case of two lines. |
| dependency | [Preserved module](Yin_C_A0457_v1.md#a-preserved-module) | Laurent polynomial finiteness and the resolution calculation in the virtually abelian case. |
| dependency | [Affiliated inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Reflection of invertibility for the finite expressions passing from local groups to the full group. |

### Decision reviewed-tree-induction

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:52 |
| status | proved |
| reason | The weighted stabilizer calculations and the projective resolution give (5). The additional ordinary assembly hypothesis gives (3) and (12), and the increasing square complexes supply that hypothesis in the stated two-tree cases. Independent review confirms that only the assembly assertion drops the common finite stabilizer bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The lifting through one or two trees, conditional induction, assembly with finite pair stabilizers and the unconditional geometric cases of (3), (5) and (12). |
| argument | [Argument](#argument) | All steps including semilinear descent, the two counts in (13)–(16), the path groups, finite-index passage and the geometry of the stabilizers. |
| dependency | [Graph presentations](Yin_C_A0399_v2.md#inputs-and-the-induction) | The descriptions of actions without inversions and their graph presentations for the permutation construction. |
| dependency | [Finite permutation actions](Yin_C_A0377_v9.md#separating-the-vertices) | The regular permutation construction adapted to the bounded finite orders on the auxiliary trees. |
| dependency | [Graphs and finite extensions](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | The bounded hierarchy for the stabilizers and their subgroups, agreement, semisimplicity, finite-index products (4), the dimension group and the two-tree application. |
| dependency | [Graph rings](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Projective factorization over the hereditary graph ring, the graph resolution, generation and the actual universal localizations with semisimple coefficients. |
| dependency | [Hereditary lifting](Yin_C_A0407_v1.md#hereditary-rings-and-the-two-maps-on-projective-classes) | Projective lifting for injective universal localizations, averaging and the simultaneous localization argument as modified above. |
| dependency | [Self-Tor](../audits/literature/NR01/Yin_U001.md#first-tor-vanishing) | Corollary 3.27 for the universal localizations, including maps of finite projectives. |
| dependency | [Free actions](Yin_C_A0435_v1.md#statement) | Intrinsic diagrams, duality, the scalar test after restriction to a free subgroup and the strict presentation for (16). |
| dependency | [Two localizations](Yin_C_A0436_v1.md#decision-reviewed-two-factors) | The free-subgroup inverse systems, finite length, finite-index operations, multiplication and the arguments for induced modules and intersections. |
| dependency | [Neighboring maps](Yin_C_A0437_v1.md#decision-reviewed-neighboring-maps) | The maximizer, duality and support decomposition arguments with the weights and changes of labels in (13)–(15). |
| dependency | [Fraction modules](Yin_C_A0438_v1.md#decision-reviewed-vertex-fractions) | The socle filtration, decomposition by vertices and transfer of the strict inequality, adapted to the finite pair stabilizers. |
| dependency | [Exchange of the classes](Yin_C_A0439_v1.md#decision-reviewed-tree-exchange) | The relation module and finite intersections in (6)–(11), with the projective and dual modifications proved here. |
| dependency | [One preserved class](Yin_C_A0440_v1.md#decision-reviewed-commensurated-vertex) | The descending finite generation argument and module preserved by the idempotent under the first hypothesis. |
| dependency | [Ordinary group rings](../audits/literature/BLR08/Yin_U001.md#blr08-u001) | Theorem 1.5(i) over the characteristic-zero field of complex numbers, giving integral induction before (5). |
| dependency | [Induction convention](../audits/literature/LR05/Yin_U001.md#lr05-u001) | The orbit maps and their common target for extension of scalars on projective classes. |
| dependency | [Center-valued traces](../audits/literature/KLS17/Yin_U001.md#the-projective-formulation-with-its-full-hypothesis) | The projective implication of Theorem 3.7 for the semisimple Artinian actual division closure and the finite-subgroup map in (12). |
| dependency | [Nonpositive curvature](../audits/literature/Lea13/Yin_U001.md#lea13-u001) | Theorems B.8 and C.9 on the locally finite square complexes with flag links and their simply connected covers. |
| dependency | [CAT(0) assembly](../audits/literature/Weg12/Yin_U001.md#weg12-u001) | Theorems 1.1 and 3.4 for the path groups acting properly and cocompactly on the finite-dimensional CAT(0) covers. |
| dependency | [Finite wreath products](../audits/literature/Weg15/Yin_U001.md#weg15-u001) | Examples 2.14 and 2.16 and Proposition 2.17 for CAT(0) groups, directed colimits with arbitrary maps and finite-index overgroups. |
| dependency | [Trivial coefficients](../audits/literature/BR07/Yin_U001.md#br07-u001) | Example 2.4 and Remark 3.3 for ordinary complex group-ring assembly after taking the trivial wreath factor. |
| dependency | [Geometric reductions](Yin_C_A0441_v1.md#decision-reviewed-tree-geometry) | The tree types, product splitting and realization arguments with their stated external inputs, the invariant hull and the local reductions with the changes for finite stabilizers. |
| dependency | [Abelian ranks](Yin_C_A0399_v3.md#conclusions) | Integer ranks of free abelian groups in the case of two lines. |
| dependency | [Preserved module](Yin_C_A0457_v1.md#a-preserved-module) | Laurent polynomial finiteness and the resolution calculation in the virtually abelian case. |
| dependency | [Affiliated inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Reflection of invertibility for the finite expressions passing from local groups to the full group. |
| support | [Diekert and Weiß, Lemma 3.23 and Theorem 3.24](../literature/pdf/DW13--arxiv-v3.pdf#page=32) | Attribution for the permutation construction for a finite graph, extended here to arbitrary graphs using the common multiple. |
| review | [R590](../audits/reviews/Yin_R_A0590_v1.md#finding) | Independent full review of the projective comparison, both counts, assembly, center-valued traces and geometric applications with their distinct hypotheses. |

## Current assessment

[Selected decision](#decision-reviewed-tree-induction)
