---
author: Yin
---

# Independent review of the determinant bound across amenable edges

## Finding

At 2026-12-15T22:16 UTC I independently reviewed for Yin the entire [C695 v1 candidate](../../claims/Yin_C_A0695_v1.md#decision-initial) at Git blob `0b98fa1d9bfb80d18d05cef196f73a2db0d5f4df`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed input and scope without the proposer's drafts, discussion, defenses or prior verdicts.
I formed and reported my initial findings from the candidate, the [A0007 v4 contract](../../tasks/Yin_T_A0007_v4.md#contract) and the necessary mathematical and source inputs before consulting prior findings on the upstream proofs.

The argument establishes (1)–(3), both versions of the approximation argument, the stabilizer and finite-index assertions and the matching result with its stated converse.
The determinant conclusion uses \(D(V_i*\mathbb Z)\) at each vertex.
The kernel identity (2) requires only amenability of the edge groups and injectivity of their maps into the indicated sofic quotients.
This is a permanence result within A0007, leaving the general hyperlinear question open.
I made no Task completion assessment.

### The two approximation arguments

The label of \(UV\) at \(x\) is \(b_U(\sigma_Vx)b_V(x)\).
Right multiplication permutes the sites and right multiplies both labels by the same element, while left multiplication is injective on the labelled basis vectors.
This gives bi-invariance, and the trace divided by \(|X|\) is the proportion of unchanged columns.
Including inverse pairs in (4) makes the adjoint error at most \(\varepsilon\), and the accumulated error for each fixed word is bounded by the number of replacements and multiplications times \(\varepsilon\).
Thus for an integral matrix of size \(n\), each Gram moment converges after division by \(|X|\) alone.
All substituted matrices are integral over the tested group \(J\), with norm bounded by the sum of absolute coefficients by unitarity.
The Gram measures have mass \(n\) on a common compact interval and omitted-zero logarithm at least zero by \(D(J)\).
Polynomial approximation and [C641 (a)](../../claims/Yin_C_A0641_v1.md#singular-limits) pass this bound to the limit.
Halving gives the logarithm for the original matrix even when the entire spectrum is zero.
This uses upper semicontinuity and requires no convergence of untruncated logarithms or prior control of nullity.

For the free extension, [C693](../../claims/Yin_C_A0693_v1.md#statement) gives \(D(J*F(X))\) from \(D(J*\mathbb Z)\), including a trivial \(J\).
Only the ordinary bound on the new label group is needed.
Each intervening nonidentity syllable in \(G\) costs at most \(\varepsilon\) of the columns, since the preceding position map is a permutation.
On the remaining columns either the \(J\)-label separates adjacent free powers or the site changes so that those powers use different generators.
Every resulting uninterrupted string of free powers is reduced and nonempty.
Endpoint labels cannot erase it.
Finite reductions of the tested products give multiplicativity by the same error estimate.

For sofic labels the permutations on a second set need only approximate a finite list of entries and their products.
The proportions of failures on the product set are bounded by the outer error plus the inner error, both for multiplication and for detecting a nonidentity element.
A moved outer point needs no separation estimate in its fiber.
Inversion converts the right word convention of [JZ19, §1.3, p. 469](../../literature/pdf/JZ19.pdf#page=6) to left actions.
Partial products and a finite union bound give simultaneous word tests from (4) with trivial labels.
Conversely the differences of chosen representative words test all required equalities in a finite table.
Thus finitely generated subgroups suffice at any cardinality.

In (3) a nontrivial first coordinate changes every label from the identity, and a nontrivial second coordinate is detected by the positions.
For an action on cosets the two labels in a product telescope to \(r_{ghx}^{-1}ghr_x\).
On a finite set the exceptions for this product lie among sites where \(hx\) or \(ghx\) leaves the set.
Their relative size is bounded by the sum of the corresponding relative boundaries.
At a fixed site, identity label implies \(r_x^{-1}gr_x=1\).
These facts give the exact finite-index model and the finite approximations for amenable quotients.
For a general amenable action both the summed boundary and the size split over orbits, so some nonempty component has at most the original ratio.
The stabilizer can vary, and the computation uses only left cosets.
Subgroup restriction follows throughout from right coset copies of the left regular representation, also after embedding \(L*\mathbb Z\) in \(G*\mathbb Z\) by reduced words.

### Matching on an edge

Inverting a left Følner test for \(a^{-1}\) gives the required bound on \(T^{-1}a\).
For any two distinct tested elements \(g,h\), a collision at a site contradicts the separation test for \(h^{-1}g\) there once the corresponding product and inverse tests hold there.
Finite unions of these exceptions suffice for all the local injections and identities in the construction.
On a site passing the translate tests, the minimum of the union in a uniform ordering lies in the symmetric difference with probability less than \(\eta/10\).
Otherwise equality \(t^{-1}=r^{-1}a\) of the two indices gives \(r=at\).
Including the excluded sites costs less than \(\eta/5\) per side for each \(a\).

At a good center \(c\), the inverse relation forces every assigned site to be \(\sigma_i(r)c\) for its recorded \(r\).
Its candidates are the images of \(t^{-1}r\) at \(c\), with \(c\) itself indexed by \(1\).
The shape therefore depends only on the induced order on the embedded copy of \(T^{-1}T\).
With \(m\) sites and \(d=|T^{-1}T|\), each order there occurs exactly \(m!/d!\) times at every good center.
No independence between centers is required.
The pieces partition the repeated sites, and an unpaired center receives at most \(|T|\) sites per copy.
The unmatched proportion is consequently at most \(\eta/10\) on either side.
On a paired piece where both translate tests succeed, the translates remain in the paired pieces and have the same new index \(ar\).
The bijection therefore intertwines the positions as well, and the exceptional proportion is at most \(\eta/10+2\eta/5<\eta\).
The same repetitions work simultaneously for finitely many incidences, including the two ends of a loop.

Conversely the two random variables \(b_i(\sigma_i(a)x)\) and \(a b_i(x)\) for uniform \(x\) disagree on less than \(\eta\) of the sites.
Their laws are the original pushforward and its translate, with \(\ell^1\) difference at most \(2\eta\).
Integration over levels gives the summed boundary divided by size arbitrarily small at some nonempty level, since the integrated size is one.
I checked [Bekka, de la Harpe and Valette, 2007 draft, Theorem G.5.1 and Lemma G.5.2, pp. 466–467](../../literature/pdf/BHV08--draft-2007.pdf#page=472).
Counting measure and finite compact sets give the discrete criterion, and strict levels give the same integrals as closed levels.
Necessity here concerns the equivariant labels in (5).

### The graph and the kernel

Each tested nonidentity coset in \(V_i/S_i\) survives under a homomorphism to a sofic group by the definition of \(S_i\).
All these maps kill \(S_i\), and their finite product detects the whole test.
The permutation models of this product have arbitrarily small multiplication errors by the coordinate union bound.
This proves soficity of \(Q_i\) independently of (2).
The incidence condition now gives all the separation needed on each edge.

I checked [Diekert and Weiß, arXiv v3, pp. 6 and 20–25](../../literature/pdf/DW13--arxiv-v3.pdf#page=20), especially Proposition 3.7, Corollary 3.9 and Remark 3.13(ii).
For right-to-left transport the edge from \(i\) to \(j\) is represented by the inverse of the source's left-to-right edge from \(i\) to \(j\).
The conjugacy relation is then exactly \(e\iota_i(a)e^{-1}=\iota_j(a)\).
The based-loop and tree presentations agree, vertex inclusions are faithful and a nonempty Britton-reduced edge sequence survives normalization.
The input requires connectedness and injective incidences and imposes no finiteness on the graph or its groups.
Each prescribed product needs only finitely many reductions to the empty loop.
Consequently one can first fix their number and the edge tests, then choose the vertex errors, common multiple of model sizes and repetitions.

In (6), replacing the source index by \(a b_i(x)\) cancels the rightmost \(\iota_i(a)\) and leaves the target multiplier \(\iota_j(a)\) on the left.
Taking inverse transport preserves the error by bi-invariance.
On every column, even an exceptional one, consecutive opposite edge letters in a reduced path have an intervening label in \(H g H\), where \(H\) is the relevant incidence image and \(g\notin H\).
This double coset excludes the identity.
No first inverse cancellation is possible, and distinct unoriented edges have separate generators.
A loop with no edges uses its actual vertex label.
This proves separation independently of any separation of the whole vertex in the permutation model.
[C693](../../claims/Yin_C_A0693_v1.md#subgroups-of-a-free-product) supplies \(D(J*\mathbb Z)\) for the finitely many vertex factors and the free edge factor.
The same argument includes trivial factors and the graph with just one vertex.
Vertex restriction gives the stated converse to (1).

Every homomorphism to a sofic group kills the vertex kernels and their normal closure \(N\), independently of the paths chosen since a change conjugates the vertex image.
Adding these relations to the tree presentation replaces precisely the vertex groups by \(Q_i\), preserving injectivity of both maps on every edge.
For the resulting graph the label group is sofic by [Elek and Szabó, arXiv v2, Theorem 1, p. 2](../../literature/pdf/ES10--arxiv-v2.pdf#page=2) with trivial amalgamation and the finite quotient separation of free groups in C693.
Only finitely many labels in each factor occur in any test.
The sofic version of (4) therefore applies to \(G/N\), yielding \(S(G)\le N\) without any determinant premise.
In the example \(V\times A\), after any vertex automorphism one composes projection to the sofic group \(A\) with the inverse automorphism to detect the moved edge.
An element of an edge lying nontrivially in \(S_i\) would instead act trivially in \(Q_i\), precluding the required separation.

### Reused evidence and attribution

I checked the relationships, bindings and relevant reasoning in [R644](Yin_R_A0644_v1.md#finding) and [R592](Yin_R_A0592_v1.md#finding).
Removing the later assessment and restoring the initial selection in memory reproduced the recorded candidate blob in each case.
I reuse their independent coverage of C693 v1 for the free product operation, the height equivalence and the free group argument, and of C641 v1 for (a).
I checked [R353](Yin_R_A0353_v1.md#amenable-actions), [R393](Yin_R_A0393_v1.md#determinants-and-center) and [R304 v4](Yin_R_A0304_v4.md#finite-graph-finding) against the cited passages for orbit selection, products of sofic models and reduced based loops respectively.
The arbitrary-graph use follows from the original normal form and the finite reductions checked above.

For attribution, the ordinary determinant transfer in (4) has a precedent in [Jaikin-Zapirain's survey manuscript, §2.6, p. 9](../../literature/pdf/JZ19b--author.pdf#page=9), [Lemma 10.6 and Proposition 10.8, pp. 35–37](../../literature/pdf/JZ19b--author.pdf#page=35).
For a finite marking, restrict the labels in each test to the countable subgroup they generate.
On pairs \((x,b)\) the generator permutations \((x,b)\mapsto(\sigma_gx,b_g(x)b)\) commute with right translations of the second coordinate.
Taking inverse actions gives the source's free left label action with finitely many orbits and commuting right free-group action, as in [JZ19, §6.3, pp. 493–494](../../literature/pdf/JZ19.pdf#page=30).
One can mark all elements in the matrix support, invert their letters and transpose the matrix indices for right multiplication.
The survey's measure formula sums over \(n\) inputs and has mass \(n\) despite the probability terminology.
For support in \([0,M]\) with \(M\ge1\) the positive logarithm is bounded in integral by \(n\log M\), and truncation can use continuity points of the limit measure.
C695 obtains the required assertion directly from C641.

The [survey's §12.1, p. 44](../../literature/pdf/JZ19b--author.pdf#page=44) uses the normal amenable quotient construction.
[Schick, arXiv v2, Theorem 1.21](../../literature/pdf/Sch01--arxiv-v2.pdf#page=6) with the [appended erratum](../../literature/pdf/Sch01--arxiv-v2.pdf#page=27) covers ordinary determinant permanence for normal amenable quotients.
The coset calculation above needs no commutation of left translations with a choice of representatives.
I checked [Lück, arXiv v2, Remark 4.2](../../literature/pdf/Luc22.pdf#page=5) and [Definition 14.14 and Theorem 14.18(4)–(5)](../../literature/pdf/Luc22.pdf#page=23) for the ordinary determinant convention and subgroup transfers.
These comparisons supply no free extension premise.
I checked [Collins and Dykema, Corollary 3.6, p. 114](../../literature/pdf/CD11.pdf#page=14) for the sofic HNN comparison with a monotileably amenable subgroup and [Elek and Szabó, Theorem 2](../../literature/pdf/ES10--arxiv-v2.pdf#page=2) for conjugacy of faithful embeddings in the finitely generated amenable case.
Neither comparison supplies (5).
I accept the stated external inputs after checking their statements and uses without a full review of their proofs.
I found no remaining attribution gap affecting this use and make no priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0695_v1.md#decision-initial) | Fixed proposal and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0695_v1.md#statement) | All quantifiers in (1)–(3), vertex converse, arbitrary graphs and actions, finite index and amenable quotients. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0695_v1.md#argument) | Whole proof, both transfers in (4), the free extension, cosets, graph construction, kernel calculation, examples and limits. |
| [Finding](#finding) | [Edge models](../../claims/Yin_C_A0695_v1.md#matching-two-actions-of-an-edge-group) | Shape counts, error bounds, simultaneous labels in (5) and necessity of amenability for these labels. |
| [Finding](#finding) | [C693](../../claims/Yin_C_A0693_v1.md#statement) | Free product closure, adding free generators and the height criterion. |
| [Finding](#finding) | [Free groups](../../claims/Yin_C_A0693_v1.md#free-groups-and-finite-index) | Finite quotient separation and restriction. |
| [Finding](#finding) | [C641](../../claims/Yin_C_A0641_v1.md#singular-limits) | Part (a) for compactly supported Gram measures with common mass. |
| [Finding](#finding) | [C377 v4](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Reduced loops and the incidence condition for opposite edges. |
| [Finding](#finding) | [DW13](../../literature/pdf/DW13--arxiv-v3.pdf#page=23) | Path and tree presentations, vertex inclusions and Remark 3.13(ii) on p. 25. |
| [Finding](#finding) | [ES10](../../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1 for the free product of sofic groups and Theorem 2 for comparison. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Finite products of permutation models and subgroup restriction. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Word tests and general approximation conventions. |
| [Finding](#finding) | [C411](../../claims/Yin_C_A0411_v1.md#ranks-subgroups-and-quotient-classes) | Simultaneous boundary estimate and choice of one orbit. |
| [Finding](#finding) | [BHV08](../../literature/pdf/BHV08--draft-2007.pdf#page=472) | Theorem G.5.1 and Lemma G.5.2 for counting measure. |
| [Finding](#finding) | [CD11](../literature/CD11/Yin_U001.md#hnn-soficity) | Corollary 3.6 for comparison only. |
| [Finding](#finding) | [JZ19b](../../literature/pdf/JZ19b--author.pdf#page=35) | General approximation, mass convention and ordinary logarithmic bound in Proposition 10.8. |
| [Finding](#finding) | [Sch01](../../literature/pdf/Sch01--arxiv-v2.pdf#page=6) | Normal amenable quotients at the scope of the erratum. |
| [Finding](#finding) | [Luc22](../../literature/pdf/Luc22.pdf#page=23) | Kernel convention, subgroup restriction and finite index. |
