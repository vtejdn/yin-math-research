---
author: Yin
---

# Independent review of integral ranks from filtrations for graphs of groups

## Whole finding

At 2026-12-12T21:19 UTC I independently reviewed for Yin the [candidate dated 2026-12-12T21:12](../../claims/Yin_C_A0399_v1.md#decision-graph-filtrations) in the working tree.
I received the fixed statement and argument, the review assignment and the task scope.
I took no part in development or repair and read no drafts, development discussion or author defenses.
I reconstructed the argument and its needed mathematical inputs before consulting earlier project review findings.
The separate review of C158 v3 became available during this inspection.
I checked its coverage after forming my first findings.

The [statement](../../claims/Yin_C_A0399_v1.md#statement) follows from the [argument](../../claims/Yin_C_A0399_v1.md#argument) in full, including the general condition (4), its verification for the specified vertices and all consequences at the stated coefficients.
I found no unresolved mathematical dependency.

### The extremal subspaces

The [affiliated operations](../literature/JZ19/Yin_U001.md#regular-closure-definitions) give actual range and kernel projections over each division ring in the statement.
The inherited involution is positive definite in every matrix size.
For a rectangle the relative inverse can be read from a square matrix with one nonzero off-diagonal block.
The image and kernel modules are therefore precisely the modules of the two relevant projections.
Elimination by units preserves actual ranks in both directions, giving integer ranks and the correspondence of algebraic dimensions with unnormalized traces.
Horizontal concatenation takes the sum of two algebraic images to the closed Hilbert sum at the level of supports.
Taking orthogonal complements gives the meet.
The [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) acts by copies on right cosets, so these operations, traces and reflection of units hold for arbitrary discrete groups.

For \(f(W)=\operatorname{tr}(W\wedge p)\), the dimension formula on \(W\wedge p,Z\wedge p\) gives supermodularity since their join lies under \((W\vee Z)\wedge p\).
For \(W\le Z\), joining \(W\) with \(Z\wedge p\) bounds the increment of \(f\) by the dimension increment.
The function \(f-t\dim\) remains supermodular.
Off the crossings of the \(n+1\) lines, let \(\delta>0\) be the gap to the other dimensions.
Any two distinct subspaces with values within \(\delta/2\) of the supremum would have the same dimension, with meet and join both in other dimensions.
Their total value would exceed that of the meet and join, a contradiction.
There is at least one such subspace by approximation, and uniqueness forces it to attain the supremum.
At dimensions zero and \(n\) the subspace is already unique.
The maximizing subspace is constant whenever the same dimension wins.

Comparing \(V_s\) with the join and \(V_t\) with the meet for \(s<t\) leaves the nonnegative term \((t-s)\dim(V_t/(V_s\wedge V_t))\) bounded above by zero.
This proves nesting.
At each jump the adjacent spaces maximize at the crossing itself, so the common supporting line gives the required degree inequality on the entire interval between them.
I checked the degree, rank and slope conventions in [Cornut, §2.1.3, p. 5](../../literature/pdf/Cor18.pdf#page=4) and [§2.4, pp. 17–19](../../literature/pdf/Cor18.pdf#page=16), especially Proposition 2.12 and Definition 2.13.
The lattice here has finite length and the one-sided limits give the graded intervals of that convention.
Only generic parameter values enter the comparisons.

The value functions are continuous maxima of finitely many affine functions.
Their generic derivatives are the negatives of the maximizing dimensions.
Over subspaces of \(W\), their endpoint values at zero and one are \(f(W)\) and zero.
The restricted optimizer meets the unrestricted one in another restricted competitor, while the join is an unrestricted competitor.
Supermodularity forces equality in both comparisons, hence the restricted maximizer lies in the unrestricted one.
Integration proves both parts of (5).
Independent block sign changes kill all off-diagonal blocks of a unique optimizer, giving the direct sum assertion.
For \(p\) over the coefficient ring the objective is \((1-t)\operatorname{tr}(W\wedge p)-t\operatorname{tr}(W-(W\wedge p))\).
On \((0,1)\) the first term is maximal and the second zero simultaneously only at \(W=p\).

### Agreement, supports and intersections

In (6) the integral is bounded by \(s\operatorname{tr}W+\int_s^1\operatorname{tr}p_t^F\,dt=s\operatorname{tr}W+\phi_F(p,s)\).
This yields the reverse inequality of the two value functions at every \(s\).
Equality of the functions gives equality of the generic optimizers by uniqueness, and (5) gives the forward implication.
Value comparison along a chain uses inputs from the smallest group, which suffices for both transitivity and restriction to an intermediate coefficient ring.

For a projection \(W\) over \(E\), the support \(p=s(\mathbb E_H(W))\) is the least projection over \(M_H\) dominating \(W\).
Indeed the complementary compression of \(W\) by an \(H\)-projection vanishes exactly when its expectation does, by faithfulness and bimodularity.
Under (4), the left side of (6) is now \(\operatorname{tr}W\) and its integrand is bounded by the same number, forcing \(W\le p_t^F\) almost everywhere.
This holds off finitely many parameters by constancy on open intervals.
Minimality now gives \(p\le p_t^F\), and (5) and faithfulness give equality there.
For \(x\in E\cap U_H\), the column \(\binom{1}{x}\) has range support over \(E\) and over \(M_H\).
Its expectation fixes it.
The ratio of its lower to upper first-column entry, multiplying by the inverse on the right, recovers \(x\) in \(F\) since \((1+x^*x)^{-1}\) is an affiliated unit.
The opposite inclusion is given.

### Restricted kernels at the two cuts

I checked the [cut construction](../../claims/Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) and [HNN amplification](../../claims/Yin_C_A0398_v1.md#the-two-hnn-corners) against the [independent review](Yin_R_A0340_v1.md#whole-finding).
Only the free models and algebraic operations enter at this stage.
For a tree edge, alternating centered group monomials have zero expectation by amalgam normal form.
For an HNN extension, write \(u\) for the stable letter and \(T=\operatorname{diag}(1,u^{-1})\).
The centered second factor has only off-diagonal terms \(c_1u\) and \(u^{-1}c_1\) on monomials.
Between opposite letters a first-factor diagonal term is centered over \(C_2\) in \(u\,x\,u^{-1}\), and over \(C_1\) in \(u^{-1}x\,u\).
Multiplication by elements of \(C_1\) on either side in the latter case preserves exclusion from \(C_1\).
Thus the words with a stable letter are reduced and have zero diagonal subgroup expectation.
Separate normality and expansion of matrix products extend this to the two von Neumann algebras and their amplifications, including equal incident subgroups.
This verifies the [Ueda model](../literature/Ued08/Yin_U001.md#ued08-u001) in the required orientation.
The vertex coefficients, matrix units and the two off-diagonal letters generate the amplified ring with the invertible letter of the graph presentation.

For \(X_{ij}e_{11}\), the extra input corner is explicitly set to zero.
Every splitting equation and the last equation defining \(w\) prescribe a unique new coordinate from the old ones.
These are maps of right affiliated modules, so there is no assertion that an unbounded word acts everywhere on a Hilbert space.
Deletion and reconstruction compose to the identity on the corresponding projection modules, forcing equality of their support ranks.
They preserve the original selected coordinates \(Jx\), hence the restriction \((1-p)Jx=0\) for every \(p\) over the first vertex von Neumann algebra.
Padding this equation with zero outputs leaves its kernel unchanged.
All dimensions use the sum of the ordinary diagonal traces, so the two corners introduce no factor of two in the recovered dimension.

In \(B_1\) the extra coordinate must equal \(Jx\).
On \(q\oplus p\) this imposes exactly the restricted first row on \(q\).
The kernel dimension is therefore \(\operatorname{tr}q-\operatorname{rk}\big(\binom{L_1}{(1-p)J}q\big)\).
The corresponding second dimension is \(\operatorname{tr}q-\operatorname{rk}(L_2q)\).
For either complete row \(L\) the multiplier \((1+LL^*)^{-1}\) is an affiliated unit in its own factor, and its product with \(L\) is bounded by the singular-value function \(r/(1+r^2)\).
This preserves kernels and every right-restricted rank.

I checked [C7 v13, (3)–(4)](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) and its [independent finding](Yin_R_A0020_v13.md#whole-finding).
For joint kernel \(P\), taking \(q=s(\mathbb E(P))\) gives \(P\le q\), and the two rows multiplied by \(q\) have joint kernel \(P+1-q\) with full expected support.
For a meet \(e\) of the two individual kernel projections with invertible expectation, apply [BBL21, arXiv v2, Theorems 3.2 and 3.5(vii), pp. 6–8](../../literature/pdf/BBL21--arxiv-v2.pdf#page=6) to their positive complements at zero with the normalized trace.
The shifted kernel identities give \(b_j e=0\), hence \(b_j=0\) by bimodularity and invertibility.
I checked the [source corrections](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint).
The factorization on p. 7 requires \(X_j-b_j\) in the subtracted term, reversing the printed sign.
The kernel in (iv) is the image of the shifted kernel under \(\beta_j^{1/2}\), preserving trace, so (iv) and (v) give the asserted trace sum even with the printing errors in the remarks.
For mere full support the common spectral cut \(1_{[0,\epsilon)}(\mathbb E(e))\) joined to both projections gives expected meet at least \(\epsilon/2\) for \(0<\epsilon<1\).
The trace of the cut tends to zero, bounding the defect of the original join by the two-projection formula.
Subtracting the complementary kernel and restoring the trace scale proves equality at the indicated \(q\), even for \(q=0\).
For any competitor the stacked rank is at most the sum of row ranks, giving the required upper bound and (8).

The kernel of \(B_1\) is over the first vertex division ring even when \(p\) is arbitrary, because \(p\) occurs only in the input projection.
For a tree edge, (4) makes the two vertex filtrations of the same \(q\) equal to the edge filtration.
For an HNN edge one uses (4) on each corner separately for the first row.
Undoing \(T\) on the second row sends its input to \(q_1\oplus u q_2u^{-1}\) over the first incident subgroup algebra.
The second filtration there is the conjugate of the \(F_2\)-filtration by trace preservation and uniqueness.
Consequently (5) and direct sums give (9) with one and the same parameter and only finitely many exceptional values for the fixed data.
No algebraic restriction was placed on the maximizing \(q\) in (8).

Each resulting trial in (8) is bounded by \(h_X(p_t^{E_A})\), proving (7).
For \(p=I_n\) the trials are integer valued since both intersections and the edge dimensions have integer traces in their respective division rings.
Their mean is at least \(h_X(I_n)\), and every trial is at most that number.
Hence the trials equal it almost everywhere, proving its integrality without any integrality assumption on the initial \(q\).

### Division closure and arbitrary graphs

I checked [C12 v1, (13)–(19)](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) and its [independent review](Yin_R_A0038_v1.md#whole-argument-finding) at the block identities only.
For \(A_i-B_iL_i^{-1}C_i\) the product pivot has upper right block \(C_1B_2\), giving the inverse block \(-L_1^{-1}C_1B_2L_2^{-1}\) and the correct product order.
Sums use diagonal pivots, and at an inverse step elimination identifies the new border with the old pivot and the actual unit being inverted.
These identities hold for affiliated coefficients, including empty initial pivots.
Each element of the scalar division closure has finite syntax, and coordinate inclusions and projections assemble finite matrices.
Subtracting the pivot size gives integer ranks throughout the closure.
Every nonzero scalar then has both supports equal to the identity and its inverse belongs to the closure.
Adjoints preserve the generators and inverse operations.

In the same border the extra input \(-L^{-1}Cx\) is uniquely prescribed with no constraint from \(p\oplus I\).
This transfers (7) to the division ring by the direct sum filtration.
Putting \(X=1-W\) gives (6) for the included vertex, with either side available on a tree cut.
Thus the incident hypotheses for each new cut pass through the preceding group by transitivity.
Canonical inclusion preserves inverses, so taking the earlier division closure first gives the same final ring.
This proves the finite induction starting at a single vertex.

Any finite list of coefficients and letters and a chosen vertex fit into a finite subgraph after adjoining the finitely many connecting tree paths.
Reduced loops there stay reduced and the vertex groups inject, giving subgroup embeddings.
The resulting division rings form a directed union closed under every required inverse.
For a fixed \(W\) in (6) only its entries and the vertex of \(p\) must be included together.
The whole vertex von Neumann algebra is already present, and traces of meets agree in the ambient group.
This handles arbitrary cardinalities without a countability restriction on the graph or a finite support hypothesis on \(p\).

The division ring contains \(\mathbb C\Gamma\), so a nonidentity element of finite order would contradict the zero product of its difference from the identity with its cyclic sum.
For the general coefficients every vertex and edge division ring is star regular and contains the corresponding minimal regular closure.
The new division ring is itself star regular, and the regular closure of the generated ring contains all the ordinary inverses used to form it.
The two closures therefore coincide.
Applying the support consequence of (6) now gives (H) on every matrix projection at each incidence.
The [conclusions of C398](../../claims/Yin_C_A0398_v1.md#conclusions) apply with those precise rings, including injectivity, the localization, projective factorizations, rank, both Grothendieck group surjections and the stated Tor vanishing.
I reused [the whole independent review of C398](Yin_R_A0340_v1.md#whole-finding) for those unchanged deductions.
The division-ring case identifies inner rank with actual rank on the graph of rings.
For canonical vertex choices the generated division closure is \(D_\Gamma\) since it contains the group algebra and all generators already lie in \(D_\Gamma\).
Larger coefficient choices make no such identification necessary.

### Permutations of copies and finite index

For any \(H\le G\), the common amalgam of copies admits every finite permutation of the indices since the identifications on \(H\) are identical.
This holds independently of a choice of tree presentation.
Disjoint nonempty finite lists generate subgroups with intersection exactly \(H\) by amalgam normal form, as in [C377 v7](../../claims/Yin_C_A0377_v7.md#recovering-the-support-of-an-edge-expectation-in-a-larger-graph) and its [review](Yin_R_A0304_v7.md#whole-finding).
An element outside \(H\) thus has infinitely many distinct images by moving its finite list of indices.
The permutations induce trace-preserving automorphisms preserving \(D_\Omega\) and fixing \(p\).
Uniqueness for this one input makes the optimizer invariant under all of them at each generic parameter.
Each bounded entry has square-summable Fourier coefficients and hence vanishes in Fourier coordinates off \(H\).
The subgroup expectation fixes the entry, so the assumed intersection puts it in \(D_H\).
This proves equality of the extreme values, and the intermediate \(D_G\) gives (4).
It also works for \(H=G\), when there is no orbit outside \(H\).

For locally indicable \(G\), folding all copies onto \(G\) is injective on each conjugate vertex group.
The kernel therefore acts freely without inversion on the Bass–Serre tree.
I checked [DW13, arXiv v3, pp. 25–26](../../literature/pdf/DW13--arxiv-v3.pdf#page=25) and [Corollary 3.20, p. 31](../../literature/pdf/DW13--arxiv-v3.pdf#page=31) with the [tree argument of C377 v4](../../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) and [its review](Yin_R_A0304_v4.md#finite-graph-finding).
Freeness requires neither finite index nor a finite quotient graph.
A nontrivial finitely generated subgroup maps onto \(\mathbb Z\) through its nontrivial image or is itself a nontrivial free group.
Thus \(\Omega\) is locally indicable independently of the theorem under review.

I checked [JZLA20, arXiv v4, Corollary 6.2, p. 31](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=30) with its [source unit](../literature/JZLA20/Yin_U001.md#atiyah-proof).
The actual complex regular closure is a division ring, which gives the same for the scalar division closure by inverse closure.
Finite expressions and reflection of units suffice to pass from finitely generated subgroups to the entire group.
In [C158 v3, (1)](../../claims/Yin_C_A0158_v3.md#statement) take the ambient group \(\Omega\) and the trivial normal subgroup.
The latter is torsion-free with complex strong Atiyah, and the right side is the scalar equality.
I checked the [independent coverage](Yin_R_A0172_v3.md#locally-indicable-quotients) of this specialization, including the fixed-intersection induction and recovery of fractions.
The [accepted decision](../../claims/Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) selects the same statement and argument as the original input.
No tensor injectivity for arbitrary subgroups or prior graph integrality is needed.

For (10), [the coset representation](../../claims/Yin_C_A0382_v2.md#finite-index-descent-does-not-require-normality) takes scalar inversions into matrices over \(D_B\), since a singular matrix over that division ring would have a nonzero kernel column even over \(U_B\).
I checked the [corresponding review](Yin_R_A0322_v1.md#whole-finding).
In this application, subgroup division rings are available by reflection of units from \(D_G\).
Each diagonal coset trace of a bounded input equals the identity trace by right translation, giving the factor \([A:B]\).
The normal inclusion preserves meets, so pushing forward trial projections gives the lower bound for the left side of (10).

For the upper bound, normality of \(B\) makes right translation by \(g\) a permutation of the \(a_iB\), with coordinate change \(b\mapsto(a_j^{-1}a_i g)(g^{-1}bg)\).
The common automorphism preserves \(D_B\), and the row and column multipliers belong to \(B\).
Hence these symmetries preserve the trial class and objective for the fixed input.
The unique maximizing projection commutes with every right translation.
Each entry agrees on the identity vector with \(\sum_i a_i x_i\) from its first block column.
This sum is bounded and belongs to \(D_A\).
Both operators commute with every right translation, so agreement holds on the entire group basis.
This gives a trial over \(D_A\), proving equality generically and then everywhere by continuity.

For \(H_0=H\cap N\), representatives \(h_i g_j\) first separate the right cosets \(HN g_j\) and then the left \(N\)-cosets within them by normality of \(N\).
Left multiplication by \(h\) keeps \(j\) fixed and gives the indicated conjugate of the \(H_0\)-entry.
Extension by normality covers all inputs in the subgroup von Neumann algebra.
Conjugation preserves \(D_N\) and its rank.
Block additivity and the assumed equality on \(H_0\le N\) thus give the factor \([G:HN][H:H_0]=[G:N]\).
Both applications of (10) use normal finite-index inclusions.
This also covers index one and \(H\le N\).
For a virtually locally indicable vertex the normal core of a locally indicable subgroup of finite index remains locally indicable and of finite index.
[LL18, Theorem 2.3(3)](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) supplies the vertex division ring under the explicit torsion-free complex rank hypothesis.
This argument assumes that hypothesis at the vertex and proves no general ascent through finite quotients.

### Consequences and source limits

Transitivity through each vertex gives (2) also for every subgroup of that vertex with the canonical rings.
The trace convention in (1) is the original [A0001 convention](../../tasks/Yin_T_A0001_v1.md#contract), including every rectangular size.
The actual division ring immediately gives the [A0002 domain assertion](../../tasks/Yin_T_A0002_v1.md#contract) on this class.
For [A0003](../../tasks/Yin_T_A0003_v3.md#contract) I checked the [C131 criterion](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) and the [independent review of the needed equivalence](Yin_R_A0172_v2.md#whole-finding).
The regular closure gives the tensor equalizer by epicity and the dominion result for regular rings.
Balancing over the group algebra reduces to generator differences including inverses by telescoping.
Clearing both outer denominators and negating the finite-rank tuple gives the stated \(sP_e b-aP_e t\), and balancing the reverse identity cancels those same outer units.
Thus for each affiliated \(u\) and each finite marking, witnesses exist exactly when \(u\) belongs to the regular closure.
Here every scalar kernel projection in the division ring is zero or the identity, so the criterion detects \(D_\Gamma\).

I found the source coverage adequate.
I checked the [published Sánchez-Peralta article, Theorems 1.1–1.2](https://link.springer.com/article/10.1007/s00039-025-00710-4) for the finite-edge comparison with countability, vertex rank and finite least common multiple assumptions.
I checked [Fisher and Sánchez-Peralta, pp. 170–171](../../literature/pdf/FSP26.pdf#page=18) for the permanence facts in the proof of Theorem 3.10 and the abstract embedding of Corollary 3.12.
The latter alone gives no identification with the regular representation.
Cornut supplies the filtration convention, while the integral estimates have direct proofs here.
I accept the established external inputs at the scopes recorded above and in the cited source units and independent findings.
I did not re-audit the complete original proofs or the references behind the semifir permanence results.
This finding establishes no priority claim and leaves all three unrestricted task contracts open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Statement](../../claims/Yin_C_A0399_v1.md#statement) | All graph and coefficient choices, (1)–(4), the general incidence criterion and its verification for the specified vertices. |
| [Whole finding](#whole-finding) | [Argument](../../claims/Yin_C_A0399_v1.md#argument) | Whole proof including (5)–(10), both restricted cuts, arbitrary graphs, closure and localization, permutations, finite index, consequences and limits. |
| [Whole finding](#whole-finding) | [Matrix regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Positive definite involution, relative inverses and actual supports in all sizes. |
| [Whole finding](#whole-finding) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings, ranks, support preservation, unit reflection and scalar division closures. |
| [Whole finding](#whole-finding) | [Two-row identity](../../claims/Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Projection dimension formula, general free factors, arbitrary expected support, rectangular rows and maximality in (4). |
| [Whole finding](#whole-finding) | [Graph localization](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Free models, linearization and corner conventions independently of (H), then conclusions (1)–(5) and the division case under (H). |
| [Whole finding](#whole-finding) | [Schur identities](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Block recursion for sums, products and inverses at actual affiliated units. |
| [Whole finding](#whole-finding) | [Tree action](../../claims/Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Vertex injections, normal form and the free action criterion without the finite-rank conclusion. |
| [Whole finding](#whole-finding) | [Amalgam normal form](../../claims/Yin_C_A0377_v7.md#decision-reviewed-auxiliary-quotient) | Intersection of subgroups generated by disjoint lists of copies over the same subgroup. |
| [Whole finding](#whole-finding) | [Locally indicable rank](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollary 6.2 in the actual complex regular representation for the amalgam of copies. |
| [Whole finding](#whole-finding) | [Intersection as cited](../../claims/Yin_C_A0158_v3.md#decision-locally-indicable-quotients) | Formula (1) with trivial normal subgroup for every subgroup of a locally indicable group. |
| [Whole finding](#whole-finding) | [Accepted intersection](../../claims/Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Same statement and proof at the preceding specialization with independent coverage. |
| [Whole finding](#whole-finding) | [Coset matrices](../../claims/Yin_C_A0382_v2.md#finite-index-descent-does-not-require-normality) | Left coset representation on affiliated rings and containment of the image in matrices over the subgroup division ring. |
| [Whole finding](#whole-finding) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Complex strong Atiyah for torsion-free vertices implies the actual division-ring assertion. |
| [Whole finding](#whole-finding) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | Detection of the division closure for all affiliated inputs on every finite marking under the division-ring conclusion. |
| [Whole finding](#whole-finding) | [Cornut](../../literature/pdf/Cor18.pdf#page=16) | Rank and degree in §2.1.3 and semistable graded intervals in §2.4, for the convention only. |
