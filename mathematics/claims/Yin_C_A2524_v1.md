---
author: Yin
---

# Approximations by permutations whose entries at fixed sites generate finite groups

On 30 December 2026 UTC I continued [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
In a permutation model with group entries, a column can return to its original site with a nonidentity entry.
For the vertex estimate across an invisible edge we want to use an ordinary lattice calculation at such sites.
This requires finite subgroups for the entries of each fixed test, with no bound on their orders.
Here I verify the approximation hypothesis, in particular on the final two-generator examples of [C700](Yin_C_A0700_v1.md#statement).
The passage through a graph with a general invisible edge is a separate question.

## Statement

Let \(\mathcal B\) be a nonempty class of groups closed under subgroups, finite nonempty direct products and \(B\mapsto C_d\wr B\) for each finite cyclic group \(C_d\).
Use restricted wreath products with the regular left action.
Assume \(D(B)\) for \(B\in\mathcal B\), meaning nonnegative regular trace logarithm of the positive singular values omitting the kernel for every integral square group matrix.
Use left convolution and sum the trace on matrix diagonals.

Use the monomial matrices and column distance of [C708](Yin_C_A0708_v1.md#column-distance).
On a finite nonempty \(X\) a group entry in every column gives the action
\[
        U_g(x,b)=(\sigma_g x,c_g(x)b)
                        \qquad(x\in X,\ b\in B).
\]
Here \(\sigma_g\) permutes \(X\) and \(c_g(x)\in B\).
The distance \(\partial\) is the proportion of columns where the position or the entry differs, and is bi-invariant.

Let \(\mathcal M\) consist of the groups \(J\) satisfying the following requirement for every finite \(F\subset J\) containing \(1\) and every \(\epsilon>0\).
Use a group \(B\in\mathcal B\), a finite nonempty \(X\) and monomial matrices \(U_g\) for \(g\in F\) such that
\[
 \begin{split}
 U_1=I,\qquad
   &\partial(U_g U_h,U_{gh})<\epsilon \quad(g,h,gh\in F),\\
   &\partial(U_g,I)>1-\epsilon \quad(g\in F\setminus\{1\}),\\
   &\Pr_{x\in X}\left[
        \left|\left\langle c_g(x):g\in F,\ \sigma_g x=x\right\rangle\right|
                       <\infty\right]>1-\epsilon .                     \tag{1}
 \end{split}
\]
The same finite subgroup at a good site must contain all the indicated entries for that test.
The group \(B\) and the set of sites can vary with both \(F\) and \(\epsilon\).

Then the following hold.

1. \(\mathcal M\) contains the sofic groups and every \(B\in\mathcal B\) having a locally finite normal subgroup with sofic quotient.
   Every \(J\in\mathcal M\) satisfies \(D(J)\) and \(D(J*\mathbb Z)\).
2. The class is closed under subgroups, directed unions, arbitrary direct products, arbitrary free products and \(J\mapsto C\wr J\) with \(C\) any cyclic group.
   It is closed under the first two approximation conditions in (1) with coefficients in \(\mathcal M\), without imposing the third on these outer approximations.
3. For an action on a nonempty set admitting finite nonempty Følner sets for every finite translation test, if the point stabilizers are in \(\mathcal M\), so is the acting group.
   This includes extensions with kernel in \(\mathcal M\) and amenable quotient.
   In a connected graph of groups with injective edge maps and vertices in \(\mathcal M\), assume every edge is amenable and at each incidence its image embeds in a sofic quotient of the vertex.
   Then the fundamental group belongs to \(\mathcal M\).
4. For one such \(\mathcal B\), all the groups \(Q,H,K,W(K)\) and the final two-generator groups of the [diagonal choice of C700](Yin_C_A0700_v1.md#the-diagonal-choice) are in \(\mathcal M\), including the nonsofic instances.
   One may take \(\mathcal B\) to consist of subgroups of finite products and iterated finite cyclic wreath products starting just with the chosen \(Q\)'s, allowing arbitrary finite iterations of both operations.

## Argument

### Substituting monomial matrices

A test on a larger finite set and at smaller error works on the prescribed test.
We can thus require that finitely many fixed words evaluate as their products up to arbitrarily small column error, including words with inverses, by adding the intermediate elements.
Indeed the errors add by bi-invariance.
An inverse used in place of its assigned matrix costs at most the multiplication error with its inverse partner.

The trivial entry group gives the sofic assertion.
For a locally finite normal subgroup of \(B\) with sofic quotient, use the quotient permutations and retain \(g\in B\) as constant label.
No nonidentity test is lost and, outside an arbitrarily small proportion of the sites, every fixing label lies in the locally finite subgroup by separation in the quotient.
The ordinary sign on \(\mathcal M\) follows immediately by [C695 (4)](Yin_C_A0695_v1.md#permutation-matrices-with-group-entries) since every entry group has the sign.

Subgroups and directed unions follow by finite tests.
For finite products take Cartesian products of the site sets, using the product entry group.
The error fractions add as upper bounds, and a nonidentity coordinate suffices for separation.
The fixed entries at a good tuple lie in the finite product of the corresponding finite subgroups.
Arbitrary products follow by first selecting finitely many coordinates separating the required nonidentity elements.

For the substitution assertion take one outer approximation with its group \(J'\in\mathcal M\).
Collect all the entries used and all products needed for column equalities in a finite test on \(J'\).
Substitute an inner approximation for these entries as in [C708 (1)](Yin_C_A0708_v1.md#column-distance), acting on pairs of sites.
A correct outer product column is correct on all but an arbitrarily small proportion of its inner columns.
An outer position change moves every column above it, and a nonidentity entry at a fixed position is detected by the inner model with arbitrarily small error.
At each good inner site, entries fixing a pair of sites are among those of the entire inner test fixing the inner site.
They therefore generate a finite subgroup.
Choosing both errors sufficiently small proves the assertion.

### Adjoining free letters

First we give the test on the entries.
For a group \(B\), a finite set \(S\) of new letters and finitely many nonidentity words in \(B*F(S)\), we can retain all these words under a homomorphism
\[
                        B*F(S)\longrightarrow B'
\]
where \(B'\) is obtained from \(B\) by finitely many successive operations \(B_0\mapsto C_2\wr B_0\).
The map is the standard inclusion on \(B\) and sends each new letter into the kernel of \(B'\to B\).
This kernel is locally finite.
At each step the new kernel over the preceding group is locally finite.
An extension of locally finite groups is locally finite since a finitely generated subgroup has finite image in the quotient and the kernel there is generated by finitely many products \(r_{gx}^{-1}g r_x\) using generators and their inverses and representatives for the image elements.
This formula follows by inserting representatives at successive partial products.

Indeed \(B*F(S)=F(B\times S)\rtimes B\), with left translation on the first index, by sending \((b,s)\) to \(bsb^{-1}\) and checking the inverse on \(B\) and \((1,s)\).
Words with nontrivial projection to \(B\) survive automatically.
For the remaining words take all the finitely many pairs \((b_i,s_i)\) used and pass their free group to a finite \(2\)-group retaining the nonidentity words by [C2522](Yin_C_A2522_v1.md#obtaining-the-finite-actions).
In the induction there, prescribe one element \(p_i\) for each pair and construct one lamp element at each stage for each \(s\in S\).
More explicitly, at the step with central kernel \(C_2\) take the earlier top entries \(b_i z_{s_i} b_i^{-1}\) generating a finite subgroup \(L\) with the map \(\phi\) onto the quotient by \(C_2\).
They project to the identity of \(B\).
Use the section functions \(f_{p_i}\) of C2522 and give the new lift of \(z_s\) lamp values
\[
        f_s(b_i^{-1}l)= f_{p_i}(\phi(l))
                        \qquad(l\in L,\ s_i=s)
\]
and identity elsewhere.
For each fixed \(s\) the sets \(b_i^{-1}L\) are disjoint by projection to \(B\), so these prescriptions are consistent.
The conjugated generators have the required lamps on the invariant set \(L\).
Restriction and descent as in C2522 give a homomorphism from their subgroup onto the prescribed finite \(2\)-group with the specified values on all these generators.
This proves the assertion, starting with identity lifts at the trivial group.

Now take a finite test on \(J*F(S)\) with \(S\) finite for \(J\in\mathcal M\).
Use a model for \(J\) over \(B\) on \(X\), and for each free letter \(s\) use the diagonal entries \(u_{s,x}\), all distinct free generators over \(B\).
In this step the entry group is \(B*F(S\times X)\).
Follow [C695](Yin_C_A0695_v1.md#permutation-matrices-with-group-entries) with distinct generators for the different letters.
Substitute into reduced representative words, using the empty word for the identity.
Each prescribed product reduction only needs the multiplication tests of \(J\) and free cancellations.
For a reduced word involving a free letter, exclude columns reaching an intervening nonidentity \(J\)-syllable where it fixes the site with identity entry.
The total exclusions can be made arbitrarily small since positions are permuted.
Elsewhere successive inverse free letters separated by that syllable have either distinct site indices or a nonidentity entry between them.
Thus no first cancellation is possible, including within already reduced free syllables.
An entire word in \(J\) uses the original separation test.

For the third condition of (1) consider the words with the free letters deleted.
Include their products and partial products in the test on \(J\).
After killing the new entry generators, the column position is unchanged and the remaining entry is that of the corresponding element of \(J\), up to a total error as small as desired.
Hence for most sites the projected entries of all words fixing the site generate a finite subgroup of \(B\).
After the model on \(X\) is fixed, use the preceding homomorphism to preserve every nontrivial entry needed for the separation tests.
It preserves product equalities, and the projection to \(B\) is just deletion of the new entry letters.
The fixed entries at the good sites generate a finite group because they belong to the inverse image of a finite group under a map with locally finite kernel.
The new entry group is in \(\mathcal B\).
This proves closure under adjoining free letters and hence the remaining sign assertion in part 1.

A free product of finitely many groups \(J_i\) embeds in \((\prod_i J_i)*F(u_i)\) by conjugating each coordinate copy by its own \(u_i\).
A reduced nonempty product remains nontrivial since adjacent different factors leave a nonempty reduced word \(u_i^{-1}u_j\) between nonidentity elements.
This proves free product closure, also for infinite lists by directed unions.

### Regular cyclic lamps

Take \(J\in\mathcal M\) and a finite cyclic group \(C\).
In a finite test of \(C^{(J)}\rtimes J\) only finitely many top labels and lamp positions and their products are used.
Use (1) for \(J\) on a sufficiently large finite set, with entry group \(B\) and sites \(X\).
Keep the same sites but use entry group
\[
                        C^{(X\times B)}\rtimes B
\]
where \(B\) acts by left translation on the second coordinate.
This lies in \(\mathcal B\) by the diagonal embedding in a product of \(|X|\) copies of \(C\wr B\).
Use the original top matrices with no lamps.
Write \(d_g(x)\) for the entry in row \(x\) of \(U_g\), so \(d_g(x)=c_g(\sigma_g^{-1}x)\).
Represent a lamp at \(g\) by a diagonal matrix whose entry at \(x\) has that lamp at
\[
                       (\sigma_g^{-1}x,d_g(x)).
\]
Different lamps add in the abelian base.
This extends the predecessor position in [C587](Yin_C_A0587_v1.md#finite-cyclic-coordinates) by recording the entry as well.

Conjugation by the top letter \(h\) transports this lamp to output site \(y=\sigma_h x\), at the pair
\[
                        (\sigma_g^{-1}x,c_h(x)d_g(x)).
\]
It is the pair for \(hg\) at \(y\) whenever the corresponding column of \(U_h U_g=U_{hg}\) is correct.
Thus all tested products are approximated by taking a sufficiently small initial error for the finitely many required relations.
Distinct prescribed lamp positions have distinct pairs on almost all rows, with any desired accuracy.
Indeed equality would mean that two top matrices have the same column at the common predecessor.
Bi-invariance and the test for their nonidentity difference bound the proportion of such columns, hence also the proportion of these rows, by an arbitrarily small number.
This detects each nonzero lamp configuration with trivial top.
A nontrivial top is detected by its own model.
At each good site for the top test, all fixed entries project to a finite subgroup of \(B\), and the lamp kernel is locally finite.
This proves (1).
For infinite cyclic lamps first reduce modulo a large integer retaining all the required nonidentity tests.
Combining with the finite cyclic assertion proves the general one.

### Further constructions

In the amenable action assertion, choose finite nonempty Følner sets for a finite test and take a piece on one orbit where the sum of the relative boundary sizes is sufficiently small.
Use the partial coset permutations and the entries in the point stabilizer of [C695](Yin_C_A0695_v1.md#products-and-coset-actions).
Complete partial permutations arbitrarily with labels in that stabilizer, keeping the identity.
On columns staying in the set throughout each required product the intermediate representatives cancel, and a fixed site with identity entry there would force the acting element to be the identity.
This gives the first two conditions with coefficients in a member of \(\mathcal M\), so substitution applies.

For a finite test in the graph assertion take the [vertex permutations](Yin_C_A0695_v1.md#models-at-the-vertices) and the [edge matching with labels](Yin_C_A0695_v1.md#the-two-labelled-actions-on-an-edge) of C695.
The edge hypothesis ensures separation on every required edge list in the permutation models.
The construction before using determinant signs gives the first two conditions of (1) with coefficients in the free product of the finitely many used vertex groups and a free group.
Indeed the two endpoint labels on a matched edge use the same edge element through their respective embeddings, so the tested relations hold on the matched columns.
In a reduced loop no first cancellation of opposite edge letters in the entries is possible, since the intervening vertex element is outside the edge image.
The coefficient group belongs to \(\mathcal M\) by part 2, and substitution finishes.

Finally take the list supplied by the diagonal choice of C700.
For \(\mathcal B\) as in part 4 the required signs are among the simultaneous tests there or follow by restriction.
The stated closure holds since a wreath product with a subgroup at the top embeds by keeping just its lamp sites.
The chosen \(Q\)'s have a locally finite central subgroup with residually finite quotient by [C700](Yin_C_A0700_v1.md#inputs-before-the-machine-is-chosen).
The subgroup is the dyadic line modulo the specified infinite cyclic group, the union of an increasing sequence of finite cyclic groups.
Thus these \(Q\)'s belong to \(\mathcal M\).
The group \(H\) embeds in \((Q*\mathbb Z)\times P\) by [C700 (6)](Yin_C_A0700_v1.md#a-centralizing-letter-and-two-descriptions-of-its-group), with \(P\) residually finite, so both \(H\) and \(K\le H\) belong to \(\mathcal M\).
For \(W(K)\) use [C700 (13)](Yin_C_A0700_v1.md#hyperlinearity-through-the-cyclic-constructions).
The vertex \(K\times\langle u\rangle\) is in \(\mathcal M\).
Both \(u\) and each \(h_j u\) project to the same generator of the infinite cyclic quotient.
Thus the cyclic edge maps embed there, so part 3 applies.
By [C700 (14)](Yin_C_A0700_v1.md#hyperlinearity-through-the-cyclic-constructions), the final two-generator group is a subgroup of a finite power of \(W(K)\) extended by the shift of infinite order.
Again use parts 2 and 3.

The graph argument at this last step does not give (1) for arbitrary invisible incidences.
The reason for imposing the finite subgroup condition is to test those incidences directly at the level of a regularized determinant.
On 30 December 2026 UTC I checked the local work on monomial approximations, wreath products, finite subgroups and lamp actions, including the [KM16 overview](../audits/literature/KM16/readme.md).
The public ACME topic search on that date supplied no other project.
Searches for metric approximations of wreath products and finite stabilizers in monomial models returned results on sofic groups and related classes.
I used the project constructions above for the fixed-site condition.

## Current assessment

[Selected decision](#decision-reviewed-fixing-labels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T08:24 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite tests and four conclusions, including closure under substitution, cyclic wreath products and the simultaneous examples. |
| argument | [Argument](#argument) | Free letters in the iterated wreath products, both parts of the predecessor label, the fixed-site condition, substitution and applications. |
| dependency | [C708](Yin_C_A0708_v1.md#decision-reviewed-vertex-stabilizers) | Column distance and substitution convention (1). |
| dependency | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Ordinary sign on finite column models, free letter separation, coset models and labelled graph approximations before the sign test. |
| dependency | [C2522](Yin_C_A2522_v1.md#decision-reviewed-lamp-comparison) | Separation by finite 2-groups and the induction for prescribed conjugates in successive wreath products. |
| support | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Original finite cyclic lamp construction using predecessor positions. |
| dependency | [C700](Yin_C_A0700_v1.md#decision-reviewed-torsion-free-hyperlinear-family) | Central quotient, (6), (8), (13)–(14), and the list in the simultaneous diagonal choice. |

### Decision reviewed-fixing-labels

| Field | Value |
| --- | --- |
| date | 2026-12-30T08:29 |
| status | proved |
| reason | The review checks all four conclusions. In part 3 the embedding of an edge image in a sofic quotient means that the quotient map of the vertex is injective on that image, as used in the proof. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite tests and four conclusions, including closure under substitution, cyclic wreath products and the simultaneous examples. |
| argument | [Argument](#argument) | Free letters in the iterated wreath products, both parts of the predecessor label, the fixed-site condition, substitution and applications. |
| dependency | [C708](Yin_C_A0708_v1.md#decision-reviewed-vertex-stabilizers) | Column distance and substitution convention (1). |
| dependency | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Ordinary sign on finite column models, free letter separation, coset models and labelled graph approximations before the sign test. |
| dependency | [C2522](Yin_C_A2522_v1.md#decision-reviewed-lamp-comparison) | Separation by finite 2-groups and the induction for prescribed conjugates in successive wreath products. |
| support | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Original finite cyclic lamp construction using predecessor positions. |
| dependency | [C700](Yin_C_A0700_v1.md#decision-reviewed-torsion-free-hyperlinear-family) | Central quotient, (6), (8), (13)–(14), and the list in the simultaneous diagonal choice. |
| review | [R2501](../audits/reviews/Yin_R_A2501_v1.md#finding) | Independent review of the full statement and argument at the indicated incidence scope, including the final groups and all closure operations. |
