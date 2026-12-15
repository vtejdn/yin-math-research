---
author: Yin
---

# The common kernel of two families of vertex localizations

A delegated researcher for Yin developed this argument on 15 December 2026 UTC for [A0005](../tasks/Yin_T_A0005_v1.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract).
The main researcher combined the comparison in the quotient with its application to conjugate tree actions.
The [ordinary image in C665 (10)](Yin_C_A0665_v1.md#an-ordinary-image-which-survives-division-closure) can leave the thick category of the combined list even on an example with integral ranks.
Here we quotient by the objects killed by both localizations and construct the bounded structure on the quotient separately.

We retain (2)–(6) for the selected simples, induced objects, resolution and comparisons in [C665](Yin_C_A0665_v1.md#a-category-over-a-single-commensurator), and (11)–(12) for the [two geometric tests of C668](Yin_C_A0668_v1.md#statement).
For any group \(J\), \(P_J=\mathbb CJ\).
Use left modules, canonical traces and unnormalized matrix traces throughout.
Use the [notation of C657](Yin_C_A0657_v1.md#rings-and-rank-denominators) for rank denominators, actual division closures and projective classes.

## Statement

### Hypotheses and conclusion

Let \(K\trianglelefteq G\) have finite index.
Suppose that \(K\) acts componentwise on two nonempty finite families of nonempty trees, called positive and negative.
Subdivide to remove inversions before taking vertex stabilizers and testing the hypotheses.
Assume the following.

1. For each tree there is at least one tree of the opposite family such that their vertex pair stabilizers in \(K\) are uniformly bounded and finite.
2. Conjugation by \(G\) preserves the two sets of commensurability classes of all vertex stabilizers or exchanges them, with the same permutation for the entire families for a given group element.
3. Use \(K\) as ambient group and for every vertex orbit in every tree choose a free subgroup of finite index in the stabilizer of a representative.
   In each family separately require the two [conditions on a support](Yin_C_A0665_v1.md#a-condition-on-elements-of-commensurators) for the nontrivial finitely generated subgroups \(L\) of these free groups.
   If such an \(L\) is commensurable with a conjugate of one from the opposite family, require \([H_L:L]<\infty\), where \(H_L:=\operatorname{Comm}_K(L)\).
   As a second option impose these requirements only for nonabelian \(L\) and use the [equivalence relation and class stabilizer assumption in the second hypothesis of C656](Yin_C_A0656_v1.md#statement) for the **union** of the families.

The indicated choice of free subgroups is possible by [C640, coefficients at a vertex](Yin_C_A0640_v1.md#coefficients-at-a-vertex), using the opposite tree in hypothesis 1.
Write \(R:=\mathbb CK,\ \Gamma:=\mathbb CG,\ D:=D_K\).
Use \(\Phi_A,\Phi_B\) for the matrix lists over the chosen free subgroups of the respective families as in [C656](Yin_C_A0656_v1.md#statement).
These are the square matrices invertible over the actual division closure of the corresponding subgroup.
The letters \(A,B\) denote the corresponding localizations of \(R\).
For a complex over \(R\) use the term \(A\)-acyclic for zero derived extension to \(A\), and likewise for the other localizations.

Then the groups \(K,G\) satisfy the [projective and center-valued conclusions of C640](Yin_C_A0640_v1.md#finite-subgroup-induction), including
\[
        K_0(\Gamma)\twoheadrightarrow K_0(D_G),
        \qquad d(G)=\ell(G).                                        \tag{13}
\]
There is no bound on the indices of the vertex groups in \(K\), and no cocompactness or local finiteness assumption.
Here and below the graph on the list of trees has an edge when all vertex pair stabilizers of the two trees are finite.
We verify hypothesis 3 when this graph is connected and bipartite with the indicated parts and \(K\) contains no copy of \(F_2\times\mathbb Z\).
As a consequence (13) holds for a normal subgroup \(K\) of finite index in \(G\) acting on two trees with uniformly bounded finite pair stabilizers and no \(F_2\times\mathbb Z\) in \(K\) whenever the graph of conjugate actions in C668 is connected.

We also obtain the assertions (14)–(22) below and the splitting of the degree-zero maps in (21).
For these module and quotient assertions only hypotheses 1 and 3 are needed, since they concern \(K\) alone.
In particular for a single pair with bounded finite pair stabilizers, take the first option of hypothesis 3 on each tree.
The commensurator conditions hold by [C665 for one tree](Yin_C_A0665_v1.md#the-graph-case), and nontrivial supports on opposite sides have trivial intersection after any conjugacy, by the pair stabilizer bound and torsion-freeness of the supports.

## Argument

### Algebraic inputs

By [C399 v4](Yin_C_A0399_v4.md#an-iteration-and-its-consequences), every subgroup of \(K\) has semisimple Artinian division closure with the regularity and subgroup support properties there.
The group ring \(R\) has global dimension at most two on either side by [C640](Yin_C_A0640_v1.md#coefficients-at-a-vertex), using a pair as in hypothesis 1.
Use [the product calculation C666 (33)](Yin_C_A0666_v1.md#products-of-arbitrary-vertex-localizations) with the combined list of trees.
Its bound on tuple stabilizers holds by hypothesis 1.
The rings \(A,B\) are the actual subrings of \(D\) generated by \(R\) and their respective vertex division closures.
They are hereditary on both sides, the two maps from \(R\) are stably flat universal localizations and
\[
           A\otimes_R^{\mathbf L}B=AB\subseteq D,\qquad
           B\otimes_R^{\mathbf L}A=BA\subseteq D                  \tag{14}
\]
by multiplication, with products denoting linear spans.
The same holds if either family is reduced to one tree.
The matrix lists defined using the free subgroups have exactly the vertex inversion property by [C657, vertex and graph localizations](Yin_C_A0657_v1.md#vertex-and-graph-localizations).
The maps \(A\to D\) and \(B\to D\) are universal localizations by the composite property of C657.
In particular they too are stably flat by heredity and the [first self-Tor calculation](../audits/literature/NR01/Yin_U001.md#first-tor-vanishing).

Let \(\mathcal T_A,\mathcal T_B\subseteq\operatorname{Perf}(R)\) be the thick categories of the two lists of cones.
The [ordinary truncation argument](Yin_C_A0665_v1.md#ordinary-truncations) applies to each by hypothesis 3.
In the second option the equivalence relation restricts to either family, with unchanged stabilizer for a class that meets the corresponding invariant set.
Indeed a group element stabilizes the class of \(a\) precisely when its conjugate of \(a\) belongs to that class.
Choose the same free abelian normal subgroup and hence compatible central products in these stabilizers for the two individual families and their union.
Write \(\mathcal F_A,\mathcal F_B\) for their ordinary hearts as identified there.
Use \(\mathcal P_A\) for the modules \(\operatorname{Ind}_L^K V\) with \(L\) one of the nontrivial finitely generated subgroups on that side and \(V\) simple satisfying (2).
Include all such pairs for the chosen free subgroups, and allow their conjugates.
These are perfect modules of projective dimension one, including the cyclic inductions.
They generate \(\mathcal T_A\) by [C656, (5)–(7)](Yin_C_A0656_v1.md#generators-of-the-thick-subcategory).
The same conventions apply for \(B\).

We use also the following consequence of the heart description.
Every object of \(\mathcal F_A\) is a quotient of a module with a finite filtration by members of \(\mathcal P_A\).
For the components \(\mathcal A_L\) this follows from their finite presentations by (3), followed by induction to \(K\).
For a separate cyclic component over its class stabilizer \(N\), a central product \(z(s)\) from [C656](Yin_C_A0656_v1.md#classes-of-cyclic-subgroups) annihilates the module.
Use a finite sum of \(P_N/P_N z(s)\) to cover it.
Right multiplication by every individual factor on \(P_N\) is injective by the infinite cyclic coset basis.
The product cokernel thus has a finite filtration by the individual cokernels.
After induction these are cyclic generators in \(\mathcal P_A\) or summands of them by the power splitting in C656.
A summand can be covered by the whole object.
To pass from two covered modules to an extension, pull the extension back to the given cover of the quotient.
That cover has projective dimension at most one by its filtration, so the pulled-back extension class lifts along the cover of the submodule by the long exact Ext sequence.
The resulting extension of the two covers surjects onto the given extension.
This proves the assertion by finite induction.

### Arbitrary acyclic modules

Let \(\mathcal M_A\) be the full category of \(A\)-acyclic left \(R\)-modules, without finiteness restrictions.
We need
\[
 \begin{gathered}
   \operatorname{Tor}_j^R(A,-)=0\quad(j>1),\\
   \text{every member of }\mathcal M_A
        \text{ is a filtered colimit of members of }\mathcal F_A .
 \end{gathered}                                                     \tag{15}
\]
Here is a direct construction, using the ordinary truncations of \(\mathcal T_A\).
Represent each cone of \(\Phi_A\) by its two-term finite free complex \(C\).
For a module \(X\) put \(X_0:=X[0]\) and construct \(X_{n+1}\) as the cone of the map to \(X_n\) from the sum of all \(C[i]\) over all shifts, all listed complexes and all chain maps \(C[i]\to X_n\), using each such chain map on its summand.
The inclusions \(X_n\to X_{n+1}\) split degreewise as maps of modules.
Put \(X_\infty:=\bigcup_n X_n\).
Every chain map from \(C[i]\) to \(X_\infty\) factors through a finite stage and becomes null homotopic at the next.
Thus each cohomology module of \(X_\infty\) is an \(A\)-module.
Indeed applying the Hom complex out of \(C\) says that precomposition by the defining matrix acts bijectively on the columns over the cohomology module.
The action map from \(R\) to its complex endomorphism ring therefore extends over the universal localization.
Here the inverse column operators are complex linear and the individual entries give the required inverse matrices.

The quotient \(X_\infty/X\) is a filtered union of finite complexes built by these cone attachments, modulo \(X\).
More precisely the underlying graded quotient is the sum of the shifted finite free cells.
A finite set of cells extends to a finite set closed under the attaching differentials by following the finitely many earlier cells used by their basis vectors, descending in the stage number.
Each resulting subcomplex is in \(\mathcal T_A\) by its finite filtration by the cells.
Its cohomology therefore belongs to \(\mathcal F_A\).
Filtered colimits are exact, and tensoring with a fixed finite-length projective right \(R\)-resolution of \(A\) commutes with them.
Consequently \(X_\infty/X\) and all of its cohomology modules are \(A\)-acyclic, and the latter are filtered colimits as in (15).

Every left \(A\)-module is identified by its unit map with its derived extension to \(A\).
For example a free right \(R\)-resolution of \(A\) tensored with \(A\) is a projective resolution of \(A\) over \(A\) by stable flatness, hence splits over \(A\) after augmentation.
Tensor this split sequence with the given module.
The same unit assertion holds for \(X_\infty\) by filtering its derived tensor by the finitely many degrees of a right projective resolution of \(A\).
Taking cohomology first in the \(X_\infty\) direction gives the Tor groups with its cohomology modules, just calculated in degree zero only.
This finite-width calculation works also for an unbounded \(X_\infty\).
Thus \(X_\infty\) represents \(A\otimes_R^{\mathbf L}X\) after restriction, compatibly with the unit from \(X\).
In degrees below \(-1\) its cohomology is also that of \(X_\infty/X\), hence is both \(A\)-local and \(A\)-acyclic, forcing zero.
This proves the Tor assertion.
For \(A\)-acyclic \(X\) we have \(X\cong H^{-1}(X_\infty/X)\), proving the other assertion.

In particular \(\mathcal M_A\) is abelian with exact inclusion and closed under extensions.
For a map between its objects the image has zero tensor as a quotient and zero first Tor as a submodule by (15).
Apply the exact sequences to deduce the other assertions.
A finitely presented object of \(\mathcal M_A\) belongs to \(\mathcal F_A\), since the identity factors through one of the finite objects in (15), and \(\mathcal F_A\) is closed under summands.
The converse holds since all objects of \(\mathcal F_A\) are finitely presented by construction.
All these facts apply symmetrically to \(B\) and to the one-tree subfamilies.

For any module \(X\) with \(\operatorname{Tor}_1^R(A,X)=0\), both the kernel and cokernel of the unit \(X\to A\otimes_R X\) belong to \(\mathcal M_A\).
Indeed applying \(A\otimes_R^{\mathbf L}-\) to the unit gives an isomorphism by stable flatness.
Equivalently, the image of the unit has zero first Tor since it lies in an \(A\)-module, and the tensor of the map is an isomorphism, so the two short exact sequences and (15) give the assertion.

### Supports occurring in both families

Each \(Y\in\mathcal P_A\) has zero first Tor with \(B\).
Its two-term finite free resolution remains injective in the differential over \(B\) since the differential becomes invertible over \(D\) and \(B\subseteq D\).
If its support is commensurable with a conjugate of a support from the opposite family, \(Y\) belongs to \(\mathcal T_B\) by finite-index restriction and the averaging section.
Otherwise the unit \(Y\to B\otimes_R Y\) is injective.
Indeed its kernel is in \(\mathcal M_B\), but there is no nonzero map from any member of \(\mathcal P_B\) to \(Y\) by the [double coset test in C656](Yin_C_A0656_v1.md#which-double-cosets-can-contribute).
By the finite covers above and (15) this vanishing holds out of all \(\mathcal M_B\).
The argument works symmetrically for \(B\).

Write \(\mathcal P_A^\infty\) for those generators at which \([H_L:L]=\infty\), excluding all cyclic generators if the second option in hypothesis 3 is used.
Define \(\mathcal P_B^\infty\) correspondingly.
For every \(Y\in\mathcal P_A\) with support not commensurable up to conjugacy with one on the opposite list, in particular for \(Y\in\mathcal P_A^\infty\), we claim
\[
                       \operatorname{Hom}_R(Y,B/R)=0 .             \tag{16}
\]
This is a statement about fractions in the opposite ring.
We allow \(A\cap B\) to exceed \(R\).

For a selected simple \(V\) on \(L\), the right module \(V^\vee:=\operatorname{Ext}^1_{P_L}(V,P_L)\) is again a selected simple, with the right version of (2).
Use the [exact duality of C435](Yin_C_A0435_v1.md#transposing-the-presentation) on a Cayley tree of \(L\), and identify the two conventions by the complex linear anti-involution \(g\mapsto g^{-1}\).
By C655 write the dual as an induction from \(J\le L\) of a selected simple.
If \([L:J]=\infty\), dualizing again would exhibit \(V\) as an induction from \(J\) of an object of \(\mathcal E_J\), contradicting the Hom condition in (2).
Indeed first Ext duality commutes with induction by inducing a two-term finite free resolution and applying finite free duality in both terms.
If \([L:J]<\infty\), (2) for the dual follows from [finite-index induction](Yin_C_A0665_v1.md#changing-the-subgroup-by-finite-index).
Thus \(Y^\vee:=\operatorname{Ext}^1_R(Y,R)\) is the corresponding right induction on the same support.
The anti-involution preserves \(B\) since it extends to the affiliated operators by adjoint followed by coefficient conjugation and preserves every subgroup division closure.

Now \(\operatorname{Hom}_R(Y,B)=0\) by \(B\subseteq D\) and \(D\otimes_R Y=0\).
In the sequence of \(R\subset B\twoheadrightarrow B/R\) the first Ext comparison is
\[
          Y^\vee\longrightarrow\operatorname{Ext}^1_R(Y,B)
                          =Y^\vee\otimes_R B .
\]
This follows by taking the cokernel on duals of the finite free resolution.
The map is the unit, injective by the preceding unit calculation on the right, since the support has not changed.
The long exact sequence gives (16).

### Submodules of filtered presentations

If \(P\) has a finite filtration by \(\mathcal P_A\) and \(Z\subseteq P\), then
\[
 Z\in\mathcal M_A,\quad B\otimes_R Z\text{ finitely presented over }B
       \quad\Longrightarrow\quad Z\in\mathcal F_A .                  \tag{17}
\]
This generalizes the [induced-module test of C640](Yin_C_A0640_v1.md#two-further-finiteness-tests).

First consider \(Z\in\mathcal M_A\) inside a single object \(P=Z_L(M)\) of the \(L\)-component of the heart, with \(M\in\mathcal A_L\).
In (15) express \(Z\) as a filtered colimit of finite heart objects.
The images of their maps into \(P\) form a directed union equal to \(Z\).
Each image is \(Z_L(N)\) for a subobject \(N\subseteq M\) in \(\mathcal A_L\).
Indeed a map from one factor in the [heart filtration](Yin_C_A0665_v1.md#ordinary-truncations) to \(P\) has this property by (6) and the separate cyclic comparison.
For a map from an extension, first take the cokernel of the map on the submodule, then the cokernel of the induced map from the quotient.
These stay in the same \(L\)-component by induction on the filtration, so its image, the kernel of \(P\) mapping to the final cokernel, does also.

The inclusions of the images come from inclusions of the indicated \(N\)'s by (6).
Their union \(N_\infty\subseteq M\) is a subobject in \(\mathcal B\) for \(H_L=\operatorname{Comm}_K(L)\).
On restriction to \(L\), the union and quotient are sums of the selected simples.
For example any directed system of such sums splits into systems on each isomorphism type, given by vector spaces over the corresponding division ring as in the [single commensurator calculation](Yin_C_A0665_v1.md#a-category-over-a-single-commensurator).
Their colimits give the same sums with the colimit multiplicity spaces, since tensor with the fixed simple commutes with colimits.
If \([H_L:L]<\infty\), the union is attained at a finite stage by finite length on restriction to \(L\), since \(M\) is covered by a finite sum of (3).
In this case \(Z\) is finitely presented without using the hypothesis on its tensor.
If the index is infinite, then \(Z\) is a quotient of a sum of members of \(\mathcal P_A^\infty\) by the generation of \(\mathcal B\).
In particular (16) gives \(\operatorname{Hom}_R(Z,B/R)=0\) in this case, independently of any finiteness of the tensor.

To prove (17) for a single generator in \(\mathcal P_A^\infty\), take \(P=Z_L(I(V))\), choosing \(L\) as representative for this calculation.
By (4) and the pullback argument \(N_\infty\) is now projective in \(\mathcal B\).
Thus \(Z=Z_L(N_\infty)\) splits off a possibly infinite sum of members of \(\mathcal P_A^\infty\) from that same support.
Take finitely many elements of \(Z\) generating \(B\otimes_R Z\) after extension.
In the split inclusion these elements use only finitely many summands.
Projection onto any other summand is zero after extension to \(B\) and therefore before extension, by the unit injections on \(\mathcal P_A^\infty\).
This gives a finite split inclusion, proving the assertion in this case.

For \(P\) induced from a separately treated cyclic heart module, the same argument on images from heart filtrations gives a directed union of induced subobjects of this cyclic heart module.
The module is Noetherian over the class stabilizer ring by [C656](Yin_C_A0656_v1.md#classes-of-cyclic-subgroups), so the directed union is attained at a finite stage.
This applies in particular to cyclic generators.
Indeed the generating character module for \(\langle a\rangle\) induced to the stabilizer is a summand of that for a suitable positive power in the free abelian normal subgroup of finite index, as in C656.
The latter is killed by the corresponding central product.

For general \(P\), intersect \(Z\) with its given filtration \(P_i\) to obtain \(Z_i\).
These and their successive quotients lie in \(\mathcal M_A\) by (15).
Since \(Z/Z_i\subseteq P/P_i\) and the factors of the latter have zero first Tor with \(B\), (15) gives the same Tor vanishing for \(Z/Z_i\).
Thus \(B\otimes_R Z_i\) embeds in \(B\otimes_R Z\).
It has zero tensor with \(D\) over \(B\) because \(Z_i\) has zero tensor with \(A\).
The [hereditary finiteness observation of C640](Yin_C_A0640_v1.md#finiteness-for-a-commensurated-stabilizer) applied to \(B\subseteq D\) makes it finitely presented.
By right exactness \(B\otimes_R(Z_i/Z_{i-1})\) is finitely presented as well.
The cases already proved apply to every \(Z_i/Z_{i-1}\), proving (17) by extensions.

### Modules killed by both localizations

Put \(\mathcal M_0:=\mathcal M_A\cap\mathcal M_B\).
Two assertions will supply actual perfect objects in the common kernel.

First, for \(Z\in\mathcal M_A\) with \(\operatorname{Tor}_1^R(B,Z)=0\), we have
\[
              \ker(Z\longrightarrow B\otimes_R Z)\in\mathcal M_0 .
                                                                    \tag{18}
\]
Put \(U:=B\otimes_R Z\).
It has zero tensor and first Tor with \(D\) over \(B\).
Indeed a projective resolution of \(Z\) extends to a resolution of \(U\) by (15), and its extension to \(D\) is acyclic by extending first to \(A\).
We have
\[
     \operatorname{Tor}_1^R(A,U)
       \cong\operatorname{Tor}_1^B(AB,U)
       \hookrightarrow \operatorname{Tor}_1^B(D,U)=0 .
\]
For the isomorphism extend a projective right \(R\)-resolution of \(A\) to \(B\) using (14).
The injection follows from \(AB\subseteq D\) and heredity of \(B\).
The image of \(Z\to U\) thus has zero first Tor with \(A\) by (15), and zero tensor as a quotient of \(Z\).
The kernel belongs to \(\mathcal M_A\) as well, and membership in \(\mathcal M_B\) follows from the unit calculation after (15).

Second, for \(C\in\mathcal F_A\) and any ordinary submodule \(Z\subseteq C\),
\[
                            Z\in\mathcal M_0
                     \quad\Longrightarrow\quad Z\text{ is perfect}. \tag{19}
\]
Write \(S:=A\cap B\).
For any set \(I\) we have
\[
                    \operatorname{Hom}_R(Z,S^{(I)})
             =\operatorname{Ext}^1_R(Z,S^{(I)})=0 .
\]
In fact in the exact sequence
\[
  0\longrightarrow S^{(I)}\longrightarrow
     A^{(I)}\oplus B^{(I)}\xrightarrow{\ (u,v)\mapsto u-v\ }
                  (A+B)^{(I)}\longrightarrow0
\]
the first map is diagonal.
The middle term has zero Hom and first Ext from \(Z\) by applying adjunction on a projective resolution, whose extension to either ring is split acyclic.
The last term embeds in \(D^{(I)}\) and thus has zero Hom from \(Z\).
This proves the two vanishings.
Every map \(Z\to (S/R)^{(I)}\) has finite support.
Indeed intersect \(Z\) with a finite heart filtration of \(C\) whose factors are single components, refining finite direct sums.
The resulting factors are \(\mathcal M_A\)-subobjects of the original factors, by the kernel and image properties in (15).
In the infinite-index components treated by (2), there are no maps from these subobjects to \(S/R\subseteq B/R\) by the calculation before (17).
In the finite-index and separate cyclic components these subobjects are finitely generated by that same calculation.
Finite support follows on the whole filtration by omitting the finitely many coordinates used on the first submodule and factoring the remaining coordinates through its quotient, inductively.
The sequence for \(R^{(I)}\subseteq S^{(I)}\) thus gives zero Hom from \(Z\) into \(R^{(I)}\) and finite support for every class in \(\operatorname{Ext}^1_R(Z,R^{(I)})\).
Moreover the restriction
\[
           \operatorname{Ext}^2_R(C,R^{(I)})\longrightarrow
                          \operatorname{Ext}^2_R(Z,R^{(I)})
\]
is onto since the global dimension is at most two.
The left side commutes with direct sums of copies of \(R\) by perfection.
Thus every class on the right comes from a finite subsum, and inclusions of subsums are split.

For detail on the resulting finiteness, take a length-two projective resolution of \(Z\).
By adding complements to its terms with zero differential obtain a bounded complex of possibly infinite free modules \(F^\bullet\) having \(Z\) as a derived summand.
Filter this complex by its finite based subcomplexes, closing any finite selection of basis vectors under differentials by including their finite supports in the next degrees.
For a single free term and every shift, the derived Hom out of \(Z\) commutes with this union by the vanishing in degree zero, the finite support in degrees one and two and the global dimension bound.
By the finite filtration by degrees, exactness of filtered colimits and the long exact Hom sequences, the same holds for the complexes.
Consequently the inclusion of the derived summand \(Z\) factors through one finite free subcomplex.
Composition with the retraction exhibits \(Z\) as a summand of a perfect object, proving (19).

It follows that
\[
 \text{every finite list in }X\in\mathcal M_0
     \text{ lies in a perfect submodule in }\mathcal M_0 .           \tag{20}
\]
Indeed consider images \(I\) in \(X\) of maps \(P\to X\) where \(P\) has a finite filtration by \(\mathcal P_A\).
They form a directed family under sums and cover \(X\) by (15) and the finite covers of \(\mathcal F_A\).
Each such \(I\) and its presentation kernel \(Z\subseteq P\) belong to \(\mathcal M_A\).
Since \(I\subseteq X\), it has zero first Tor with \(B\) by (15).
Thus \(B\otimes_R Z\) injects into the finitely presented \(B\otimes_R P\) and has zero tensor with \(D\).
It is finitely presented by the hereditary finiteness observation.
Apply (17) to deduce \(Z\in\mathcal F_A\) and hence \(I\in\mathcal F_A\), in particular perfect.
Starting with the given list in one such \(I\), enlarge \(I\) until each listed element maps to zero in \(B\otimes_R I\).
This is possible since the directed colimit of these tensors is \(B\otimes_R X=0\).
The kernel in (18), now for \(I\), contains the list and is perfect by (19).
This argument never asserts that an arbitrary submodule of an acyclic module is acyclic.

### The quotient by the common kernel

Put
\[
        \mathcal T:=\operatorname{thick}(\mathcal T_A,\mathcal T_B),
        \qquad \mathcal C:=\mathcal T_A\cap\mathcal T_B,\qquad
        \mathcal Q:=(\mathcal T/\mathcal C)^\natural ,
\]
where \(\natural\) denotes idempotent completion.
The ordinary bounded \(t\)-structure restricts to \(\mathcal C\), since it restricts to both categories separately.
Its heart consists of the perfect modules in \(\mathcal M_0\) by (15).
Here a perfect module is finitely presented, by discarding split positive degrees of a bounded finite projective resolution complex and taking its last cokernel.

We compute morphisms in the homotopy category of \(\mathcal Q\), omitting the quotient functor in the notation.
Discard the generators whose supports are commensurable up to conjugacy with supports on the opposite list.
As seen above these are zero in \(\mathcal Q\) and are killed by both derived extensions.
For all remaining generators the unit into the extension to the opposite ring is injective.
For \(X,Y\in\mathcal P_A\cup\mathcal P_B\),
\[
 \begin{aligned}
 \operatorname{Hom}_{\mathcal Q}(X,Y[i])&=0&& (i<0),\\
 \operatorname{Hom}_{\mathcal Q}(X,Y)&=
 \begin{cases}
 \operatorname{Hom}_B(B\otimes_R X,B\otimes_R Y)&X,Y\in\mathcal P_A,\\
 \operatorname{Hom}_A(A\otimes_R X,A\otimes_R Y)&X,Y\in\mathcal P_B,\\
 0&\text{for opposite families}.
 \end{cases}
 \end{aligned}                                                      \tag{21}
\]
The two comparisons are by derived extension, which kills \(\mathcal C\).
In particular they respect compositions within each family.

For the quotient calculation use [BGT13, arXiv v4, Proposition 5.14, pp. 35–36](../literature/pdf/BGT13--arxiv-v4.pdf#page=35), with finite colimits and the small stable inclusion of \(\mathcal C\) into \(\mathcal T\), and the [Verdier quotient description in The26b, Lemma 13.6.6 and Definition 13.6.7](../literature/pdf/The26b/05RA--20261215.html#05RG) with the [left calculus of fractions, Lemma 4.27.2 and preceding construction](../literature/pdf/The26b/04VB--20261215.html#04VD).
The inclusion into the idempotent completion does not change Hom between the original objects.
Thus each morphism is represented by \(X\to Y'[i]\leftarrow Y[i]\) with an exact triangle
\[
                      Y\longrightarrow Y'\longrightarrow C
                                     \longrightarrow Y[1],
                      \qquad C\in\mathcal C .
\]
Assume \(Y\in\mathcal P_A\).
There is no nonzero map from \(H^{-1}(C)\) to \(Y\) since the former is killed by \(B\) and \(Y\) embeds in its extension to \(B\).
It follows that \(Y'\) has the same negative cohomology as \(C\), and
\[
                 0\longrightarrow Y\longrightarrow Z
                   \longrightarrow H^0(C)\longrightarrow0,
                 \qquad Z:=H^0(Y').                                \tag{22}
\]
The negative truncation of \(Y'\) belongs to \(\mathcal C\) by its finite cohomology filtration.
Postcompose the roof with \(Y'\to\tau_{\ge0}Y'\).
The new middle object still belongs to \(\mathcal T\), and the denominator remains invertible in the quotient.
For \(i<0\) there is no map from a module to the shifted middle object by ordinary truncation.
For \(i=0\) the numerator factors through \(Z\), and the denominator factors through \(Y\to Z\), by the canonical map from degree-zero cohomology to the nonnegative truncation.
Thus the given morphism is represented by
\[
                            X\longrightarrow Z\longleftarrow Y
\]
with denominator the inclusion in (22).
The same argument works if \(Y\in\mathcal P_B\).

Keep \(Y\in\mathcal P_A\).
We have \(Z\in\mathcal M_A\) and \(\operatorname{Tor}_1^R(B,Z)=0\) by (22).
By (18) the kernel \(L\) of \(Z\to B\otimes_R Z\) belongs to \(\mathcal M_0\).
It is perfect by (19) since \(Z\in\mathcal F_A\) by (22).
Any map from \(X\in\mathcal P_B\) to \(Z\) lands in \(L\), hence vanishes in \(\mathcal Q\).
Likewise any numerator from \(X\in\mathcal P_A\) giving the zero map over \(B\) vanishes in \(\mathcal Q\).
This proves the required injectivity and the mixed vanishing.

For surjectivity take \(X,Y\in\mathcal P_A\) and a \(B\)-map between their extensions.
By adjunction it gives \(f:X\to B\otimes_R Y\).
Put \(Q_Y:=(B\otimes_R Y)/Y\).
The unit calculation gives \(Q_Y\in\mathcal M_B\).
Moreover
\[
                \operatorname{Tor}_1^R(A,Q_Y)=0 .
\]
In fact \(Y\) is \(A\)-acyclic, so it suffices to check this on \(B\otimes_R Y\).
A projective resolution of \(Y\) extends to a resolution over \(B\), and the extension of a right resolution of \(A\) to \(B\) resolves \(AB\) by (14).
Hence the required group is \(\operatorname{Tor}_1^R(AB,Y)\).
It vanishes since the defining differential for \(Y\) becomes injective over \(AB\subseteq D\).
Consequently the kernel of \(Q_Y\to A\otimes_R Q_Y\) is in \(\mathcal M_0\) by (18) with the roles reversed.
The image of \(f\) modulo \(Y\) lies in this kernel because \(A\otimes_R X=0\).
By (20) a perfect common acyclic submodule \(C'\subseteq Q_Y\) contains the images of a finite generating set and hence the whole image modulo \(Y\).
The preimage of \(C'\) in \(B\otimes_R Y\) serves as \(Z\) in (22), with \(C'\) in place of \(H^0(C)\).
The map \(f\) now gives a roof through \(Z\).
Upon extension the denominator is an isomorphism whose inverse is given by the inclusion of \(Z\) into \(B\otimes_R Y\) and multiplication.
Thus the roof realizes the prescribed \(B\)-map.
This proves (21).

### Splitting after extension to the opposite family

We show that every map between finite sums of the displayed generators in \(\mathcal Q\) admits a reverse \(b\) satisfying \(fbf=f\).
By (21) it suffices to prove the assertion for \(B\otimes_R Y\) with \(Y\in\mathcal P_A\) and for the corresponding opposite family.
For each \(Y\) choose a negative tree with ring \(B_j\) paired by hypothesis 1 with the positive tree giving \(Y\).
For a hereditary ring \(P\) between \(R\) and \(D\) with \(P\to D\) a universal localization, use \(\mathcal E_P\) for the finitely presented modules killed by derived extension to \(D\).
It is full abelian with exact inclusion by the hereditary argument of [C640](Yin_C_A0640_v1.md#finiteness-for-a-commensurated-stabilizer).
The [splitting in C667 (23)](Yin_C_A0667_v1.md#statement) gives finite semisimplicity of \(B_j\otimes_R Y\) in \(\mathcal E_{B_j}\).
Indeed its inducing group \(L\) acts freely on the chosen negative tree by hypothesis 1 and torsion-freeness.

Here is why extending further to \(B\) preserves the splitting property.
Every \(D\)-acyclic \(B_j\)-module \(W\) has \(\operatorname{Tor}_1^{B_j}(B,W)=0\), by \(B\subseteq D\) and heredity of \(B_j\).
For \(M\) simple in \(\mathcal E_{B_j}\) the kernel and cokernel of \(M\to B\otimes_{B_j} M\) are killed by derived extension to \(B\), by the unit argument at (15) over the hereditary ring \(B_j\).
The map \(B_j\to B\) is a universal localization by the remaining lists, hence stably flat by heredity.
Thus this kernel and cokernel are also \(D\)-acyclic.
The kernel is finitely presented by the hereditary finiteness observation.
Simplicity implies that the extension either vanishes or contains \(M\) by the unit.
It belongs to \(\mathcal E_B\) by extending a finite projective resolution.

In the nonzero case let \(U\) be a subobject of that extension in \(\mathcal E_B\).
Its restriction to \(B_j\) is \(D\)-acyclic by stable flatness, and \(U\cap M\) is \(D\)-acyclic by the hereditary kernel calculation.
This intersection is finitely presented over \(B_j\), so it is zero or \(M\).
If zero, \(U\) embeds into the unit cokernel.
The quotient of this cokernel by \(U\) is \(D\)-acyclic as well and therefore has zero first Tor with \(B\).
Consequently \(U=B\otimes_{B_j}U\) embeds into the zero extension of that cokernel.
If \(U\) contains \(M\), then it is the entire extension since \(M\) generates over \(B\).
Thus the extension of each simple is simple or zero, proving the desired reverse map.

### Passage to the overgroup

Take \(\mathcal T_G\) in \(\operatorname{Perf}(\Gamma)\) generated as a thick subcategory by all the cones from the two lists.
Conjugation by \(G\) preserves or exchanges the two thick subcategories of \(\operatorname{Perf}(R)\).
For this assertion a finite-index change of the free subgroup does not change its thick category of induced cones.
Indeed every simple generator restricted to the common finite-index subgroup remains in the length category there, and induction of the restriction contains the original module as a summand by averaging.
Apply this in both directions.
These commensurability comparisons apply in either direction by hypothesis 2.
It follows that induction and restriction take \(\mathcal T,\mathcal T_G\) into one another, since restriction of induction is a finite sum of transports.
Define
\[
 \mathcal C_G:=\{X\in\mathcal T_G:\operatorname{Res}_K^G X\in\mathcal C\},
 \qquad \mathcal Q_G:=(\mathcal T_G/\mathcal C_G)^\natural .
\]
Induction carries \(\mathcal C\) into \(\mathcal C_G\).
The ordinary \(t\)-structure restricts to a bounded one on \(\mathcal C_G\).
Indeed restriction of an ordinary truncation is the truncation of the restriction, hence in \(\mathcal C\), and the original truncation is a summand of the induction of this restriction by the averaging section.
This applies to complexes degreewise.

Induction and restriction descend to the homotopy categories of the quotients, retaining their adjunction and the averaging section of the counit.
The unit, counit and section descend by naturality with respect to the inverted maps, and their identities persist.
The images of \(\operatorname{Ind}_K^G Y\), \(Y\in\mathcal P_A\cup\mathcal P_B\), generate \(\mathcal Q_G\) as a thick category.
Their restrictions are finite sums of generators of the same kind or summands thereof.
Indeed a transported support is contained in a free subgroup commensurable with one on the list.
Intersect it with that subgroup and use the finite-index result for (2) and the averaging section to recover the transported generator as a summand.
Thus there are no negative Hom groups between the indicated generators in \(\mathcal Q_G\), by adjunction and (21).
For a map \(f:X\to Y\) between finite sums of these generators take a reverse \(b_0\) of \(\operatorname{Res} f\) by (21) and the splitting just proved.
The reverse property passes to summands by extension by zero and compression.
If \(\sigma\) denotes the averaging section and \(\epsilon\) the counit, use
\[
              b:=\epsilon_X\,\operatorname{Ind}(b_0)\,\sigma_Y .
\]
Naturality gives \(fbf=f\).

For completeness these two properties give a bounded \(t\)-structure on \(\mathcal Q_G\).
Let \(\mathcal H\) denote the closure of the generators under finite sums and summands.
Use cohomological indexing.
For the two halves in degrees \(\le0\) and \(\ge1\) take extensions and retracts of the \(H[j]\), \(H\in\mathcal H\), with \(j\ge0\) and \(j<0\), respectively.
They have the required shift inclusions and are orthogonal by the negative Hom calculation.
To see existence of the decomposition triangle, start with a finite succession of extensions of shifts.
Extensions are associative by the octahedral axiom.
Two consecutive factors in the wrong order give a triangle
\[
                  H[j]\longrightarrow E\longrightarrow H'[i]
                            \longrightarrow H[j+1],
                      \qquad j<0\le i .
\]
Its boundary is zero unless \(j=-1\) and \(i=0\).
In that case a reverse of the boundary splits it into an isomorphism and a zero map using the two idempotents, so \(E\) is the sum of an object of \(\mathcal H\) and a shift by \(-1\) of another.
In both cases the factors can be put in the required order.
Sorting finitely many factors gives a triangle with the two asserted halves.
Such finite extensions form the triangulated subcategory generated before taking retracts, by closure under shifts and rotation of triangles.
For a retract, the idempotent of the middle term lifts uniquely to the two terms by orthogonality and the shift inclusions.
Splitting these idempotents gives the desired triangle for the retract, since a retract of a cofiber sequence in an idempotent complete stable category is a cofiber sequence.
Equivalently the first arrow splits into two summands and its cone is the sum of their cones, with the corresponding projections on the last term by uniqueness.
The finite shift ranges give boundedness.

Apply [Burklund and Levy, Theorem 1.3](../literature/pdf/BL23--arxiv-v1.pdf#page=2) to the identities of \(\mathcal C_G\) and \(\mathcal Q_G\).
Both first negative groups vanish, so the [nonconnective localization sequence used in C424](Yin_C_A0424_v1.md#a-localization-observation) gives
\[
                    K_{-1}(\mathcal T_G)=0 .
\]
Here and in C424 use nonconnective algebraic \(K\)-theory on small stable categories, taking essentially small models and the indicated idempotent completions.
The identity functors are exact, generate their targets and are fully faithful on the respective hearts, as required in the cited theorem.
The injection in C424 gives surjectivity from \(K_0(\Gamma)\) to the formal localization at both lists.
The [last hereditary step of C657](Yin_C_A0657_v1.md#inverting-all-the-conjugate-lists) applies to these lists as well.
Indeed over \(R\) the localization at all conjugates is a further universal localization of any one hereditary vertex localization.
The crossed product description, hereditary passage and final localization at the matrices over \(R\) invertible in \(D\) use the same proof.
Finally [C640, two-tree assembly](Yin_C_A0640_v1.md#two-tree-assembly) for a pair in hypothesis 1 and its finite-index overgroup, followed by its finite-subgroup induction argument, gives (13) and the center-valued conclusion.

### Checking the hypotheses for a connected bipartite graph

In the preceding two-family statement, assume hypotheses 1 and 2, that \(K\) has no subgroup isomorphic to \(F_2\times\mathbb Z\) and that the graph of pairs having finite vertex pair stabilizers is connected and bipartite with these parts.
We verify hypothesis 3 for the positive family, the other verification being identical.
The [cyclic argument of C668](Yin_C_A0668_v1.md#the-cyclic-supports-and-the-remaining-factor) applies for each tree paired with its neighbor, giving [C656, (3)](Yin_C_A0656_v1.md#statement) for each element of the union of the two sets of roots.
The first condition at every nonabelian \(L\) holds by the [graph argument](Yin_C_A0665_v1.md#the-graph-case) using its particular positive tree \(T_i\).
If \([\operatorname{Comm}_K(L):L]\) is finite the condition on elements follows by taking powers.
Otherwise take any \(a\in\operatorname{Comm}_K(L)\).
Using \(T_i\) and a neighboring negative \(T_j\) form the subgroup \(\Lambda=\langle L,t,a\rangle\) with the cocompact action on \(S\times U\subseteq T_i\times T_j\) as in [the nonabelian support calculation](Yin_C_A0668_v1.md#checking-the-nonabelian-supports).
The infinite index gives the translating \(t\) by the orbit count there, even if \(a\) itself is elliptic.
Both subtrees have branching.
Apply [C668 (11)](Yin_C_A0668_v1.md#two-classes-of-elliptic-elements) along every edge of the graph.
The two elliptic sets in \(\Lambda\) are different, so connectivity gives \(E_\Lambda(S)\) at every positive tree and \(E_\Lambda(U)\) at every negative tree.
This verifies the condition on elements, since \(a\) elliptic in any positive tree fixes a vertex on \(T_i\), hence has a positive power in \(L\).
Also no nonidentity member of \(L\) is elliptic on a negative tree, because \(L\) acts freely on \(U\).
In particular the support cannot be commensurable with one from the negative family.

In particular (13) holds for a finite-index overgroup of a group acting on two trees with uniformly bounded finite pair stabilizers and no \(F_2\times\mathbb Z\) whenever the [graph of conjugate actions](Yin_C_A0668_v1.md#a-graph-of-conjugate-tree-actions) is connected.
If this graph has no bipartition, there is no tested branching product by (11), so the [application of C668](Yin_C_A0668_v1.md#a-graph-of-conjugate-tree-actions) already applies.
Otherwise take the two parts of that graph as the families.
Connectivity ensures that every graph automorphism preserves or exchanges the parts.
The classes of stabilizers of the action \(T_i^g\) are the classes of \(gK_xg^{-1}\) for all vertices \(x\) of \(T_i\), giving precisely hypothesis 2.
This includes exchange of the two parts even when there is no invariant pair of individual classes.

## Current assessment

[Selected decision](#decision-reviewed-common-kernel)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:40 |
| status | open |
| reason | The intersection of the two ordinary hearts gives a category to remove before splitting the induced modules on the opposite side. The entire argument and application require independent assessment. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All quantifiers and both options for two families, projective classes, rank and center-valued consequences, including (14)–(22) over the subgroup and the applications with a connected graph. |
| argument | [Argument](#argument) | Arbitrary acyclic modules, finite presentations, the quotient, the two bounded structures, the transfer to the overgroup and the geometric tests. |
| dependency | [C665](Yin_C_A0665_v1.md#statement) | The two hypotheses, induced component categories, restriction and induction at finite index, projective resolutions, Hom and the ordinary hearts. |
| dependency | [C666](Yin_C_A0666_v1.md#products-of-arbitrary-vertex-localizations) | Inclusion and stable flatness, the two tensor products and simultaneous localization. |
| dependency | [C667](Yin_C_A0667_v1.md#statement) | Semisimplicity (23) over the opposite tree ring. |
| dependency | [C668](Yin_C_A0668_v1.md#statement) | Matching on a cocompact subgroup, the cyclic comparison and the application when there is no tested branching product. |
| dependency | [C656](Yin_C_A0656_v1.md#statement) | Generation of the thick subcategories, restrictions on double cosets, and the separate cyclic comparison and power splitting. |
| dependency | [C655](Yin_C_A0655_v1.md#statement) | Extraction of an inducing pair and the two tests for the same simple. |
| dependency | [C435](Yin_C_A0435_v1.md#transposing-the-presentation) | Exact duality for the free group categories. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#an-iteration-and-its-consequences) | Semisimple Artinian rings with the actual subgroup properties. |
| dependency | [C640](Yin_C_A0640_v1.md#coefficients-at-a-vertex) | Global dimension, finite-index free subgroups and the finiteness observation for a hereditary localization. |
| dependency | [C640, assembly](Yin_C_A0640_v1.md#two-tree-assembly) | Assembly and induction from finite subgroups for the overgroup, with rank and center-valued conclusions. |
| dependency | [C657](Yin_C_A0657_v1.md#vertex-and-graph-localizations) | The vertex matrix lists, composite localization and the last hereditary step at finite index. |
| dependency | [Neeman and Ranicki](../audits/literature/NR01/Yin_U001.md#first-tor-vanishing) | Vanishing of the first self-Tor for universal localizations. |
| dependency | [Blumberg, Gepner and Tabuada, Proposition 5.14](../literature/pdf/BGT13--arxiv-v4.pdf#page=35) | Identification of the homotopy category of the stable quotient with the triangulated quotient. |
| dependency | [Stacks, 05RG and 05RI](../literature/pdf/The26b/05RA--20261215.html#05RG) | Multiplicative system and the definition of the quotient. |
| dependency | [Stacks, 04VD](../literature/pdf/The26b/04VB--20261215.html#04VD) | Left fractions, including their description before the lemma. |
| dependency | [Burklund and Levy, Theorem 1.3](../literature/pdf/BL23--arxiv-v1.pdf#page=2) | Vanishing of the first negative groups for the two identity functors with bounded structures. |
| dependency | [C424](Yin_C_A0424_v1.md#a-localization-observation) | Nonconnective localization sequence and the injection of the cokernel on projective classes. |

### Decision reviewed-common-kernel

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:52 |
| status | proved |
| reason | The independent assessment validates the computation on the subgroup under hypotheses 1 and 3, both cyclic alternatives, the overgroup argument under hypothesis 2 and the connected applications. I accept these conclusions including the intermediate unit, finiteness and quotient assertions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All quantifiers and both options for two families, projective classes, rank and center-valued consequences, including (14)–(22) over the subgroup and the applications with a connected graph. |
| argument | [Argument](#argument) | Arbitrary acyclic modules, finite presentations, the quotient, the two bounded structures, the transfer to the overgroup and the geometric tests. |
| dependency | [C665](Yin_C_A0665_v1.md#statement) | The two hypotheses, induced component categories, restriction and induction at finite index, projective resolutions, Hom and the ordinary hearts. |
| dependency | [C666](Yin_C_A0666_v1.md#products-of-arbitrary-vertex-localizations) | Inclusion and stable flatness, the two tensor products and simultaneous localization. |
| dependency | [C667](Yin_C_A0667_v1.md#statement) | Semisimplicity (23) over the opposite tree ring. |
| dependency | [C668](Yin_C_A0668_v1.md#statement) | Matching on a cocompact subgroup, the cyclic comparison and the application when there is no tested branching product. |
| dependency | [C656](Yin_C_A0656_v1.md#statement) | Generation of the thick subcategories, restrictions on double cosets, and the separate cyclic comparison and power splitting. |
| dependency | [C655](Yin_C_A0655_v1.md#statement) | Extraction of an inducing pair and the two tests for the same simple. |
| dependency | [C435](Yin_C_A0435_v1.md#transposing-the-presentation) | Exact duality for the free group categories. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#an-iteration-and-its-consequences) | Semisimple Artinian rings with the actual subgroup properties. |
| dependency | [C640](Yin_C_A0640_v1.md#coefficients-at-a-vertex) | Global dimension, finite-index free subgroups and the finiteness observation for a hereditary localization. |
| dependency | [C640, assembly](Yin_C_A0640_v1.md#two-tree-assembly) | Assembly and induction from finite subgroups for the overgroup, with rank and center-valued conclusions. |
| dependency | [C657](Yin_C_A0657_v1.md#vertex-and-graph-localizations) | The vertex matrix lists, composite localization and the last hereditary step at finite index. |
| dependency | [Neeman and Ranicki](../audits/literature/NR01/Yin_U001.md#first-tor-vanishing) | Vanishing of the first self-Tor for universal localizations. |
| dependency | [Blumberg, Gepner and Tabuada, Proposition 5.14](../literature/pdf/BGT13--arxiv-v4.pdf#page=35) | Identification of the homotopy category of the stable quotient with the triangulated quotient. |
| dependency | [Stacks, 05RG and 05RI](../literature/pdf/The26b/05RA--20261215.html#05RG) | Multiplicative system and the definition of the quotient. |
| dependency | [Stacks, 04VD](../literature/pdf/The26b/04VB--20261215.html#04VD) | Left fractions, including their description before the lemma. |
| dependency | [Burklund and Levy, Theorem 1.3](../literature/pdf/BL23--arxiv-v1.pdf#page=2) | Vanishing of the first negative groups for the two identity functors with bounded structures. |
| dependency | [C424](Yin_C_A0424_v1.md#a-localization-observation) | Nonconnective localization sequence and the injection of the cokernel on projective classes. |
| review | [R620](../audits/reviews/Yin_R_A0620_v1.md#finding) | Independent review of the entire comparison and the proof on each family and its intersection, and the overgroup with the additional symmetry hypothesis. |
