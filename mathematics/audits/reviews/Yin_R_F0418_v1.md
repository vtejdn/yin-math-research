---
author: Yin
---

# Independent review of the sitewise relation for stacked row systems

## Finding

At 2026-12-15T16:16 UTC an isolated Codex reviewer outside proof development checked the [statement](../../claims/Yin_C_F0414_v1.md#statement) and the entire argument through (4).
The initial inputs were the candidate, the Task scope, the necessary mathematical inputs and the governing rules.
No prior finding on the candidate, development discussion or proposer defense was supplied.
I verified the local clarification that the Gaussian probability in the rectangle argument is a lower bound.

The implication holds with probability tending to one for each prescribed partition and admissible joint law of the coefficients and phases.
It supplies one bounded site diagonal map for all diagonal completions satisfying the hypotheses on that event.
The extra transpose and phase hypotheses and the assumed rank bounds limit this result to an intermediate step for [F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
This review makes no almost sure convergence or Task completion finding.

### Rectangles and training

In each tested column the large coordinates in one color provide at least \(\delta n/g\) terms.
After conjugating the whole sum if necessary they belong to one row of that color.
The remaining colors and the subtracted copy contribute translations independent of those terms.
For the first copy, deleting rows with too many exceptional positions under (L-off) loses \(o(n)\) indices, uniformly in the chosen groups.
The truncated second moment of an independent difference at a good position is at least \(1/n\) up to \(2\eta_n\).
Thus (6) of F0398 applies with the spare coefficient and output thresholds and gives the required \(1/20\) bound.
Disjointness of the groups makes the column samples independent despite Hermitian reflection.

The first witness from the countable test family has expected copied count at most \(|J|/20+o(n)\).
Swapping the two samples independently by column gives a sign sum with coefficients of modulus at most one and threshold \(|J|/4\).
Its upper tail is at most \(e^{-|J|/32}\).
The two square windows per column use eight real hyperplanes in \(2g|I|\) variables, with boundary patterns obtained by a small common contraction.
For \(|J|\ge n/20\) the logarithm of the pattern count divided by \(|J|\) tends uniformly to zero as \(\alpha\downarrow0\).
Hence \(\alpha\) works independently of the window size and of \(a\).

When \(\operatorname{Tr}Q\ge\epsilon n\), at least \(\epsilon n/2\) coordinates have \(Q_{rr}\ge\epsilon/(2g)\).
Their Gaussian tail probabilities are \(\exp(-\epsilon/(4gQ_{rr}))\ge e^{-1/2}\).
Since the count is bounded by \(gn\), its expectation yields a fixed positive probability of a linear count, compatible with the norm cutoff by Markov.
Rescaling contradicts the uniform vector bound for sufficiently small fixed \(\rho\).
The resulting estimate for every fixed \(\epsilon\) even permits the common singular value cutoff \(e^{-\sqrt n}\) for large \(n\).
On passing to the \(q\) channels the adjoint coefficient map is bounded below by \(\sqrt c\), and avoiding the bad singular space costs at most \(q\) times its dimension.

The truncated inverse and \(L\) use only the training cross and the independent parameters.
The training block of \(V\) has expected squared Hilbert–Schmidt norm \(O(n)\), so the factors in the row and column operations have subexponential norm on the indicated events.
Writing \(d=\operatorname{rank}Q_0\), the zero lower left block follows from \(LQ_0=0\).
Deleting \(Q_0U_0\) costs rank at most \(d\), and \(q|I|-d\) unit singular values remain in the first block.
This bounds the count in (6) by \(r_n+2d\) because \(e^{-an+o(n)}<e^{-3an/4}\).

### Cuts and diagonal blocks

The restricted test has a deterministic rank allowance and contains no diagonal variables.
For the maximizing cut fixed by training, condition further on the unchanged validation rows and write \(p\) for the conditional success probability.
Let \(G\) be the training event of at least \(\epsilon n\) large cut singular values.
The probability of \(G\) and both successes is \(\mathbb E[\mathbf1_Gp^2]\ge(\mathbb E[\mathbf1_Gp])^2\).
The difference rectangle has its original independent difference law conditional on training and the unchanged rows.
Avoiding its exceptional left directions after applying the cut adjoint costs \(o(n)\) dimensions.
The product then has at least \(\epsilon n-o(n)\) singular values above \(e^{-an/2-o(n)}\), incompatible with the two approximations at combined error \(2e^{-3an/4}\).
This uses a uniform bound for each chosen rectangle without requiring simultaneous success over all cuts.

If the pivot size \(k>2r\), its scaled determinant is at most \(\exp(-ank/20+r\,o(n))<1\).
The empty pivot is allowed.
Adjoining a scalar row and column at distinct unused sites is admissible, so the determinant ratio bounds the corresponding residual entry by \(\lambda\).
The pivot subtraction and the exceptional rows and columns cost at most \((1+4q)k\) in rank altogether.
The remaining norm error is at most \(qn\lambda<1\), so at most \((1+4q)k\) diagonal blocks can have norm above \(\|L\|+1\).
Zeroing them still costs \(o(n)\) in rank.
Returning to (6) on all columns, the errors sum to at most \(e^{-3an/4}+qn\lambda P_n<e^{-an/6}\) eventually.
The formula defining the blocks is fixed by training even on failure of a validation test.

### Directions and the common map

The weighted mass starts at \(2/n\) by centering.
The lower cutoff loses at most \(n^{-2}\), and the upper cutoff loses \(o(1/n)\) uniformly by the two single-copy tail bounds and independence.
The identity \(|\Delta|^2|\sigma_j\theta^2-1|^2=|\Delta-\sigma_j\bar\Delta|^2\) transfers (1) to the weighted directions outside \(o(n^2)\) positions.
Coordinate medians and a nearest unit point preserve convergence to one, and conjugating the choices preserves the reverse law.

If three quarters of the weighted mass have discrepancy at most \(u\), the projected median has discrepancy at most \((1+4\sqrt2)u\).
Thus a violation of (8) yields (9) with probability at least \(c'/(n\eta_n^2)\) since \(e^{-an/12}/(10n)>e^{-an/10}\) eventually.
With \(\epsilon n^2\) violations, deleting fewer than \(\epsilon n/4\) endpoints leaves at least \(\epsilon n^2/2\) eligible edges.
Independence and \(\eta_n\to0\) make the probability of no success there negligible even after the \(2^{2n}\) choices.
The matching is chosen from pair samples before the independent bits.
Conditioning also on the shared bits and other colors gives the same conditional square bound as for cuts.
With probability tending to one at least \(\epsilon n/32\) changed matching blocks each contribute a singular value above \(e^{-an/10}\), exceeding the two-test tolerance \(2e^{-an/6}\).
This proves (8) on the required implication events.

Only finitely many cells and colors are combined, so all normalized exceptional counts admit common deterministic vanishing allowances by a diagonal choice.
After removing vertices of high exceptional degree and large phase error, the degree bound exceeds \(2n/3\) since \(m\ge40\).
Every retained vertex lies in a triangle.
The lower norm bound on each \(K_j\) and the conjugate reverse choices yield the stated products \(z_i z_l\).
The triangle gives \(|z_i^2-1|=O(e^{-an/12})\), and \(z_i=1+o(1)\) ensures \(|z_i+1|\ge1\), so \(|z_i-1|=O(e^{-an/12})\).
On those sites \(c\|D_i\|^2\le\sum_j\|D_iK_j\|^2\le g(C+1)^2\) eventually.
Truncation by this fixed norm bound alone therefore costs rank \(o(n)\).
The stacked error \(\sqrt m e^{-an/6}\) and the phase errors \(O(e^{-an/12})\) fit (4).
All validation events omit the diagonal blocks, and the deterministic norm and rank implications hold for every admissible completion.

### Source scope

The [BCH24 source inspection](../literature/BCH24/Yin_U001.md#bch24-u001) identifies the concentration inequality (4.8) and the copied-sample argument of Lemma 4.1 in arXiv v2, pp. 9–11.
I used that inspection for the external input and checked the reflected and rectangular applications in the indicated claims.
The weighted cutoff and matching arguments use only the cited portions of F0405 and F0412, with the [difference law](../../claims/Yin_C_F0402_v1.md#statement) checked directly.
No pseudovariance gap, nonlinear polynomial estimate or diagonal tail condition enters these applications.
I found no unresolved source dependence in this proof and did not repeat the original literature proof audit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0414_v1.md#statement) | Hypotheses (1)–(3), quantifiers, diagonal uniformity and both estimates in (4). |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0414_v1.md#rectangle) | Independent differences, copied columns, Gaussian projection and the channel map. |
| [Finding](#finding) | [Training](../../claims/Yin_C_F0414_v1.md#training) | Truncated inverse and full-column residual rank in (5)–(6). |
| [Finding](#finding) | [Cuts](../../claims/Yin_C_F0414_v1.md#cuts) | Conditional comparison, disjoint pivot, truncation and (7). |
| [Finding](#finding) | [Directions](../../claims/Yin_C_F0414_v1.md#directions) | Weighted directions, medians, matching probability and the switch in (8)–(9). |
| [Finding](#finding) | [Reverse orientation](../../claims/Yin_C_F0414_v1.md#reverse) | Triangle estimates, fixed norm cutoff and simultaneous conclusion. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Centering, variance, within-size independence, reflection and (L-off). |
| [Finding](#finding) | [Scalar concentration](../../claims/Yin_C_F0398_v1.md#proof) | Equation (6) on good rows with translated disks and one color. |
| [Finding](#finding) | [Copied rows](../../claims/Yin_C_F0398_v1.md#spread) | First witness, independent interchanges and real hyperplane count. |
| [Finding](#finding) | [Direction law](../../claims/Yin_C_F0405_v1.md#signs) | Cutoff and weighted distribution of independent differences. |
| [Finding](#finding) | [Matching switch](../../claims/Yin_C_F0412_v1.md#matching) | Conditional product law of the refreshed matching choices. |
| [Finding](#finding) | [Difference normalization](../../claims/Yin_C_F0402_v1.md#statement) | Equation (2) and the retained second moment. |
| [Finding](#finding) | [BCH24 source inspection](../literature/BCH24/Yin_U001.md#bch24-u001) | Recorded arXiv v2 Sections 4.1–4.2 for (4.8) and the copied-sample count. |
