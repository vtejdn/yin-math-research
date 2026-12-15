---
author: Yin
---

# The integral determinant bound across amenable edges detected in sofic quotients

On 15 December 2026 UTC I investigated the [amalgamation question for A0007](../strategies/Yin_S_A0034.md#next-step-and-decision-conditions) using [the free product criterion](Yin_C_A0693_v1.md#statement).
On a vertex group the permutation part of an approximation only needs to separate elements on the incident edges.
Keeping the original vertex labels in the entries of a permutation matrix detects the other elements.
A partition of two finite permutation sets will make the two edge actions agree on most points, with the **labels** agreeing there as well.

For comparison, [Collins and Dykema](../audits/literature/CD11/Yin_U001.md#hnn-soficity) treat the sofic HNN construction for monotileably amenable subgroups.
[Elek and Szabó, Theorems 1 and 2](../literature/pdf/ES10--arxiv-v2.pdf#page=2) give soficity for free products of sofic groups with amalgamation over an amenable subgroup and uniqueness up to conjugacy of faithful sofic embeddings in the stated finitely generated amenable case.
The proof below supplies the finite partitions and the matching of labels directly.
It allows nonsofic vertex groups.

## Statement

For a discrete group \(G\), write \(D(G)\) for the [integral determinant bound](../tasks/Yin_T_A0007_v4.md#upgraded-question) with left convolution, trace summed on matrix diagonals and zero singular values omitted.
Write
\[
           S(G)=\bigcap_{\phi:G\to Q,\ Q\ {\rm sofic}}\ker\phi .
\]
Use soficity on finite sets, without assuming countability, equivalently soficity on every finitely generated subgroup.
The condition \(D(G*\mathbb Z)\) has [an equivalent height test on \(G\)](Yin_C_A0693_v1.md#statement).

Let \(G\) be the fundamental group of a connected graph of discrete groups with vertex groups \(V_i\) and injective edge maps.
Allow arbitrary graphs, including loops and multiple edges.
Assume that

* \(D(V_i*\mathbb Z)\) holds at each vertex,
* every edge group \(A\) is amenable, and
* at each incidence with map \(\iota:A\to V_i\) one has \(\iota(A)\cap S(V_i)=1\).

Then
\[
                               D(G*\mathbb Z).                         \tag{1}
\]
In particular \(D(G)\) holds.
The converse from (1) to the vertex determinant conditions holds by restriction.
The sofic quotients used at different incidences need not arise from any given homomorphism on \(G\).
In fact under just the last two assumptions
\[
             S(G)=\langle\!\langle\,S(V_i): i\text{ a vertex}\,
                                   \rangle\!\rangle_G .             \tag{2}
\]
Here the vertex maps into \(G\) are given by paths from a fixed vertex.
Changing paths does not change the normal closure.

There is also a permanence statement for the finite approximations specified next.
It includes
\[
   D(J*\mathbb Z),\quad Q\text{ sofic}
                     \quad\Longrightarrow\quad D((J\times Q)*\mathbb Z).        \tag{3}
\]
If \(L\le G\) has finite index, \(D(L*\mathbb Z)\) and \(D(G*\mathbb Z)\) are equivalent.
In a group with amenable quotient by a normal subgroup \(L\), the implication from \(D(L*\mathbb Z)\) to \(D(G*\mathbb Z)\) still holds.
More generally \(D(G*\mathbb Z)\) follows from an [amenable action on a nonempty set](Yin_C_A0411_v1.md#ranks-subgroups-and-quotient-classes) for which \(D(L*\mathbb Z)\) holds at each point stabilizer \(L\).
We do not assert closure under arbitrary extensions with amenable kernel.

## Argument

### Permutation matrices with group entries

For a group \(J\) and a finite nonempty set \(X\), consider matrices with exactly one group element of \(J\) in each row and column and zero elsewhere.
Write
\[
                        Ue_x=e_{\sigma_U x} b_U(x)
\]
on the free right group module with coordinate basis \(e_x\).
Define \(\partial(U,V)\) as the fraction of different columns.
It is a bi-invariant metric by the permutation rule and cancellation of labels.
These matrices are unitary and their group trace divided by \(|X|\) is \(1-\partial(U,I)\).
Both the position and the entry must agree for a column to be counted as equal.

Assume that for every finite \(F\subset G\) containing the identity and every \(\varepsilon>0\) there are \(J,X\) as above, with \(D(J*\mathbb Z)\), and matrices \(U_g\) for \(g\in F\) with
\[
      U_1=I,\qquad
      \partial(U_gU_h,U_{gh})<\varepsilon \ (g,h,gh\in F),\qquad
      \partial(U_g,I)>1-\varepsilon \ (1\ne g\in F).                 \tag{4}
\]
Then \(D(G*\mathbb Z)\) holds.
The label group and the sets can vary with the test.

First, the condition with \(D(J)\) gives \(D(G)\).
Choose a finite integral square matrix and consider any finite list of moments of its Gram matrix.
Enlarge \(F\) to include all the needed labels, inverses and partial products.
Replacing labels by \(U_g\), the normalized traces on products of bounded length approach the original group traces as \(\varepsilon\) decreases.
Indeed errors add along the product by bi-invariance, \(U_g^*\) is within \(\varepsilon\) of \(U_{g^{-1}}\), and changing a fraction of columns changes the normalized trace by at most that fraction.
Sum these estimates with the fixed coefficients of the moments.
Only the auxiliary trace on \(X\) is normalized.
The substituted integral matrices have uniformly bounded norm by the original coefficient sums and nonnegative logarithm by \(D(J)\).
Taking a sequence of tests for increasingly many moments gives weak convergence of the Gram measures on a common compact interval by polynomial approximation.
[C641 (a)](Yin_C_A0641_v1.md#singular-limits) proves the assertion even in the presence of a kernel, after dividing the resulting logarithm by two.

For the free extension, replace the label group by
\[
                            J*F(u_x:x\in X)
\]
and represent the added generator by the diagonal \(e_x\mapsto e_x u_x\).
This label group has the determinant bound by [C693](Yin_C_A0693_v1.md#subgroups-of-a-free-product).
Use any finite number of words in \(G*\mathbb Z\), writing them in reduced form.
Their evaluation is asymptotically multiplicative since each fixed reduction uses finitely many multiplications in \(G\) and cancellations of opposite powers in the new generator.
Every nonidentity reduced word involving this generator has nonidentity label on all but a proportion tending to zero of the columns.
To see this, at each intervening nonidentity \(g\in G\) exclude the columns reaching a coordinate on which \(U_g\) is the identity.
Each exclusion costs at most \(\varepsilon\), since the preceding steps on the column positions are permutations.
For the remaining columns, consecutive powers of the diagonal letters are separated by a nonidentity label of \(J\) or else have different site indices, since in the latter case the intervening \(g\) changes the site.
Thus the free letters cannot cancel.
A word entirely in \(G\) uses the original test.
This gives (4) on the free extension with the ordinary bound on the new label group, which is sufficient by the first argument.

We will also use the following sofic version, without determinant hypotheses.
If one can satisfy (4) with sofic label groups \(J\), the tested group \(G\) is sofic.
For the finite set of labels and the products needed for a fixed choice of matrices, take a permutation approximation of \(J\) on a second finite set.
Replace each entry by that permutation, taking the identity exactly.
Each column product which was correct is still correct on a proportion arbitrarily close to one of this new set.
Each changed position still moves every point above it, and each nonidentity label at a fixed position moves a proportion arbitrarily close to one.
This gives ordinary sofic approximations by first choosing (4) and then taking the second error small.
We use the [finite word convention of JZ19](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions), writing actions on the left by inversion.
For equivalence with finite tables take all partial products in the finitely generated subgroup in one direction, and evaluate fixed representatives of the finitely many tested elements in the free generators in the other.
Equality of two such representatives is one word test.
These arguments also apply to arbitrary groups by using the finitely many labels of each test.

### Products and coset actions

For (3) take a permutation approximation of \(Q\) and use the label \(j\) in every column for the element \((j,q)\).
The position is that of the approximation to \(q\), so (4) holds.
For \(L\le G\) of finite index the exact coset action on \(X=G/L\) has labels in \(L\).
Choose representatives \(r_x\) and put
\[
                 \sigma_g x=gx,\qquad b_g(x)=r_{gx}^{-1}g r_x.
\]
The rule respects products, and a column fixed with identity label forces \(g=1\).
Thus (4) applies and restriction gives the converse.
For \(L\) normal with amenable quotient use instead a finite left Følner set \(X\subset G/L\) for the required translations.
Use that same rule where both \(x,gx\in X\).
Complete each partial bijection to a permutation, choosing arbitrary labels on the remaining columns and using the identity matrix for the identity.
For each fixed product, all columns with every intermediate site in \(X\) still give the correct rule.
Their proportion can be taken arbitrarily close to one, and the same is true of the columns with the correct nonidentity test.
This proves the assertion by (4).
For an amenable action on a set, choose a finite nonempty Følner set with small sum of relative symmetric differences over the finite translation list as in C411.
Decompose it by orbits and choose a nonempty piece whose ratio is at most that of the whole set, by the weighted average.
Its orbit is \(G/L\) for the corresponding point stabilizer.
The same partial coset rule works on this piece since \(r_{gx}^{-1}gr_x\in L\) for left cosets whether or not \(L\) is normal.
The orbit and \(L\) may vary with the test as allowed in (4).

### Matching two actions of an edge group

Use [the Følner criterion](../literature/pdf/BHV08--draft-2007.pdf#page=472) throughout.
Fix an amenable group \(A\), a finite \(L\subset A\) containing the identity and an error \(\eta>0\).
Suppose two permutation models \(\sigma_i\) of \(A\), \(i=1,2\), on sets of equal cardinality are sufficiently multiplicative and separate nonidentity elements on sufficiently large finite subsets, all specified by \(A,L,\eta\).
Only ordinary sofic tests on these subsets are required.
We may repeat each model on equally many disjoint copies.
There are a bijection \(p:X_1\to X_2\) of the enlarged sets and functions \(b_i:X_i\to A\) such that for each \(a\in L\), on a proportion greater than \(1-\eta\) of \(x\in X_1\),
\[
 \begin{split}
         p(\sigma_1(a)x)&=\sigma_2(a)p(x),\\
         b_1(\sigma_1(a)x)&=a b_1(x),\qquad
         b_2(\sigma_2(a)p(x))=a b_2(p(x)).                           \tag{5}
 \end{split}
\]
Here is a finite construction.

Take a finite nonempty \(T\subset A\) with
\[
                     |T^{-1}a\mathbin{\triangle} T^{-1}|
                                  <(\eta/10)|T|\qquad(a\in L).
\]
In each model take one disjoint copy for every linear ordering of its sites.
In a copy declare the center of \(x\) to be the least site in
\[
                        \{\sigma_i(t^{-1})x:t\in T\}.
\]
Record \(b_i(x)=t\) for the chosen site, breaking any ties with a fixed order on \(T\).
For a site on which the tests for \(T^{-1}\cup T^{-1}a\) are exact and distinct elements give distinct sites, the two candidate sets at \(x,\sigma_i(a)x\) are indexed injectively by these two translates.
In the second list we use \(\sigma_i(t^{-1})\sigma_i(a)x=\sigma_i(t^{-1}a)x\).
The probability of different centers in a uniform ordering is the size of the symmetric difference divided by the size of the union.
For a common center the two indices satisfy \(b_i(\sigma_i(a)x)=a b_i(x)\).
The tests can make the exceptional site fraction less than \(\eta/10\), so across all copies each of these failures, for fixed \(a\), has fraction less than \(\eta/5\).

To match the partitions, call a site \(c\) good before repetition if the map \(g\mapsto\sigma_i(g)c\) is injective on
\(\{1\}\cup T\cup T^{-1}T\),
the inverse relations hold at \(c\) in both orders for \(t\in T\), and
\[
                   \sigma_i(t^{-1})\sigma_i(r)c=\sigma_i(t^{-1}r)c
                                                  \quad(t,r\in T).
\]
These equalities and injectivity outside an arbitrarily small proportion follow by finitely many table tests on the listed elements and their products and inverses.
Make the fraction of sites which are not good less than \(\eta/(10|T|)\).
Over a good center \(c\) the assigned sites are precisely \(\sigma_i(r)c\) for a subset of \(r\in T\), with recorded value \(r\).
Indeed \(\sigma_i(t^{-1})x=c\) implies \(x=\sigma_i(t)c\) by the inverse relation at \(c\).
The subset is exactly
\[
        U(c)=\{r\in T:c\text{ is least among the }
                         \sigma_i(t^{-1}r)c,\ t\in T\}.
\]
It is determined by the order on a copy of the same finite set \(T^{-1}T\).
Thus the frequencies of all shapes \(U(c)\) over the repeated copies of one good center agree exactly with those for every other good center in either model.
Every center, even a bad one, receives at most \(|T|\) sites by bijectivity of each \(\sigma_i(t^{-1})\).

Pair good centers in the two original sets up to the smaller count.
Over the repetitions of each such pair match the occurrences of each shape by a bijection, then match the assigned points according to their elements of \(T\).
This defines a partial bijection on whole pieces.
The unmatched fraction in either model is at most \(\eta/10\), since the number of unpaired centers is at most the larger of the two bad counts.
Complete the bijection arbitrarily.
If \(x\) belongs to a paired piece and neither exceptional case from the comparison with the translate occurs at \(x\) or at \(p(x)\), the centers are unchanged and the two recorded elements are both multiplied on the left by \(a\).
Within the paired pieces the bijection matches precisely these elements, giving all of (5).
The matched pieces used here are good so each is indexed injectively.
Discarding the exceptional cases estimated above gives (5).
In applying the bounds we may take \(0<\eta<1\).

The dependence on amenability in this particular matching is necessary.
If the second line of (5) holds on one side with arbitrarily small errors for all finite tests, the pushforward of uniform mass under \(b_i\) gives finitely supported probability functions almost invariant in \(\ell^1(A)\) under the prescribed translations.
For such a function the integral over levels of the sizes of its nonempty strict superlevel sets is one.
The integral of each translated symmetric difference is the corresponding \(\ell^1\) difference.
Taking the sum over a finite list gives a level at which the sum of boundary proportions is arbitrarily small.
This is the Følner condition.

### Models at the vertices

Let \(S_i=S(V_i)\).
The quotient \(Q_i=V_i/S_i\) is sofic.
For each finite test in it choose representatives and separate the finitely many tested nonidentity elements by a product of the given homomorphisms into sofic groups.
The product kills \(S_i\) and its target is sofic by taking products of the permutation models.
Indeed the error in a multiplication is at most the sum of the coordinate errors and a nonidentity element is detected in one coordinate.
This proves the assertion by finite tests, as in the [product argument of C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes).

Work with paths acting from right to left, so an oriented edge \(e:i\to j\) transports from the \(i\)-space to the \(j\)-space.
Write \(\iota_i,\iota_j\) for the respective maps of its group \(A_e\), distinguishing the incidences also for a loop.
The relation is
\[
                        e\,\iota_i(a)=\iota_j(a)\,e .
\]
Use the [path description and normal form in C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop), with [Diekert and Weiß, Proposition 3.7 and Corollary 3.9](../literature/pdf/DW13--arxiv-v3.pdf#page=23) and [Remark 3.13(ii)](../literature/pdf/DW13--arxiv-v3.pdf#page=25).
Thus \(G\) is the group of loops at a base vertex.
A reduced loop with a nonempty edge sequence is nonidentity, and for consecutive opposite edges in such a loop the intervening vertex element is outside the corresponding edge image.
The opposite edge has inverse transport.

For a finite test (4) in \(G\), choose loop representatives for all elements of the test, reduced for the nonidentity elements and empty for the identity.
Take finite reductions to the identity for the finitely many products \(g h(gh)^{-1}\) required in the test, where the three symbols use the chosen representatives and the inverse of a loop is the reversed loop with labels inverted.
These reductions use vertex multiplications, edge relations and removal of inverse pairs.
They exist by the defining path relations and the normal form.
Only finitely many vertices and edges, finitely many vertex labels and finitely many edge group elements occur in these choices.
Enlarge the vertex tests to include the inverses and intermediate products, and the extra finite tests required by (5) at the used incidences.

Use permutation models \(\sigma_i(g)\) obtained by mapping the vertex labels into \(Q_i\).
Take the identity exactly.
These permutations are arbitrarily multiplicative on the finite lists.
The restrictions to each edge are also sufficiently separating for (5), since \(A_e\to Q_i\) is injective.
No separation in the vertex permutation model is required for elements of \(S_i\).
Take disjoint repetitions to give all vertex sets a common size, using for instance a common multiple of the finitely many sizes.
Repeat once more over all orderings as in (5).
Use the same enlarged models at every incidence, allowing the recorded functions and bijections to be chosen separately for each edge.

### The two labelled actions on an edge

Use as label group \(J\) the free product of the finitely many used vertex groups and the free group on one letter \(u_e\) per used unoriented edge, with \(u_{e^{-1}}=u_e^{-1}\).
This has \(D(J*\mathbb Z)\) by [C693](Yin_C_A0693_v1.md#statement) and the vertex hypotheses.
At vertex \(i\) use the matrix \(U_i(g)\) with permutation \(\sigma_i(g)\) and constant label \(g\) in the corresponding vertex factor of \(J\).
For \(e:i\to j\) use the bijection \(p\) from (5) with label on the column \(x\) given by
\[
                      \iota_j(b_j(p x))\,u_e\,\iota_i(b_i(x))^{-1}.   \tag{6}
\]
Here \(b_i,b_j\) are the two functions of that edge model.
Use the adjoint matrix for the reverse edge.

Denote this transport by \(T_e\).
On every \(x\) in (5) the columns of \(T_e U_i(\iota_i(a))\) and \(U_j(\iota_j(a)) T_e\) coincide.
Their positions coincide by the first line of (5).
For the first matrix the label is
\[
   \iota_j(a b_j(p x))\,u_e\,\iota_i(a b_i(x))^{-1}\iota_i(a)
      =\iota_j(a)\iota_j(b_j(p x))\,u_e\,\iota_i(b_i(x))^{-1},
\]
which is the label for the second matrix.
The reverse relation has the same error by taking the inverse transport and using bi-invariance of the distance.
Vertex multiplications cost just their permutation errors.
Treating a vertex inverse as the inverse matrix instead costs at most the error for multiplication to the identity.
Since there are only finitely many operations in the chosen reductions, these errors can be made so small that every required product has error less than \(\varepsilon\) in (4).

Every reduced nonidentity loop has a nonidentity entry in the label group on **each** column, even where an edge matching fails.
For a loop with no edge the label is the original nonidentity vertex element.
Otherwise follow a column through the path, retaining the ordered sequence of free edge letters in (6).
Consecutive opposite free letters are separated by a product of a vertex element outside the edge image with elements of that image on both sides.
This product is nonidentity.
Consequently no first cancellation of opposite free letters is possible in the free product normal form.
Other consecutive letters with no intervening vertex element form reduced words in the free group.
Thus a nonempty edge word cannot disappear.
This proves (4), and hence (1), with inverse orientations and loops included.
The reverse implication to the vertex tests follows from the vertex inclusions and the reduced form for free products after adjoining one more generator.

### The quotient by the normal closure

Let \(N\) be the normal closure on the right of (2).
It lies in \(S(G)\) since any homomorphism to a sofic group kills \(S_i\) on restriction.
By the path or spanning tree presentation, \(G/N\) is exactly the fundamental group obtained by replacing the vertex groups by \(Q_i\) and composing the edge maps with the quotient maps.
Indeed adding the indicated vertex relations imposes precisely those quotients and leaves the path relations with their projected labels.
All the new edge maps are injective.
Run the construction just given on this new graph, using the sofic vertex groups themselves in the permutation models.
In this application the label group is a free product of finitely many sofic groups and a finitely generated free group, so is sofic by [Elek and Szabó, Theorem 1](../literature/pdf/ES10--arxiv-v2.pdf#page=2) with trivial edge group.
One may apply that result just to countable groups by restricting the finitely many tested labels in each free factor to their finitely generated subgroup.
The free group itself has the separating finite quotients described in [C693](Yin_C_A0693_v1.md#free-groups-and-finite-index).
We use here the sofic version of (4), with no determinant hypothesis on the vertices.
It follows that \(G/N\) is sofic, proving the reverse inclusion \(S(G)\le N\).

### Extent of the edge condition

Given a possibly nonsofic group \(V\) with \(D(V*\mathbb Z)\) and any amenable group \(A\), the two copies of \(V\times A\) can be amalgamated over their common \(A\), also after moving the embeddings by automorphisms of the vertex groups.
Indeed \(A\) is sofic, as seen by restricting translations to finite Følner sets as in the coset argument with trivial subgroup.
Now use (3), the projections onto \(A\) and (1).
The matching proof also allows several unrelated amenable subgroups detected in different sofic quotients.
For an edge group meeting a vertex \(S_i\) nontrivially, the separation in (5) cannot be obtained from those quotient maps.
Equation (2) is not being used to assume that separation for the original graph.

## Current assessment

[Selected decision](#decision-reviewed-amenable-edges)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:11 |
| status | open |
| reason | The candidate argument uses the entire vertex groups as labels and obtains edge matching by disjoint repetitions over orderings. Both the finite action construction and its application to arbitrary graphs require review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral determinant bound after adjoining a free generator, the intersection of kernels of maps to sofic groups, direct products, finite index, amenable quotients and actions. |
| argument | [Argument](#argument) | Labelled permutation approximation, free letter separation, finite partitions of the edge actions and labelling a reduced loop. |
| argument | [Edge models](#matching-two-actions-of-an-edge-group) | Simultaneous matching of positions and group entries, and necessity of the Følner condition for the stated labellings. |
| dependency | [C693](Yin_C_A0693_v1.md#statement) | The free product operation and adjoining further free generators. |
| dependency | [C641](Yin_C_A0641_v1.md#singular-limits) | Upper semicontinuity of the singular logarithmic integral for the Gram measures. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Path groups and preservation of nonempty reduced edge sequences. |
| dependency | [Diekert and Weiß](../literature/pdf/DW13--arxiv-v3.pdf#page=23) | Proposition 3.7, Corollary 3.9 and [Remark 3.13(ii)](../literature/pdf/DW13--arxiv-v3.pdf#page=25) for arbitrary graphs. |
| dependency | [Elek and Szabó](../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1 with trivial edge group in the proof of (2). Theorem 2 is a comparison only. |
| dependency | [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Product of finite permutation models and subgroup restriction. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Sofic approximation convention. |
| dependency | [C411](Yin_C_A0411_v1.md#ranks-subgroups-and-quotient-classes) | Amenable action by the simultaneous Følner test and the single orbit reduction. |
| dependency | [Bekka, de la Harpe and Valette](../literature/pdf/BHV08--draft-2007.pdf#page=472) | G.5.1 for amenability and finite Følner sets. |
| support | [Collins and Dykema](../audits/literature/CD11/Yin_U001.md#hnn-soficity) | Corollary 3.6 at the stated scope for the sofic comparison. |

### Decision reviewed-amenable-edges

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:25 |
| status | proved |
| reason | The label construction gives the required overlap at every incidence and simultaneous separation of reduced loops. The kernel identity needs no hypothesis on determinants. I accept the result with the stated restriction on edge groups. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral determinant bound after adjoining a free generator, the intersection of kernels of maps to sofic groups, direct products, finite index, amenable quotients and actions. |
| argument | [Argument](#argument) | Labelled permutation approximation, free letter separation, finite partitions of the edge actions and labelling a reduced loop. |
| argument | [Edge models](#matching-two-actions-of-an-edge-group) | Simultaneous matching of positions and group entries, and necessity of the Følner condition for the stated labellings. |
| dependency | [C693](Yin_C_A0693_v1.md#statement) | The free product operation and adjoining further free generators. |
| dependency | [C641](Yin_C_A0641_v1.md#singular-limits) | Upper semicontinuity of the singular logarithmic integral for the Gram measures. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Path groups and preservation of nonempty reduced edge sequences. |
| dependency | [Diekert and Weiß](../literature/pdf/DW13--arxiv-v3.pdf#page=23) | Proposition 3.7, Corollary 3.9 and [Remark 3.13(ii)](../literature/pdf/DW13--arxiv-v3.pdf#page=25) for arbitrary graphs. |
| dependency | [Elek and Szabó](../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1 with trivial edge group in the proof of (2). Theorem 2 is a comparison only. |
| dependency | [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Product of finite permutation models and subgroup restriction. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Sofic approximation convention. |
| dependency | [C411](Yin_C_A0411_v1.md#ranks-subgroups-and-quotient-classes) | Amenable action by the simultaneous Følner test and the single orbit reduction. |
| dependency | [Bekka, de la Harpe and Valette](../literature/pdf/BHV08--draft-2007.pdf#page=472) | G.5.1 for amenability and finite Følner sets. |
| support | [Collins and Dykema](../audits/literature/CD11/Yin_U001.md#hnn-soficity) | Corollary 3.6 at the stated scope for the sofic comparison. |
| support | [Jaikin-Zapirain](../literature/pdf/JZ19b--author.pdf#page=35) | Lemma 10.6 and [Proposition 10.8](../literature/pdf/JZ19b--author.pdf#page=37) for approximation by labelled permutations, using total mass \(n\) and the upper bound \(n\log M\) on the positive part for support in \([0,M]\) with \(M\ge1\). See also [Section 12.1](../literature/pdf/JZ19b--author.pdf#page=44). |
| support | [Schick](../literature/pdf/Sch01--arxiv-v2.pdf#page=6) | Theorem 1.21 under the [erratum](../literature/pdf/Sch01--arxiv-v2.pdf#page=27) for ordinary determinant bounds and normal amenable quotients. The free extension and general action need the argument here. |
| review | [R646](../audits/reviews/Yin_R_A0646_v1.md#finding) | Independent review of the entire argument, both model transfers, all stated consequences and the scope of the comparisons. |
