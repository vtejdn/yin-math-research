---
author: Yin
---

# Passing through one edge for a free extension of a Kazhdan group

A delegated researcher for Yin obtained this argument on 15 December 2026 UTC for [A0007](../tasks/Yin_T_A0007_v4.md#contract) along [S43](../strategies/Yin_S_A0043.md#next-step-and-decision-conditions).
The argument incorporates the main researcher's normalizer formulation from [C708](Yin_C_A0708_v1.md#normal-subgroups-in-the-common-kernel).
For the [dyadic group of C467](Yin_C_A0467_v1.md#statement) we have property (T) on the kernel of the free quotient.
Consequently the [choice of vertices on expanding components](Yin_C_A0708_v1.md#a-field-of-vertices) controls its labels but leaves the labels of the normalizers unspecified.
Here we compare the normalizers on double cosets of edge subgroups.
The freeness of the quotient allows the comparison to use a function that is equivariant on both sides without being a homomorphism on the entire coefficient group.

We use the comparison twice for [the finite presentation of C697](Yin_C_A0697_v1.md#statement).
The auxiliary edges are amenable.
Among the remaining loops only one obstructs a homomorphism to the group on the distinguished site.
The domain of this loop has just one other module direction.
Compressing the whole module to those two directions, separately for each double coset, leaves only an additional solvable action.

## Statement

Take a finitely generated group
\[
                            P=N\rtimes F
\]
where \(N\) is finitely generated and has property (T), and \(F\) is a free group of finite rank acting by automorphisms.
Write \(S(P)\) for the intersection of kernels of all maps to sofic groups.
For a finite set \(X\ne\varnothing\) and a group \(G\) use the [monomial groups with column distance](Yin_C_A0708_v1.md#column-distance).
A member of \(M(X,G)\) sends \((x,h)\) to \((\sigma x,c(x)h)\) on \(X\times G\), with \(\sigma\) a permutation and \(c(x)\in G\).
Its length \(\ell_X\) is the fraction of columns having \(\sigma x\ne x\) or \(c(x)\ne1\).

Take any fixed finite marking and assign to the free generators monomials with nonempty finite column sets \(X_n\) and coefficient groups \(G_n\).
Call the resulting maps \(\rho_n\) on the free group.
Say that \(w\) survives if
\[
        \ell_{X_n}(\rho_n(r))\to0
                  \quad\text{for every relation }r\text{ of }P,\qquad
                   \liminf_n\ell_{X_n}(\rho_n(w))>0 .               \tag{1}
\]
As in the column distance argument, (1) is equivalent to detection under a homomorphism into a metric ultraproduct with such coefficients, allowing the sequences to be chosen.

Put \(\mathcal L\) equal to the class consisting of the sofic groups and the groups \(Q(e)\) of [C696, (5)](Yin_C_A0696_v1.md#the-central-line-at-the-vertex-and-at-the-edges) and [C697, (6)](Yin_C_A0697_v1.md#the-loops), at all indices where defined.
The choices of coefficient groups may vary with \(n\).

1. For \(w\) representing any element of \(S(P)\), survival is impossible with \(G_n\in\mathcal L\).
2. Let \(U\triangleleft P\) be finitely generated, \(U\subseteq S(P)\), and let \(w\) represent a member of \(U\).
   Fix any finitely presented group \(\Delta\) mapping onto \(U\).
   Survival is impossible also in the family of coefficients obtained by the following rules.

   * Include \(\mathcal L\).
     Include every group \(G\) in which each nontrivial image \(J\le G\) of \(\Delta\) survives under some homomorphism of its normalizer \(N_G(J)\) to a sofic group, meaning that the image of \(J\) is nontrivial.
   * Take subgroups, arbitrary direct products, finite extensions, extensions with kernel receiving only trivial homomorphisms from \(\Delta\), and restricted permutational wreath products for arbitrary actions.
   * Include any group admitting [general approximations as in C458](Yin_C_A0458_v1.md#general-approximations) with coefficients from the family.
     It even suffices for each nonidentity element to survive separately in the sense of (1) on every finitely generated subgroup containing it.

   These rules can be interleaved with no common bound on the number of operations.
   In particular the last rule covers local embeddings on finite multiplication tables.

For \(\Delta=U=C_2\) the normalizer condition becomes survival of each involution in a sofic image of its centralizer, and the extension kernel need only contain no involution.
In particular part 2 excludes general approximations for the group of C467 with these coefficients, including every group in the mixed product and cyclic lamp tests of [C700](Yin_C_A0700_v1.md#the-diagonal-choice), with or without an additional sofic direct factor.
At each positive tolerance for the length of its central involution, a finite family of true relations with sufficiently small column errors forces the length below that tolerance uniformly over these coefficient groups.
This does not prove or disprove the determinant bound for the dyadic group itself.

## An HNN extension as coefficient group

Here is the transfer needed for part 1.
For each index take a countable coefficient group \(G\) which is a multiple HNN extension of a group \(A\).
Suppose the two incident subgroups for each stable letter are the same subgroup \(B_i\le A\), identified by an automorphism.
Use a nonempty finite list indexed by \(i\), allowing repetitions.
Assume there is a sofic group \(L\) with embeddings \(\lambda_i:B_i\to L\) and functions
\[
     f_{ki}:G\to L,\qquad
     f_{ki}(b_k g b_i)=\lambda_k(b_k) f_{ki}(g)\lambda_i(b_i)
                         \quad (b_k\in B_k,\ b_i\in B_i).            \tag{2}
\]
Only these equivariances will be used.
The groups, the number of loops and all the functions may vary with the index.

If (1) holds over such \(G=G_n\) for an element of \(S(P)\), then it holds over the **base groups** \(A=A_n\), after passage to a subsequence and change of the column sets if needed.

We use that the quotient by \(N\) is free in two ways.
First \(S(P)\subseteq N\), since a free group is sofic by [the finite path argument of C467](Yin_C_A0467_v1.md#two-central-quotients).
Take \(w\) to be a word in the chosen generators of \(N\).
Changing the word for the same element costs a vanishing column fraction, and changing the marking works by the same substitutions.
Second, use a presentation of \(P\) on a finite symmetric generating set \(S\) of \(N\) and a free basis \(T\) of \(F\), with all the relations of \(N\) and just
\[
                  t s t^{-1}=\alpha_t(s)
                           \qquad(t\in T^{\pm1},\ s\in S).          \tag{3}
\]
On the right use fixed words in \(S\).
Indeed these relations allow moving the free letters to the right and then testing the two factors separately.
Thus it suffices to realize (3) and the relations of \(N\) up to vanishing column fractions.
Every fixed consequence follows by bi-invariance of the column distance.

### Putting the kernel labels in the base

First we may assume that for every \(s\in S\) every label of \(\rho_n(s)\) is in \(A\).
We explain the modification, since discarding all but one expanding component might lose the relations (3).

Pass to a subsequence on which the permutation lengths of all words converge.
As in [the expanding component argument](Yin_C_A0708_v1.md#retaining-an-expanding-component), let \(D\) be the image of \(P\) in the permutation ultraproduct.
It is sofic by [C658](Yin_C_A0658_v1.md#sofic-images-and-the-common-involution).
Enlarge the sites by the product with a sofic approximation of \(D\), retaining the labels independently of this extra site.
Then the permutation part is a sofic approximation of \(D\), and (1) still holds.
On \(S\) the permutations approximate the image of \(N\), a Kazhdan group.
The [same use of Kun's theorem](Yin_C_A0708_v1.md#retaining-an-expanding-component) edits these permutations on a vanishing fraction of columns to give invariant components with one common positive expansion bound.
This includes the finite image case and letters with repeated or trivial projections.
Keep all the labels and leave the free letters unchanged.
The edits preserve (1).

Apply [the choice of vertices, (4)](Yin_C_A0708_v1.md#a-field-of-vertices) on these components with the tree of the HNN presentation of \(G\), without inversions as in [C586](Yin_C_A0586_v1.md#the-subgroup-and-its-presentation).
We get a field \(v(x)\) on the whole finite set such that
\[
                        v(\sigma_s x)=c_s(x)v(x)
                    \quad(s\in S)\quad\text{off a vanishing fraction}.      \tag{4}
\]
Here and below we often suppress \(n\).
To justify passage from individual components, minimize the sum of the failure probabilities on each component, a minimum since the quantities are counts divided by component size.
If the weighted mean of these minima failed to tend to zero, some fixed positive lower bound would hold on components of total weight bounded away from zero along a subsequence.
From them select one component at each stage on which the errors on a growing list of \(N\)-relations tend to zero.
This is possible since every fixed error tends to zero in weighted mean.
The selected components contradict the field conclusion, which requires no survival condition on any word.

All vertices of this tree lie in one \(G\)-orbit with stabilizer \(A\) at the base vertex.
Change coordinates at each site by an element of \(G\) carrying that vertex to \(v(x)\).
Use this same diagonal change on **all** the letters, including \(T\).
In the convention of [the stabilizer calculation](Yin_C_A0708_v1.md#passing-to-coefficients-in-one-stabilizer) the new label from \(x\) to \(x'\) is the old label multiplied by the chosen element at \(x\) on the right and the inverse of the chosen element at \(x'\) on the left.
By (4) we may change the remaining exceptional labels for \(S\) to the identity.
This achieves the required assertion on \(S\), still respecting (1).

### Finding the part carried by the edges

Use \(\sigma_u,c_u\) for the permutation and labels of any word \(u\) after the preceding changes, so \(c_u(x)\in A\) for an \(S\)-word.
For \(t\in T^{\pm1}\) write \(q_t(x)=c_t(x)\).
For every fixed \(S\)-word \(u\), (3) gives
\[
 \begin{split}
       \sigma_t\sigma_u x&=\sigma_{\alpha_t(u)}\sigma_t x,\\
        q_t(\sigma_u x)c_u(x)&=c_{\alpha_t(u)}(\sigma_t x)q_t(x)
 \end{split}                                                         \tag{5}
\]
off a vanishing fraction, using chosen word expressions throughout.

Consider sequences of subsets \(Y\subseteq X_n\) accompanied by a choice of index \(i_x\) and element \(b_x\in A\) at each site of \(Y\).
We require, for every \(s\in S\), that for \(x\in Y\) and \(x'=\sigma_s x\),
\[
             x'\in Y,\qquad i_{x'}=i_x,\qquad
                  b_{x'}^{-1}c_s(x)b_x\in B_{i_x}                 \tag{6}
\]
apart from \(o(|X_n|)\) exceptions.
In particular each such \(Y\) is invariant under the permutations for \(N\) up to vanishing fractions, testing any fixed word.
This follows first on a generator by bijectivity and the first condition.
Equation (6) also holds for inverse letters by reversing the good arrows, and for fixed words by following their finitely many steps.
The following operations preserve (6).
One may intersect \(Y\) with any subset almost invariant under \(S\), retaining the choices.
One may take the union of two sets with choices, retaining the first choices on their overlap.
Indeed in the second operation the only additional errors come from edges entering or leaving the first set, again a vanishing fraction.

For each \(t\in T^{\pm1}\) set \(D_t=\{x:q_t(x)\notin A\}\).
We claim \(D_t\) admits choices satisfying (6).
The double coset \(A q_t(x) A\) is unchanged across each \(S\)-edge except at the exceptions to (5).
For a double coset outside \(A\) choose a representative \(r\).
There are \(v_r\in A\) and an index \(i(r)\) such that
\[
                  A\cap r^{-1} A r\ \subseteq\
                          v_r B_{i(r)} v_r^{-1}.                    \tag{7}
\]
Indeed an element of this intersection fixes the base vertex and the vertex represented by \(r^{-1}A\), which are distinct.
It fixes the first edge of the path between them.
The incident edge stabilizers at the base vertex are exactly the \(A\)-conjugates of the edge subgroups, by [the graph of groups action](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability).
The same inclusion follows from the first pinch required when reducing \(r a r^{-1}\) for \(a\in A\).

Write \(q_t(x)=l_x r k_x\) with \(l_x,k_x\in A\), consistently using the same representative on each double coset.
On a good edge \(x\to x'=\sigma_s x\) in \(D_t\), (5) gives
\[
         r k_{x'} c_s(x) k_x^{-1} r^{-1}
                  =l_{x'}^{-1}c_{\alpha_t(s)}(\sigma_t x)l_x\in A .
\]
Thus \(k_{x'} c_s(x) k_x^{-1}\) belongs to the left side of (7).
Use \(i_x=i(r)\), \(b_x=k_x^{-1}v_r\) in (6).
This proves the claim without any word length bound on \(r\).

We now choose \(Y\) of asymptotically largest relative size satisfying (6).
For clarity let \(e_n\) be the sum over \(s\in S\) of the numbers of failed tests in (6), divided by \(|X_n|\).
For each integer \(k\ge1\) take the maximum fraction \(m_n(k)\) of sites in a set with choices having \(e_n\le1/k\).
The maximum exists because the empty set is allowed and the possible fractions form a finite list.
Pass to a subsequence so that each \(m_n(k)\) converges, with limit \(m(k)\).
The numbers \(m(k)\) decrease to some \(m\).
Choose \(k(n)\to\infty\) sufficiently slowly that \(m_n(k(n))\to m\), and use maximizing sets and choices.
Every sequence satisfying (6) on this subsequence has upper limiting fraction at most \(m(k)\) for every \(k\), hence at most \(m\).
By the union property, every other such sequence is contained in the chosen \(Y\) up to \(o(|X_n|)\) points.
In particular
\[
                             |D_t\setminus Y|=o(|X_n|).            \tag{8}
\]

The chosen \(Y\) is also invariant under the free letters up to vanishing fractions.
Fix \(t\in T^{\pm1}\).
We have \(\sigma_t D_t=D_{t^{-1}}\) by the inverse rule for the labels.
On \(Y\setminus D_t\), transport the choices to the sites \(y=\sigma_t x\) by using \(i_x\) and \(q_t(x)b_x\).
These choices are in \(A\) there and satisfy (6) on the image set.
Indeed, for each generator \(s\in S\), use \(u\) representing \(\alpha_t^{-1}(s)\) in (5).
On all but \(o(|X_n|)\) sites under consideration, \(x'=\sigma_u x\) is still in \(Y\setminus D_t\), the types agree by (6) for the fixed word \(u\), and
\[
       (q_t(x') b_{x'})^{-1} c_s(y) (q_t(x)b_x)
                                =b_{x'}^{-1}c_u(x)b_x\in B_{i_x}.
\]
Here (5) uses the equality with the word \(s\) in \(N\), so the output site is \(y'=\sigma_s y=\sigma_t x'\).
It follows by maximality and (8) at the inverse letter that \(|\sigma_t Y\setminus Y|=o(|X_n|)\).
Bijectivity gives the analogous bound for the reverse difference.

### Two new coefficient systems

Both \(Y\) and its complement are thus almost invariant under the entire finite marking.
When using one of these sets for a new assignment, we may retain the original generator permutations on internal arrows, completing the partial bijections by arbitrary permutations of that set and using the identity action outside it.
Keep the prescribed new labels on internal arrows, using identity labels for completions and elsewhere.
These changes of boundary arrows affect only \(o(|X_n|)\) initial points in a fixed word test on the set, by a union bound along the word.
No lower bound on the size of the set is required, since the total number of columns stays \(|X_n|\).

On \(X_n\setminus Y\) we obtain assignments over \(A\), using the original labels wherever they belong to \(A\).
For \(S\) they always do and for \(T\) the exceptions are negligible by (8).
Every relation still has vanishing column length.
For \(w\) the length in this new assignment is the original contribution on the complement, divided by \(|X_n|\), up to a vanishing error.

On \(Y\) first make the simultaneous diagonal change by \(b_x\) in (6).
Now a good \(S\)-arrow within type \(i\) has label in \(B_i\).
Replace this label by its image under \(\lambda_i\).
For a \(t\)-arrow from type \(i\) to type \(k\) replace its new label \(q\) by \(f_{ki}(q)\).
Use these prescriptions for \(t\) in the positive basis only, with the inverse arrows then determined by inversion.
Arbitrary exceptions to the prescriptions for \(S\) are set to the identity.
On \(S\)-words the new label is the image of the conjugated label under the same \(\lambda_i\) along the whole word off the exceptional columns, so the relations of \(N\) pass to this assignment.

For \(t\) in the positive basis the second equality of (5), after changing coordinates, has the form
\[
                          q' b_i=b_k q,\qquad b_i\in B_i,\quad b_k\in B_k .
\]
Indeed each of the two \(S\)-paths is in its own type by (6), so the two \(t\)-arrows have the same pair of endpoint types.
By (2) we have
\(f_{ki}(q')\lambda_i(b_i)=\lambda_k(b_k)f_{ki}(q)\).
The underlying permutations still satisfy the first equality of (5) away from negligible exceptions.
Thus the positive basis instances of (3) also pass, which suffice since the \(\alpha_t\) are automorphisms.
Equivalently the functions on reversed arrows are \(q\mapsto f_{ki}(q^{-1})^{-1}\) with the two types exchanged.
This proves convergence of all the relations over the sofic coefficient groups \(L\).

The length at \(w\) in the assignment on \(Y\) is its original contribution there up to a vanishing error, since \(w\) is an \(S\)-word and each \(\lambda_i\) is injective.
This contribution must vanish.
Otherwise use a subsequence and [the length approximation with sofic coefficients](Yin_C_A0708_v1.md#passing-to-coefficients-in-one-stabilizer) to obtain a sofic image of \(P\) detecting \(w\).
That approximation of monomial lengths uses no property (T).
Consequently (1) holds over \(A\) by the complement calculation.
This proves the transfer.

## Implementing the double cosets

For embeddings \(\lambda_i:B_i\to L\), condition (2) holds if for each \(B_k,B_i\) and a representative \(r\) of each double coset \(B_k r B_i\) there is an \(l_r\in L\) such that
\[
             l_r\lambda_i(b)l_r^{-1}=\lambda_k(r b r^{-1})
                         \quad(b\in B_i\cap r^{-1}B_k r).            \tag{9}
\]
Indeed set \(f_{ki}(b_k r b_i)=\lambda_k(b_k) l_r \lambda_i(b_i)\).
For two expressions of the same element the ratio \(b_i (b_i')^{-1}\) on the right belongs to the indicated intersection and conjugates by \(r\) to \(b_k^{-1}b_k'\).
Thus (9) makes the definition independent of the expression and gives (2).

### Amenable edges

If all \(B_i\) are amenable, take the base \(\prod_i B_i\) and embed each group as its own factor, denoting the embedding by \(\lambda_i\).
For each pair \(k,i\) and representative \(r\) adjoin a separate HNN letter \(l_r\) implementing the isomorphism (9) of subgroups of this base.
The copies of the \(B_i\) stay embedded by HNN normal form.
The resulting group \(L\) is sofic.
Indeed the initial product is countable amenable, the identified subgroups are amenable, and one can use [the HNN argument of C697](Yin_C_A0697_v1.md#restoring-the-dyadic-columns-and-the-extra-loops) successively.
For the countable list of letters use the increasing union, since every finite list is contained in one stage.
This proves the claim without any control on the double coset representatives in the word metric.

Consequently in C697 we can remove all auxiliary loops \(s_y\) when testing (1) at \(w\in S(P)\).
Their subgroups are quotients of [the solvable groups in C697, (5)](Yin_C_A0697_v1.md#the-loops), still embedded in the vertex after imposing the central relation, with the same subgroup on both ends.
Present \(Q(e)\) by first adjoining all original loops and then the auxiliary ones, which is the same presentation.
This is exactly the HNN situation of the transfer.
There are no auxiliary loops to remove in C696.

### The two-direction group

Use \(R=\mathbb Z[1/2]\), and use \(j_*\) for the module generator at the star of the target.
Let \(D_0\) be the free \(R\)-module on \(j_*\) and all the label vectors \(g a_\alpha\) in [C696, (3)](Yin_C_A0696_v1.md#the-central-line-at-the-vertex-and-at-the-edges).
Use the same notation on the sites in C697.
Put \(a=\sum_\alpha a_\alpha\) and
\[
                   D=\mathbb Q\otimes_{\mathbb Z}D_0,\qquad
                   E=\mathbb Q j_*+\mathbb Q a .
\]
The two vectors in \(E\) are independent since the label list is nonempty.

For a rational vector space \(Z\) containing \(j_*\) put
\[
 \begin{split}
       M_*(Z)&=(Z^3\oplus Z)/\{(0,2n j_*):n\in\mathbb Z\},\\
       T_*&=(\mathbb Q^3\rtimes\mathrm{SL}_3(\mathbb Z))
                                            \rtimes\langle t\rangle,\\
       L(Z)&=M_*(Z)\rtimes\big(T_*\times\mathrm{GL}(Z;j_*)\big).
 \end{split}                                                         \tag{10}
\]
Here \(t\) has infinite order, halves the column in \(\mathbb Q^3\) and fixes the linear matrices.
The action of the pair \((v,\ell)\) on a site row \(u\) and last entry \(c\) is
\[
                         (u,c)\longmapsto
                       (u\ell^{-1},c-u\ell^{-1}v).
\]
The generator \(t\) doubles the row and fixes \(c\), and \(\mathrm{GL}(Z;j_*)\) is the group of rational linear automorphisms fixing \(j_*\), acting on all four module entries.
These actions commute between the two indicated factors.
They preserve the identified subgroup and give (10) by [the same action verification as in C697, (2)–(4)](Yin_C_A0697_v1.md#the-vertex).

The group \(L(E)\) is sofic.
First omit \(t\) and \(\mathrm{GL}(E;j_*)\).
On the basis \(j_*,a\) exhaust the remaining group by rows and columns in \((n!)^{-1}\mathbb Z\) and last coordinates in \((n!)^{-2}\mathbb Z\) with the indicated quotient on the \(j_*\)-coordinate, keeping the whole linear group.
Multiplying row and column by \(n!\) and the last entries by \((n!)^2\) is compatible with the pairing.
The resulting integral coordinates have just one last entry reduced modulo \(2(n!)^2\).
Ordinary reduction of all the others, including the linear matrices, modulo arbitrarily large multiples of \(2(n!)^2\) gives separating finite images.
This proves residual finiteness at each stage and soficity of the union.
Restore \(t\) by [the infinite cyclic extension argument of C555](Yin_C_A0555_v1.md#two-generators-suffice).
Finally, \(\mathrm{GL}(E;j_*)\) acts by
\[
                     a\longmapsto \lambda a+\mu j_*,
                          \qquad \lambda\in\mathbb Q^\times,\quad
                                    \mu\in\mathbb Q .
\]
This group has normal additive subgroup \(\mathbb Q\) with quotient the abelian group \(\mathbb Q^\times\).
One can therefore restore it by two extensions with abelian quotients.
For clarity, soficity passes through an abelian quotient by exhausting that quotient by finitely generated subgroups, filtering each by cyclic factors and using the finite and infinite cyclic cases of C555 on the successive preimages.
Every finite test lies in one of these preimages.
This proves soficity of \(L(E)\).

### The single remaining shear at the star

Write \(G\) for the group \(Q(e)\) of C696 or the group left in C697 after removing the auxiliary loops.
Use the vertex module coordinates of C697.
For C696 with its original three-coordinate law, a triple \((u,v,z)\) has additive row and last entries \((u,z-uv)\) followed by the column \(v\).
Changing to these entries gives the same formula as in (10), restricted to integral columns.
For both presentations let \(B\) be the incident group of \(b_{j_*}\), with its central quotient already taken.
In [C696, (4)](Yin_C_A0696_v1.md#the-central-line-at-the-vertex-and-at-the-edges) its module is \(Ra+Rj_*\).
It uses the corresponding additive entries and the column and linear groups, also \(t\) in C697.
In C697 these labels are on a clique.
Using the same coordinates defines an embedding \(\lambda_B:B\to L(E)\), with trivial \(\mathrm{GL}(E;j_*)\)-entry.
No relation other than the prescribed integral multiples of \(2j_*\) in the last slot is lost.

We first construct a homomorphism
\[
                                  G\longrightarrow L(D).            \tag{11}
\]
Use the additive coordinates on all sites, mapping a graph product in C697 by the sum of the contributions from its syllables.
This is a homomorphism on the graph part since the target is abelian.
It is the original additive embedding on every clique after the indicated central relation.
Use the stated actions of the columns, linear matrices and \(t\) when present.
Map \(\Lambda\) to its permutations of the labels in \(\mathrm{GL}(D;j_*)\).
For each original loop, its prescribed action on its edge module extends to an automorphism of \(D\) fixing \(j_*\).
Indeed it is invertible on the rational span of that module by the explicit linear formulas in C696.
Take the identity on a complement and use the resulting element of \(\mathrm{GL}(D;j_*)\).
It fixes the other acting entries of the edge as required.
This verifies every relation of (11).
The restriction to \(B\) is exactly its named coordinates, now in \(L(D)\).
No injectivity on \(G\) is needed.

For \(r\in G\) write its image as \((u_r,t_r,\beta_r)\) according to (10).
There exists a rational projection \(p:D\to E\) fixing \(E\) such that
\[
                     \gamma=p\beta_r|_E\in\mathrm{GL}(E;j_*).
\]
Indeed \(\beta_r(a)\) is independent of \(j_*\).
If it belongs to \(E\) any such projection works, and otherwise prescribe \(p\beta_r(a)=a\) and extend linearly.
Apply \(p\) on the four slots also as a map \(M_*(D)\to M_*(E)\).
It fixes the subgroup used for the central relation and commutes with the \(T_*\)-action.
Set
\[
                           l_r=(p u_r,t_r,\gamma)\in L(E).
\]
For \(b\in B\) such that \(b'=r b r^{-1}\in B\), write the two images under (11) as \((v,h,1),(v',h',1)\).
Here \(v,v'\) use only \(E\).
Conjugation in the semidirect product gives
\[
                  h'=t_r h t_r^{-1},\qquad
                  v'=t_r\beta_r(v)+(1-h')u_r .
\]
Projecting the second equality by \(p\) gives exactly the conjugation by \(l_r\) in \(L(E)\).
Thus (9) holds for the single subgroup \(B\).
The freedom to choose \(p\) separately for each \(r\) is permitted because (2) uses only double cosets and (3) imposes no relations among the free basis letters.
In particular the argument has not replaced (11) by a homomorphism \(G\to L(E)\) using a fixed projection.

By the HNN transfer we may remove the loop \(b_{j_*}\) as well.
At every reduction, if both C696 and C697 types occur, first pass to a subsequence of one fixed type.

## The base after removing the loops

Let \(A\) now denote the group with the original vertex and all the original loops except \(b_{j_*}\), and no auxiliary loops.
It is an embedded subgroup of \(Q(e)\) by HNN normal form.
The restrictions of two maps give an embedding in a sofic group, as follows.

* First use the quotient of \(Q(e)\) by the full last star line \(C=Z(Rj_*)/Z(2\mathbb Zj_*)\).
  It is residually finite by [C696](Yin_C_A0696_v1.md#two-residually-finite-groups) or [C697](Yin_C_A0697_v1.md#compatibility-on-every-loop).
  The kernel on \(A\) is exactly \(C\).
* On the vertex retain the star coordinates and the \(T_*\)-entries of (10), discarding all the other sites and \(\Lambda\).
  This takes values in \(L(E)\).
  Send every remaining loop in \(A\) to the identity.
  For \(b_z\) with \(z\ne j_*\), the residual vector \(z\) has zero star component.
  Thus sending \(a\) to \(a+z\) preserves the retained entries.
  The \(d_{z,\alpha}\) change a nonstar basis entry and fix the star, so also preserve the retained entries.
  All these loops preserve the \(T_*\)-entries.
  This proves the asserted map on \(A\), which is injective on \(C\).

The product is injective and both factors are sofic.
Hence \(A\) is sofic at every unflagged index.
A sequence with (1) over coefficients in \(\mathcal L\) can first be restricted to a subsequence of sofic groups or to one of the two indicated types of coloring groups.
In every case the preceding reductions of (1) would yield a sofic image detecting \(w\), a contradiction.
This proves part 1.

## Normalizers and approximations of the coefficients

This part uses [the normal subgroup argument of C708](Yin_C_A0708_v1.md#reduction-for-a-normal-subgroup), with the finitely presented group \(\Delta\) in the role of \(A\) there.
We will need neither expansion nor property (T) in this step.
In particular the argument here also strengthens the closure assertion of C708 itself, by taking the initial class \(\mathcal L\) in this step to consist instead of the groups acting without inversions on trees with sofic vertex stabilizers.

### A finite table condition

Fix the class \(\mathcal L\) and \(\Delta\).
For a group \(C\) and a nontrivial normal subgroup \(J\) that is an image of \(\Delta\), consider the following condition.
For every finite \(T\subseteq C\) containing the identity and every \(\varepsilon>0\), there exist \(L\in\mathcal L\), a nonempty finite \(Z\), and a function \(\psi:T\to M(Z,L)\) with
\[
  \begin{aligned}
   &\psi(1)=I,\qquad
      d_Z(\psi(a)\psi(b),\psi(ab))<\varepsilon
                       &&(a,b,ab\in T),\\
   &\Pr_{z\in Z}\big[\psi(b)\text{ agrees with }I
             \text{ at column }z\text{ for every }b\in B\big]
                          <\varepsilon
                       &&(B\subseteq J\cap T,\ \langle B\rangle=J).
  \end{aligned}                                                     \tag{12}
\]
Every generating subset inside the chosen table is tested, of which there are only finitely many.
Say a group \(G\) satisfies the condition on normalizers if (12) holds for each pair \((N_G(J),J)\) with \(J\le G\) a nontrivial image of \(\Delta\).

We record two facts for a finitely generated \(C\).

* If (12) holds for \((C,J)\), some member of \(J\) survives in (1) for the group \(C\) with coefficients in \(\mathcal L\).
  Indeed, fix a finite generating set \(B\) for \(J\) and a finite marking of \(C\) including \(B\).
  Exhaust \(C\) by finite tables containing this marking and take precisions tending to zero.
  Each fixed product of the marked elements is approximated with vanishing column error by successive applications of the first line of (12), also using the products with inverses that give the identity.
  Thus all the relations converge.
  The sum of the lengths of the members of \(B\) is at least \(1-o(1)\), so one survives along a subsequence.
* Conversely, if some member of \(J\) survives with coefficients satisfying the condition on normalizers, then (12) holds for \((C,J)\).

The second assertion is the key to allowing successive applications of the approximation rule.
It gives (12) over the **initial** \(\mathcal L\) even though each coefficient group in the hypothesis need satisfy (12) only on normalizers.

### Restricting to one conjugacy class

To prove the second assertion, let \(w_1,\ldots,w_k\) be words for the images of the generators of a finite presentation of \(\Delta\) mapping onto \(J\).
Take assignments on a fixed finite marking of \(C\) with coefficients \(G_n\) as in the hypothesis.
If the permutation length of some \(w_i\) stays bounded below on a subsequence, the image of \(C\) in the permutation ultraproduct is sofic by [C658](Yin_C_A0658_v1.md#sofic-images-and-the-common-involution) and the image of \(J\) is nontrivial.
Use this homomorphism in (12), taking that sofic group as \(L\) with one site.
So we may assume that all \(w_i\) have vanishing permutation lengths.

Apply [the calculation of C708, (8)](Yin_C_A0708_v1.md#one-conjugacy-class-on-a-component) before the appeal to expansion there.
At sites fixed by all the \(w_i\) their labels generate subgroups \(J_x\) of \(G_n\), and elsewhere set \(J_x=1\).
Off a vanishing fraction these are images of \(\Delta\), since its presentation has finitely many relations and all the products at such fixed sites use just the labels there.
The fraction with nontrivial \(J_x\) stays bounded below because of survival of a member of \(J\), a fixed word in the \(w_i\).
For each generator \(s\) of \(C\), with permutation \(\sigma_s\) and label \(c_s(x)\), we have
\[
                  J_{\sigma_s x}=c_s(x)J_x c_s(x)^{-1}
                  \quad\text{off a vanishing fraction}.              \tag{13}
\]
As in (8) there, express each of the conjugates of the \(w_i\) by \(s\) and by \(s^{-1}\) as words in the \(w_i\), and use both lists of equalities.
They give the two inclusions in (13) wherever the tests hold and both endpoints are fixed by all the \(w_i\).

Color a site by the conjugacy class of \(J_x\), using one extra color for the exceptional sites or the trivial subgroup.
Here the exceptional sites can include all failures of the fixed-site tests and the presentation of \(\Delta\).
The sum of the outgoing boundary counts of all colors over the marking is \(o(|X_n|)\) by (13).
Also, on a sufficiently slowly increasing exhaustion by finite lists of relations of \(C\), the sum of all the failure counts, including the failures of (13), is \(o(|X_n|)\).
Select a nontrivial color with the sum of both counts on this color divided by its own size tending to zero, possible by averaging over the nontrivial colors.
This replaces the choice of a predominant color by expansion in C708.

On this one color retain all internal arrows of each generator, completing by arbitrary permutations with identity labels on the added arrows.
For any fixed word the exceptional fraction caused by the completion tends to zero relative to the selected color.
Indeed each first exit uses an outgoing boundary edge at a prescribed step of the word, and the preceding permutation is injective.
For inverse edges the incoming and outgoing counts agree by bijectivity.
Thus relations still converge, and the \(w_i\) have fixed sites with their original labels on all but a vanishing fraction of the restricted sites.

Choose one subgroup \(J_n\) in the selected class and choose diagonal coordinates identifying each \(J_x\) on this color with \(J_n\).
By (13) the new generator labels belong to \(N_{G_n}(J_n)\) except on a vanishing fraction of columns.
Replace exceptional generator labels by identities.
On the restricted sets we have obtained assignments over \(N_{G_n}(J_n)\) with all relations converging, such that at a fraction tending to one of the sites all \(w_i\) fix the site and their labels generate precisely \(J_n\).

### Substitution at a chosen precision

Fix the finite table \(T\) in (12) for \((C,J)\).
Use representatives by words in the marking for its elements, with the empty word for \(1\), and denote their monomials in the last assignments by \(V_a\), \(a\in T\).
Their errors in the first line of (12) tend to zero.
For each \(B\subseteq J\cap T\) generating \(J\), express all elements of \(B\) and all the \(w_i\) by each other in \(C\).
At a fraction tending to one of the sites, simultaneously for these finitely many expressions, each \(V_b\) for \(b\in B\) fixes the site and their labels generate exactly \(J_n\).
Indeed the expressions in the \(w_i\) give fixed sites and containment, and the reverse expressions give generation.
Choose one index large enough that all table errors and all exceptional fractions here are below \(\varepsilon/3\).

Form a finite table inside \(N_{G_n}(J_n)\) containing the identity, all labels of the \(V_a\), and all products of two such labels.
Use (12) on this pair with \(J_n\) and precision \(\varepsilon/3\).
Replace every label by its new monomial and use [substitution of monomials, C708, (1)](Yin_C_A0708_v1.md#column-distance).
On every outer column where the original product test held, the new discrepancy on its inner columns has fraction below \(\varepsilon/3\).
For each generating \(B\) and every good fixed outer site the corresponding labels generate \(J_n\), so the second line of (12) applies to that very subset of the inner table.
Thus the fraction of failures on its inner sites is also below \(\varepsilon/3\).
Averaging proves both lines of (12) for \((C,J)\).
No bound on the lengths of expressions between different generating sets of \(J_n\) is needed, since the finite inner table is chosen **after** the outer assignments and all its generating subsets are tested.

### Verification of the rules

Any \(G\in\mathcal L\) satisfies the normalizer condition by inclusion and one site.
The same is true with the indicated sofic images of the normalizers.
The exact group constructions in [C708](Yin_C_A0708_v1.md#verification-under-the-operations) still work.
For clarity we give the substitution check.
In each case, for a given nontrivial image \(J\) of \(\Delta\), the exact construction either directly gives a sofic image detecting \(J\), or gives a homomorphism
\[
               N_G(J)\longrightarrow M(Y,N_H(J'))
\]
for a group \(H\) already satisfying the condition and a nontrivial image \(J'\le H\) of \(\Delta\).
Here \(Y\) is nonempty finite and every element of \(J\) is diagonal, with entries ranging over all of \(J'\) in each column as the element varies.

* For a subgroup use inclusion into the ambient group, and for a direct product project to a coordinate with nontrivial image of \(J\).
  For an extension whose kernel receives only trivial maps from \(\Delta\), use projection to the quotient.
  These use a single site.
* For a finite index subgroup \(H\le G\), use the action on \(G/H\) if \(J\) has nontrivial permutation image.
  Otherwise \(J\le H\), and the action of \(N_G(J)\) on its cosets of \(N_H(J)\) with the representative labels in C708 gives the required map with \(J'=J\).
  Conjugating \(J\) by each representative preserves it.
* For a restricted permutational wreath product use projection if \(J\) has nontrivial projection.
  Otherwise use the finite union of the supports of a generating list for \(J\) in the base.
  It is invariant under the projected normalizer.
  On any orbit there the evaluations of \(J\) are nontrivial mutually conjugate subgroups in the lamp group \(H\).
  The coordinate changes in C708 identify them with one \(J'\), giving the displayed homomorphism.

For a prescribed table of \(N_G(J)\), take in \(N_H(J')\) all the labels and their pairwise products.
Apply (12) there and substitute just as above.
The labels of any generating subset of \(J\) in each column generate \(J'\), proving the second line of (12) after substitution.
This checks the exact operations with approximate maps on the final normalizers.

For the approximation rule let \(G\) satisfy its hypothesis, take \(J\) as above, and fix \(T\subseteq N_G(J)\) for (12).
The subgroup \(C=\langle T,J\rangle\le N_G(J)\) is finitely generated, since \(\Delta\) is.
Some member of \(J\) survives in (1) for this \(C\) with coefficients satisfying the condition on normalizers.
By the second fact just proved we obtain (12) for \((C,J)\), which gives the required map on \(T\).
In particular general approximations suffice by [the representative calculation of C708](Yin_C_A0708_v1.md#application-to-the-dyadic-block-group), and local embeddings by using one column and exhausting the finite tables.
This proves closure under all the stated operations, with (12) relative to the same \(\mathcal L\) throughout.

Finally if the word in part 2 survives, apply the second fact to \((P,U)\).
Then the first fact supplies survival of some member of \(U\) with coefficients in \(\mathcal L\), contradicting part 1.
The element that survives need not have been the original word, which is why we use \(U\subseteq S(P)\).
For a central involution the subgroup has just one nonidentity element and there is no such change.

## The prescribed dyadic group

For [C467](Yin_C_A0467_v1.md#the-group) take \(N=\Gamma\) there, which is finitely generated with property (T), and take its indicated action of the two free generators.
The central involution belongs to \(S(P)\) by [C659](Yin_C_A0659_v1.md#a-concrete-starting-group).
Hence part 2 applies.
The groups \(H\) of C700 have free finite residual and its \(K,W(K),B\) are torsion-free, so all are covered by part 2 as in [the case of a Kazhdan source](Yin_C_A0708_v1.md#application-to-the-dyadic-block-group).
The general approximation convention would require length tending to one on the involution, by [the representative calculation of C458](Yin_C_A0458_v1.md#general-approximations).
The finite tolerance assertion follows because otherwise one could exhaust the relations by finite lists and let their errors tend to zero while keeping a fixed positive length at the involution.

The proof uses the kernel field and expansion arguments of the preceding construction independently of its conclusion about the block group.
The external inputs have the scopes of the indicated upstream proofs.
The reduction to a double coset uses freeness of the quotient, and the compression of the label space uses the single additional direction in the domain of \(b_{j_*}\).
It gives no general obstruction for coefficients having the determinant bound without these extra structural assumptions.

## Current assessment

[Selected decision](#decision-reviewed-free-extensions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:03 |
| status | open |
| reason | Use a free quotient of the source to replace labels on a double coset by maps equivariant on both sides. Check the branch through the two-direction groups, the approximate normalizers and the simultaneous obstruction at the prescribed central involution. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes of coefficient groups, survival and the uniform finite tolerance consequence. |
| argument | [HNN transfer](#an-hnn-extension-as-coefficient-group) | Property (T) on the normal subgroup, vertex choices on components, location of the edges and substitution for the two coefficient systems. |
| argument | [Double cosets](#implementing-the-double-cosets) | Two equivariances, amenable loop subgroups, module maps and the single remaining shear. |
| argument | [Base](#the-base-after-removing-the-loops) | The surviving coefficient groups after substitution and reduction to soficity. |
| argument | [Normalizers](#normalizers-and-approximations-of-the-coefficients) | Test (12) with one conjugacy class, substitutions, closure and the impossibility in part 2. |
| argument | [Dyadic group](#the-prescribed-dyadic-group) | The group of C467 and all the indicated comparison groups. |
| dependency | [C708](Yin_C_A0708_v1.md#column-distance) | Metric model, expansion, fixed vertices on components, normal subgroup tests and the normalizer operations. |
| dependency | [C696](Yin_C_A0696_v1.md#the-central-line-at-the-vertex-and-at-the-edges) | The module and edge formulas and the [residual finiteness argument](Yin_C_A0696_v1.md#two-residually-finite-groups). |
| dependency | [C697](Yin_C_A0697_v1.md#statement) | The vertex, loop groups, restoration of columns and the compatibility equations on the finite presentation. |
| dependency | [C467](Yin_C_A0467_v1.md#the-group) | The dyadic semidirect product, property (T) and free group path argument. |
| dependency | [C659](Yin_C_A0659_v1.md#a-concrete-starting-group) | The central involution killed by every sofic image. |
| dependency | [C458](Yin_C_A0458_v1.md#general-approximations) | Representative form of general approximations. |
| dependency | [C700](Yin_C_A0700_v1.md#the-diagonal-choice) | Applications to the free finite residual and torsion-free family. |
| dependency | [C658](Yin_C_A0658_v1.md#sofic-images-and-the-common-involution) | Passage to a sofic target with varying coefficients. |
| dependency | [C586](Yin_C_A0586_v1.md#the-subgroup-and-its-presentation) | The structure of the subgroup and its presentation. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | HNN normal form and the tree. |
| dependency | [C555](Yin_C_A0555_v1.md#two-generators-suffice) | The free group embedding used for the base. |

### Decision reviewed-free-extensions

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:15 |
| status | proved |
| reason | The coefficient substitution uses equivariance on each double coset, with no relation between the free letters to restore. The normalizer criterion works through all the stated operations. The C555 input is its cyclic and finite extension argument. C586 only points to the tree action, correcting the earlier descriptions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes of coefficient groups, survival and the uniform finite tolerance consequence. |
| argument | [HNN transfer](#an-hnn-extension-as-coefficient-group) | Property (T) on the normal subgroup, vertex choices on components, location of the edges and substitution for the two coefficient systems. |
| argument | [Double cosets](#implementing-the-double-cosets) | Two equivariances, amenable loop subgroups, module maps and the single remaining shear. |
| argument | [Base](#the-base-after-removing-the-loops) | The surviving coefficient groups after substitution and reduction to soficity. |
| argument | [Normalizers](#normalizers-and-approximations-of-the-coefficients) | Test (12) with one conjugacy class, substitutions, closure and the impossibility in part 2. |
| argument | [Dyadic group](#the-prescribed-dyadic-group) | The group of C467 and all the indicated comparison groups. |
| dependency | [C708](Yin_C_A0708_v1.md#column-distance) | Metric model, expansion, fixed vertices on components, normal subgroup tests and the normalizer operations. |
| dependency | [C696](Yin_C_A0696_v1.md#the-central-line-at-the-vertex-and-at-the-edges) | The module and edge formulas and the [residual finiteness argument](Yin_C_A0696_v1.md#two-residually-finite-groups). |
| dependency | [C697](Yin_C_A0697_v1.md#statement) | The vertex, loop groups, restoration of columns and the compatibility equations on the finite presentation. |
| dependency | [C467](Yin_C_A0467_v1.md#the-group) | The dyadic semidirect product, property (T) and free group path argument. |
| dependency | [C659](Yin_C_A0659_v1.md#a-concrete-starting-group) | The central involution killed by every sofic image. |
| dependency | [C458](Yin_C_A0458_v1.md#general-approximations) | Representative form of general approximations. |
| dependency | [C700](Yin_C_A0700_v1.md#the-diagonal-choice) | Applications to the free finite residual and torsion-free family. |
| dependency | [C658](Yin_C_A0658_v1.md#sofic-images-and-the-common-involution) | Passage to a sofic target with varying coefficients. |
| support | [C586](Yin_C_A0586_v1.md#the-subgroup-and-its-presentation) | The action without inversions, through C377 v5. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | HNN normal form and the tree. |
| dependency | [C555](Yin_C_A0555_v1.md#two-generators-suffice) | Infinite cyclic extensions by shifts and the [finite extension argument](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups). |
| support | [Diekert and Weiß](../literature/pdf/DW13--arxiv-v3.pdf#page=23) | Tree and edge stabilizers at the base vertex. |
| support | [Elek and Szabó](../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1 on amenable amalgamation as used in the coefficient constructions. |
| review | [R670](../audits/reviews/Yin_R_A0670_v1.md#finding) | Both conclusions including the application to the central involution, finite tolerances and the precise inputs. |
