---
author: Yin
---
# Independent review of Nielsen transformations and the determinant quotient

## Finding

At 2026-12-13T19:35 UTC I completed an independent mathematical review for Yin of the entire [candidate](../../claims/Yin_C_A0483_v1.md#decision-initial) dated 2026-12-13T19:28 UTC, unfiltered Git blob `cf264ff0e39730f3993642202f605d28da95958f`.
I was a separate Codex reviewer with no role in proof development.
I received the fixed input, review instructions and source locators without the development discussion, author defenses or prior review conclusions.
I formed my findings from the statement, argument, original question and mathematical inputs before consulting [R410](Yin_R_A0410_v1.md#finding) for the scope of C466 and an unrelated review for formatting.

**Conclusion.**
The argument establishes all four assertions at their stated scopes.
The property (T) conclusion in part 2 uses \(m\ge46\).
The construction in part 3 gives one group \(P\), one marked generator and a single quotient of the increasing union.
Part 4 bounds the variance of the coordinate average for fixed \(m\) under the soficity hypothesis.
Failure of local finite embeddings leaves the existence of approximate permutation models open, so this finding does not settle [A0007](../../tasks/Yin_T_A0007_v1.md#contract).

### Conjugation and compression

Precomposition with the inverse gives the stipulated left action, with the right translation acting by multiplication by \(g^{-1}\).
Evaluation at the identity homomorphism recovers the inverse automorphism, so the tuple calculations detect actual identities.
The free product normal form forces both coefficients of each unchanged \(g_i^{-1}X_i h_i=X_i\) to be trivial.
The opposite translations commute even at the same index.
This proves the direct product assertion, and extending by the identity on new free generators gives injective inclusions.
Translation on a finite tuple space detects any nontrivial image of the coefficient, and restriction to the given copy proves the reverse implication.

For \(z=x_i\) and \(z=x_i^{-1}\), the roles of \(L_i\) and \(R_i\) interchange.
In the left multiplication rows of (4), applying \(T^{-1}\) first replaces the target \(y\) by \(z^{-1}y\).
The two conjugations then produce \((gz)z^{-1}y=gy\) and \((zg^{-1})gz^{-1}y=y\).
In the right multiplication rows the corresponding products are \(yz^{-1}(zg^{-1})=yg^{-1}\) and \(yz^{-1}g^{-1}(gz)=y\).
The source changes by \(a(g)\) and \(b(g)\), respectively, and the unused translation at the target commutes with \(T\).
The first identity in (4) gives \(\ker a\subseteq\ker d\) after passage to any quotient.
Both directions occur across distinct indices, and one intermediate index suffices for labels at a common index even when \(m=2\).

I checked KKN21, arXiv:1812.03456v2, (1) on p. 2, the generators on p. 3, Proposition 4.1 and its scaling on p. 10, Corollary 4.2 on p. 11 and Proposition 5.7 on p. 19.
The rank-five sum of squares is \(\operatorname{Adj}_5+2\operatorname{Op}_5-0.278\Delta_5\).
The condition \(4\le m-3\) and the multiplier \((m-2)/3\) give \(\Delta^2\ge\lambda_m\Delta\) in each representation, with no division by the number of generators.
Inverting the Nielsen transformations only permutes that list.

For \(u\) fixed by \(B\), the second conjugation makes \(\rho(T)u\) fixed by \(b(G)\), and the first gives diagonal invariance.
The coordinate projections commute with all coordinate actions, including their own.
Projecting onto the \(a(G)\)-fixed space thus preserves diagonal invariance and enforces \(d(G)\)-invariance as well.
Either projection gives the full \(B\)-fixed part.
The residual vector lies in \(\ker P_a\cap\ker P_d\) and in the ranges of all the other projections.
Distinct unordered pairs give orthogonal subspaces because a label in their symmetric difference requires a kernel in one and a range in the other.
There are two terms per pair of labels at distinct indices.
The squared norm of each pair sum costs a factor of two, and the sum of squared displacements is \(2\langle\Delta u,u\rangle\).

The resulting compression \(M\) is positive and satisfies \(M^2\ge(\lambda_m-4)M\), with \(\lambda_{46}-4=29/375\).
Zero energy fixes all the Nielsen generators, hence all of \(A\), in addition to \(B\).
Telescoping the product of coordinate projections bounds the distance to the \(B\)-fixed space by the sum of the coordinate distances.
Each summand tends to zero by the Kazhdan pair inequality in BJ26, arXiv:2612.02968v1, p. 2.
The projected vectors retain vanishing Nielsen displacements at fixed rank.
The compression gap therefore forces distance to the full fixed space to vanish uniformly over representations.
Pullback along a surjection preserves that fixed space.

### Detection and the simultaneous quotient

EJZ10, arXiv:0809.4095v2, Theorem 1.1 on p. 1 applies at rank three to the finitely generated unital associative ring \(\mathbb F_2[P]\).
Addition and the distinct-index commutator produce all root elements on sums and ordered products from the finite ring generators.
A finite quotient separating \(w\) from the identity keeps the corresponding two basis elements distinct.
Conversely the kernels in the additive root groups have finite index and coincide by conjugation by elementary transpositions in characteristic two.
Putting a kernel element successively in the first and second slots of the commutator gives closure under right and left multiplication.
The resulting proper finite-index ideal excludes \(w-1\), so the units of the quotient ring detect \(w\).

Pairings of equal terms witness zero sums over \(\mathbb F_2\), including the empty sum.
Parallel enumeration of proofs of the required equalities suffices for each pairing, each matrix identity and then the presentation of \(G*F_m\).
The finitely many checks on the \(X_i\) therefore enumerate the relators of \(N_m(G)\) uniformly.
I checked [C466, part 1](../../claims/Yin_C_A0466_v1.md#effective-compactness-and-radicals), including the [rational approximation](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation).
The decreasing polynomials vanish at zero, and their traces on \(A^*A\) converge to twice the omitted-zero logarithmic determinant by monotone convergence of the differences.
Each test uses finitely many bits.
The normal subgroup axioms, enumerated relators and exclusion of \(L_1(u)\) thus admit a finite inconsistency certificate exactly when detection in a \(D\)-quotient is impossible.
This is the scope also covered by R410.

For finite groups the product of the nonzero Gram eigenvalues is a positive integer, including the empty product.
The divisor for its logarithm is twice the group order with the unnormalized matrix trace.
Consequently any nontrivial finite quotient of \(P\) leaves at least one generator immune to rejection at every rank by (5).
If all groups with only trivial finite quotients admitted a rejection for each generator at some possibly different rank, the finitely many generator searches run over all ranks would recognize every negative instance.
The empty generating list passes vacuously.
Searching permutation images recognizes the positive instances.
The coset action and kernel implications identify this decision problem with BW15b, arXiv:1401.2273v3, Theorem A on p. 2.
Its undecidability gives a single negative instance and generator with no rejection at any rank.

Eventual membership along one diagonal subsequence respects every finite normality test in the union and keeps the marked element outside the kernel.
On any fixed finite generating list from a stage this gives convergence of marked kernels.
The larger quotients restrict to subgroups with the same matrix spectral measures by decomposition over right cosets.
Closedness from C466 gives \(D(H_m)\), and finite matrix support then gives \(D(H)\).
No compatibility between the originally chosen quotients is required.

### The two failures of local finite embeddability

Finite generation and the absence of nontrivial finite quotients force trivial abelianization.
On the selected two coordinates the first three elementary factors give the off-diagonal entries \(x,x^{-1}\) and zero diagonal.
The final transposition makes the product diagonal.
Taking the indicated commutator on overlapping coordinate pairs and using perfectness puts \(d(P)\) in \(G\).
Its first entry distinguishes group elements.
Since \([d(w),e_{12}(1)]=u\), the image of \(d(w)\) is noncentral whenever \(u\) survives.
Moreover, centrality of the image of \(u\) would kill the permutation conjugate \(e_{13}(w-1)\), which is impossible.
In particular \(w\) survives in the central quotient too.

A partial embedding of the finite set of images specified in C483 sends the identity to an idempotent and preserves inverse pairs.
Induction over prefixes forces the relators to hold and preserves the distinction of \(w\) from the identity.
That would give a forbidden finite quotient of \(P\).
The equal kernels in (4) propagate the conclusion to all coordinates in every detecting homomorphism.
Thus \(K\) is infinite, and each \(H_m\) contains such a copy and inherits property (T) in the asserted ranks.

### Expanding models and variance

I checked BS15, arXiv:1501.05753v1, Proposition 3.4 and Remark 3.6 on pp. 7–8 against its source unit.
Adding trivial generators and restricting the free models gives the finite-rank criterion.
Fixed word substitutions preserve these tests on subgroups.
Kun16, arXiv:1606.04471v5, Theorem 1 on pp. 1–2 gives graph decomposition for countably infinite Kazhdan groups.
The specific labeled input is AT26, arXiv:2608.05362v1, Definitions 2.1–2.2 and Theorem 2.5 on pp. 3–4.
It permits small changes to each generator permutation on the same vertex set, with leftover vertices fixed.
Both the ambient stage and its coordinate images meet these hypotheses.
For each finite word list the sum of errors is a size-weighted average of component sums after the edits.
Selecting a component at or below the mean along increasing lists with vanishing total error gives a connected approximation.
Its sizes tend to infinity since arbitrarily many distinct elements must have distinct images at a common vertex by the word tests.
The coordinate edits are then performed separately on restrictions of the ambient model.

For any of the stated models and edits, let \(s=\sigma_n(t)\) with \(t\) commuting with the coordinate group.
Changing a coordinate permutation on \(o(|V_n|)\) points preserves its vanishing commutation error with \(s\) and \(s^{-1}\).
I checked the counting proof of KT26, arXiv:2608.06222v3, Lemma 2.4 on p. 4, including multiplicities.
Applied to the two colorings it gives total exceptional size \(o(|V_n|)\) in each direction.
Outside the forward exceptions and the inverse image under \(s\) of the backward exceptions, the source and target components choose each other.
For these mutually chosen pairs \((U,W)\),
\[
 \sum_{(U,W)}\bigl\lvert |U|-|W|\bigr\rvert
 \le \sum_{(U,W)} |sU\mathbin{\triangle}W|=o(|V_n|),
\]
since the two parts of each difference count forward and backward exceptions and the matching is injective.
Unmatched sources have negligible mass.
Weighting by \(|U|/|V_n|\) gives (6) in probability, without a lower bound on individual sizes.
The logarithmic differences tend to zero in probability, and uniform Lipschitz control and bounded range give \(L^2\) convergence of the summand differences.
The coordinate's own generators stay in its cells up to negligible error.
Thus the average is asymptotically \(B\)-fixed, and the three possible exceptional labels for a Nielsen transformation cost at most \(3/(2m)+o(1)\).

In the subsequential Gram construction, each fixed linear combination is represented by uniformly bounded mean-zero functions.
Approximate multiplication changes their translates by \(o(1)\) in normalized \(L^2\), so left translation preserves the limiting inner product and has an inverse on the completion.
For the ambient graphs the two median truncations each have positive support of size at most half.
Integrating the boundary inequality for squared truncations and using \((a(x)+a(y))^2\le2(a(x)^2+a(y)^2)\) gives the factor \(2D_0/h^2\).
Their energies sum to at most the original energy and the shift to a median cannot decrease the squared norm of a mean-zero function.
This proves the required inequality also for complex functions by splitting real and imaginary parts.
For attribution, the regular case agrees with [BSS13, arXiv:1204.3873v2, §1.2 and Theorem 1.1, pp. 3–4](../../literature/pdf/BSS13--arxiv-v2.pdf#page=3), where the normalized Cheeger constant is \(h/D_0\) for degree \(D_0\).
C483 supplies its own bounded-degree proof.

The normalized edge energy is controlled by the finite sum of squared generator displacements.
Passing the uniform inequality first to the span and then to its completion excludes nonzero invariant vectors.
The vector at the identity has squared norm equal to the chosen variance limit.
Applying (1) to it gives numerator \(\tfrac12\,4m(m-1)(3/(2m))^2=9(m-1)/(2m)\) in (3).
The estimate requires neither simultaneous edits of the ambient action nor equality of individual component sizes.

### Source scope

The identified original passages cover the external inputs used in the proof.
I accept them at the indicated statements and parameters, including the labeled decomposition in AT26.
I checked the specific proof steps described above without auditing all source proofs or reproducing the computer-assisted certificate in KKN21.
The BSS13 comparison identifies the classical estimate and supplies no additional premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0483_v1.md#statement) | All four conclusions, including the ranks, simultaneous quotient, every detecting homomorphism and conditional variance bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0483_v1.md#argument) | Whole proof from the tuple action and spectral estimate through finite detection, marked limits, local embeddings and expanding models. |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0483_v1.md#decision-initial) | The open candidate and its declared mathematical inputs at the inspected revision. |
| [Finding](#finding) | [KKN21](../../literature/pdf/KKN21.pdf#page=10) | Equation (1), generators, Proposition 4.1, Corollary 4.2 and Proposition 5.7 with the stated rank-five parameters. |
| [Finding](#finding) | [EJZ10](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | Theorem 1.1 at rank three for the finitely generated group algebra. |
| [Finding](#finding) | [Bridson and Wilton](../../literature/pdf/BW15b.pdf#page=2) | Theorem A for arbitrary finite presentations. |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | Part 1 on effective closedness and uniform semidecision with computably enumerable relators. |
| [Finding](#finding) | [BS15](../literature/BS15/Yin_U001.md#bs15-u001) | Proposition 3.4 and Remark 3.6 on free permutation models and normalized fixed fractions. |
| [Finding](#finding) | [AT26](../../literature/pdf/AT26.pdf#page=4) | Theorem 2.5 on labeled decompositions on the original vertex sets for both the ambient stage and coordinate restrictions. |
| [Finding](#finding) | [KT26](../../literature/pdf/KT26--arxiv-v3.pdf#page=4) | Lemma 2.4 for majority colors in both matching directions. |
| [Finding](#finding) | [Kun16](../../literature/pdf/Kun16.pdf#page=1) | Theorem 1 on the underlying graph decomposition. |
| [Finding](#finding) | [BJ26](../../literature/pdf/BJ26.pdf#page=2) | Uniform distance inequality for a Kazhdan pair. |
| [Finding](#finding) | [BSS13](../../literature/pdf/BSS13--arxiv-v2.pdf#page=3) | Comparison only with the normalized graph Cheeger inequality, §1.2 and Theorem 1.1. |
| [Finding](#finding) | [Original question](../../tasks/Yin_T_A0007_v1.md#contract) | Trace normalization, omitted zero singular values and remaining soficity question. |
