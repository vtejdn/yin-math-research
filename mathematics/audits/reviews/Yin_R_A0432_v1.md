---
author: Yin
---
# Independent review of sofic approximations on Nielsen component sets

## Finding

At 2026-12-13T20:35 UTC I completed an independent mathematical review for Yin of the whole [C490 candidate](../../claims/Yin_C_A0490_v1.md#decision-initial) dated 2026-12-13T20:30 UTC, unfiltered Git blob `4fe453c9681463e4a70cabf534affa35ecf92ea0`.
I was a separate Codex reviewer with no role in developing the proof.
I received the fixed input and review scope without development dialogue, author defenses or previous findings.
I formed my findings from the candidate, the original question, the mathematical inputs and the comparison statements before consulting [R425](Yin_R_A0425_v1.md#finding) for the existing coverage of C483 and R405 for format.

The proof establishes the existence of the stated quotient under the soficity assumption on \(H\), and both (1) and (2) for every such quotient and every decomposition specified there.
The first bound in (1) concerns each fixed nonidentity element of \(B\).
Vanishing return probability is proved for the designated subgroup \(D\).
The argument leaves soficity of \(H\) and [A0007](../../tasks/Yin_T_A0007_v1.md#contract) open.

### Detection and relabeling

In [C483](../../claims/Yin_C_A0483_v1.md#failure-of-local-finite-embeddings), the commutator of \(d(w)\) with \(e_{12}(1)\) is precisely the element detected in the first coordinate of \(H\).
Thus the starting kernel is admissible.
At the union of the kernels, losing all generators of the marked subgroup would already have occurred at a single finite stage.
Every finite list of equalities among chosen representatives holds from some stage on, and each required inequality holds at every stage.
This transfers the finite permutation tests, including the identity convention, and countability gives a sequence of tests for the quotient.
A further quotient with nontrivial kernel kills the image of some enumerated element that survived the union.
Its pullback would have been available at that element's step if it were sofic and still detected the marked subgroup.

On the joint support of any finite list of words, relabeling agrees with a single conjugation by an even permutation, using two spare indices if necessary.
This preserves and reflects equality in \(Q\), with image exactly the subgroup on the relabeled indices.
Disjoint supports commute since all automorphisms fix the coefficients.
The kernel comparisons of C483 apply in \(Q\) and show that every coordinate still detects some generator of \(P\).
The generator can depend on the quotient.
The finite set of relator prefixes, generators, inverses and identity in the image would give a genuine nontrivial finite image of \(P\) under a partial embedding.
Hence this coordinate image of \(P\) is infinite and cannot be LEF.
Pullback preserves the Kazhdan bound on each coordinate group, and the distance to the joint fixed space is at most the sum of the distances to the individual fixed spaces by their commuting projections.

### From size weights to the uniform law

The two colorings of C483 work for the generators of the specified \(A\), since the edited permutations still commute with each \(\sigma_n(b)\) up to vanishing normalized Hamming error.
Mutual choices give an injection on the matched cells and cover all but a vanishing fraction of vertices.
Completion gives (3).
For products, the intermediate vertex under \(\sigma_n(c)\) is uniform.
Coupling the two labels in (3) bounds the displayed sum of absolute weight differences by twice their mismatch probability.
Equivalently, the mean under \(p_n\) of the absolute deviation of \(p_n(\beta_n(b)i)/p_n(i)\) from one tends to zero.
This gives convergence of the log displacement in probability without an integrability assumption on log sizes.

For each fixed interval width the random shift bounds the crossing probability by a bounded function of displacement tending to zero in probability.
Taking successively larger finite lists at successively smaller fixed widths, and waiting until the sums of errors and mean crossing probabilities are small, gives the required diagonal choice.
Some shift does at least as well as the average.
If the combined error is \(\eta_n\), intervals with conditional error above \(\sqrt{\eta_n}+1/n\) have weight at most \(\sqrt{\eta_n}\).
A prescribed event of weight at least \(\delta\) must then have conditional probability at least \(\delta/2\) in some remaining interval for large \(n\).
There the density of the conditional law relative to the uniform label law lies between \(e^{-\epsilon_n}\) and \(e^{\epsilon_n}\).
The points lost by restriction of each label permutation are included in the crossing event.
The completed permutation preserves uniform measure, controlling the next step of any fixed product even when the interval has small total weight.
Finally, the edited words for any fixed number of distinct elements of \(A\) send a typical vertex to that many distinct points of its cell.
The bounded reciprocal cell size tends to zero in probability and its expectation equals \(|I_n|/|V_n|\).

### Stabilizers and the centralizer

Joint finite comparisons of the completed permutations reduce to fixed-point indicators of \(k^{-1}h\) by the product and inverse tests.
With a uniform starting point the change by \(\rho_n(c)\) gives conjugation invariance, and the countably many subgroup tests hold almost surely.
The union of null initial cylinders is null.
For each remaining \(J\), one can increase the pattern length one step at a time, requiring the exceptional fraction for the current error list to fall below half the positive limiting pattern mass.
This selects cells \(W_n\) along a subsequence depending on \(J\).
The edited word tests give an expanding sofic approximation of \(A\) there.
For \(b\in J\), the label is eventually fixed, and the departure fraction from \(W_n\) tends to zero by the selected conditional test for (3).
When comparing a completed product with an ambient product, each change of a factor costs its conditional error because the preceding completed maps preserve the uniform law of \(W_n\).
The ambient tests on that cell therefore give multiplicativity, separation and commutation with the edited generators.
This embeds \(J\) into the permutation centralizer without requiring faithfulness on an abstract direct product.

For a representative of any element of the centralizer, every edge leaving its fixed set gives a generator commutator failure.
Expansion forces the ultralimit of the fixed fraction to be zero or one.
The metric identification in AT26 transports this conclusion to the full metric ultraproduct of the finite \(F_n\).
If intermediate lengths in \([1/5,4/5]\) occurred on a set in the ultrafilter, a choice of one such element at each of those indices would contradict the dichotomy.
Thus on a set in the ultrafilter there are no intermediate lengths, and the product of two elements of length below \(1/5\) has length below \(2/5\), hence below \(1/5\) by the gap.
This subgroup is normal by bi-invariance.
For finitely many chosen representatives of distinct ultraproduct elements, each required product discrepancy has length tending to zero and each pairwise difference has length tending to one along the ultrafilter.
The simultaneous finite intersection of these tests gives a partial embedding into a single finite quotient, as required for LEF.

### Finite orbits and the proper quotient

For fixed \(N\) and \(r\), normality makes translation by \(b\) a bijection between the \(N\)-orbits of \(J\) and \(bJ\).
At fixed \(l\) the tests for retained cells, transport and return involve only finitely many comparisons of products.
On the event \(E\) the two finite orbits are exhausted from every one of their members for all sufficiently large \(l\), which can depend on \(J\) and \(b\).
Off \(E\) the increasing base list eventually has size different from \(r\), including when the orbit is infinite.
Bounded convergence in the limiting model followed by a diagonal choice for the countable tests thus gives kept mass tending to \(\mu(E)\) and joint kept and return mass tending to \(\mu(E\cap\{b\in NJ\})\).
This argument also covers \(r=1\) and finite \(N\).

The retained cells are disjoint or equal by the common list at every member.
Equal cardinalities transfer the law of a uniform kept point exactly to the uniform cell law.
Bijective transport is a property of the entire source cell.
The failed transports and their relevant inverse images have vanishing relative mass among kept points since \(\mu(E)>0\).
At a remaining point where the ambient product agrees, the two image cells coincide.
This gives the product tests on cells and fixed fractions tending to \(p_b\).
The limiting length has a normal zero set by the triangle inequality and conjugation invariance.
The power \(k_n\) can be increased slowly enough that its product with each fixed multiplicative error and each kernel displacement tends to zero.
For \(p_b<1\) the fixed fractions are eventually bounded away from one and their powers vanish.
Two representatives of the same quotient element differ by a kernel element, so their amplified permutations agree up to vanishing error.

This kernel contains \(N\).
If it contained the relabeled marked image \(P_0\), countability would give \(P_0\le NJ\) almost surely on \(E\).
The subgroup \(NJ\) acts by left translation on its \(r\) cosets of \(J\), even if \(J\) is not normal there.
The restriction to \(P_0\) is trivial since it factors through a finite image of \(P\).
Fixing the base coset would put \(P_0\) inside the LEF subgroup \(J\), a contradiction.
The resulting proper sofic quotient detecting \(P_0\) contradicts minimality under relabeling, proving (4).
A nonidentity element belonging to \(J\) almost surely would put its countably many conjugates there almost surely as well, contradicting (4) for its normal closure.

### Disjoint copies and the two limits

The one-label condition allows the first identity in C483 (4) on each pair of corresponding indices, with no opposite source translation to transform.
The pairs are disjoint and the target translations commute with the source translations.
Their combined conjugation therefore takes \(b_i\) to \(b_i b_j\) and fixes every word supported away from both blocks.
Even permutations realizing finite permutations of the copies can use spare indices outside all the blocks.

The right action is isometric on the space of sections by conjugation invariance of the Gram matrix.
The off-diagonal inner products for each \(e_h\) equal \(\mu(b_j^{-1}b_i\in J)\) by the same invariance and are constant on distinct ordered pairs.
This gives the stated Cauchy estimate, hence strong convergence by the uniform contraction bound.
Only finitely many blocks can fail to commute with a fixed word.
In testing \(M_l^2\) against \(e_h,e_k\), only \(O_{h,k}(l)\) of the \(l^2\) pairs are diagonal or meet the two supports.
For every remaining pair conjugation identifies the matrix coefficient of \(U(b_i b_j)\) with that of \(U(b_i)\).
Strong convergence of the squares now gives \(M^2=M\).
The equal squared displacements of \(M e_1\) by the copies have mean tending to zero by this identity, so each vanishes.
Right translates of \(e_1\) span a dense subspace, and left commutation gives invariance of the range under the normal closure of \(b\).
Summable mean successive differences along a subsequence yield almost sure convergence on the fibers, with the pointwise norm bound giving mean square convergence to the same vector.
Countability makes pointwise invariance simultaneous.
An invariant square summable vector is zero on the infinite orbit of \(J\) from (4), proving (5) by the base coefficient.

For \(B\) a subsequence with return tending to one would preserve that property in the chosen intervals by including the failure indicator.
For \(D\) a positive upper return probability would survive by prescribing the return event.
These contradict (4) and (5), respectively.
Afterward the vanishing fixed fractions for \(D\) can be included as errors on the whole sequence, yielding the asserted uniform approximations on at most \(|I_n|\) labels.
For (2), any fixed \(r\) distinct elements of one infinite coordinate of \(A_2\) give pairwise distinct \(A_1\)-labels with probability tending to one by testing their quotients.
Their edited words stay in the same \(A_2\)-cell with that probability.
At most one image is then marked, so uniformity bounds the limiting upper marked fraction by \(1/r\).
This bounds the mean intersection fraction relative to the \(A_2\)-cell, and \(r\) is arbitrary.
Exchanging the groups bounds the other fraction, and the sum dominates their maximum.
The estimates on absolute intersection sizes in [C484](../../claims/Yin_C_A0484_v1.md#consequences-for-two-commuting-actions) and [C486](../../claims/Yin_C_A0486_v1.md#statement) give no positive lower bound on either fraction.

### Source coverage

I found no missing proof input.
I used R425 for the unchanged C483 construction and checked the interfaces above.
The [JZ19 convention](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) on finite word tests agrees with the countable formulation by taking fixed representatives, using inverses for right actions and exhausting finite lists.
The law of \(J\) has precisely the [Man25 definition](../literature/Man25/Yin_U001.md#man25-u001).
I accept [Alekseev and Thom, arXiv:2608.05362v1](../../literature/pdf/AT26.pdf#page=6), Definitions 2.1–2.3, Lemma 2.4 and Theorems 2.5 and 3.1 on pp. 3–6.
The edited generators define homomorphisms from the free group as required, and the equivalences identify the normalized metrics because the deleted and added proportions tend to zero along the ultrafilter.
I also checked the passage from Proposition 4.5 to Proposition 5.1 and Theorem 3.1 on pp. 14–17, including the uniform approximation and the restriction back from the enlarged sets.
No ergodicity of the centralizer is required for this theorem.
I did not independently audit all source proofs.

For comparison, [Kun and Thom, arXiv:1901.03963v3](https://arxiv.org/abs/1901.03963v3), Lemmas 4.1–4.2 on pp. 7–8, use a related Hamming distance gap and finite group of classes of almost automorphisms.
Their Theorem 1.1 on p. 2 assumes a sofic approximation of a direct product with expansion on the Kazhdan first factor and finite generation of the second factor.
C490 uses AT26 and the centralizer argument above, without assuming that \(A\) and \(J\) realize such a direct product.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0490_v1.md#statement) | Existence and quantification of the minimal quotient, arbitrary allowed expander decompositions, both fixed-element limits, uniform approximations of D and (2). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0490_v1.md#argument) | Whole argument from the kernel selection through the uniform label law, LEF stabilizers, finite-orbit quotient, disjoint-copy averages and both component estimates. |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0490_v1.md#decision-initial) | The dated candidate and its declared inputs before assessment. |
| [Finding](#finding) | [C483](../../claims/Yin_C_A0483_v1.md#decision-reviewed-nielsen-quotient) | Nielsen relations and kernel comparisons, marked quotient, Kazhdan coordinates, finite presentation obstruction and matching of components in both directions. |
| [Finding](#finding) | [AT26](../../literature/pdf/AT26.pdf#page=6) | Lemma 2.4 and Theorem 2.5 on p. 4, Theorem 3.1 on p. 6 and the identification of the entire permutation centralizer with a metric ultraproduct. |
| [Finding](#finding) | [Soficity](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Finite word conventions and their passage to countably many elements. |
| [Finding](#finding) | [Random subgroup](../literature/Man25/Yin_U001.md#man25-u001) | Conjugation-invariant probability law on the subgroup space. |
| [Finding](#finding) | [Original question](../../tasks/Yin_T_A0007_v1.md#contract) | Scope comparison only, with the determinant converse still open. |
