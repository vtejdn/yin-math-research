---
author: Yin
---

# Integral matrix ranks after adjoining roots along abelian subgroups

## Statement

Let \(A\) be a finitely generated torsion-free sofic group with complex strong Atiyah.
Let \(H\le A\) be a finitely generated abelian subgroup which is separable in \(A\).
Thus for every \(a\in A\setminus H\) some finite quotient \(q\) of \(A\) satisfies \(q(a)\notin q(H)\).
Let \(B\) be a torsion-free abelian group containing an identified copy of \(H\).

First suppose \(B\) is finitely generated.
Let \(B_0\) be the inverse image of the torsion subgroup of \(B/H\) and put \(d=[B_0:H]\).
Assume that for some finite quotient \(q_*\) of \(A\),
\[
                  H\cap\ker q_*\ \subseteq\ H^{d!},
       \qquad H^n:=\{h^n:h\in H\}.                         \tag{1}
\]
For \(d=1\) this condition is automatic.
Then
\[
                             G=A*_H B                     \tag{2}
\]
is torsion-free and sofic and satisfies complex strong Atiyah.
The two vertices are separable in \(G\), and every finite quotient of \(A\) is induced on \(A\) by a finite quotient of \(G\), allowing a larger finite codomain.
In particular one can adjoin finitely many such abelian groups along subgroups of the original \(A\), testing each hypothesis in \(A\).
The incident subgroups may overlap or coincide.

If every \(H^n\) is separable in \(A\), the rank, torsion and soficity conclusions in (2) hold for **any** torsion-free abelian \(B\) containing \(H\).
Here soficity for an arbitrary group means soficity of each finitely generated subgroup.
The same three conclusions hold for arbitrarily many such adjunctions at the original \(A\) with the indicated hypothesis on each subgroup.

For example, at
\[
 V=\ker(\mathrm{SL}_3(\mathbb Z)\to\mathrm{SL}_3(\mathbb F_3)),
 \qquad b=I+3E_{12},\quad c=I+3E_{13},
\]
one may take \(A=V\) and \(H=\langle b\rangle\) or \(\langle b,c\rangle\).
In particular all groups \(\langle V,t\mid t^m=b\rangle\), \(m\ge1\), are covered, including \(3\mid m\).
One can also enlarge the indicated rank-two lattice to its entire rational span \(\mathbb Q^2\) by amalgamation.

The assertion on ranks uses every finite matrix over the complex group ring, in the left regular representation, with unnormalized matrix trace.
The group algebras are domains.
For every finitely generated group covered here the local condition of [A0003](../tasks/Yin_T_A0003_v3.md#contract) can be deleted.
This result has no assumption of a simultaneous embedding of the two vertices into one group with integral ranks agreeing on \(H\).

## Argument

### Passing to copies of the original vertex

First let \(B=B_0\), so \(D=B/H\) is finite of order \(d\).
In the map \(G\to D\) kill \(A\) and take the quotient on \(B\).
Let \(K\) be its kernel.
Choose representatives \(b_s\in B\) of \(s\in D\), with \(b_1=1\).
Then
\[
                      K=*_{H,\,s\in D} b_s A b_s^{-1}.       \tag{3}
\]
Indeed, moving the \(B\)-letters to the right in a word gives conjugates of elements of \(A\) by partial products in \(B\) and a final \(B\)-letter which lies in \(H\) for a kernel word.
Writing a partial product as \(b_s h\) absorbs \(h\) in \(A\).
All the copies agree on \(H\) since \(B\) centralizes it.
In a reduced word on the right of (3), consecutive different copies give intervening \(b_s^{-1}b_r\notin H\), while the interior \(A\)-letters lie outside \(H\).
The first and last \(B\)-letters may disappear, leaving a nonempty reduced word whenever some \(A\)-letter is outside \(H\).
Words in \(H\) already inject.
This proves (3) by the [amalgam normal form](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability).

Every finite amalgam of copies of \(K\) over \(H\) is accordingly a finite amalgam of copies of \(A\) over the same \(H\).
The fold to \(A\) and the trivial auxiliary group meet the hypotheses of [C377 v8](Yin_C_A0377_v8.md#decision-reviewed-sofic-ambient) on a tree of these copies.
Thus \(K\) and all these larger groups are torsion-free and sofic with integral ranks.
The group \(G\) is torsion-free by the tree action since its vertices are torsion-free, and it is sofic by the [finite-extension model](Yin_C_A0377_v8.md#graph-ranks-and-soficity).

For a group \(J\), put \(U(J)=L^0(\mathcal N(J))\) and write \(\mathcal D(J)\) for the division closure of \(\mathbb CJ\) in \(U(J)\).
We always use the [canonical subgroup inclusions](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
In particular \(\mathcal D(K)\) and the corresponding closures of the larger amalgams are division rings by the [torsion-free criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface).

### The edge projection in a larger kernel group

For a group-ring matrix over \(G\) with \(N\) inputs let \(p\) denote its kernel projection.
Under the [finite-index representation](Yin_C_A0382_v2.md#finite-index-descent-does-not-require-normality) over \(K\), the original matrix becomes a group-ring matrix over \(K\).
Its kernel projection therefore has entries in \(\mathcal D(K)\).
Indeed matrices over a division ring have inner inverses, and a matrix ring with proper involution over this regular ring contains its support projections and relative inverses, agreeing with the affiliated ones by uniqueness.
This uses the [matrix regularity and proper involution facts](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
The diagonal block at the identity coset is \(E_K(p)\), where \(E_J\) denotes entrywise canonical trace-preserving expectation onto \(J\).
This follows first on group elements by compression to \(\ell^2(K)\) and then by normality.
Thus \(u=s(E_K(p))\) belongs to \(M_N(\mathcal D(K))\).

The edge support for \(p\) is
\[
                 Q=s(E_H(p))=s(E_H(u)).                     \tag{4}
\]
For a bounded positive operator the support of its expectation is the least projection in the target dominating its support, by faithful compression with the complementary projection.
Apply this twice using \(H\le K\).

Let \(J\) be the amalgam of \(2(N+1)\) copies of \(K\) over \(H\), using the original \(K\) first.
Then
\[
                  Q\in M_N(\mathcal D(J)\cap U(H)).          \tag{5}
\]
Indeed, take the joins of successive copies of \(u\) in this matrix ring over \(\mathcal D(J)\), formed by taking the range of their concatenation.
Each strict increase costs at least one unit of trace.
For some \(1\le j\le N+1\) the next copy adds nothing.
Permutations fixing the first \(j\) copies show that their join dominates every copy.
The join is invariant under every permutation and is therefore also the join from a disjoint list of \(j\) copies.
The two subgroups generated by the disjoint lists intersect exactly in \(H\) by normal form.
Fourier support puts the join over \(H\), so it equals (4) by minimality.
This is the [finite join argument of v7](Yin_C_A0377_v7.md#recovering-the-support-of-an-edge-expectation-in-a-larger-graph), now used only on copies of \(K\).
In particular we have not assumed integral rank over \(G\).

### An abelian extension of the coefficient field

Write \(E=\mathcal D(J)\cap U(H)\).
It is a commutative field, since both rings contain the inverse of each nonzero element of the intersection.
For \(U(H)\) this follows by reflection of affiliated invertibility.
The fold \(J\to A\) restricts to the given inclusion on \(H\).
Compose it with \(q_*\), put \(J_0\) equal to the kernel and \(H_0=J_0\cap H\).
We have
\[
             E=\bigoplus_{h\in H/H_0}h E_0,\qquad
             E_0=\mathcal D(J_0)\cap U(H_0),                \tag{6}
\]
using one representative of each coset.
In fact the first column of the coset matrix of \(x\in E\) has entries in \(\mathcal D(J_0)\) by finite-index restriction.
Decomposing it first over \(H_0\) inside \(H\) gives the same column, extended by zeros, with entries in \(U(H_0)\).
This is the [coset component calculation](Yin_C_A0382_v8.md#coset-components-of-affiliated-operators), valid also for unbounded elements.
The reverse inclusion follows from the actual subgroup inclusions.
Consequently any character of \(H\) trivial on \(H_0\) preserves \(E\) under multiplication of the group elements by their character values.
Such a character acts by a trace-preserving automorphism of the von Neumann algebra, implemented by the diagonal character unitary, and extends to \(U(H)\).

Now work inside \(U(B)\), using only the actual coefficients in \(U(H)\), and put
\[
                           L=\bigoplus_{s\in D} b_s E.       \tag{7}
\]
This is a commutative \(d\)-dimensional algebra over \(E\).
Products of representatives differ from the representative of the product by an element of \(H\), and the direct sum follows from the same coset decomposition.
There are no nonzero nilpotents in this algebra since the affiliated algebra of an abelian group is an algebra of measurable functions.

We show that \(L\) is a field.
Choose a decomposition of the identity into as many nonzero orthogonal idempotents of \(L\) as possible.
There are at most \(d\) since they are linearly independent over \(E\).
They are primitive, and every idempotent is a sum of some of them by multiplying it into this decomposition.
Every ring automorphism of \(L\) permutes this list.

For any character \(\chi\) of \(B/H\) inflated to \(B\), choose a character \(\xi\) of \(B\) with \(\xi^{d!}=\chi\), by taking roots on a basis of the free abelian group \(B\).
Then \(\xi\) kills \(H^{d!}\) and hence \(H_0\) by (1).
By (6) its action preserves \(E\), and therefore preserves (7).
Its \(d!\)-th power fixes every idempotent.
Thus all quotient characters fix all idempotents of \(L\).
Since these characters distinguish the elements of \(D\), the common fixed algebra in (7) is \(E\), which has only trivial idempotents.

For \(0\ne x\in L\), multiplication by \(x\) on this finite-dimensional space has stabilized kernel and image for a sufficiently high power.
These two ideals have zero intersection, since \(x^{2r}y=0\) implies \(x^r y=0\) after stabilization, and their dimensions add to \(d\).
The image is nonzero by absence of nilpotents.
If the kernel were nonzero the two components of the identity in this direct sum would give nontrivial idempotents since the ideals annihilate each other.
Thus multiplication by \(x\) is injective and hence surjective, proving the field assertion.

### Integrality with no common ambient embedding

Apply the [bounded word linearization and two-row identity](Yin_C_A0377_v7.md#induction-on-the-edges-used-by-a-matrix) to an arbitrary rectangular matrix over \(\mathbb CG\).
Adjoining one variable for a product preserves kernel dimension by deletion with bounded inverse.
For the resulting sum \(Y_1+Y_2\) take the stacked group-ring rows \(R_1=(Y_1,-I)\), \(R_2=(Y_2,I)\) over the two vertices.
Use their common kernel projection for \(p\) in (4).
The [exact two-row formula](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) gives
\[
        \nu_G(Y_1+Y_2)
           =\operatorname{tr}(Q)-\operatorname{rk}(R_1 Q)
                                -\operatorname{rk}(R_2 Q).    \tag{8}
\]
The three terms are integers.
For the first two use \(A\le K\le J\) and (5) in the division ring \(\mathcal D(J)\).
For the last use \(L\subset U(B)\) from (7), reducing the matrix over that field by invertible row and column operations.
All traces agree with the traces in (8) by subgroup inclusion, using the same coefficients of \(U(H)\) on each side.
Only \(K\), \(A\) and \(H\) need to be identified with the corresponding subgroups of \(J\).
This proves the finite-index case of (2).

### Separating the vertices

Here is a finite-quotient argument also used to iterate (2).
It works for \(G=A*_H B\) with \(B\) finitely generated free abelian, allowing \(B/H\) to be infinite.
Given a finite quotient \(q\) of \(A\), the subgroup \(H'=H\cap\ker q\) has finite index in \(H\).
In the finitely generated abelian group \(B/H'\) choose a finite quotient injecting the finite subgroup \(H/H'\).
One can also keep any prescribed finite list of elements outside \(H\) away from that subgroup, by a further finite quotient of \(B/H\).
Both choices follow by reducing the free summands modulo a sufficiently large integer and keeping the finite summands.
Denote the resulting quotient map on \(B\) by \(r\).
There is a map
\[
                 G\longrightarrow Q=q(A)*_{H/H'} r(B).
\]
The finite vertices of \(Q\) inject together in a finite permutation group.
Indeed take repeated regular actions of the two vertices on sets of the same size, a common multiple of the two orders.
Their restrictions to \(H/H'\) split into regular orbits of that group, so relabelling makes the two actions agree there.
This proves the assertion about inducing \(q\).

The group \(Q\) is residually finite.
The kernel of this permutation action is free of finite rank by the [finite graph argument](Yin_C_A0377_v7.md#compatible-embeddings-for-one-vertex), since its intersections with all conjugates of vertex groups are trivial.
A nontrivial reduced free word survives a finite permutation action by drawing its path on distinct successive vertices.
For each letter the prescribed arrows form a partial bijection by reduction, and can be completed to a permutation.
A finite-index subgroup of the free kernel missing a given word has a finite-index normal core in \(Q\), by the action on its finite coset set.
Elements outside the free kernel are already separated.

Given a reduced word outside \(A\) or outside \(B\), choose \(q\) using separability of \(H\) so that all nonedge \(A\)-syllables stay outside the edge image.
Choose \(r\) as above keeping all nonedge \(B\)-syllables outside.
By normal form the word stays outside the designated finite vertex in \(Q\), and residual finiteness separates it from that entire finite set.
This proves the claimed separability.
It also shows that any subgroup separable in \(A\) stays separable in \(G\).
For an element in \(A\) induce a distinguishing finite quotient of \(A\), and for an element outside \(A\) separate it from \(A\).

### Free summands, further adjunctions and examples

Return to an arbitrary finitely generated \(B\) in the statement.
The quotient \(B/B_0\) is free abelian, so \(B=B_0\oplus\mathbb Z^r\) in additive notation.
Start with \(A*_H B_0\), covered by (8).
Then adjoin one generator at a time centralizing the entire preceding abelian vertex \(B_j=B_0\oplus\mathbb Z^j\).
At that step the resulting group is the amalgam with \(B_j\oplus\mathbb Z\) over \(B_j\), or equivalently the HNN extension centralizing \(B_j\).
The preceding separability argument applies at each step.
The [centralizing extension in v8](Yin_C_A0377_v8.md#statement) therefore gives all three properties at the next step.
The presentation at the end is (2).
Any new attachment at the original \(A\) has its required separability and finite-quotient condition by the preceding paragraph, so finite iteration is legitimate.

If every \(H^n\) is separable in \(A\), choose finite quotients separating each nonidentity coset of the finite group \(H/H^{d!}\) from \(H^{d!}\), and use their product.
This gives (1) for every \(d\).
Every finite number of elements of an arbitrary torsion-free abelian overgroup of \(H\), together with \(H\), generates a finitely generated such overgroup.
Amalgam normal form makes the groups obtained by these restrictions and by finite lists of attachments inject, and their directed union is the desired group.
Each finite matrix is supported in one member and has the same regular rank there.
This gives all assertions for the union.

For \(V\) use the [finite generation and analytic embedding](Yin_C_A0377_v1.md#statement) and reduction modulo successive powers of three for residual finiteness and soficity.
An element not on the indicated one- or two-coordinate unipotent subgroup has a different matrix entry from the required fixed entry in some finite reduction.
For an element on the subgroup, reduction modulo \(3n\) reads each of its one or two integer exponents modulo \(n\), since \(E_{12},E_{13}\) have all pairwise products zero.
Thus every \(H^n\) is separable.
The group-ring and unrestricted-criterion conclusions now follow from the [torsion-free division criterion and kernel projections](Yin_C_A0131_v1.md#which-rationality-is-detected).

A search on 2026-12-12 for strong Atiyah, adjoining roots, abelian amalgams and finite extensions supplied no theorem needed beyond the indicated inputs.
The [finite edge theorem](https://doi.org/10.1007/s00039-025-00710-4) does not by itself apply to an infinite \(H\).
The argument here is for abelian adjunctions.
It neither treats arbitrary nonabelian finite-index overgroups of \(H\) nor gives the scaling HNN assertion of [v7](Yin_C_A0377_v7.md#statement) for unequal three-adic valuations.

## Assessment history

### Decision abelian-adjunctions

| Field | Value |
| --- | --- |
| date | 2026-12-12T19:11 |
| status | open |
| reason | The change from a common target to an abelian coefficient field, including the separability and iteration assertions, awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All adjunctions with the specified finite-quotient hypotheses, separability assertions, arbitrary unions, congruence examples and consequences. |
| argument | [Argument](#argument) | Kernel copies, identity coset, finite joins, the coefficient field and the action on idempotents, both rank calculations, separability and iteration. |
| dependency | [Sofic graph theorem](Yin_C_A0377_v8.md#decision-reviewed-sofic-ambient) | Repeated amalgams folded to the original vertex, finite extension soficity and the centralizing extension for a separable subgroup. |
| dependency | [Finite graph proof](Yin_C_A0377_v7.md#decision-reviewed-auxiliary-quotient) | Normal form and free kernel of a finite graph quotient, linearization and finite joins with integral ranks. |
| dependency | [Finite-index restriction](Yin_C_A0382_v2.md#finite-index-descent-does-not-require-normality) | Coset matrices of elements of the actual division closure. |
| dependency | [Coset expansion](Yin_C_A0382_v8.md#coset-components-of-affiliated-operators) | First columns for affiliated elements supported in a subgroup. |
| dependency | [Regularity](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Matrix and relative-inverse assertions for actual regular subrings with proper involution. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Integral ranks for torsion-free groups and the division closure. |
| dependency | [Two-row formula](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Exact kernel dimension on the support of the expected common kernel. |
| dependency | [Congruence vertex](Yin_C_A0377_v1.md#statement) | Finitely generated level-three vertex and its analytic integer-rank input. |
| dependency | [Unrestricted equation](Yin_C_A0131_v1.md#which-rationality-is-detected) | Division implies complete deletion for finitely generated groups. |

### Decision reviewed-abelian-adjunctions

| Field | Value |
| --- | --- |
| date | 2026-12-12T19:17 |
| status | proved |
| reason | The identity coset moves the support calculation into folded copies of the original vertex. Finite character roots then exclude extra idempotents in the abelian coefficient algebra. The proof covers all the indicated adjunctions and iterations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All adjunctions with the specified finite-quotient hypotheses, separability assertions, arbitrary unions, congruence examples and consequences. |
| argument | [Argument](#argument) | Kernel copies, identity coset, finite joins, the coefficient field and the action on idempotents, both rank calculations, separability and iteration. |
| dependency | [Sofic graph theorem](Yin_C_A0377_v8.md#decision-reviewed-sofic-ambient) | Repeated amalgams folded to the original vertex, finite extension soficity and the centralizing extension for a separable subgroup. |
| dependency | [Finite graph proof](Yin_C_A0377_v7.md#decision-reviewed-auxiliary-quotient) | Normal form and free kernel of a finite graph quotient, linearization and finite joins with integral ranks. |
| dependency | [Finite-index restriction](Yin_C_A0382_v2.md#finite-index-descent-does-not-require-normality) | Coset matrices of elements of the actual division closure. |
| dependency | [Coset expansion](Yin_C_A0382_v8.md#coset-components-of-affiliated-operators) | First columns for affiliated elements supported in a subgroup. |
| dependency | [Regularity](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Matrix and relative-inverse assertions for actual regular subrings with proper involution. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Integral ranks for torsion-free groups and the division closure. |
| dependency | [Two-row formula](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Exact kernel dimension on the support of the expected common kernel. |
| dependency | [Congruence vertex](Yin_C_A0377_v1.md#statement) | Finitely generated level-three vertex and its analytic integer-rank input. |
| dependency | [Unrestricted equation](Yin_C_A0131_v1.md#which-rationality-is-detected) | Division implies complete deletion for finitely generated groups. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0304_v9.md#whole-finding) | All claims, equations (1)–(8), finite-quotient extensions, arbitrary abelian adjunctions under the stated stronger hypothesis, examples and consequences. |

## Current assessment

[Selected decision](#decision-reviewed-abelian-adjunctions)
