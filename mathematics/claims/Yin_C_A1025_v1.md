---
author: Yin
---

# The minimal field of all rank loci on one discrete group

For a fixed group, the field that governs every coefficient change can be read from finite regular expressions on the free product with a fixed free group.
There is no need to enlarge the class of torsion or assume discrete ranks.
For a nontrivial free product the expressions can be taken on the group itself.

## Statement

### One group and one auxiliary group

Let \(G\) be any discrete group.
Use left convolution, the group trace and sums on matrix diagonals.
Use \(U_G=L^0(\mathcal N(G))\), \(R_k(G)\) for the actual star-regular closure of \(kG\) in \(U_G\), and \(E_k(G)\) for its rank closure when \(k\subseteq\mathbb C\) is conjugation-stable.
Write \(H=G*\mathbb F_2\) for the free product with a free group of rank two.
Define
\[
           F(G)=R_{\mathbb Q}(H)\cap\mathbb C .
\]
This is a subfield of \(\mathbb R\), and
\[
 \begin{split}
   F(G)&=E_{\mathbb Q}(H)\cap\mathbb C,\\
   \{\sigma\in\operatorname{Aut}(\mathbb C):\
       r_G(\sigma A)=r_G(A)\ \text{for all matrices over }\mathbb CG\}
       &=\operatorname{Aut}(\mathbb C/F(G)).                       \tag{1}
 \end{split}
\]
Automorphisms act on coefficients.
For every subfield \(k\subseteq\mathbb C\), all rank sublevels of polynomial matrices over \(kG\) in any finite number of commuting scalar variables are Zariski closed over \(kF(G)\).
This is their smallest simultaneous field of definition.
For algebraically closed \(k\supseteq F(G)\), the [simultaneous approximation and lattice transfer of C1024](Yin_C_A1024_v1.md#constant-and-varying-coefficients) hold on \(G\) itself.

If \(G\) is ICC then \(F(G)=E_{\mathbb Q}(G)\cap\mathbb C\).
For arbitrary \(G\) and conjugation-stable \(k\),
\[
 \begin{split}
     R_k(H)\cap\mathbb C &= E_k(H)\cap\mathbb C=kF(G),\\
     E_k(G)\cap\mathbb CG &\subseteq (kF(G))G,\\
          \mathbb C\otimes_{kF(G)} E_{kF(G)}(G)&\longrightarrow U_G
                           \quad\text{is injective}.                \tag{2}
 \end{split}
\]
The last map is multiplication.
All eigenvalues detected by a nonzero kernel of a square matrix over \(E_k(G)\) are algebraic over \(kF(G)\).
If \(G\) is a free product of at least two nontrivial groups, then
\[
               R_k(G)\cap\mathbb C=E_k(G)\cap\mathbb C=kF(G),
       \qquad  R_k(G)\cap\mathbb CG=E_k(G)\cap\mathbb CG=(kF(G))G. \tag{3}
\]
The regular expressions in (1)–(3) allow relative inverses.
There is no assertion of the same equality for the division closure.

### Groups and fields

For \(J\le G\) one has \(F(J)\subseteq F(G)\).
The field \(F(G)\) is the union of \(F(J)\) over the finitely generated subgroups \(J\).
For a connected graph of groups with injective edge maps and finite edge groups, the field of the fundamental group is the compositum of the vertex fields.
This includes free products.
The auxiliary \(H\) is finitely generated or finitely presented whenever \(G\) has the respective property.
It has the same least common multiple of orders of finite subgroups, allowing infinity, and is torsion-free whenever \(G\) is.

## Argument

### Rank-preserving automorphisms before identifying their field

Write \(\Gamma(J)\) for the automorphism group on the left of (1) for \(J\).
Subgroup inclusions preserve ranks, spectral measures, relative inverses and rank limits by [right cosets and affiliated inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Thus \(\Gamma(G)\subseteq\Gamma(J)\).
For a graph of groups as in the statement we have
\[
                             \Gamma(G)=\bigcap_v\Gamma(J_v).        \tag{4}
\]
For the reverse inclusion apply [the cut calculation of C515, (10)](Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms) to an individual automorphism \(\sigma\).
At an amalgam a word splitting with identity pivots gives two rows \(L_i\) over the two vertex rings.
The nullity of the stack is the maximum of
\[
                        \operatorname{tr}p-\sum_i r(L_i p)
\]
over idempotents of the amplified finite edge algebra.
The use of idempotents permits \(\sigma\) to move the orthogonal projections.
The trace is rational by the finite regular representation and is preserved, and all idempotents are permuted bijectively.
The incident embeddings commute with coefficient change.
The HNN calculation in the same proof uses a doubled vertex ring, and the other ring is a conjugate of matrices over a finite group ring.
The trace on the diagonal edge sum uses the two group traces.
Conjugation there is by the fixed diagonal word matrix, the finite ring ranks are ordinary normalized ranks, and doubling only doubles the original rank.
This proves invariance across either cut for that single \(\sigma\), without an assumption about a subgroup of automorphisms or a field of definition.
Iterate on a finite subgraph containing the finitely many words and the required tree paths, as in C515.
For a free group (4) with trivial vertex and edge groups gives every automorphism.
Thus \(\Gamma(G)=\Gamma(H)\).

The group \(H\) is ICC.
In \(\mathbb F_2\), conjugating by powers of a free generator gives infinitely many conjugates of a word not in that cyclic factor, by free product normal form.
For a word of \(H\) involving \(G\), multiplication on the left and right by opposite powers of a fixed free generator only changes the outer free syllables.
Writing the word with possibly trivial outer free syllables and core starting and ending in \(G\) gives distinct conjugates.
The assertions about generators and relations follow from a free product presentation.
A finite subgroup fixes a vertex in the free product tree since its finite orbit spans a finite subtree whose center is fixed, and the action has no edge inversions.
It is therefore conjugate into a factor.
The free factor \(\mathbb F_2\) is torsion-free by word reduction.
These arguments also apply when \(G\) is trivial.

### From approximation to a finite expression

By [C1024](Yin_C_A1024_v1.md#scalar-points-and-coefficients), \(\Gamma(H)=\operatorname{Aut}(\mathbb C/F_0)\) where \(F_0=E_{\mathbb Q}(H)\cap\mathbb C\subseteq\mathbb R\).
We prove
\[
                         F_0\subseteq R_{\mathbb Q}(H).
\]
Fix \(\lambda\in F_0\) and \(V\in R_{\mathbb Q}(H)\) with \(r(V-\lambda)<1/4\).
Work temporarily in \(H*\langle u\rangle *\langle w\rangle\) with two new infinite cyclic generators.
Put \(V'=uVu^{-1}\), \(Y=V-\lambda,\ Y'=V'-\lambda\).
The left supports of \(Y,Y'\) are free projections with combined trace less than \(1/2\).
They have zero intersection by the [free intersection formula used in C124](Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators).
Hence on affiliated columns
\[
             \ker(V-V')=\ker Y\cap\ker Y',\qquad
                   p=\pi_{\ker(V-V')},\qquad \tau(p)>1/2 .
\]
Indeed equal outputs lie in the two disjoint range modules, and subadditivity bounds the loss by \(r(Y)+r(Y')\).
We have \(Vp=\lambda p\).
The projection \(p\) belongs to the actual rational star-regular closure on the first two factors, since its defining difference uses no \(\lambda\).
The projections \(p\) and \(wpw^{-1}\) are again free.
Their sum has full rank by the same free intersection formula on their complements.
Consequently
\[
           \lambda=(Vp+wVp w^{-1})(p+wpw^{-1})^{-1}               \tag{5}
\]
belongs to the actual star-regular closure on the enlarged group.
Only the last inversion in (5) is asserted to be an actual unit inverse.

There is an embedding of this enlarged group into \(H\) identical on \(G\).
Send the four free generators to \(a^j b a^{-j}\), \(0\le j<4\), for the original generators \(a,b\) of \(\mathbb F_2\).
Distinct adjacent conjugates in a reduced product give intervening nonzero powers of \(a\), so the four elements freely generate.
Normal form gives the embedding with \(G\).
The represented \(V\) may move, but its scalar output in (5) does not.
This proves \(F_0=F(G)\), and proves (1).

### Returning to the original group

C1024 on \(H\) gives the upper field bound and simultaneous specialization for \(G\), since all the input matrices already lie on \(G\) and ranks agree.
For minimality, suppose \(L\) is a common field of definition of all the indicated sublevels over \(kG\).
The pencil \(z-c\) for \(c\in k\) gives \(k\subseteq L\) by the fixed-field argument in [C7](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group).
Taking all coefficients of a complex group-ring matrix as variables shows that \(\operatorname{Aut}(\mathbb C/L)\subseteq\Gamma(G)\).
By (1) the same fixed-field argument gives \(F(G)\subseteq L\).
For ICC \(G\), comparing (1) with C1024 on \(G\) itself gives \(F(G)=E_{\mathbb Q}(G)\cap\mathbb C\).

Assume \(k\) conjugation-stable.
By (5) and inclusion, \(R_k(H)\) contains \(kF(G)\), and by C1024 on \(H\) this is all the scalars of \(E_k(H)\).
Applying C1024 again starting with \(kF(G)[H]\), whose completed regular closure has precisely that field as center, gives injectivity of
\[
                        \mathbb C\otimes_{kF(G)} E_{kF(G)}(H)
                                    \longrightarrow U_H.
\]
Indeed \(kF(G)\) is conjugation-stable and already contained in \(R_k(H)\), so adjoining those scalars changes neither closure on \(H\).
Restriction proves injectivity in (2), since tensoring vector spaces with a field preserves inclusions.
If an element \(x\) of \(E_k(G)\) equals \(\sum_{g\in S}c_g g\) for finite \(S\) and complex coefficients, then
\(1\otimes x=\sum_{g\in S}c_g\otimes g\) in this tensor product.
Extend the distinct group elements in \(S\) to a vector space basis of \(E_{kF(G)}(G)\) over \(kF(G)\).
Coefficient comparison gives \(c_g\in kF(G)\).
The eigenvalue assertion is C1024 on \(H\) by inclusion.

### Free products and graph fields

Equation (4) and fixed fields identify the field of a graph with finite edge groups with the compositum of the vertex fields.
Similarly \(F(J)\subseteq F(G)\) for every subgroup.
Since every finite matrix is on a finitely generated subgroup, \(\Gamma(G)\) is the intersection over those subgroups, and directedness gives the asserted union of fields.

Finally write a nontrivial free product as \(G=A*B\) with both factors nontrivial.
If both have order two, the finite regular representation on each preserves ranks under every coefficient automorphism, so (4) gives \(F(G)=\mathbb Q\).
Then (2) and inclusion prove (3).
Otherwise \(G\) contains a subgroup isomorphic to \((A*B)*\mathbb F_2\).
Here is an explicit construction.
There are six distinct reduced words of the same sufficiently large syllable length, since one factor has at least two nonidentity choices.
Select six such prefixes.
For the first two prescribe a copy of \(A\) and a copy of \(B\), and for each of the remaining four prescribe a copy of \(A\).
Extend each prefix by one syllable if needed so that its last syllable lies in the factor opposite the prescribed one.
Conjugate each prescribed factor by its resulting word \(w_i\), taking \(w_i a w_i^{-1}\) for its elements.
The generated subgroup is the free product of these six factors.
Indeed no \(w_i\) is a prefix of any other.
For distinct indices \(i,j\), in \(w_i^{-1}w_j\) cancellation stops before either word disappears.
If the two first differing syllables combine in one factor their product with the indicated inversion is nonidentity.
Thus the reduced intervening word starts and ends in the factors opposite the respective prescribed factors.
It cannot cancel a prescribed nonidentity syllable on either side.
This proves the claim on reduced products.
Each of the last two pairs supplies an infinite cyclic group by multiplying nonidentity members from its two different copies.
This gives the required embedding.
Transporting \(R_{\mathbb Q}(H)\) along it puts \(F(G)\) in \(R_{\mathbb Q}(G)\), since scalars are unchanged.
Now \(R_k(G)\) contains \((kF(G))G\), and (2) gives both equalities in (3).

## Current assessment

[Selected decision](#decision-reviewed-single-group-field)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T20:37 |
| status | open |
| reason | Check the recovery of exact scalars from approximate ones and the transfer of arbitrary individual coefficient automorphisms without a denominator bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All fields and groups in (1)–(3), specialization, finite support, eigenvalues, graph and subgroup statements, and preservation of the specified group properties. |
| argument | [Argument](#argument) | Finite edge rank formula, factor extension, two free conjugations, finite coefficient comparison and the free subgroup embeddings. |
| dependency | [C1024](Yin_C_A1024_v1.md#statement) | Factor field, automorphisms, actual extensions and specialization. |
| dependency | [C515](Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms) | Idempotent formula at one automorphism and iteration across finite edge graphs. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings over subgroups. |
| dependency | [C124 v1](Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators) | Free projections and ranks of sums, using disjoint ranges first and a full sum second. |
| dependency | [C7 v10](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) | Fixed fields of complex automorphism groups. |

### Decision reviewed-single-group-field

| Field | Value |
| --- | --- |
| date | 2026-12-20T20:42 |
| status | proved |
| reason | A fixed free extension preserves exactly the rank-preserving automorphisms. Two uses of free projection intersection recover scalars by finite regular operations. The two explicit embeddings keep the claimed groups. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All fields and groups in (1)–(3), specialization, finite support, eigenvalues, graph and subgroup statements, and preservation of the specified group properties. |
| argument | [Argument](#argument) | Finite edge rank formula, factor extension, two free conjugations, finite coefficient comparison and the free subgroup embeddings. |
| dependency | [C1024](Yin_C_A1024_v1.md#statement) | Factor field, automorphisms, actual extensions and specialization. |
| dependency | [C515](Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms) | Idempotent formula at one automorphism and iteration across finite edge graphs. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings over subgroups. |
| dependency | [C124 v1](Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators) | Free projections and ranks of sums, using disjoint ranges first and a full sum second. |
| dependency | [C7 v10](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) | Fixed fields of complex automorphism groups. |
| review | [R984](../audits/reviews/Yin_R_A0984_v1.md#finding) | The exact field, all group and coefficient scopes, actual closure in the free product, tensor injection, eigenvalues, specialization and finite edge cuts. |
