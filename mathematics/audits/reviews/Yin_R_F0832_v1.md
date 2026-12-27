---
author: Yin
---

# Gaussian corrections at a sublinear number of kernel directions

## Finding

At 2026-12-27T21:21 UTC a separate agent for Yin independently checked the full [candidate of 2026-12-27T21:18](../../claims/Yin_C_F0828_v1.md#decision-gaussian-rank-candidate), including (8)–(12), both sufficient ranks and the finite and free realizations.
The reviewer had no part in development and received the fixed candidate, its selected inputs and the review instructions without development discussion or prior verdicts.
I find the argument valid at its stated scope.
There is no outstanding mathematical gap in this candidate.
The conclusion concerns each fixed parameter separately under each admissible coupling.
It leaves open the almost sure limit of an arbitrary uncorrected expression on singular sizes.

### Conditional laws and the criterion

The measurable version retains the convention that \(\pi\) is an orthogonal projection of rank \(k\) on \(\mathbb C^{qn}\).
At each size the data, including any chosen amplitude, must leave the fresh Gaussian matrices conditionally independent with their specified laws.
One need never condition on the data at other sizes.
A measurable isometry \(U\) onto the projected space is obtained by orthonormalizing projected coordinate vectors in order and skipping zero residuals.
Then \(GU,HU\) are independent lists of \(k\) columns with entry variance \(1/n\), by their Gaussian covariances and zero pseudocovariances.
Orthogonality matters here.
For example the oblique idempotent \(e_1(e_1+e^n e_2)^*\) has rank one, but the norm of the resulting outer product is \(\|Ge_1\|\,\|H(e_1+e^n e_2)\|\).
Dividing by \(e^n\) gives a limit of \(m\) in probability by concentration of the two squared column norms, so even the proposed amplitude \(e^{-\sqrt{n/2}}\) would not suffice in that enlarged class.

Off the finite spectrum put \(T=(zI-F_n)^{-1}\).
Factoring out \(zI-F_n\) and reversing the rectangular factors inside the determinant gives the stated \(k\)-square ratio with sign \(-u\).
The one-step estimate applies to \(-uT\) without bounds on \(T\).
For \(1\le k\le n\), the logarithmic error divided by \(N\) is bounded outside its failure event by a constant times
\[
  \frac{k}{N}\log(e n/k)+\frac{\log n}{N},
\]
which vanishes along every sublinear sequence.
The empty determinant gives equality at \(k=0\).
On each disk integrate the failure indicator restricted to \(1\le k\le n\).
Its expected area is \(O_D(n^{-12})\), hence the probability of area exceeding \(n^{-2}\) is \(O_D(n^{-10})\).
One can discard \(k>n\) pathwise without assuming summability of those probabilities.
Integer disks suffice.
For fixed \(u\ne0\) the extra cost is at most \(k|\log|u||\).
For (10) the exact summand is \(\log^+(|u_n|/s)=(\log^-s-b_n)^+\) since \(b_n\ge0\).
The indicated choice has \(b_n\to\infty\) and \(kb_n/n\le\sqrt{k/n}\).
The Gaussian norm bounds therefore give the asserted vanishing in norm.

Local convergence in area of the comparison error gives convergence of its two-level difference in product area.
For the actual potentials the [centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) is bounded and continuous as a function of its center \(y\) on the sphere with values in \(L^v(D_R)\) for every \(1\le v<\infty\).
This gives necessity and, after subtracting the unit disk averages, the centered norm and moment conclusions by bounded convergence.
The same reasoning for bounded continuous tests gives the mean measure conclusion.
Conversely the two-level errors for actual potentials are bounded in disk-product \(L^2\), so convergence in measure implies convergence in \(L^1\).
Averaging in the second variable removes a constant.
Taking the Laplacian gives vague convergence, which suffices since the target has total mass one.
This argument imposes no integrability bound on the discarded random constants.

### Sufficient ranks

For the first choice, intersection with \(\ker\Delta_n\) costs at most \(k\) dimensions in either singular value comparison.
In increasing order the lower estimate on singular values for \(i>k\) bounds the retained negative sum above by \(D_{n,0}(A_n,z)\).
The upper estimate for \(k<i\le N-k\) bounds it below by \(D_{n,2k}(A_n,z)\).
Their separation is exactly \(J_{2k}((zI-A_n)^{-1})/N\), so (6) applies even at the realized ranks.
For positive logs the difference between the two centered sums on the disk of radius \(R\) is at most \(2R/M+2k\log M/N\).
The first term uses the \(1/M\)-Lipschitz tail and the second uses rank interlacing twice.
This establishes the comparison in the required order of limits even for unbounded errors.

For the second choice the weak singular laws at zero and at almost every shift give the limits of fixed truncations.
The same Lipschitz bound controls the centered positive tails.
The free evaluation has finite positive logarithm under normalized matrix trace, so the [recorded Haagerup–Schultz Theorem 2.7](../../claims/Yin_C_F0394_v1.md#proof) applies and \(D=P-U_\mu\) is locally integrable.
For each fixed \(j\), bounded convergence gives the claimed disk \(L^1\) convergence.
Under the product coupling the violations at threshold \(1/j\) are independent since each uses only one size and a deterministic target.
Their almost sure eventual absence forces summability.
Thus the block selection gives total violation probability sum at most \(\sum_j 2^{-j}\) under **every** coupling, by unchanged one-size marginals.
Monotone convergence on each fixed disk now gives the moving truncation limit.

Since \(m\) is fixed, \(\lceil N/\sqrt{j_n}\rceil=o(n)\) and is eventually at most \(n\).
More than this many values below \(e^{-j_n}\) would force \(B_{n,j_n}>\sqrt{j_n}\), on an area tending to zero by the disk integral bound.
Elsewhere trimming at least that many makes the remaining negative sum at most \(B_{n,j_n}\).
The lower bound \(B_{n,j}-jk/N\) works at every fixed \(j\), yielding the same limit after \(n\) and then \(j\) tend to infinity.
Neither estimate requires the chosen rank to be independent of \(F_n\).
In the prescribed kernel construction the exceptional edges cost \(O(k_n/n)\) in (L-off) and occur with probability at most \(n^{-3}\) per size.
The prescribed diagonal sites cost \(k_n/n\) in (D-trunc), and the complementary determinant is a nonzero polynomial in continuous independent diagonals.
This realizes the eventual ranks without altering the original laws.

### Compressed Gaussian and realizations

Conditionally \(U^*ZU\) has covariance \(n^{-1}I\) on its \(k^2\) entries and zero pseudocovariance.
The two nets give a tail at most \(9^{4k}\exp(-ns^2/4)\) for its norm above \(s\).
In Gram–Schmidt order, \(R_j\) equal to \(n\) times the squared residual has a conditional gamma law of unit rate and shape equal to the remaining dimension \(j\).
Its negative moment of order \(\alpha/2\) is bounded by \(C_\alpha j^{-\alpha/2}\) for \(0<\alpha<1\), using \(\mathbb E[R_j^{-1}]=1/(j-1)\) for \(j>1\) and direct integration for \(j=1\).
The determinant thus has negative moment of order \(\alpha\) at most \(C_\alpha^k(n^k/k!)^{\alpha/2}\).
Markov's inequality and eventual norm at most one give (12).
These bounds can be applied on the single-size good events before passing to almost sure conclusions.

After both singular basis changes the lists remain independent.
Write \(X_a,Y_a\) for their first \(a\) columns.
Extraction of column phases gives, up to sign,
\[
 \left(\prod_{i=1}^a d_i\right)
 \det(Y_a^*\operatorname{diag}(s_i^\downarrow(T))X_a).
\]
The two sets of row phases select exactly the first \(a\) rows in Cauchy–Binet.
The singular product is \(e^{J_k(T)}\), with empty product one.
The weight loss is bounded by \(-\sum_{i=1}^k\log d_i=J_k(Z_0^{-1})\).
At most \(k+2a\) scalar phase integrations and two square Gaussian determinants cost \(O(k\log(e n/k))\) in the logarithmic moment estimate since \(a\log(e n/a)\) increases up to \(n\).
The upper bound follows from the singular factors \(1+C s_i^\downarrow(T)\).
This verifies both tails needed for the disk argument.
Full column rank of the lists and invertibility of the compression give exact rank \(k\) eventually, including the zero correction at \(k=0\).

Independent GUE pairs yield independent circular entries even across reflected positions by joint Gaussianity and both vanishing cross covariances.
The weight \(t=1\) yields half the projection, so multiplier \(2X_0\) realizes the original error.
A general complex \(u\) can likewise be absorbed into the output multiplier \(2uG\) at weight one.
In (11) the splitting \(\operatorname{ran}L_0\oplus\ker L_0^*\) forces the second and fourth unknowns successively for every input, independently of the minimum-norm choices.
The sign in the output gives the positive correction in the \(D-CQ^\dagger B\) convention.
Grouping equations in pairs makes the denominator block triangular with invertible affiliated diagonal blocks at the free tuple, since the free square injective \(L_0\) has dense range.
Consequently the free projection vanishes and the free output is unchanged.

I checked the cited project results at the interfaces used here and the Gaussian and centering arguments in detail.
The source check uses the recorded statement of the Brown representation for the affiliated logarithmic class.
I found no missing substantive source input at this scope and did not re-audit the external theorem or the full upstream chains of the nested limit theorems.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Gaussian corrections](../../claims/Yin_C_F0828_v1.md#statement) | Full criterion, both sufficient choices and vanishing corrections for the stated data and coupling quantifiers. |
| [Finding](#finding) | [Conditional comparison](../../claims/Yin_C_F0828_v1.md#argument) | Gaussian realization, determinant ratio, (8)–(9), summability in area and equivalence in both directions. |
| [Finding](#finding) | [Rank comparison](../../claims/Yin_C_F0828_v1.md#same-rank) | Trimmed negative sums, centered positive logarithms, unrestricted magnitude of the rank error and repeated kernel. |
| [Finding](#finding) | [Deterministic sufficient rank](../../claims/Yin_C_F0828_v1.md#floor) | Free limits, moving truncations, transfer from the product coupling and all eventual sublinear ranks above the threshold. |
| [Finding](#finding) | [Vanishing corrections](../../claims/Yin_C_F0828_v1.md#amplitude) | Measurable data in (10), compressed matrix, weighted phases, affine blocks, norm and rank in (11)–(12). |
| [Finding](#finding) | [Qualitative setting](../../claims/Yin_C_F0827_v1.md#statement) | Within-size independence, actual Moore–Penrose convention, fixed parameters and coupling scope. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized singular evaluations and normalization only. |
| [Finding](#finding) | [Nested result](../../claims/Yin_C_F0799_v1.md#statement) | Unmodified limit in probability and free evaluation conventions. |
| [Finding](#finding) | [Reference hypotheses](../../claims/Yin_C_F0827_v1.md#reference) | Pathwise (6) and weak convergence as hypotheses, including the stated scope of normal and polynomial examples. |
| [Finding](#finding) | [Projective test](../../claims/Yin_C_F0827_v1.md#transfer) | Two-level criterion (4) only. |
| [Finding](#finding) | [Weighted realization](../../claims/Yin_C_F0827_v1.md#realization) | Formula (7), finite weight convention, centered conclusions and prescribed ranks. |
| [Finding](#finding) | [Gaussian estimates](../../claims/Yin_C_F0627_v1.md#gaussian) | One-step comparison, norm and negative moment bounds, phase extraction and adaptation to unequal weights. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_F0510_v1.md#centering) | Centered kernels, local norms, Laplacian and tightness. |
| [Finding](#finding) | [Nested singular limits](../../claims/Yin_C_F0477_v1.md#arrays) | Ranks, weak singular probabilities for shifts and finite positive free logarithm. |
