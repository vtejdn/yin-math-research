---
author: Yin
---

# Arbitrary strict width deficits with finite presentations and left-orderable kernels

On 16 December 2026 UTC I investigated [the retractive extensions in S46](../strategies/Yin_S_A0046.md#question-and-criterion) for [A0008](../tasks/Yin_T_A0008_v2.md#original-question).
In [C739](Yin_C_A0739_v1.md#statement) the lamp that is torsion-free contains a congruence subgroup construction.
Its torsion-freeness does not give a left order.
Here the same full triangle lift as in [C740](Yin_C_A0740_v1.md#the-extension-and-its-action) works at **every** prime, with no change of the lamp group.
The two generating rotations have different orders modulo the center.
Powers relatively prime to one of these orders still force the same rank bound, without assuming conjugacy to those powers.
A finite set of group identities then allows replacement of the infinite collection of commutations by a finite collection of orbits of relations.

## Statement

Let \(p\) be prime and \(G\) any discrete group.
Use left convolution, regular trace summed on matrix diagonals, and the [coset comparisons of C739 (3)](Yin_C_A0739_v1.md#statement) for Sylvester matrix ranks on \(\mathbb F_pG\).
Take any list of subgroups \(L\le G\) for the comparisons, allowing all subgroups.
Optionally prescribe also
\[
                        r(\bar T)\le \operatorname{rk}_G T           \tag{1}
\]
for any list of integral matrices over \(G\), allowing all finite rectangles.
Suppose no single rank meets these requirements.
Then there is a split extension \(W\to G\) with left-orderable kernel, with the following properties.

* The group \(W\) has a presentation over \(G\) with finitely many new generators and finitely many new relations.
  In particular it is finitely generated or finitely presented whenever \(G\) is, respectively.
* Stable finiteness of \(R[W^m]\) is equivalent to that of \(R[G^m]\) for every \(m\ge1\) and every associative coefficient ring \(R\) with identity.
  Coefficients commute with group elements.
  Torsion-freeness, diffuseness and left orderability each pass from \(G\) to \(W\).
* Over \(W\) there is a square integral matrix \(S\) of some size \(h\) with
  \[
                   S\equiv I_h\bmod p,\qquad
                   \operatorname{rk}_W S<h .                        \tag{2}
  \]
  Thus \(W\) fails \(\mathrm{EF}_p\) and \(D\) with the eigenvalue and logarithm consequences of [C739](Yin_C_A0739_v1.md#a-finite-comparison-certificate).

The conclusion holds in particular given (1) of [C740](Yin_C_A0740_v1.md#statement) with just \(w<d\), including arbitrary finite field extensions of \(\mathbb F_p\).
For this application **none** of the extra bounds (1) here is required.
More generally, one may use blocks over different subgroups \(H_i\) with epimorphisms to \(\mathbb Z\), as long as each block has an invertible leading coefficient after possible row and column multiplication by group elements, and the sum of their sizes exceeds the factorization width.
Unlike C740, we give no bound \(2a_0d\) on the size of the witness.

The single group \(B=\Gamma(2,3,7)\) of [C740](Yin_C_A0740_v1.md#the-extension-and-its-action) can also replace either lamp in the rank and comparison conclusions of C739, including the regular action with locally finite stabilizers in the coset tests and the quantitative bound on completed expressions there.
For the regular action the conclusion (2) therefore holds already on \(B\wr G\) if the rank requirements fail for that list.
The finite presentation assertion concerns the replacement \(W\), which need not be the wreath product.

Consequently, if the implication \(\mathrm{SF}_+^\infty\Rightarrow\) [the modular inverse test of C738](Yin_C_A0738_v1.md#statement) holds throughout the finitely presented diffuse groups, then on **each** finitely presented diffuse group with \(\mathrm{SF}_+^\infty\) one has the consistent symmetric multiplicative family satisfying all the comparisons and (1) on every direct power.
The same is true with left orderability, torsion-freeness or no restriction in place of diffuseness, and with finite generation or no finiteness restriction in place of finite presentation.
If a group with the stable finiteness property violates this necessary condition, an extension of a power as above gives the separation including failure of evaluation faithfulness.
The premise on stable finiteness of a proposed base remains necessary for this argument.

## Powers of the two rotations

Write \(a,b\) for the two generators of \(B\) above.
We use its finite presentation, perfectness, residual finiteness, left order and the integral matrix \(P\) of size two with augmentation \(I_2\) and regular rank one in [C740 (4)](Yin_C_A0740_v1.md#the-extension-and-its-action).
For odd \(p\) take \(w=a\), and for \(p=2\) take \(w=b\).
Write \(l=2,3\) respectively, so \(w^l\) is central.

Use the direct sum \(B^{(X)}\) and its semidirect product with \(G\) for \(X\) as in C739.
For a fixed finite coset test use its disjoint sets \(D_{x,i}\) of sites for the different positions \(x\) and indices \(i\), with \(w_{x,i}\) equal to \(w\) on that set.
We first handle the copies of prescribed orbits and the infinite regular case.
The finite regular case uses exactly the finite group argument in [C739](Yin_C_A0739_v1.md#integral-tests-in-the-lamps).
For distinct \(x,y\), put \(a_i=w_{x,i}-w_{y,i}\).
For every \(n\ge0\), in the modular group algebra,
\[
                     a_i^{p^n}=w_{x,i}^{p^n}-w_{y,i}^{p^n}.
\]
Fix a site of \(D_{x,i}\).
The normal closure of the ratio \(w_{x,i}^{p^n}w_{y,i}^{-p^n}\) inside the groups at these sites contains **all** of \(B\) at that one site.
Indeed commuting the ratio with elements \(u\) there gives the commutators \([w^{p^n},u]\) at that site only.
In the quotient of \(B\) by their normal closure \(w^{p^n}\) and \(w^l\) are central, so \(w\) is central by coprimality.
The group is generated by \(w\) and just one other element, hence this quotient is abelian and trivial by perfectness.

Moreover the commutators depend only on \(p^n\bmod l\).
It follows that each entry of \(I_2-P\) at the chosen site is, after reduction, a sum of a bounded number of two-sided multiples of \(a_i^{p^n}\) by group elements of the indicated sites and scalar coefficients.
The bound is independent of \(i,n\).
Indeed the entries are sums of differences of group elements from the identity.
Use words in conjugates of the displayed commutators and their inverses for the finitely many differences needed and each of the finitely many residue classes.
Expand differences of products.
Each commutator is itself the commutator with the ratio, and the ratio minus one is a right unit multiple of \(a_i^{p^n}\).

## A uniform row estimate

In the whole semidirect product require only the prescribed bounds (1) and the upper bound **one** on the rank of the reduction of each external product of copies of \(P\) on distinct individual sites.
Those are valid regular upper bounds by (4) of C740 and multiplication of regular ranks on external products.
Let \(r\) be any Sylvester rank with those bounds.
In the notation of [C739 (6)](Yin_C_A0739_v1.md#a-scalar-over-a-finite-field-extension), put
\[
                  z_m(n)=r(a_1^{p^n},\ldots,a_m^{p^n}),\qquad
                  z_m=\lim_{n\to\infty} z_m(n)=R(a_1,\ldots,a_m).
\]
Here the limit exists by monotonicity on all positive integer powers and restriction to a cofinal subsequence.

The [row argument of C739](Yin_C_A0739_v1.md#rows-of-commuting-differences) now gives for all \(m,t\ge1\) and \(n\ge0\)
\[
          2^t\le 2^t z_m(n)+M_t(z_{m+t}(n)-z_m(n))+1,               \tag{3}
\]
with \(M_t\) independent of \(m,n\).
Use the external product on one chosen site at each of \(m+1,\ldots,m+t\) in place of its test \(P\).
The terms of the difference from the identity are bounded in number for fixed \(t\) by the uniform expansion just proved.
Their group multipliers commute with the first \(m\) entries since the sites are disjoint.
Thus each new single-term column increases rank by at most \(z_{m+t}(n)-z_m(n)\), and the last summand in (3) uses exactly the imposed rank bound one.

First send \(n\) to infinity, then send \(m\) to infinity with \(t\) fixed.
The increasing sequence \(z_m\) has a limit \(z\le1\) and \(2^t\le2^t z+1\).
Thus \(z=1\).
This replaces the simultaneous power conjugations in C739.
The [selection argument C739 (7)–(8)](Yin_C_A0739_v1.md#a-scalar-over-a-finite-field-extension) uses exactly this lower bound on \(R\), commutation and the site transport.
It gives commuting scalar labels after a finite field extension with differences arbitrarily close to full rank simultaneously in the finite test.
The restriction to \(\mathbb F_pG\) thus satisfies all the required coset comparisons, as well as (1).
The rest of the [coset and power conclusions of C739](Yin_C_A0739_v1.md#cosets-and-direct-powers) follows unchanged when one assumes its modular inverse test on the extension.
This proves the assertion for \(B\) in place of the earlier lamps.

Under the premise of the present statement such a restricted rank cannot exist.
Thus there is no rank on the semidirect product with just the indicated upper bounds.
The [finite comparison certificate of C739](Yin_C_A0739_v1.md#a-finite-comparison-certificate) gives finite matrices
\[
              S=U T V\equiv I_h\bmod p,\qquad \alpha(T)<h ,          \tag{4}
\]
where \(T\) is a block sum of the external products above with cost one each, identities with cost their sizes and, if prescribed, matrices of (1) with cost their regular ranks in \(G\).
Indeed the list used for the dominated functional there need only be closed under block sum with additive costs and include the identities.
For real costs the same rational order comparison applies, since clearing a rational multiple of the order unit repeats each additive cost the same integer number of times.
The strict inequality suffices for both integer choices in the triangular shift.
This yields (2) on the current group.

## Graph products with a finite set of edge orbits

We explain how to retain (4) in a group with finitely many additional generators and relations.
Use an untwisted graph product of copies of \(B\), where the groups at distinct sites commute when the sites are adjacent and there are no other relations between sites.
For a graph with a \(G\)-action the semidirect product has these additional data in a presentation over \(G\).

* Use one presentation of \(B\) for each orbit of vertices.
* At the chosen vertex of each orbit require its generators to commute with generators of the stabilizer.
* For representatives of the orbits of edges require the transported generators of the two vertex groups to commute.

Here transport uses conjugation by elements of \(G\) giving the required vertices.
The stabilizer relations make transport independent of the choice.
These relations hold in the semidirect product and conversely define a homomorphism from each vertex group respecting all commutations and the \(G\)-action.
They therefore give the presentation.
In particular it is finite over \(G\) for finitely many vertex and edge orbits with finitely generated vertex stabilizers.

Start with the complete graph, giving the direct sum used in (4).
Choose representative words for the finitely many labels of (4), writing the middle block products using their actual sites.
For the identity in the modular group algebra keep finitely many derivations of group equalities that witness cancellation or equality to the desired coefficients.
Such a list exists by grouping the finite sums by the group element they represent and using the normal closure description of equality in a presentation.
Only finitely many orbits of vertices, stabilizer relations and edge relations occur.
Keep these orbits, including those of the sites in all the chosen words and products.
At each retained base vertex replace its stabilizer \(L\) by the subgroup \(L_0\le L\) generated by the finitely many stabilizer elements actually used there.
Take the resulting new orbit \(G/L_0\), mapping to the old orbit.
Each retained edge relation between two transported copies specifies an edge on the new orbits by the very same transport words.
Add all \(G\)-translates of these finitely many edges.
For every individual external product of \(P\)'s used in \(T\), include also the finitely many pairwise edges of its chosen transported sites, and their translates.
Different original sites stay distinct by the equivariant map, so none of the required edges is a loop.
This gives a graph with the asserted finiteness properties.
The chosen derivations still hold over the new presentation, giving (4) with labels lifted by their words.
We only had to retain equalities, as any additional merging of modular coefficient sums would also preserve a matrix identity.

Each product of \(P\)'s is still on a direct product of distinct copies of \(B\).
Indeed deleting the complement of the corresponding complete subgraph is a retraction.
Its rank is still one by coset decomposition, and every group-ring matrix from \(G\) keeps its regular rank by the splitting.
We have retained (2) since \(S\) factors through \(T\) of rank at most \(\alpha(T)\).

## The kernel and the stable finiteness tests

We include the relevant graph product facts.
Compare the general [residual theorem of Berlai and Ferov](../literature/pdf/BF16--arxiv-v2.pdf#page=1) for the residual finiteness assertion.
Delete a vertex with group \(A\), let \(D\) be the remaining graph product and \(L\le D\) the subgroup on the neighbors, which is a retract by deletion.
The whole graph product is
\[
                       \left(*_{D/L} A\right)\rtimes D .           \tag{5}
\]
Indeed \(D\) permutes the factors by the left action.
The presentation has \(D\), the base copy of \(A\) and precisely the commutations of \(A\) with \(L\), by the same verification as for the vertex orbits above.
This proves (5).

For finite graphs induction and [C740](Yin_C_A0740_v1.md#free-products-and-finite-sets-of-factors) now give left orderability and residual finiteness.
For the latter, separate elements visible in \(D\) there.
For a nonidentity free product word preserve its finitely many distinct cosets in a finite quotient \(D'\) with subgroup \(L'\) the image of \(L\).
Indeed for finitely many \(g\notin L\), take a finite quotient map \(\phi\) distinguishing each \(g\) from its retraction \(r_L(g)\).
Use the joint image under \((\phi,\phi r_L)\), in which the image of \(L\) is diagonal while the specified elements are not.
Take as \(g\)'s the differences of representatives of distinct cosets.
The map to the product in (5) with \(D',L'\) now preserves the nonidentity word.
That product is residually finite by the free product and finite-index arguments of C740.
For infinite graphs each finite set of elements lies in a retract on finitely many vertices.
This proves residual finiteness and also left orderability, for instance by the diagonal embedding in the product of all those finite graph groups.

Apply [C701](Yin_C_A0701_v1.md#examples-and-products) to the graph product kernel.
On a direct power one uses the disjoint copies of the vertex set with all possible edges between different copies.
The kernel on any finite set is residually finite and the pointwise stabilizer acts trivially there.
Thus its product with that stabilizer has stably finite group ring whenever the original power of \(G\) does, by the finite quotient argument of [C740](Yin_C_A0740_v1.md#stable-finiteness-with-the-prescribed-twists).
The converse is by subgroup inclusion.
The other group properties pass by the extension arguments of C740, and the spectral assertions follow from (2) by C739.

## Width and the conditional implication

In the stated width test replace field coefficients by their multiplication matrices over \(\mathbb F_p\).
This preserves invertibility of a leading coefficient and multiplies both dimensions and widths by the same degree.
For any rank satisfying the comparisons with each character kernel, [C704](Yin_C_A0704_v1.md#ranks-on-the-stabilizers-and-leading-coefficients) at the first precision gives full rank on every block separately.
The lowest coefficient works by reversing the character.
In the two-degree case of C740 use the identity at exponent zero and the support at exponent one.
When \(C_i=0\) the block is already the identity, and otherwise its character is onto.
Hence full block sum rank contradicts the strict width by the product inequality.
This proof drops (1).

Finally, if every power admits a rank with (1) and all the coset comparisons then the multiplicative choice follows by [C739 part 3 and its proof](Yin_C_A0739_v1.md#cosets-and-direct-powers).
Only existence in each degree was used in that conditioning argument.
Thus failure of the simultaneous family implies the premise of the present result on some power.
The classes in the statement are closed under finite direct products and under the indicated extension at the corresponding finiteness level.
This proves the conditional implications.

## Current assessment

[Selected decision](#decision-reviewed-strict-deficits)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:52 |
| status | open |
| reason | The same perfect lamp can serve all primes once the row proof is uniform on powers. Check this uniformity, the restricted costs and the graph on the refined vertex orbits, including the strict width case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both kinds of rank restrictions, the finite extension of the presentation, orders and stability, the strict width and the universal implications with their exact classes. |
| argument | [Rotations](#powers-of-the-two-rotations) | The union of the two prime ranges, normal generation by commutators and uniformity. |
| argument | [Rows](#a-uniform-row-estimate) | Three limits, restricted costs, and the proof with any list of integral upper bounds. |
| argument | [Presentation](#graph-products-with-a-finite-set-of-edge-orbits) | Lifting the finite identities, stabilizers, the new edge orbits, and the exact costs of the retained tests. |
| argument | [Kernel](#the-kernel-and-the-stable-finiteness-tests) | The decomposition, left orders, residual finiteness and the powers of the extension. |
| argument | [Width](#width-and-the-conditional-implication) | Coefficient restriction, leading term criterion and the failure of simultaneous ranks in one degree. |
| dependency | [C740](Yin_C_A0740_v1.md#the-extension-and-its-action) | Triangle group, unit augmentation test, order, finite quotient and extension arguments. |
| dependency | [C739](Yin_C_A0739_v1.md#statement) | Site and rank constructions, conditioning, finite comparison certificate and logarithms. |
| dependency | [C701](Yin_C_A0701_v1.md#statement) | Deletion on graph products and stable finiteness. |
| dependency | [C704](Yin_C_A0704_v1.md#ranks-on-the-stabilizers-and-leading-coefficients) | Leading coefficient through a cyclic quotient. |
| support | [BF16](../literature/pdf/BF16--arxiv-v2.pdf#page=1) | Prior graph product theorem for residual properties. |

### Decision reviewed-strict-deficits

| Field | Value |
| --- | --- |
| date | 2026-12-16T04:00 |
| status | proved |
| reason | The independent review verifies the uniform power argument and the finite relative presentation for the replacement action. The prior graph product results have been located explicitly, including the order and absolute finiteness arguments and the correct page of Theorem A. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both kinds of rank restrictions, the finite extension of the presentation, orders and stability, the strict width and the universal implications with their exact classes. |
| argument | [Rotations](#powers-of-the-two-rotations) | The union of the two prime ranges, normal generation by commutators and uniformity. |
| argument | [Rows](#a-uniform-row-estimate) | Three limits, restricted costs, and the proof with any list of integral upper bounds. |
| argument | [Presentation](#graph-products-with-a-finite-set-of-edge-orbits) | Lifting the finite identities, stabilizers, the new edge orbits, and the exact costs of the retained tests. |
| argument | [Kernel](#the-kernel-and-the-stable-finiteness-tests) | The decomposition, left orders, residual finiteness and the powers of the extension. |
| argument | [Width](#width-and-the-conditional-implication) | Coefficient restriction, leading term criterion and the failure of simultaneous ranks in one degree. |
| dependency | [C740](Yin_C_A0740_v1.md#the-extension-and-its-action) | Triangle group, unit augmentation test, order, finite quotient and extension arguments. |
| dependency | [C739](Yin_C_A0739_v1.md#statement) | Site and rank constructions, conditioning, finite comparison certificate and logarithms. |
| dependency | [C701](Yin_C_A0701_v1.md#statement) | Deletion on graph products and stable finiteness. |
| dependency | [C704](Yin_C_A0704_v1.md#ranks-on-the-stabilizers-and-leading-coefficients) | Leading coefficient through a cyclic quotient. |
| support | [BF16](../literature/pdf/BF16--arxiv-v2.pdf#page=1) | Prior graph product theorem for residual properties. |
| review | [R692](../audits/reviews/Yin_R_A0692_v1.md#finding) | All assertions, arguments and specified inputs. The following precedents cover the individual graph product properties. |
| support | [BF16, Theorem A](../literature/pdf/BF16--arxiv-v2.pdf#page=2) | The full theorem, with [Fact 2.2 and Lemma 3.2](../literature/pdf/BF16--arxiv-v2.pdf#page=4) on pp. 4–5 for deleting one vertex and the diagonal separation of a retract. |
| support | [AM15](../literature/pdf/AM15--arxiv-v3.pdf#page=22) | Corollary 5.13 on the equivalent right-order assertion. |
| support | [KM16](../literature/pdf/KM16--arxiv-v5.pdf#page=6) | Theorem 2.4 and Lemma 2.5 on absolute presentation and generation of graph-wreath products. |
