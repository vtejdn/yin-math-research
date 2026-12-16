---
author: Yin
---

# Independent review of strict width deficits and finitely presented extensions

## Finding

At 2026-12-16T03:57 UTC I independently reviewed for Yin the full [C741 v1 proposal](../../claims/Yin_C_A0741_v1.md#decision-initial) at Git blob `058cf4921e02a4eb1fd0fa7bd9fbb929d328e614`.
I worked in a separate agent context and had no part in developing the proof.
I formed my first findings from the fixed proposal, the relevant questions in [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) and [A0006 v2](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions), applicable rules, necessary upstream proofs and source checks before consulting the earlier independent findings.
No proposer dialogue, author defenses, strategy discussions or drafts entered the review.

The argument establishes the stated implications, including every strict deficit \(w<d\), for each fixed prime.
It preserves the stable finiteness test at each power and gives a relative finite presentation without requiring finite generation of the original stabilizers.
The result supplies neither a base group realizing the conditional separation nor a bound on the new witness size in terms of \(2a_0d\).
I found no unresolved mathematical reliance.
The attribution findings below identify the known graph product results separately.
This review makes no completion assessment for either Task.

### The triangle lift and the power estimates

The group in [C740](../../claims/Yin_C_A0740_v1.md#the-extension-and-its-action) has \(z_0=b^{-1}a\) and central \(a^2=b^3=c\).
The images of \(a,b\) are rotations of orders two and three around distinct vertices.
An element centralizing both in the projected group fixes both centers and is the identity, so the orders modulo the center are indeed two and three.
The two relator rows of [C560](../../claims/Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation) have exponent determinant \(-1\), giving perfectness and the integral change of rows to augmentation \(I_2\).
The difference column annihilated by those rows has rank one since \(a-1\) is injective, and the entry \(1+a\) is also injective since \(a\) has infinite order.
Thus the changed matrix \(P\) has rank exactly one for the trace summed on the diagonal.

For any chosen site of \(D_{x,i}\), let \(q_i=w_{x,i}^{p^n}w_{y,i}^{-p^n}\).
The disjoint supports permit Frobenius on the two commuting entries, and \(q_i-1=a_i^{p^n}w_{y,i}^{-p^n}\).
For \(u\) at that site the commutator with \(q_i\) is supported there alone.
Factoring the site group by the normal closure of all these commutators makes both \(w^{p^n}\) and \(w^l\) central.
The choice \(l=2\) for odd \(p\) and \(l=3\) for \(p=2\) gives \(\gcd(l,p^n)=1\), including \(n=0\).
Thus the images of the two generators commute, making the quotient abelian and hence trivial by perfectness.

Changing \(p^n\) by a multiple of \(l\) leaves each site commutator unchanged since \(w^l\) is central.
For each residue attained by \(p^n\) one can therefore fix words in finitely many conjugates of these commutators and their inverses for the finitely many labels of \(I_2-P\).
In expanding their differences from the identity one uses
\[
 [q_i,u]-1=(q_i-1)u q_i^{-1}u^{-1}-u(q_i-1)q_i^{-1}u^{-1}.
\]
The number of terms is independent of \(i,n\), even though the group labels themselves can change.
Zero augmentation converts each entry into a sum of the required differences.
The expansion uses only sites of that index and needs no conjugacy of \(w\) to its powers.

### Rows, scalar selection and the regular action

For \(t\) new indices use one site each, so their product of copies of \(P\) has size \(2^t\) and regular rank one by the tensor product of range projections and right coset decomposition.
Telescoping its difference from the identity and expanding the other \(P\) factors costs at most a fixed \(M_t\) single terms.
On the \(2^t\) diagonal copies of the old row, adjoining one such term costs at most \(z_{m+t}(n)-z_m(n)\).
Indeed right units and nonzero scalars may be removed, and undoing the left multiplier on the affected row allows restoration of its old columns by right multiplication since the supports are disjoint.
[C673 (6)](../../claims/Yin_C_A0673_v1.md#elementary-matrix-comparisons) gives the same upper bound after other columns have been appended.
Together the new difference columns and the product matrix span the identity by addition, which proves (3).

For fixed \(m\), increasing a common positive exponent factors the row through the preceding row by right diagonal multiplication.
The \(p^n\) are cofinal, so the first limit is the quantity in [C739 (6)](../../claims/Yin_C_A0739_v1.md#a-scalar-over-a-finite-field-extension).
The limiting \(z_m\) increase and are bounded by one.
At fixed \(t\), the difference \(z_{m+t}-z_m\) then tends to zero, giving \(1-z\le 2^{-t}\).
This proves \(z=1\) without interchanging limits or bounding \(M_t\) uniformly in \(t\).

For a finite comparison, disjoint sites exist in the copies of \(G/L\).
In the infinite regular case the finitely many transport elements generate a finite subgroup of the locally finite \(L\), and successive translates avoid finitely many collisions.
Using [C739 (7)–(8)](../../claims/Yin_C_A0739_v1.md#a-scalar-over-a-finite-field-extension) for each pair, the expected limiting rank of the common linear combination is at least \((1-1/|K|)^{m-1}z_m\) for that pair.
First choose a common \(m\), then a large finite extension \(K\), and sum the deficiencies over all pairs.
One coefficient choice works for all pairs, including the vacuous case of a single position.
Rank at exponent one dominates the limiting rank.
Conjugation transports the resulting labels because the same coefficients were used at every position.
[C704 (5)–(7)](../../claims/Yin_C_A0704_v1.md#a-change-of-basis-using-commuting-group-elements) therefore give the two comparisons with errors tending to zero.
Representing \(K\) by multiplication matrices and dividing by its degree keeps the two endpoint ranks over the prime field fixed.
Empty support is immediate.
For finite \(G\) in the regular case the normalized modular regular rank already satisfies the comparisons by the [finite group calculation](../../claims/Yin_C_A0739_v1.md#integral-tests-in-the-lamps) and every integral upper bound by reduction of minors.
No infinite family of disjoint translates is needed there.

Under the modular inverse test on the wreath extension, [C738 part 1](../../claims/Yin_C_A0738_v1.md#the-identity-comparison-on-one-group) supplies all integral bounds at once.
With the trivial stabilizer available, a singleton input and the \(s\) output sites of a nonzero scalar force rank at least \(1/s\).
Restriction gives the same finite subgroup values, Følner limits and faithfulness as in [C739](../../claims/Yin_C_A0739_v1.md#cosets-and-direct-powers).
The border comparison [C738 (10)](../../claims/Yin_C_A0738_v1.md#the-bordered-matrix) transfers the bound after dividing to the first nonzero completed digit, with the pivot hypothesis inherited from the extension.
The completed-zero implication in that argument still uses \(D(G)\).

### Restricted costs and finite presentations

In the cases requiring disjoint translates, even without the modular inverse hypothesis, any rank satisfying just the external product bounds and the prescribed integral bounds would give the forbidden rank by restriction.
For a finite group in the regular case the premise of infeasibility is impossible.
The [certificate argument of C739](../../claims/Yin_C_A0739_v1.md#a-finite-comparison-certificate) works with the additive cost of each chosen block presentation.
Indeed, if \(bu\le[\bar T]\) implied \(b\le\alpha(T)\) for positive integers \(b\), repeating the blocks clears any rational denominator without changing the inequality per copy.
In the infimum of [C738](../../claims/Yin_C_A0738_v1.md#the-identity-comparison-on-one-group), identities supply finite trials and \(x\ge-mu\) implies \(\alpha(T)\ge l-am\) whenever \(ax+lu\le[\bar T]\).
The same comparison and identity trials give \(c(bu)=b\) for every rational \(b\).
Repetition and block sums give rational homogeneity and subadditivity, so the dominated extension gives a positive normalized rank satisfying every proposed bound.
This contradiction produces a comparison with strict excess \(h_0-\alpha(T)>0\).
Only the coefficient of the order unit needed denominator clearing.
For the stabilization in [C662 (5)](../../claims/Yin_C_A0662_v1.md#passing-to-an-additive-state), take \(j\) large enough for \(aj(h_0-\alpha(T))>l_0\).
Then \(m\) can absorb the fixed excess number of copies in [C662 (3)](../../claims/Yin_C_A0662_v1.md#shifting-the-two-parts-of-the-diagonal).
The inverse of the resulting unitriangular matrix can be absorbed into an outside multiplier before integral lifting.
This proves (4) even for real costs and an infinite list of tests.

In the relative presentation a vertex lift by \(g\) is independent of the representative because the base copy commutes with the stabilizer.
Transporting all generator commutations for one edge per orbit therefore imposes precisely the required edge commutations, including when a group element interchanges the ends.
Conversely the transported copies define the inverse homomorphism on the graph product and respect the action.
For (4), expand each coefficient using fixed words, keeping the site words for each factor of each external product.
Group equalities identifying the terms with their chosen representatives suffice for all modular cancellations and for the identity coefficient.
Each equality uses only finitely many conjugates of defining relators.
Retaining all vertex orbits occurring in these words and proofs and generating each \(L_0\) by the used stabilizer elements keeps all the chosen stabilizer relators valid.
Each required edge lifts using the original transport words, and adding the pairwise edges within each tested product preserves a complete subgraph there.
The maps \(G/L_0\to G/L\) send its distinct vertices to distinct old sites, excluding loops.
All the selected derivations thus survive, although the proof requires no section of these maps.
There are finitely many vertex and edge orbits, with finitely generated stabilizers and finitely presented vertex groups.
If there are no retained vertices, the extension is just \(G\).
Deletion onto any tested complete subgraph splits its inclusion, and projection to \(G\) splits the base inclusion.
The corresponding regular ranks are unchanged, giving \(\operatorname{rk}_W S\le\alpha(T)<h\).

### Kernel, powers and spectral conclusions

Deleting one vertex leaves \(D\) with the link subgroup \(L\) as a retract.
In (5) the base free factor commutes with \(L\) and its \(D\)-conjugates are indexed by \(D/L\).
The preceding presentation argument with no edges between those factors recovers exactly the missing vertex and its link relations.
Finite graph induction uses [C740](../../claims/Yin_C_A0740_v1.md#free-products-and-finite-sets-of-factors) for free products and extensions of left-orderable groups.
For residual finiteness, elements of nontrivial projection are detected in \(D\).
For a reduced kernel word the finitely many distinct cosets \(d_iL\) stay distinct if all \(d_i^{-1}d_j\notin L\) for distinct cosets remain outside the subgroup image.
Residual finiteness separates each such element from its retraction, and the joint image of \((\phi,\phi r_L)\) makes the subgroup diagonal.
The induced map of free products preserves reducedness and syllables, and the new semidirect product has a residually finite free product of groups as a finite-index subgroup.
Here each free factor is a copy of the residually finite \(B\).
For arbitrary graphs, retractions onto the groups of finite induced subgraphs jointly separate the elements, giving both residual finiteness and an embedding into a product of left-orderable groups.

On \(m\) copies all cross-copy edges are present, giving the direct power of the kernel.
Deletion and untwisted transport meet [C701 (1)](../../claims/Yin_C_A0701_v1.md#statement), including the empty subset.
Each pointwise stabilizer centralizes its finite set of vertex groups.
If \(UV=I\) but \(VU\ne I\) in matrices over the corresponding group ring, a finite quotient separating the distinct kernel labels of a nonzero entry of \(VU-I\) would preserve both assertions.
The resulting ring embeds in matrices over the stabilizer ring by left multiplication on a free right module, and the stabilizer ring embeds unitally in \(R[G^m]\).
This proves the forward transfer for every unital \(R\) with commuting group labels, and inclusion of \(G^m\) gives the converse.
The left-orderable kernel is torsion-free and diffuse, so the extension arguments of C740 apply to each stated class.

A nonzero kernel projection of \(S\) precludes an affiliated inverse despite the identity reduction.
For \(Y=S^*S\) the integral matrix \(Z=(I_h-Y)/p\) has eigenvalue \(1/p\) with trace multiplicity \(h-\operatorname{rk}_W S\).
The triangular test of [C739](../../claims/Yin_C_A0739_v1.md#a-finite-comparison-certificate) has singular-value product \(t^2\) at \(t>0\) and sole positive singular value \(p^{-j}\) at \(t=0\).
Its omitted-zero logarithm is \(2\mathcal P_W(Y)-j(h-\operatorname{rk}_W S)\log p\), including the possible value \(-\infty\) since the positive parts are bounded for fixed \(j\).
This violates \(D(W)\) and gives unbounded losses at fixed size \(2h\), leaving open individual divergence and bounds with controlled coefficient complexity.

### Width and simultaneous ranks

Restriction of scalars preserves products, inverses of leading coefficients and group translations, and multiplies both width and every block size by the field degree \(a_0\).
For exponents \(u,\ldots,v\) in a cyclic quotient, the last \(N\) block rows on the output interval \([u,N-1+v]\) for inputs \(0,\ldots,N-1\) give a triangular submatrix with conjugate leading blocks.
The upper comparison in [C704](../../claims/Yin_C_A0704_v1.md#ranks-on-the-stabilizers-and-leading-coefficients) gives \(Na_0d_i\le(N+v-u)r(M_i)\) for the restricted block.
Letting \(N\) grow proves full rank, also when \(u=v\).
The lowest term is treated by reversing the character.
In [C740 (1)](../../claims/Yin_C_A0740_v1.md#statement) any label of \(C_i\) has degree one, so a nonempty support forces surjectivity and the constant term is the identity.
An empty support for \(C_i\) already gives full rank.
All blocks are tested by the same rank regardless of overlaps among the subgroups, and summing gives \(a_0d\le a_0w\), a contradiction without using (1) of C741.

For all subgroup comparisons on every power, averaging and restricting from the largest degree in a finite test preserve both the comparisons and all regular bounds.
Compactness gives an initial symmetric consistent family.
Conditioning by \(a=1\oplus X\) on \(G^b\) preserves the comparisons by using \(G^b\times L\le G^b\times H\) and representatives trivial on the added coordinates.
The [conditioning argument of C738](../../claims/Yin_C_A0738_v1.md#bounds-preserved-by-conditioning) only needs this invariance on the compact convex set defined without the regular bounds and one initial family satisfying them.
It gives multiplicativity together with all bounds, so failure of the required family entails failure of joint feasibility in some degree \(n\).
The extension for that degree compares each power \(m\) with \(G^{nm}\), preserving \(\mathrm{SF}_+^\infty\) under the stated base hypothesis.
Finite generation, finite presentation and each stated order or torsion condition pass to finite powers and then to the extension as required.

### Review reuse and source completeness

I checked the independent relationships and target bindings in [R652](Yin_R_A0652_v1.md#finding), [R655](Yin_R_A0655_v1.md#finding), [R689](Yin_R_A0689_v1.md#finding), [R690](Yin_R_A0690_v1.md#finding) and [R691](Yin_R_A0691_v1.md#finding).
The proposal blobs for C701, C704, C738 and C739 matched after restoring each original selector and omitting subsequent decisions in memory.
C740 matched the R691 input directly.
I reuse only the unchanged arguments and their source checks at the interfaces above, including the triangle presentation, the linear and surface group inputs to residual finiteness, free products, diffuseness, the rank axioms, scalar selection and conditioning.

The proposal's link to [Berlai and Ferov, arXiv v2, p. 1](../../literature/pdf/BF16--arxiv-v2.pdf#page=1) gives the graph convention and a historical attribution to Green.
The precise general result is [Theorem A, p. 2](../../literature/pdf/BF16--arxiv-v2.pdf#page=2) with the class of finite groups, closed under subgroups and finite products, for which free-by-finite groups are residually finite by the normal core argument.
[Fact 2.2, p. 4](../../literature/pdf/BF16--arxiv-v2.pdf#page=4) gives the vertex and link presentation, and [Lemma 3.2, p. 5](../../literature/pdf/BF16--arxiv-v2.pdf#page=5) uses the same diagonal separation of a retract.
For the other established conclusions, the following passages supply the attributions missing from the proposal blob.
[Antolín and Minasyan, arXiv v3, Corollary 5.13, p. 22](../../literature/pdf/AM15--arxiv-v3.pdf#page=22) gives the right-order version, equivalent by transporting orders through inversion on the factors and on the product.
[Kropholler and Martino, arXiv v5, Sections 1.7 and 1.9](../../literature/pdf/KM16--arxiv-v5.pdf#page=4) and [Definition 2.1, p. 5](../../literature/pdf/KM16--arxiv-v5.pdf#page=5) give the untwisted graph-wreath product and allow edge inversions.
Their [Theorem 2.4 and Lemma 2.5, p. 6](../../literature/pdf/KM16--arxiv-v5.pdf#page=6) cover the absolute finite presentation and generation assertions for nonempty graphs with the common nontrivial vertex group \(B\) and the respective hypotheses on the acting group.
I checked these original statements and their applicability, including the proof of Lemma 3.2, without re-auditing the other external proofs or assessing priority.
These sources identify known results proved locally.
The relative presentation and the preservation of the specified finite equalities and costs were checked directly above.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C741 v1 proposal](../../claims/Yin_C_A0741_v1.md#decision-initial) | Fixed proposal, declared inputs and limitations. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0741_v1.md#statement) | All quantifiers, actions, rank requirements, classes, strict widths and conditional consequences. |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_A0741_v1.md#powers-of-the-two-rotations) | Both prime ranges, site commutators, normal generation and uniform expansions. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_A0741_v1.md#a-uniform-row-estimate) | All limits, scalar selection, cosets, restricted real costs and the integral certificate. |
| [Finding](#finding) | [Presentation](../../claims/Yin_C_A0741_v1.md#graph-products-with-a-finite-set-of-edge-orbits) | Finite derivations, smaller stabilizers, edge lifts, complete subgraphs and preserved ranks. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_A0741_v1.md#the-kernel-and-the-stable-finiteness-tests) | Free factors, orders, residual finiteness, every coefficient ring and power, torsion, diffuseness and spectral conclusions. |
| [Finding](#finding) | [Width](../../claims/Yin_C_A0741_v1.md#width-and-the-conditional-implication) | Restriction of scalars, leading coefficients, conditioning and all class restrictions. |
| [Finding](#finding) | [C740 v1](../../claims/Yin_C_A0740_v1.md#the-extension-and-its-action) | Full triangle lift, matrix, order, residual finiteness and extension properties. |
| [Finding](#finding) | [C740 free products](../../claims/Yin_C_A0740_v1.md#free-products-and-finite-sets-of-factors) | Orders, free products and finite-index overgroups. |
| [Finding](#finding) | [C740 stability](../../claims/Yin_C_A0740_v1.md#stable-finiteness-with-the-prescribed-twists) | Finite quotients in a direct product and arbitrary unital coefficients. |
| [Finding](#finding) | [C739 v1](../../claims/Yin_C_A0739_v1.md#statement) | Actions, comparisons, first-digit estimate, consequences and power conditions. |
| [Finding](#finding) | [C739 selection](../../claims/Yin_C_A0739_v1.md#a-scalar-over-a-finite-field-extension) | Extended ranks and (6)–(8) with the new limiting row estimate. |
| [Finding](#finding) | [C739 certificate](../../claims/Yin_C_A0739_v1.md#a-finite-comparison-certificate) | Ordered comparison, integral lifting and omitted-zero logarithms. |
| [Finding](#finding) | [C738 v1](../../claims/Yin_C_A0738_v1.md#statement) | Modular inverse criterion, conditioning and the border argument via C739. |
| [Finding](#finding) | [C701 v1](../../claims/Yin_C_A0701_v1.md#statement) | Deletion criterion for graph products, pointwise stabilizers and powers. |
| [Finding](#finding) | [C704 v1](../../claims/Yin_C_A0704_v1.md#ranks-on-the-stabilizers-and-leading-coefficients) | First-precision consequences and cyclic quotients. |
| [Finding](#finding) | [BF16](../../literature/pdf/BF16--arxiv-v2.pdf#page=1) | Graph convention, abstract and historical attribution. |
| [Finding](#finding) | [BF16 Theorem A](../../literature/pdf/BF16--arxiv-v2.pdf#page=2) | Specialization to finite groups. |
| [Finding](#finding) | [BF16 Fact 2.2](../../literature/pdf/BF16--arxiv-v2.pdf#page=4) | Presentation using the link subgroup. |
| [Finding](#finding) | [BF16 Lemma 3.2](../../literature/pdf/BF16--arxiv-v2.pdf#page=5) | Diagonal separation of a retract. |
| [Finding](#finding) | [AM15](../../literature/pdf/AM15--arxiv-v3.pdf#page=22) | Corollary 5.13 for orderability by inversion. |
| [Finding](#finding) | [KM16](../../literature/pdf/KM16--arxiv-v5.pdf#page=6) | Sections 1.7 and 1.9, Definition 2.1, Theorem 2.4 and Lemma 2.5 for absolute finiteness statements. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Trace, signs, evaluation faithfulness, powers and separation hypothesis only. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) | Omitted-zero convention, individual divergence and complexity distinction only. |
