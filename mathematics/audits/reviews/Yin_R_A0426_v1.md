---
author: Yin
---
# Independent review of bounded color multiplicities and diagonal components

## Finding

At 2026-12-13T19:51 UTC I completed an independent mathematical review for Yin of the [open candidate C484](../../claims/Yin_C_A0484_v1.md#decision-initial) dated 2026-12-13T19:46 UTC, unfiltered Git blob `425c8df0ded2e24dc325547efc93b2ee31269de7`.
I was a separate Codex reviewer with no role in proof development.
I received the fixed input, the review assignment and source locators without the development discussion, author defenses or prior findings on the proof.
I formed my conclusions from the statement, argument, original question and mathematical inputs before consulting [R425](Yin_R_A0425_v1.md#finding) for coverage of C483 and an unrelated review for formatting.

The entire argument establishes the coloring criterion and both consequences, including (1) for the original three partitions when the combined graph requires edits.
The finite kernel can depend on the subsequence and the coloring.
The estimates hold for each fixed pair of bounds \(k_0,L_0\).
They leave unbounded intersections untreated and do not decide [A0007](../../tasks/Yin_T_A0007_v1.md#contract).

### Concentration and the choice of a component

For each coordinate of a vector the absolute difference between its mean and median is bounded by the mean absolute deviation from the median.
Summing the scalar median inequalities proves (2) with factor two independently of the dimension.
All generator sets are fixed, so vanishing mean changes per generator control the normalized sum over edges with multiplicities.
Singletons contribute zero.
Coupling \(y\) with \(sy\) gives (3) and controls the row densities.
Their mean is at least \(\delta\), so the bad fraction tends to zero.

For close rows, a good member of the pair supplies the lower bound \(\delta/4\) on their fraction of nonblank agreements.
Summing at the columns gives at most \(M\) good neighbors even at an exceptional center.
Thus if \(F\) is the set of rows with excessive \(e_s\), at most \(2M|F|\) rows with both \(x,sx\) good can see \(F\) near \(x\) or \(sF\) near \(sx\).
Elsewhere each matched distance is either capped on both sides or changes after capping by at most twice the error threshold.
Sorting cannot increase this uniform discrepancy.
Boundedness converts convergence in probability to vanishing mean changes.
After (2) and subsequence selection, the finitely many limiting means give a gap below every positive limit.
The first \(M\) entries contain every distance strictly below the cap at a good row.
Hence a single vanishing bound works on a set of relative size tending to one.
The triangle inequality gives transitivity there.
Applying (3) forward and backward across the gap gives the class injection in (4), with an arbitrary completion on the remaining labels.
The column argument uses the opposite multiplicity bound and admits a common subsequence.

For (5), at a column in \(Y^*\) the first \(l\) independent draws are entirely blank with probability at most \((1-\delta/2)^l\).
Otherwise they leave at most \(L\) candidate columns.
Conditional on these draws, each candidate in a different good class survives the fresh \(l\) draws with probability at most \((1-\eta_Y)^l\).
Collisions with exceptional columns cost at most \(L\) columns per exceptional nonblank tuple, and an all-blank tuple is already ambiguous.
The same fiber bound on both sides of a generator step confines changes of ambiguity to the mismatches and their old and new nonblank fibers.
The estimate for \(u\) follows by summing the uniform within-class disagreement over at most \(r\binom{M}{2}\) tests per class and weighting by class size.

The gaps are fixed before choosing \(r=2l\), which stays fixed in every subsequent limit.
The word tests on the diagonal product are powers of the original fixed fractions.
A fixed word incurs at most the sum of its letter errors under edits, including inverses.
After decomposition, the mean of \(b\) is below \(\eta_X/16+o(1)\), so the cells of mean below \(\eta_X/8\) have weight at least \(1/2-o(1)\).
The size-weighted mean of the within-cell deviations tends to zero by (2).
For each successive word list choose indices far enough out that its total error and all other required nonnegative errors have vanishing sum in weighted mean.
Restricting to the indicated positive weight still gives a vanishing mean, hence a choice of \(C\) satisfying all bounds.
Markov's inequality then gives the pointwise requirements, including \(b<\eta_X/4\) outside a negligible set.
No independence of coordinates conditional on \(C\) is needed.

### From labels to centralizing permutations

Transport of \(\nu\) costs at most twice the number of failed label steps.
Every change of an integer mass costs at least one, and at most \(M^r\) points carry each label.
Thus the multiplicity function on \(C\) concentrates by (2), and its integer values force concentration at one \(j_n\).
In particular \(j_n|W|=(1-o(1))|C|\), so a loss of \(o(|C|)\) labels is negligible on \(W\).
The nonexceptional labels have equal masses, and changing the remaining points affects the law by \(o(1)\) in total variation.
Equivariance for inverse letters follows by changing the uniform starting point, and the union bound gives each fixed word.

For \(M_{\mathbf x,\mathbf z}\), coupling the column variable under the generator bounds the mean change by twice the sum of the two tuple error means, up to the negligible edits.
The diagonal on \(C^2\) again satisfies the word tests.
Thus (2) on its edited cells gives a common vanishing deviation bound for retained pairs.
Within one cell equal first labels permit replacing \(\mathbf x'\) by \(\mathbf x\) at cost at most \(2r\epsilon_n\) in the joint law.
After removal of ambiguous fibers each first tuple identifies one column class.
Removing classes on which either target varies therefore removes whole remaining fibers.
On every surviving fiber with differing targets the two laws contribute twice the fiber mass to their \(\ell^1\) difference.
This proves the displayed disagreement bound in C484, which is strictly below \(\eta_X\) for large \(n\).
Each target coordinate has at most this disagreement, hence the target labels agree.
Swapping the two slots preserves the comparison of the laws and proves injectivity, without assuming the cell is symmetric.

For independent uniform \(x,z\in C\), write \(E\) for their cell and \(H_x\) for its conditional histogram given \(x\).
Coupling \(z\) with \(sz\) controls the changes of \(H_x\) by the fraction of edited edges.
The identity
\[
 \mathbb E_E d_{\rm TV}(\operatorname{Law}(x\mid E),\operatorname{Unif}(C))
   =\tfrac12\mathbb E_x\|H_x-\mathbb E H_x\|_1
\]
and (2) give precisely the size-weighted bound, also for the other marginal.
The event that both pairs are retained, the cell stays fixed and both label steps succeed has probability \(1-o(1)\) under the original product law.
On this event the two compositions in (6) agree at the first label.
Replacing its conditional law by uniform on \(W\) costs \(o(1)\) in mean by the histogram bound and the law of \(q_0\).
For (7) make the same replacement in reverse and use the recovered second label.
Independence is used after averaging over the cells, when the two original points have their product law.

### Kernel and ergodicity

For any sequence of subsets, (7) gives mean displacement \(2p_n(1-p_n)+o(1)\) with a total variation error uniform in the subsets.
By (6) the weight of cells with excessive commutator error for any generator tends to zero at a sufficiently slowly decreasing threshold.
Displacement is bounded by one, so some remaining permutation attains the claimed lower bound up to \(o(1)\).
The choice can depend on the subset sequence.
For a word's fixed set the displacement is at most twice the commutation error with the word, since every fixed point sent outside witnesses a failure to commute.
The word error is bounded by the sum of its letter errors.
Thus each fixed fraction approaches the set \(\{0,1\}\), and countability permits convergence for all words on one subsequence.
Bi-invariance of the Hamming metric gives normality of the limiting kernel in the free group.
Near equivariance and the nearly uniform label law put all relations of \(K\) in that kernel.

Given any finite list of distinct elements of its image \(N\) in \(K\), apply the nonidentity word tests on \(C\) to their pairwise differences.
With probability tending to one their images of a common point are distinct, have its \(q_0\)-label and each avoid the reassigned points, since every word acts by a permutation.
They lie in one genuine \(q\)-fiber, proving \(|N|\le M^r\) even if some \(q_0\)-fiber is large.
The quotient is infinite, its word tests are those of a sofic approximation and the sizes of \(W\) tend to infinity by testing arbitrarily large finite lists of distinct quotient elements.

For each internal set the chosen permutations define an element of the metric ultraproduct centralizing every generator.
An invariant measurable set at distance \(a\) in measure from that internal set bounds its displacement by \(2a\).
Internal sets approximate every Loeb measurable set in measure, since they form the generating algebra before completion.
If the invariant set had measure strictly between zero and one, the lower bound \(2p(1-p)\) for the displacement of an internal approximation of measure \(p\) would stay positive as \(a\) tends to zero.
This proves ergodicity of the centralizer of the sofic embedding.
Pullback preserves the invariant space and almost invariance, giving property (T) for \(K/N\).
Theorem A of AT26 gives LEF without a finite presentation assumption.

### Product and common models

For the first consequence, failure of divergence gives positive mass below a fixed size multiple along a subsequence.
The row histogram has vanishing mean generator change by simultaneous transport of the columns.
After (2), multiplication by \(|X||Y|\) gives the claimed absolute count error.
Each mean nonblank count is at most \(L_0\) by division of the cell size by \(|X|\), and likewise by \(|Y|\) for columns.
Counts above \(2L_0\) cost at least half their mass in error.
Removing both exceptional sets measured on the original coloring loses vanishing density and changes each generator error by at most twice that loss.
Rounding \(2L_0\) up gives the fixed multiplicity bound.

In the common model, commutation up to negligible error survives the edits and inversion.
The image labels under a generator of the other system thus give negligible total crossing edges.
The largest-color bounds in both directions give mutually chosen cells off a negligible set, allowing simultaneous transport of \(I,J\) by permutations up to those errors.
For the table of \((I,T)\) let \(c_i\) be row \(i\) of total mass \(a_i\), and \(\sigma\) the induced permutation of \(I\) under \(\gamma_s\).
Since \(T\) is preserved up to negligible error,
\[
 \sum_i a_i\|c_i/a_i-c_{\sigma i}/a_{\sigma i}\|_1
 \le 2\sum_i\|c_i-c_{\sigma i}\|_1=o(|V|).
\]
The same conditional histogram is almost invariant under \(\alpha\), hence under \(\beta_s=\alpha_s^{-1}\gamma_s\).
Combined expansion proves the product estimate.
For \(J,T\) use \(\beta\) and \(\gamma\), and for \(I,J\) use preservation of \(I\) by \(\alpha\) and of \(J\) by \(\beta\).
Only pairwise product estimates enter.

An integer count change costs at least one in the table error.
At each crossing of a fixed threshold the smaller side bounds the number of successfully transported points.
This makes \(k_{IJ}\le k_0\) almost invariant, so its positive lower probability and combined expansion force probability tending to one.
For (8), either factor-two violation costs at least half the observed count in the respective absolute error.
On the event in (1), \(d_T\le L_0b_J\) and \(d_T\le L_0a_I\), giving the bound \(4L_0 k_0\) in both cases.
The resulting list of qualifying labels is nonempty on a positive fraction.
For transport by \(\gamma_s\) discard small source pairs touching a failure and small target pairs touching its image.
Pulling the latter set back costs the same number of vertices because the step is a permutation.
Each side costs at most \(k_0\) times the number of failures.
Apart from threshold crossings, the remaining small pairs correspond bijectively point by point, since a successful target preimage must have the unique inverse pair of labels.
Both predicates and \(T\) are then preserved on all points of these pairs, justifying the fixed-order choice.
The total variation bound for \((I,J)\) transfers the density and the generator tests to the product law.

The conditional marginal errors, large-intersection fractions, edits and label errors all have vanishing size-weighted means on the respective component families.
Increasing finite lists of word tests therefore permit the two selections on the same subsequence.
Independent uniform sampling in \(U\times V'\) gives the required product law up to these two marginal errors.
The induced steps on \(I(y),J(x)\) are those of \(\beta_s,\alpha_s\), respectively, which also give the steps of \(\gamma_s\) up to the stated errors.
After blanking excessive rows and columns, distinct \(I\)-labels producing \(t\) at fixed \(J\) use distinct witnesses in \(B_J\cap D_t\), at most \(R\) in number.
Each contributes at most \(k_0\) columns, and interchanging the roles gives the row bound.
This is the required contradiction to the criterion.

### Combined decomposition and the coordinate group

In each old system sum over the cells the number of vertices outside their cell's most frequent combined component.
The largest-color bound makes this sum negligible relative to the whole model size.
With a slowly vanishing threshold \(\epsilon\), the cells whose most frequent component contains less than \(1-\epsilon\) of their mass also have negligible total mass.
Thus size-weighted selection can preserve positive event mass and all the vanishing errors, including the three containment requirements.
The edited combined permutations restrict to that component, and the product permutations there retain the diagonal word tests.

Write \(Z\) for the selected component.
The total outside mass of old cells having at least \(1-\epsilon\) of their size in \(Z\) is at most \(\epsilon |Z|/(1-\epsilon)\).
This controls the edges touching the outside in the reverse comparison because degrees are bounded.
Together with the restricted edit bounds, the two majority arguments give mutual choices except on \(o(|Z|)\) points.
Summing differences of matched cells counts only forward or backward exceptions and the indicated outside mass.
Dividing by the old sizes and weighting by the numbers of selected points gives relative errors tending to zero in probability.
Consequently the diagonal size condition transfers with factor \(2L_0\).
For intersections one needs the stronger counting argument in C484.
After removing points failing either matching, each new pair corresponds to at most one old pair.
Every additional point in a new pair must then be exceptional, and can affect at most \(k_0\) retained vertices from a small old pair.
The fixed bound therefore survives on the event except for \(o(|Z|)\) points.

I checked the coordinate and conjugation arguments in [C483](../../claims/Yin_C_A0483_v1.md#decision-reviewed-nielsen-quotient) and used R425 for its unchanged upstream construction.
Removing the subsequent decision and restoring the initial selector reproduces the blob inspected in R425.
The coordinate group is a quotient of the finitely generated Kazhdan elementary group there.
The commutator with \(e_{12}(1)\) detects the image of \(d(w)\), giving a nontrivial map from \(P\).
Any nontrivial image of this finitely presented \(P\) in a LEF group would detect some generator, and adjoining inverse pairs and all relator prefixes gives a forbidden finite quotient.
If \(K/N\) were LEF, the map would thus land in finite \(N\), again impossible.
This also forces \(K\) to be infinite.
The four rows of (4) in C483 cover all choices at distinct indices and conjugate the diagonal to a coordinate.
The two commuting copies generate a quotient of \(K\times K\), which has property (T) by the commuting fixed-space projections and passage to quotients.
Under the soficity hypothesis the restricted word tests therefore permit the combined decomposition, with repeated generator images represented by the same permutation up to negligible errors.

### Source scope

The original passages cover the external inputs at the stated scopes.
I checked BS15, arXiv:1501.05753v1, Proposition 3.4 and Remark 3.6 on pp. 7–8 against its source unit, including extension by trivial generators and restriction to the free group on a finite alphabet.
I checked KT26, arXiv:2608.06222v3, Lemmas 2.4 and 2.5 and their counting and level-set proofs on pp. 4–5 for multigraphs.
In AT26, arXiv:2608.05362v1, Definitions 2.1–2.2 and Theorem 2.5 on pp. 3–4 allow the labeled generator edits on the same sets, with fixed singleton leftovers.
I checked Theorem A on p. 2 and its use of arbitrary finite sets and normalized Hamming metrics in the proof on p. 17, including the passage through Theorem 3.1 and Proposition 2.9.
I accept these external inputs for the indicated uses without a full independent audit of their proofs and underlying references.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0484_v1.md#statement) | Coloring criterion, both diagonal component conclusions, combined edits and application to the coordinate group. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0484_v1.md#argument) | Whole proof including both selections of expanding models, the finite kernel, ergodicity, pair laws, bounded intersections and transfer of the original event. |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0484_v1.md#decision-initial) | Open candidate and declared dependencies at the inspected blob. |
| [Finding](#finding) | [C483](../../claims/Yin_C_A0483_v1.md#decision-reviewed-nielsen-quotient) | Detecting coordinate group, finitely presented source, property (T), conjugation and subgroup restrictions. |
| [Finding](#finding) | [R425](Yin_R_A0425_v1.md#finding) | Unchanged construction of the quotient and its coordinate images in C483. |
| [Finding](#finding) | [BS15](../literature/BS15/Yin_U001.md#bs15-u001) | Proposition 3.4 and Remark 3.6 for the fixed-word tests in free permutation models. |
| [Finding](#finding) | [AT26](../../literature/pdf/AT26.pdf#page=2) | Theorem A for the ergodic centralizer of the sofic embedding of the Kazhdan quotient. |
| [Finding](#finding) | [AT26 decomposition](../../literature/pdf/AT26.pdf#page=4) | Theorem 2.5 for the fixed tuple product, its selected component squared, and the common models. |
| [Finding](#finding) | [KT26](../../literature/pdf/KT26--arxiv-v3.pdf#page=4) | Lemmas 2.4 and 2.5 on pp. 4–5 for majority and median estimates, including vector concentration. |
| [Finding](#finding) | [Original question](../../tasks/Yin_T_A0007_v1.md#contract) | Comparison only with the full determinant converse and the remaining soficity question. |
