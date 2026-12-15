---
author: Yin
---

# One diagonal transformation for all small singular thresholds

## Finding

At 2026-12-15T17:55 UTC I completed an independent check of the [candidate dated 2026-12-15T17:52](../../claims/Yin_C_F0414_v2.md#decision-relative-candidate), including the whole proof of (2).
I worked in a separate Codex context outside proof development.
I formed my conclusions from the candidate, its mathematical inputs, the Task and applicable rules before consulting the independent findings on [the previous row estimate](Yin_R_F0418_v1.md#finding) and [the matching switch](Yin_R_F0416_v1.md#finding) for the unchanged inputs.
I received no development discussion or proposer defense.

The implication holds simultaneously over the stated diagonal completions and the closed interval of thresholds, including zero.
The partition is prescribed and the phases and coefficients may be jointly random under the stated independence and deterministic bounds.
This is an intermediate result in probability for [F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
The review makes no Task completion finding.

### Training and the disjoint cut

Within a cell the training and validation rectangles use disjoint unordered edges.
Conditioning on the prior coefficients and phases therefore preserves independence.
The wide rectangle argument applies both to the training group and to a training-selected row subset against the validation group.
Both column groups have at least \(n/20\) sites.
For differences the second copy acts as a translation in the scalar concentration bound, and the independent column interchanges still apply.
The adjoint coefficient map is bounded below by \(\sqrt c\) and avoiding the exceptional directions in each channel costs \(o(n)\) dimensions.
This gives the claimed deterministic cutoffs and exceptional counts with a uniform probability bound for each selected rectangle.

The truncated inverse is a Borel function of the training block, with norm bounded by the reciprocal cutoff.
The training part of \(V\) has expected squared Hilbert–Schmidt norm \(O(n)\), giving the required subexponential bound on \(L\).
The two multiplications cost a deterministic subexponential factor on the norm events.
The lower left block vanishes because \(LQ_0=0\).
Writing \(d=\operatorname{rank}Q_0\), deleting the upper right block costs at most \(d\) in rank and leaves \(q|I|-d\) unit singular values.
Since \(te^{o(n)}<1\) uniformly, one can choose a deterministic nonnegative integer \(r=o(n)\) bounding \(r_n+2d\) on these events as the rank allowance in (3).

For the first maximizing cut let \(p\) be the probability of the contrary validation test conditional on training and the unchanged rows.
The two trials on \(u>0\) have joint probability \(\mathbb E[\mathbf1_{\{u>0\}}p^2]\ge(\mathbb E[\mathbf1_{\{u>0\}}p])^2\).
On the rows \(A\) the \(V\) terms cancel.
Apply the cut adjoint to its first \(h\) left singular directions and require the image to avoid the bad left directions of the difference rectangle.
This leaves at least \(h-o(n)\) dimensions on which the product adjoint is bounded below by \(u e^{-o(n)}\).
For fixed positive \(\delta,\epsilon\) this exceeds the double-success error \(2u e^{-\epsilon n}\) on more than \(2r\) dimensions.
This proves (4) without assuming any positive deterministic lower bound for \(u\).
Taking the accuracies to zero sufficiently slowly now gives \(h=o(n)\) and \(u\le t e^{o(n)}\) on (3), also forcing \(u=0\) when \(t=0\).

### The pivot at relative precision

Deleting a scalar row and column preserves disjointness of the underlying site sets.
For a nonempty maximizing pivot at \(u>0\), the cofactor ratios are at most \(1/\lambda\), hence \(\|P^{-1}\|\le k/\lambda\).
If \(k\ge h\), restriction gives \(s_h^\downarrow(P)\le u\), contradicting \(\lambda/k>u\).
For \(u=0\) the same restriction excludes a nonzero minor of order at least \(h\).
The empty pivot covers the case of no usable entry.

Adjoining an off-diagonal scalar entry at unused sites preserves admissibility.
The determinant ratio bounds the residual entry by \(\lambda\), exactly zero in the maximal-order case.
Pivot subtraction and loss of the pivot sites cost rank at most \((1+4q)k\) in total.
The remaining norm error \(qn\lambda\) is at most \(t e^{o(n)}<1\) on the implication events.
Each block removed at the cutoff \(\|L\|+1\) contributes a singular value above this cutoff before removal, so there are at most \((1+4q)k\) such blocks by the rank bound.
Multiplication by \(U_0\) costs at most \(P_n\) on the error and leaves the rank allowance unchanged.
Thus (5) holds on all columns with a deterministic \(r_1=o(n)\) fixed before the phase tests.

### Directions, matching and uniformity

The truncated difference weight has mass \((2+o(1))/n\) on good pairs by centering, the two upper tail bounds and a lower cutoff loss at most \(n^{-2}\).
The identity \(|\Delta|^2|\sigma_j\theta^2-1|^2=|\Delta-\sigma_j\bar\Delta|^2\) gives the required convergence of the medians off \(o(n^2)\) pairs.
Conjugating the choices respects the reversed laws.

For \(w>0\), at least \(\lceil\delta n^2\rceil\) good pairs have discrepancy at least \(w\).
Mass \(3/4\) within \(w/10\) would put both coordinate medians in the box of radius \(2w/(10\|K_j\|)\) about one such direction.
Nearest unit projection would give discrepancy at most \((1+4\sqrt2)w/10<w\).
The weight bound \(4\eta_n^2\) and the lower length \(1/n\) therefore yield the asserted probability for each block difference above \(w/(10n)\).
Deleting \(\delta n/4\) endpoints leaves at least \(\delta n^2/2\) eligible pairs.
Independence and \(\eta_n\to0\) make the probability of no success there negligible even after the \(2^{2n}\) choices.

The matching is fixed by the pair samples before drawing the fair bits.
Conditioning also on shared bits and other colors gives the same square bound as for cuts, now on \(w>0\).
The binomial bound on changed bits holds before conditioning on test success.
At least \(\delta n/32\) changed blocks give separate singular values above \(w/(10n)>2w e^{-\epsilon n}\) with high probability on \(w>0\), ruling out a double success except with vanishing probability.
The quantile bound also works at \(w=0\), when fewer than \(\lceil\delta n^2\rceil\) discrepancies are positive.

All events used to compare the training quantiles with the validation residuals omit the threshold and the diagonal blocks.
The two successive choices of slowly decreasing accuracies can be made deterministically for all finitely many cells and colors.
Removing the excluded neighboring cells costs at most \((1/m+1/5)n+O(m)\) neighbors per site.
Discarding sites of high exceptional degree and large phase error then leaves degree above \(2n/3\).
On each triangle the conjugate reverse medians give the asserted products \(z_i z_l\) within \(O(t e^{o(n)})\) of one, using \(\|K_j\|\ge c\).
Taking two products divided by the third and using \(|1+z_i|\ge1\) eventually preserves this error even at zero.
The retained blocks obey \(c\|D_i\|^2\le\sum_j\|D_iK_j\|^2\le g(C+1)^2\) eventually.
Clipping by this fixed bound costs rank \(o(n)\), and stacking the residuals multiplies the maximal error by at most \(\sqrt m\).
These estimates yield common deterministic \(r'_n,L_n\) as stated.

The finite optimizations, tie rules, two pivot cases and norm cutoffs give a measurable \(D\) using only the allowed data.
The implication itself is measurable as well.
With \(D\) treated as an input, exhaust each strict failure by closed tests with margin \(1/b\) for integers \(b\ge1\), and project out the compact threshold interval and diagonal blocks bounded by \(P_n\).

### Sources

The [BCH24 inspection](../literature/BCH24/Yin_U001.md#bch24-u001) covers the scalar estimate (4.8) and copied-sample argument of Lemma 4.1 in arXiv v2, pp. 9–11.
I checked their indicated rectangular uses through the project inputs without repeating the original source audit.
I found no unresolved source dependence in the relative estimates.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0414_v2.md#statement) | Both conclusions in (2), the common map, all diagonal choices and every allowed threshold. |
| [Finding](#finding) | [Cuts](../../claims/Yin_C_F0414_v2.md#cuts) | Whole argument beginning with the training factors, rank accounting and conditional comparison (3)–(4). |
| [Finding](#finding) | [Pivot](../../claims/Yin_C_F0414_v2.md#pivot) | Cofactor ratios, maximal nonzero minors, clipping and the all-column implication (5). |
| [Finding](#finding) | [Validation](../../claims/Yin_C_F0414_v2.md#validation) | Random quantiles, switching, reverse comparisons, deterministic rates and zero threshold. |
| [Finding](#finding) | [Row setting](../../claims/Yin_C_F0414_v1.md#statement) | Signed discrepancy, phases, coefficient bounds, independence and prescribed partition. |
| [Finding](#finding) | [Training](../../claims/Yin_C_F0414_v1.md#training) | Disjoint split, truncated inverse and the two block operations. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0414_v1.md#rectangle) | Width and row conditions, independent differences and the coefficient map. |
| [Finding](#finding) | [Cut comparison](../../claims/Yin_C_F0414_v1.md#cuts) | Conditional resampling and the adjoint restriction for the product. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_F0414_v1.md#directions) | Difference weights, medians, reverse choices and matching probability. |
| [Finding](#finding) | [Two orientations](../../claims/Yin_C_F0414_v1.md#reverse) | Neighbor counts, triangle estimate, fixed norm cutoff and stacking. |
| [Finding](#finding) | [Matching switch](../../claims/Yin_C_F0412_v1.md#matching) | Pair samples, shared choices and the conditional law of the two trials. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, reflection, variance, centering and (L-off). |
| [Finding](#finding) | [Scalar bound](../../claims/Yin_C_F0398_v1.md#proof) | Equation (6) for one color and translated disks. |
| [Finding](#finding) | [Copied rows](../../claims/Yin_C_F0398_v1.md#spread) | Countable tests and independent swaps in rectangular applications. |
| [Finding](#finding) | [Direction weights](../../claims/Yin_C_F0405_v1.md#signs) | Truncated independent differences and the weighted law only. |
| [Finding](#finding) | [BCH24](../literature/BCH24/Yin_U001.md#bch24-u001) | Recorded concentration and interchange inputs to the rectangle argument. |
