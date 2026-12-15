---
author: Yin
---

# Independent review of prime power factorizations and the integral residual

## Finding

At 2026-12-15T14:46 UTC I found the full [statement](../../claims/Yin_C_A0642_v1.md#statement) of C642 v1 proved by its [argument](../../claims/Yin_C_A0642_v1.md#argument).
I checked the [initial decision](../../claims/Yin_C_A0642_v1.md#decision-initial) of 2026-12-15T14:36 UTC at Git blob 58323a0a5116f4c6f8c4c035771dd6a19be19325.
I worked for Yin in a separate agent context and took no part in developing or repairing either candidate.
I received the fixed candidates and review scope without development dialogue, author defenses or prior findings on them.
I first reviewed [C641 v1](../../claims/Yin_C_A0641_v1.md#statement) and then inspected C642, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary mathematical and source inputs.
I consulted the project reviews of unchanged dependencies after forming my initial findings on both candidates.
My [C641 finding](Yin_R_A0592_v1.md#finding) covers the arithmetic tests and the tests for finite sets of entries used below.

### Prime powers and length

I checked [C607](../../claims/Yin_C_A0607_v1.md#argument) with [R557](Yin_R_A0557_v1.md#finding) for the modular factors, label graphs and twists.
Its intermediate dimension is \(b=8p^6\), so \(b/t\le256000000/p\) and the required strict inequality holds for all sufficiently large primes.
The lift difference is divisible coefficientwise by \(p\).
In \(H_p\) the central scalar \(c\) commutes with \(pD\), so multiplication by \(V\) on the right in (g) telescopes to \(c^a I_t-(pD)^a\).
For \(1\le i<a\) the valuation of \(\binom{p^l}{i}\) is at least \(l-v_p(i)\ge a\).
The lower powers of \(1-s\) therefore disappear modulo \(p^a\), also for \(a=1\) when only the constant term needs checking.
The remaining quotient has degree at most \(p^l\) and gives an integral left lift after choosing coefficients.

For the HNN relation I checked the [normal form in C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) and [R304 v3](Yin_R_A0304_v3.md#compatible-hnn-finding) against [Diekert and Weiß, arXiv v3, pp. 22–25](../../literature/pdf/DW13--arxiv-v3.pdf#page=22).
In Example 3.12 take \(y=h^{-1}\) and the isomorphism \(s^j\mapsto s^{pj}\).
Corollary 3.9 embeds \(H_p\), and Remark 3.13(ii) detects any surviving stable letter.
A conjugate minimizing stable-letter length admits no pinch across the join of two copies, since a cyclic permutation would shorten it.
Thus positive powers retain all stable letters when any remain, as in [C480](../../claims/Yin_C_A0480_v1.md#the-same-target-at-many-primes).
This proves torsion-freeness, and the single added relation suffices for the cyclic subgroups.
Conjugation by \(h^{-l}\) changes the target to \(cI_t\) in \(J\), with no centrality assumption there and no requirement of compatible factors across precisions.

For (j), a reduced loop of label \(j\) in C607 lifts to a geodesic between the corresponding translates of the chosen lift of \(W_0\).
The tip link maps give angular separation at least \(\pi\) at each reduced turn, using the link convention and Theorem 2.2 in [Osajda and Przytycki, pp. 3–4](../../literature/pdf/OP22.pdf#page=3).
Insertion of the row-zero and column-zero tree paths charges at most one free basis letter per edge.
The common edge length and the maximum displacement by a generator of \(G_0\) therefore bound \(|\chi_j(f)|\) by a constant times \(|f|_{G_0}\), uniformly over the finite label set.
All the twisting subgroups are in \(G_0\times\langle s\rangle\).
An outer pinch can first have its middle word reduced to that base by induction on the preceding extensions.
Removing the pinch preserves the \(G_0\) subword and changes the exponent by at most \(O(L)\) for an original word of length \(L\).
At most \(L/2\) removals suffice, giving \(|n|=O(L^2)\).
The diagonal basis element with character one gives the commutator \(s^{uv}\), and the largest square at most \(|n|\) leaves remainder \(O(\sqrt{|n|})\).
This proves both directions in the intrinsic word metric of \(H_p\).

### Models and sofic images

Left translation by an infinite-order element has no invariant square-summable vector, so \(1-s\) and every positive power have rank one.
For each fixed \(a\), (g) permits applying (f) of C641 under (c) and \(p\nmid q\), or (h) for a finite set of entries and \(p\nmid D_0\), to \((1-s)^a\) before taking \(a\) to infinity.
Choosing representatives separately gives maximum length \(O(\sqrt a)\) even in an overgroup, and distinct powers give coefficient norm \(2^a\).
After division by \(a\) the limiting inequality would be \((1-b/t)\log p\le\log 2\), impossible.
In \(J\) the same contradiction follows with a fixed word and a constant right side.
The polynomial denominator and growth constant in (h) can be fixed before choosing the matrix.
Consequently each admissible denominator \(q\) or content \(D_0\) must be divisible by the chosen prime.
On the single [universal group in C413](../../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) the same positive integer would have to be divisible by arbitrarily large primes, excluding both types of models there.
I checked [Chiodo, arXiv v4, Theorem 3.9](../../literature/pdf/Chi14--arxiv-v4.pdf#page=6) with [R355](Yin_R_A0355_v1.md#conjugacy-orbit).
Both finitely presented torsion-free groups qualify for every such prime.
Vanishing normalized Hilbert–Schmidt perturbations between unitary tuples preserve the trace limits by a sum of errors over each fixed word.

A subsequence with maximal normalized relator rank tending to zero would have (c) for every fixed product of conjugates of relators and their inverses, contradicting the exclusion.
Thus some relator has normalized rank \(\rho\ge\eta>0\) at each large index.
For that relator the sum of the positive squared singular values on a good embedding is at most \(N_j\varepsilon^2\), giving mean at most \(\varepsilon^2/\rho\) over those values.
The arithmetic-geometric mean bound and (b) apply separately at each index with the same length upper bound \(L\).
Dividing by \(\rho\) gives \(\alpha\log(2\sqrt\eta/\varepsilon)\le L\log q+\log 2\) for the simultaneous good fraction.
The chosen embedding has \(\varepsilon_j>0\) eventually by rank and \(\varepsilon_j\to0\) by the finitely many trace tests, so its weight gives the asserted degree bound.

If \(s\) survived in a sofic image, the image of \(1-s\) would have rank at least \(1/2>b/t\), including finite order by the cyclic averaging projection.
Restricting the sofic tests to the finitely generated image gives [BS15](../literature/BS15/Yin_U001.md#bs15-u001) permutation models satisfying (c) by the moved-point bound.
The factorizations survive the homomorphism, contradicting (f) with \(q=1\) and unbounded \(a\).
All \(u_i\) therefore lie in the common kernel, and their \(p\)-th powers are \(s\), central in their subgroup.
In a reduced product modulo this central subgroup, \(h^{-1}s^k h\) cannot pinch for \(0<k<p\).
The other possible pinch \(h g^{j-i}h^{-1}\) fails at a change of index by the exponent map on \(g\).
Hence the product lies outside the base and the quotient is the indicated free product.
Alternating nonzero powers of \(u_0u_1\) and \(u_2u_3\) remain reduced there, proving freeness upstairs.

### The spectral and circuit implication

The polynomial quotient and the words in the fixed supports of (g) give at most \((1+p^l)\exp(O(a))\) possible labels per entry before reduction.
Since \(p^l\le ap^a\), bounding the reduced coefficients by \(p^a\) and multiplying by the fixed \(V\) gives the claimed logarithmic norm bound.
For arbitrary lifts, right cosets preserve the kernel projection of \(V\) and its trace, at least \(t-b\).
On this kernel \(W_a\) acts by the single nonzero block \(p^{-a}(1-s^{p^l})\), injective with norm at most \(2p^{-a}\).
Every kernel vector of \(W_a\) would already lie there.
The spectral projection for \([0,2p^{-a}]\) is injective on the same subspace by strict reverse norm inequality on its complement.
This is [C448 (4)](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold), checked with [R390](Yin_R_A0390_v1.md#injective-determinants) and [Lück, printed pp. 73–74](../../literature/pdf/Luc02--book-manuscript.pdf#page=86) at a nonnegative threshold.
The zero atom vanishes before padding, proving (i).

Adding \(b\) zero columns leaves all positive counts unchanged.
Their integral against \(du/u\) on \([2p^{-a},1]\) is at least \((t-b)(a\log p-\log 2)\).
The circuit for \(V\) costs a fixed number of gates, and passing to a further overgroup preserves the counts.
Thus \(n=2(t+b)+3(k_a+O(1))\) in the circuit convention of [C616](../../claims/Yin_C_A0616_v1.md#statement).
Its cost \(nd^2/b_{\rm circ}\) has the claimed upper bound, including bounded \(k_a\).
I checked the applicability of the unbounded-ratio implication of C616 (4) with [R566](Yin_R_A0566_v1.md#finding), reusing its coverage of the fixed template and transfer to an injective Gram matrix across varying groups.
The proposed rate would suffice along a subsequence and allows torsion in the resulting finitely generated group.

### Support and signed cancellations

In the adaptation of [L104 (7)](../../ledger/Yin_L_A0104_v1.md#bounded-support-on-a-fixed-projection), restriction to \(H_p\) discards only translates of the fixed Fourier supports disjoint from \(H_p\).
In a bounded list of terms, pairwise relative labels can simultaneously be made constant or escaping along a subsequence.
The labels \(1,s^{p^l}\) escape each other.
Choosing a basis for each fixed class after translation gives a combined Gram matrix tending to an invertible block diagonal matrix by finite-support approximation.
Thus the identity class separates exactly, regardless of coefficient sizes.
A rational functional taking value one on the fixed nonzero row forces \(p^{-a}\) into a subgroup of \(\mathbb Q\) with bounded denominator, a contradiction.

Since \(b<t\), some coordinate row lies outside the augmented row space.
If the two target pairs were disconnected, retaining the identity component would give this row after augmentation, since all contributions to a right vertex lie in its component.
A shortest path uses distinct vertices.
Successive right labels differ by \(v^{-1}v'\) with \(v,v'\) in the fixed support of \(V\), so the entire path stays in \(H_p\).
By (j) there are at least \(c_0p^{l/2}\) left vertices and at least \(c_0p^{l/2}-1\) interior right vertices.
Every surviving interior sum is divisible by \(p^a\) and gives a nonzero residual coefficient.
The sign hypotheses ensure survival.
Both support and absolute coefficient sum per circuit output are bounded by \(2^{k_a}\), since each new gate at most doubles the preceding maximum even with reuse.

The perturbation \(pL[I_b\ 0]\) preserves the reduction and gives the claimed lower bound by the reverse triangle inequality on adjoints.
Under \(VV^*\ge\delta I_b\) the geometric truncation of \(R\) has support radius \(O(n)\) and error at most \((\|V\|/\delta)(1-\delta/A)^n\).
Since \(\|B_a\|\le2+tp^a2^{k_a}\), taking \(n=O(1+a+k_a)\) makes the approximation error to \(M_a=B_aR\) strictly below one at every coefficient.
Integrality forces every path label on the left to lie within \(O(n)\) of the row support of \(B_a\) in \(H_p\).
The endpoints belong to that support modulo \(p\).
Assigning nearby supporting labels and removing loops gives at most \(2+2^{k_a}\) steps of length \(O(1+n)\).
By (j) this gives the linear lower bound, separating \(k_a\le a\) from \(k_a>a\).

With only square-summable coefficients one still has \(B_aR=M_a\) by finite convolution on the left.
Taking \(n=O((p^a2^{k_a})^{1/\beta})\) with a sufficiently large constant makes the total coefficient error less than one.
The same path bound yields \((1+1/\beta)k_a\ge(l/2-a/\beta)\log_2 p-O(1)\), giving the stated positive coefficient for \(\beta>2\).

The cited sources suffice for the checked uses.
I accepted the general external theorems at the indicated statements and hypotheses without reauditing their full proofs.
The argument leaves open signed lifts outside the right inverse assumptions and the possibility of varying both factors.
It gives no circuit meeting the sufficient rate and no resolution of the general A0006 v2 questions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0642_v1.md#statement) | All quantifiers, groups, factorizations, model and degree restrictions, common kernel, spectral implication, support and circuit lower bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0642_v1.md#argument) | Whole proof of (g), (j), (i) and all intervening and subsequent assertions, including the two right inverse hypotheses. |
| [Finding](#finding) | [C607](../../claims/Yin_C_A0607_v1.md#decision-reviewed-three-dimensional-lines) | Dimensions, group, central binomial, geodesic label graphs, characters and associated subgroups. |
| [Finding](#finding) | [C641](../../claims/Yin_C_A0641_v1.md#statement) | Conditions and normalizations of (b), (c), (f), (h) and the fixed polynomial denominator. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universality for finitely presented torsion-free groups. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Both HNN pinch orientations, base injections and detection of surviving stable letters. |
| [Finding](#finding) | [BS15](../literature/BS15/Yin_U001.md#bs15-u001) | Permutation traces on the finitely generated sofic image. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Dimension inequality (4) at the included endpoint. |
| [Finding](#finding) | [C616](../../claims/Yin_C_A0616_v1.md#decision-reviewed-grouped-translations) | Gate convention and the implication of an unbounded ratio in (4) over arbitrary discrete groups. |
| [Finding](#finding) | [C480](../../claims/Yin_C_A0480_v1.md#the-same-target-at-many-primes) | Method of conjugating the target and preserving torsion-freeness. |
| [Finding](#finding) | [L104](../../ledger/Yin_L_A0104_v1.md#bounded-support-on-a-fixed-projection) | Fixed projection and the separation argument adapted to the identity and an escaping label. |
