---
author: Yin
---

# Finitary complex representations and permutation actions with abelian kernel

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S32](../strategies/Yin_S_A0032.md#finite-presentations-and-the-remaining-product-question).
The [trace argument of C618](Yin_C_A0618_v1.md#statement) requires the complex actions to have commuting images on the common kernel of the first family of tests.
For locally finite groups we can arrange this for every finitary complex action by adjoining a finitary permutation action.
In the infinite-dimensional primitive case, we use a theorem on finite primitive groups and bound the number of points moved by each fixed element independently of the finite subgroup under consideration.

## Statement

Let \(U\) be a locally finite group, so every finite subset generates a finite subgroup.
Following [Hal06, §3.1, p. 457](../literature/pdf/Hal06.pdf#page=13), write \(\operatorname{FSym}(\Omega)\) for the group of permutations of a set \(\Omega\) that move only finitely many points.
For a complex vector space \(V\) of arbitrary dimension let \(\rho:U\to\operatorname{GL}(V)\) be finitary, meaning that
\[
                        \operatorname{rank}(\rho(u)-I)<\infty
                                      \qquad(u\in U).
\]
There exist a set \(\Omega\) and a homomorphism \(\pi:U\to\operatorname{FSym}(\Omega)\) such that
\[
                 \ker\rho\le\ker\pi,\qquad
                 \rho(\ker\pi)\ \text{is abelian}.                     \tag{1}
\]
In particular, for faithful \(\rho\) there is an abelian normal subgroup \(A\) of \(U\) with \(U/A\) isomorphic to a group of finitary permutations.
If a family \((\rho_i)_{i\in I}\) of such actions separates points, the intersection \(A\) of the corresponding permutation kernels is abelian and \(U/A\) embeds into the product of the permutation groups.

Fix a prime \(p\).
Use any family \((\rho_i)_{i\in I}\) of finitary complex linear actions, together with any family of finitary permutation actions and finitary linear actions over finite fields of characteristic different from \(p\).
We allow these actions to have a nontrivial common kernel.
Write \(L\) for the intersection of all these original kernels, taking an empty intersection to be \(U\).
Let \(b=(b_u)_{u\in U}\) have coefficients in \(\mathbb Z_p\), with \(v_p(p)=1\), \(v_p(0)=+\infty\), and put \(E_j=\{u:v_p(b_u)<j\}\).
Suppose
\[
             |E_j|<\infty\quad(j\ge1),\qquad
             \sum_{j\ge1}\frac{1}{1+\log_p(1+|E_j|)}=\infty .
\]
For every \(j\ge1\) and every finite subgroup \(F\le U\) containing \(E_j\), assume that
\[
                    \mathbb Z_p F\left[p^{-j}\sum_{u\in F}b_u u\right]
                                 \subseteq \mathbb Q_p F
\]
has bounded coefficients, with a common lower bound on valuations allowed to depend on \(F,j,b\).
Then
\[
                         \sum_{u\in L} b_{tu}=0\qquad(t\in U).           \tag{2}
\]
The sums converge in \(\mathbb Z_p\) since only finitely many terms matter at each precision.
In particular \(b=0\) when the actions separate points.

For any discrete group \(G\) assume \(D(G)\), the nonnegativity of the omitted-zero logarithmic Fuglede–Kadison determinant for all square matrices over \(\mathbb ZG\) in the left regular representation, with the regular trace summed on the diagonal.
Suppose the intersection \(S\) of kernels of maps from \(G\) to sofic groups is locally finite.
If the actions in (2) separate points of \(U=S\), then the [evaluation map of C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse)
\[
      \theta_G:R_p(G)\longrightarrow L^0(\mathcal N(G)),\qquad
      R_p(G)\subseteq\varprojlim_j(\mathbb Z/p^j\mathbb Z)G
\]
is injective.
This evaluates completed expressions \(BA^{-1}C\) in the affiliated algebra for a square integral group-ring matrix \(A\) invertible modulo \(p\) and an integral row and column \(B,C\).
In particular the conclusion holds for every prime if \(S\) admits one faithful finitary complex representation or, more generally, is separated by homomorphisms to groups admitting such representations.

## Argument

### Passing from finite subgroups to the whole group

We use [the axiom of choice and Zorn's lemma in Hun74, §7, p. 13](../literature/pdf/Hun74.pdf#page=39).
For a locally finite group \(H\), choose an ultrafilter on the set of its finite subgroups containing each set of the form \(\{F:F\ge F_0\}\) for \(F_0\) finite.
Indeed these sets have the finite intersection property by local finiteness.
Extend them to a maximal family with that property by Zorn's lemma, using unions of chains.
Maximality gives closure under finite intersections and supersets.
If neither a set nor its complement belonged to the family, each would be disjoint from some finite intersection of members, contradicting the same property.
Call a member of this ultrafilter a large set.

Suppose each finite subgroup \(F\le H\) has an action on a nonempty set \(\Omega_F\) with abelian kernel.
Assume that for each \(h\in H\) there is an integer \(m(h)\) bounding the number of points moved by \(h\) in all actions with \(F\ni h\).
The support and kernel assertions below are the finite subgroup case of [Hal06, Lemma 2.9, p. 454](../literature/pdf/Hal06.pdf#page=10), which we verify directly.
Take the product of the \(\Omega_F\) modulo equality on a large set of coordinates.
On this quotient let \(h\) act coordinatewise by the given actions when \(h\in F\) and by the identity otherwise.
This preserves the equivalence relation and defines a group action since the subgroups containing any two prescribed elements form a large set.

If \(h\) moved \(m(h)+1\) distinct classes, a finite intersection of large sets would give a coordinate where their representatives are distinct and all moved by \(h\).
This contradicts the bound.
An element acting trivially on the quotient acts trivially on a large set of coordinates, since otherwise one could choose a moved point on each coordinate of a large set and arbitrary points elsewhere.
For two elements of the kernel, intersect these two large sets with the large set of finite subgroups containing both elements.
At any coordinate in the intersection the elements belong to the same abelian kernel, so they commute.
This proves the existence of a finitary permutation action of \(H\) with abelian kernel.

We also need the finite-dimensional case of (1) with a bound on the size of the permutation set.
By [LP11, Theorem 0.2, p. 1106](../literature/pdf/LP11.pdf#page=2), for each \(e\ge1\) some integer \(J(e)\ge1\) bounds the index of a normal abelian subgroup of every finite subgroup of \(\operatorname{GL}_e(\mathbb C)\).
In their notation, (b) and (d) give \(\Gamma_1=\Gamma_2\) and \(\Gamma_3=\{1\}\) in characteristic zero, (c) gives commutativity and (a) the index bound.
This is the Jordan bound stated in [LP11, Theorem 0.1, p. 1105](../literature/pdf/LP11.pdf#page=1).
For locally finite \(H\le\operatorname{GL}_e(\mathbb C)\) choose such subgroups \(B_F\triangleleft F\) and put
\[
                       B=\{h\in H:\{F:h\in B_F\}\text{ is large}\}.
\]
Taking finite intersections of large sets gives closure under products, inverses and conjugation by any fixed element, and commutativity.
If \(J(e)+1\) elements represented distinct left cosets of \(B\), the elements \(h_i^{-1}h_j\) for distinct representatives \(h_i,h_j\) would all lie outside \(B_F\) at some coordinate containing all those elements.
This contradicts the index bound on \(F\).
Hence \(Q=H/B\) has at most \(J(e)\) elements and its left regular action gives the assertion.

### An irreducible action with a system of imprimitivity

Write \(r_V(h)=\operatorname{rank}(h-I)\).
Let \(H\le\operatorname{GL}(V)\) be locally finite and act irreducibly and finitarily.
We call the action imprimitive if \(V\) is a direct sum of at least two nonzero subspaces, called blocks, permuted by \(H\).
An irreducible action without such a decomposition is primitive.

Suppose \(V=\bigoplus_{i\in\Delta} V_i\) is such a decomposition.
The action on \(\Delta\) is transitive since the sum over an orbit is invariant.
If \(h i\ne i\), then \(h-I\) is injective on \(V_i\) since \(V_i\cap V_{hi}=0\).
Thus the blocks have a common finite dimension \(e\).
On a cycle of length \(l>1\) the fixed space has dimension at most \(e\) since a fixed vector is determined by its component in one block.
The contribution to \(r_V(h)\) is at least \((l-1)e\).
All cycles are finite since \(h\) has finite order.
Each setwise fixed block on which \(h\) acts nontrivially contributes at least one.
Consequently at most \(2r_V(h)\) blocks fail to be fixed pointwise.

Fix a block \(V_o\) and choose \(t_i\in H\) with \(t_i V_o=V_i\).
The image \(D\) on \(V_o\) of its setwise stabilizer is locally finite, since we can lift any finite list of its elements to the stabilizer.
By the finite-dimensional assertion take a quotient map \(\alpha:D\to Q\) with abelian kernel and \(|Q|\le J(e)\).
On \(\Delta\times Q\) put
\[
            h(i,q)=\left(hi,\alpha\bigl((t_{hi}^{-1}h t_i)|_{V_o}\bigr)q\right).
\]
The intermediate transporters cancel in a product, giving an action.
A block fixed pointwise contributes no moved points, so the support has size at most \(2J(e)r_V(h)\).
An element of the kernel fixes every block setwise and acts on it, after transport to \(V_o\), by an element of \(\ker\alpha\).
Two such elements commute on each block and hence on \(V\).

### The normal closure in an infinite-dimensional primitive action

Now assume \(H\) acts irreducibly, primitively and finitarily on infinite-dimensional \(V\).
Fix \(1\ne g\in H\) and set
\[
              N=\langle hgh^{-1}:h\in H\rangle,\qquad
              P=I-\frac{1}{s}\sum_{j=0}^{s-1}g^j,\qquad s=\operatorname{ord}(g).
\]
As \(g\) has finite order it is diagonalizable, since \(T^s-1\) splits with simple roots over \(\mathbb C\).
Thus \(P\) is the projection onto \(\operatorname{im}(g-I)\) along the fixed space of \(g\).
In particular \(0<\dim PV=r_V(g)<\infty\).

We first show that for \(0\ne x\in PV\) and any \(M\le H\) containing \(g\), every nonzero \(M\)-invariant subspace \(Y\) of \(\mathbb C[M]x\) satisfies \(PY\ne0\).
Indeed choose \(0\ne y\in Y\) and a finite subgroup \(D\le M\) containing \(g\) and the elements in a linear combination of translates of \(x\) giving \(y\).
Average a positive definite Hermitian inner product on \(\mathbb C[D]x\) over \(D\).
If \(PY=0\), the entire space \(\mathbb C[D]y\) is fixed by \(g\).
It is then orthogonal to \(x=Px\) because the average of the powers of \(g\) is an orthogonal projection.
By \(D\)-invariance it is orthogonal to \(\mathbb C[D]x\), contrary to \(y\ne0\).

Among \(N\)-invariant subspaces \(X\) with \(PX\ne0\), choose one minimizing \(\dim PX\).
Take \(0\ne x\in PX\subseteq X\), where the inclusion follows from \(P\in\mathbb C[N]\) acting on \(V\).
Then \(S_0=\mathbb C[N]x\) is simple as an \(N\)-module.
Indeed for any nonzero submodule \(Y\le S_0\) the preceding paragraph gives \(PY\ne0\), so minimality and \(Y\subseteq X\) give \(PY=PX\).
Hence \(x\in Y\) and \(Y=S_0\).

By normality of \(N\), all the translates \(hS_0\) are simple \(N\)-modules, and they span \(V\) by irreducibility for \(H\).
Choose a maximal subfamily with direct sum by Zorn's lemma, using that a linear dependence involves only finitely many summands.
Every remaining translate meets that sum nontrivially and is therefore contained in it.
Collecting isomorphic summands gives the direct decomposition into isotypic components.
Indeed each simple submodule projects to zero on every nonisomorphic summand, as a nonzero map between simple modules is an isomorphism.
Each component is thus the sum of all submodules of its type.
Conjugation by \(h\) twists the \(N\)-action by the same automorphism on each summand, so \(H\) permutes these components.
Primitivity leaves just one type.

The element \(g\) acts nontrivially on every summand, since all are isomorphic and it acts nontrivially on \(V\).
There are at most \(r_V(g)\) summands, each therefore infinite dimensional.
It follows by projection to the summands that \(V\) has no nonzero finite-dimensional \(N\)-submodule.
For the \(N\)-equivariant projection \(E\) onto one summand and \(h\in H\), the operator
\[
                     hEh^{-1}-E=(h-I)Eh^{-1}+E(h^{-1}-I)
\]
is \(N\)-equivariant by normality and has finite rank by finitarity.
Its image must vanish.
Thus the chosen summand is \(H\)-invariant and equals \(V\).
We have proved irreducibility for \(N\).

### Finite subgroups acting on large irreducible spaces

Fix a finite subgroup \(F\le H\).
We construct a finite subgroup \(N_0\le N\) generated by conjugates of \(g\) in \(H\) and a finite-dimensional irreducible \(N_0\)-submodule \(W\) containing
\[
                             \sum_{f\in F}\operatorname{im}(f-I).
\]
We can require \(\dim W\) to exceed any prescribed bound.

Fix \(0\ne x\in PV\).
The compression of \(\mathbb C[N]\) by \(P\) acts irreducibly on \(PV\), since for every \(0\ne z\in PV\) we have
\[
                       P\mathbb C[N]Pz=P\mathbb C[N]z=PV
\]
by irreducibility for \(N\).
This compressed algebra on \(PV\) is finite dimensional.
Choose preimages in \(\mathbb C[N]\) of a basis.
Also choose a finite list of vectors containing a basis of the displayed sum and as many linearly independent vectors of \(V\) as required.
Each vector on the list equals \(a x\) for some \(a\in\mathbb C[N]\).
Write the group elements in the supports of all the chosen preimages and all these \(a\) as words in conjugates of \(g\) and their inverses.
Take \(N_0\) generated by those finitely many conjugates and \(g\) itself.
It is finite by local finiteness.
The space \(W=\mathbb C[N_0]x\) contains the list and also \(PV\), since \(P\in\mathbb C[N_0]\) and the compressed algebra on \(PV\) is unchanged.
Every nonzero \(N_0\)-submodule \(Y\) of \(W\) has \(PY\ne0\) by the averaging argument above.
As \(PY\) is stable under the compressed algebra, \(PY=PV\), so \(x\in Y\) and \(Y=W\).

Each \(f\in F\) preserves \(W\) because \(\operatorname{im}(f-I)\subseteq W\).
The restriction of \(F\) to \(W\) is faithful, since \(f|_W=I\) would give \((f-I)^2=0\) and finite order then forces \(f=I\).
Write \(H_0\) for the image of \(\langle F,N_0\rangle\) on \(W\).
It is finite and irreducible.
With
\[
                   r=r_V(g),\qquad d=\max\bigl(\{r\}\cup\{r_V(f):f\in F\}\bigr)
\]
choose the preceding list so that \(\dim W>144d^2\).
Every generator just used for \(H_0\) differs from the identity on \(W\) by rank at most \(d\), by conjugacy and restriction.

If \(H_0\) acts primitively, apply [Hal06, Theorem 5.2, p. 480](../literature/pdf/Hal06.pdf#page=36) with the algebraically closed field \(\mathbb C\), degree bound \(d\) and \(k(d)=144d^2\).
The alternative involving a finite field of the same characteristic is impossible.
Hence \(H_0\) is an alternating or symmetric group in its natural module.
By [Hal06, p. 457](../literature/pdf/Hal06.pdf#page=13), in characteristic zero this is the subspace of the permutation module with coefficient sum zero.
Hall uses right actions, which give our left actions by acting with the inverse, preserving both the ranks and the supports.
The complementary line of constants is fixed.
Thus a cycle of length \(l\) contributes \(l-1\) to the rank of the difference from the identity on the full permutation module, and the total rank is unchanged upon restriction to the natural module.
The faithful permutation action restricted to \(F\) therefore moves at most \(2r_V(f)\) points for \(f\in F\).

If \(H_0\) acts imprimitively, the generators of \(N_0\) cannot all fix every block setwise because \(N_0\) is irreducible on \(W\).
Some conjugate of \(g\) moves a block, so the common block dimension \(e\) is at most \(r\).
Apply the block construction to \(H_0\) and restrict the resulting action to \(F\).
Its kernel on \(F\) is abelian by faithfulness of the restriction to \(W\).
In both cases we have an action of \(F\) with abelian kernel moving at most
\[
                         2r_V(f)\max_{1\le e\le r}J(e)                  \tag{3}
\]
points for each \(f\in F\).
Here \(d\) may grow with \(F\), while \(r\) was fixed before choosing \(F\).
The passage from finite subgroups to the whole group therefore gives a finitary permutation action with abelian kernel for \(H\).

### Combining irreducible quotients

Return to an arbitrary finitary complex action of \(U\).
Work first with its image \(H=\rho(U)\), which is locally finite.
Choose a maximal chain \(\mathcal C\) of \(H\)-invariant subspaces of \(V\) by Zorn's lemma.
It contains zero and \(V\), and is closed under intersections and unions of nonempty subchains, since each such subspace is comparable with every member of \(\mathcal C\).
For \(0\ne x\in V\) put
\[
        V_x^-=\bigcup_{X\in\mathcal C,\ x\notin X}X,\qquad
        V_x^+=\bigcap_{X\in\mathcal C,\ x\in X}X.
\]
We have \(x\in V_x^+\setminus V_x^-\), and every member of the chain either lies in \(V_x^-\) or contains \(V_x^+\).
By maximality no invariant subspace can lie strictly between these two spaces.
Thus each distinct pair gives a nonzero irreducible quotient \(V_x^+/V_x^-\) on which the induced image is locally finite and finitary.

Together these actions are faithful on \(H\).
Indeed if \(h\ne I\), diagonalizability of this finite order element gives an eigenvector \(x\) of eigenvalue different from one.
The action on the corresponding quotient is nontrivial.
Moreover \(h\) acts nontrivially on at most \(r_V(h)\) distinct quotients in this family.
For each pair on which it acts nontrivially, choose \(y\in V_x^+\) with \((h-I)y\notin V_x^-\).
The resulting vectors \((h-I)y\) are linearly independent.
For any finite list of distinct pairs, order them by their upper spaces.
The lower space of each pair contains all earlier upper spaces since the chain has no member strictly between the two spaces of a pair.
Thus each chosen vector lies outside the span of its predecessors, proving the bound.

For each pair apply the preceding cases to its irreducible image.
On the disjoint union of the resulting permutation sets we obtain a finitary action of \(H\) by the bound just proved.
Two elements of its kernel commute on each irreducible quotient, hence on \(V\) by joint faithfulness.
Composing with \(\rho\) proves (1), including the trivial action when \(V=0\).
For a separating family \((\rho_i)\) the corresponding homomorphisms \(\pi_i\) have a common kernel \(A\) whose commutators lie in every \(\ker\rho_i\), hence are trivial.
The product map with coordinates \(\pi_i\) induces the claimed embedding of \(U/A\).

### Consequences for the coefficient test

Adjoin every \(\pi_i\) to the original permutation and finite field actions.
Write \(K\) for the common kernel of this enlarged collection of permutation and finite field actions.
For each \(i\), (1) makes \(\rho_i(K)\) abelian.
Also
\[
                           K\cap\bigcap_{i\in I}\ker\rho_i=L
\]
since \(\ker\rho_i\le\ker\pi_i\).
The hypotheses of [C618 (3)](Yin_C_A0618_v1.md#statement) now hold for the given \(p,b\) and these two collections of actions, so its conclusion gives (2).
For \(L=\{1\}\) the sum is \(b_t\).
The [application in C618](Yin_C_A0618_v1.md#the-group-ring-application) with \(U=S\) and the same actions yields injectivity of \(\theta_G\).
If homomorphisms into groups with faithful finitary complex representations separate points, composing each with its representation gives the required separating family.

Local finiteness is retained throughout.
For instance \(\mathbb Z\) is separated by finite cyclic quotients, but a coefficient family supported at a generator with coefficient one would have no finite subgroup containing \(E_1\).
Here every finite subgroup test would be vacuous and (2) would fail for the separating family.
The argument leaves open the comparison for arbitrary \(S\) and the general lower bounds of A0006.

## Sources and scope of verification

A search on 14 December 2026 UTC for locally finite primitive finitary linear groups in characteristic zero, systems of imprimitivity and Jordan bounds gave the following inputs and comparisons.
For the proof we accept the finite group theorems [LP11, Theorem 0.2](../literature/pdf/LP11.pdf#page=2) and [Hal06, Theorem 5.2](../literature/pdf/Hal06.pdf#page=36) in the published editions of 2011 and 2006, respectively.
We checked the statements and their applicability above, including the [degree convention in Hal06, p. 445](../literature/pdf/Hal06.pdf#page=1).
Hall gives \(k(d)=144d^2\) by reference to his Theorems 4.8 and 5.1, the latter a result of Hall, Liebeck and Seitz using the classification of finite simple groups.
We have not audited the proofs of these external theorems.

### Blocks and ultraproducts

For comparison, [Leinen and Puglisi, LP00, p. 1916](https://www.researchgate.net/publication/228827704_Periodic_groups_covered_by_transitive_subgroups_of_finitary_permutations_or_by_irreducible_subgroups_of_finitary_transformations), §2.2, describe the finite-dimensional blocks and restricted wreath product in the imprimitive case.
The last paragraph gives the normal subgroup dichotomy between irreducibility and finite-dimensional homogeneous components.
Section 2.3 describes the ultraproduct action used here.
We checked these passages in the author-posted journal text and supplied the arguments needed above.

### The infinite-dimensional classification

The [published abstract of Wehrfritz, Weh01](https://academic.oup.com/plms/article-abstract/83/1/71/1497755) gives a shorter route in the infinite-dimensional primitive case.
Over a division ring of characteristic zero, a locally finite primitive group of finitary linear automorphisms in infinite dimension is isomorphic to a finitary symmetric or alternating group.
For the complex irreducible image this would give a faithful finitary permutation action directly.
Only the abstract was checked, and the proof of (1) uses the finite group theorem of Hall instead.

## Current assessment

[Selected decision](#decision-reviewed-finitary-permutation-quotients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T14:45 |
| status | open |
| reason | The reduction through finite primitive groups, the support bound independent of the finite subgroup and the applications of C618 await review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The permutation action in (1), the product embedding for separating families, the sums in (2) and injectivity under the stated assumptions on the radical. |
| argument | [Argument](#argument) | Whole argument including normal closure irreducibility, finite irreducible restrictions, (3), the maximal chain and the application to the common kernel. |
| dependency | [Hun74, §7](../literature/pdf/Hun74.pdf#page=39) | Choice and Zorn's lemma on printed p. 13 for the ultrafilter, direct subfamily and maximal chain. |
| dependency | [LP11, Theorem 0.2](../literature/pdf/LP11.pdf#page=2) | Printed p. 1106, (a)–(d) in characteristic zero give the uniform index bound used in finite dimension and on blocks. |
| dependency | [Hal06, Theorem 5.2](../literature/pdf/Hal06.pdf#page=36) | Printed p. 480 for the finite primitive image, with the [natural module on p. 457](../literature/pdf/Hal06.pdf#page=13) and degree as on p. 445. |
| dependency | [C618](Yin_C_A0618_v1.md#statement) | Formula (3) there gives (2) here, and its [group-ring application](Yin_C_A0618_v1.md#the-group-ring-application) gives injectivity for a separating family. |
| support | [Hal06, Lemma 2.9](../literature/pdf/Hal06.pdf#page=10) | Printed p. 454 on the kernel and support in the permutation ultraproduct, checked directly above for finite subgroups. |
| support | [LP00, §§2.2–2.3](#blocks-and-ultraproducts) | Printed p. 1916 on blocks, normal subgroups and ultraproducts, with the needed cases proved directly. |
| support | [Weh01, abstract](#the-infinite-dimensional-classification) | Comparison with the classification of infinite-dimensional locally finite primitive finitary groups in characteristic zero. |

### Decision reviewed-finitary-permutation-quotients

| Field | Value |
| --- | --- |
| date | 2026-12-14T15:01 |
| status | proved |
| reason | The finite restrictions in the primitive case have a uniform bound on the number of moved points for each fixed group element. The action on all jumps of a maximal chain remains finitary, and its kernel acts by commuting transformations. This permits the use of C618. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The permutation action in (1), the product embedding for separating families, the sums in (2) and injectivity under the stated assumptions on the radical. |
| argument | [Argument](#argument) | Whole argument including normal closure irreducibility, finite irreducible restrictions, (3), the maximal chain and the application to the common kernel. |
| dependency | [Hun74, §7](../literature/pdf/Hun74.pdf#page=39) | Choice and Zorn's lemma on printed p. 13 for the ultrafilter, direct subfamily and maximal chain. |
| dependency | [LP11, Theorem 0.2](../literature/pdf/LP11.pdf#page=2) | Printed p. 1106, (a)–(d) in characteristic zero give the uniform index bound used in finite dimension and on blocks. |
| dependency | [Hal06, Theorem 5.2](../literature/pdf/Hal06.pdf#page=36) | Printed p. 480 for the finite primitive image, with the [natural module on p. 457](../literature/pdf/Hal06.pdf#page=13) and degree as on p. 445. |
| dependency | [C618](Yin_C_A0618_v1.md#statement) | Formula (3) there gives (2) here, and its [group-ring application](Yin_C_A0618_v1.md#the-group-ring-application) gives injectivity for a separating family. |
| support | [Hal06, Lemma 2.9](../literature/pdf/Hal06.pdf#page=10) | Printed p. 454 on the kernel and support in the permutation ultraproduct, checked directly above for finite subgroups. |
| support | [LP00, §§2.2–2.3](#blocks-and-ultraproducts) | Printed p. 1916 on blocks, normal subgroups and ultraproducts, with the needed cases proved directly. |
| support | [Weh01, abstract](#the-infinite-dimensional-classification) | Comparison with the classification of infinite-dimensional locally finite primitive finitary groups in characteristic zero. |
| dependency | [Hungerford, IX.1.10](../literature/pdf/Hun74.pdf#page=445) | Printed p. 419, parts (i)–(ii) of Schur's lemma on the projections between simple modules for the normal subgroup. |
| review | [Independent finding R569](../audits/reviews/Yin_R_A0569_v1.md#finding) | Full proof of (1)–(3), with the characteristic zero finite group theorems, reduction to blocks, ultraproduct, maximal chain, separating families and all hypotheses of C618. |
