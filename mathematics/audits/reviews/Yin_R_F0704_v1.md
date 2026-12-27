---
author: Yin
---

# Independent review of the rectangular estimate for several site classes

## Finding

Reviewed at `2026-12-27T06:22` UTC for Yin by a separate agent who took no part in developing the proof.
I examined the [candidate dated 2026-12-27T06:17](../../claims/Yin_C_F0700_v1.md#decision-rectangular-classes-candidate), its fixed inputs and the relevant Task scope in isolation, without prior project review findings, development discussion or author defenses.

**Verdict.** The whole argument establishes (4) and (5) with the stated simultaneous probability bound, including the omitted spans, the two-type specialization and the scalar example.
I found no unresolved step requiring repair for this Claim.
A test has one exceptional set and one inverse for all its inputs.
The finite lists of maps are prescribed given the auxiliary data, even though the partition and the choice from its list can depend on the sample.
The result leaves the construction of suitable maps in specific applications, recovery on the exceptional sites and convergence for singular rational evaluations open.

### Conditioning and input estimates

For a fixed labelled partition, freeze the independent auxiliary data and every unordered pair incident to \(P\).
Within each rectangle all unordered pairs are distinct and have both endpoints in \(O\), so the entries there retain their product law.
The second rectangle also avoids the frozen old principal blocks.
One can test (3) after the first freezing and the old singular count after the second.
The global row, singular and diagonal bounds enter by deterministic implications, with one failure allowance outside all unions.
In particular, no conditional estimate assumes that the sample selected this partition.

Both orientations of every omitted column are known at the first freezing.
Expanding a deleted input in a basis of each output class puts its contribution in (6) using the identity multiplier.
Restriction kills the endpoint coordinate space, and with \(m_D\) auxiliary multipliers the dimension in (6) is bounded by
\[
  \sum_s\dim H_s\left(\dim\mathcal L+2g m_D |P|\right).
\]
Thus sublinear omissions and auxiliary dimension fit (3) when the class weights describe proportions before those deletions.
Fixed signs and conjugation preserve the hypotheses and the paired spans.
Summability works under arbitrary coupling across sizes.

I checked the common row bound by splitting the matrix into the two triangles and the real and imaginary tests as in the [scalar argument](../../claims/Yin_C_F0398_v1.md#spread).
Each triangle has independent rows.
For threshold parameter \(K'\), the expected truncated supremum is \(O(1/K')\) by symmetrization and contraction, and its change under one row replacement is at most \(1/n\).
Taking the threshold large and splitting the exception allowance among finitely many input coordinates and classes gives the required bound even for sample-dependent vectors.
For the [spectral comparison](../../claims/Yin_C_F0397_v1.md#weak) one needs only a single zero-diagonal color.
After truncation and centering, double traversals of tree edges use the absolute second moments, and the average variance deficit tends to zero by (L-off).
The limiting law is supported on \([-2,2]\).
A continuous piecewise linear cutoff vanishing there and equal to one beyond modulus 3 has exponentially small fixed deviations since changing an upper row changes rank by at most two, as in the [bounded differences estimate](../../claims/Yin_C_F0186_v4.md#row-concentration).
Principal compression cannot increase the singular count.
For each fixed positive diagonal cutoff, (D-trunc) gives \(o(n)\) expected exceedances, so independent indicators give an exponential bound at each fixed positive fraction.

### Largest inputs and translated rows

Joint injectivity is uniform by compactness, and a line in a joint kernel would violate (1).
The observation residual rules out at most \(c^2n/(b_0a)^2\) of the largest sites by the threshold \(b_0a\).
Pigeonholing first over output classes and then over colors and coordinates gives the stated \(\delta n/(2kgq)\) lower count at the relaxed scalar threshold.
The chosen output class has at least \(4\beta n\) sites, enough for a disjoint row set \(J\).
This also explains why the scalar example with only \(B_{2,1,1}\) nonzero uses class two as output and has gain \(v_2-v_1\).

For a fixed relaxed witness the component tests imply a disk of radius \(2\sqrt{2}b_1/\sqrt n\).
Relative to the coefficient lower bound this gives \(u=4\sqrt{2q}b_1/b_0\) in the scalar estimate (6) of F0398.
Using a single color with zero diagonal avoids any assumption on diagonal logarithms.
The bound is uniform in the center after conditioning on the other colors.
The \(o(n)\) deterministic bad rows leave at least \(m/3\) good successes out of \(m/2\) original successes, and the two threshold relaxations allow a countable dense choice.

The translation uses the same parameters on every copy.
The first witness has at most \(m\) extra successes with conditional probability at least \(1/2\) by the stated expectation bound.
After rowwise permutation, any prescribed \(\lceil m/3\rceil\) selected successes must use distinct rows, giving the factor \(M_0^{-\lceil m/3\rceil}\).
The hyperplane count uses at most \(2(\delta d+\alpha)n\) real variables, including translations.
Contraction clears equality at the positive thresholds while preserving failures, and the permutation count does not need the column constraints.
Hence the copy count and dimension allowance can be fixed before \(b_1\).
Among more than \(m/2\) large translated outputs, at least one survives the two losses of at most \(\beta n/8\) rows each for large \(n\).
The resulting lower bound \(b\sqrt n\,a\) on the complementary input norm justifies (9) with \(M=1/b\), even for unbounded values on \(F\).

### Weighted rank and the old projection

At fixed input dimensions, limiting planes under vanishing observation errors are admissible and every positive limiting eigenvalue is eventually counted at thresholds tending to zero.
The range of \(C_s\) is the sum in (1).
This yields both uniform margins by compactness, including at a change of observation kernel dimension.
Replacing the weights by the retained proportions costs \(O(\alpha)\) in normalized gain.
Individual gains can be negative.
Zero input dimension and vanishing total output dimension are covered directly as stated.

The first spectral gap of the trace-one block covariance gives a nonzero direct sum of planes and discarded trace at most \(d\eta_{r+1}\).
Equation (10) tests the actual inputs on each class.
Affine independence bounds the support of a minimal convex representation of \(Q/h\) by \(d^2+1\) group covariances, whose unweighted sum dominates the average.
The vector net changes each class covariance by at most \(2\epsilon\) and moving its plane costs at most \(\sigma\epsilon\).
Thus (11) applies separately even for identical channel spaces.

Deleting \(U\) and the last three projected spaces costs at most \(2\zeta n\) dimensions in total.
The first space costs at most \(\sum_t |O_t|r_t\).
For a spectral projection \(E\), the loss \(\operatorname{Tr}((I-\mathcal P_R)E)\) is at most the codimension of the range of \(\mathcal P_R\), which proves (12) without commutation.
The high part of each scalar matrix lands in \(S_j\) before application of \(N_{jt}\), so all its channel images vanish after projection.
The remaining scalar factor has norm at most 3 and commutes with the channel projection in the sense of the displayed factorization.
Squaring the drift identity costs \(9g\), and summing the squared Hilbert–Schmidt norms over \(j,t\) gives exactly \(\operatorname{Tr}(\mathcal P_R\Phi^I)\).
This verifies (13) with no separate lower bound on any single output class.

### Cross rows and the common inverse

The normalization \(\sqrt n\) cancels the entry variance in the complex covariance, with no cross terms between distinct columns or colors.
The trace bound and uniform norm bound give linearly many positive eigenvalues at a fixed threshold, preserved at scale \(\sigma\) by (11).
Realification doubles each complex eigenspace and the two real quadratic forms related by multiplication by \(i\) sum to that complex form.
Their low spectral spaces therefore cannot both have codimension below \(b_2n/2\).
This verifies the Gaussian estimate (14) even for singular real row covariances, with arbitrarily large fixed exponent by choosing \(u\) first and \(b_3\) second.

For the row coupling, the summand bound \(CM|W_{j,il}|\) transfers the averaged tail condition to uniform Lindeberg bounds outside \(o(n)\) deterministic rows.
Along convergent covariance subsequences, real projections with positive limiting variance can be normalized and those of zero limiting variance vanish in mean square.
Matching masses on small continuity sets then gives the required fixed accuracy uniformly.
Each conditional comparison can be made for the event on \(Z\) alone after the witness implication.
Enlarging \(R'\) by the bad rows and coupling failures only shrinks the projected space.
The Gaussian bound is summed over fixed erasures without conditioning on them.
The residual errors divided by \(\sqrt\sigma\) are controlled by \(a_*/\sqrt\sigma\), \(c_1\sqrt\sigma\) and \(\sqrt{d/h}\).
One can fix \(h\) large before choosing \(a_*\) for the finitely many gaps.
The log cost per site of partitions, three subsets and nets is at most \(\log(k+1)+3\log 2+1+o(1)<A_0\).
The bounded lists and the earlier rectangle fit the same allowance.

For each realized test, \(\mathcal A B\) has block row \([\pi_{\operatorname{ran}\mathcal A},0]\), so its squared Hilbert–Schmidt norm equals the rank.
The second moment bound gives \(9/32\) for each large block and the count argument gives \(5\theta/32\) without independence between blocks.
Applying (4) at \(\theta/8\) would force an order \(n^3\) squared residual on that event, against expectation \(O(n)\).
Scaling all nonzero kernel rows above the threshold leaves fewer than \(\theta n\) exceptional sites.
On the remaining rows the inverse has norm at most \(n^{3/2}\) and the kernel projection vanishes in the reconstruction identity.
Measurable bases and compact bounded witness tests justify the countable reductions.

For F0680, \(P_1=I\) detects the joint noise map on \(K^\perp\), and \(T'\) detects its kernel on the observed class.
The tested planes give exactly [the weighted inequality (2)](../../claims/Yin_C_F0679_v1.md#statement) with \(v=\rho\), since the observed fraction after omissions is \(\lceil\rho n\rceil/(n-o(n))=\rho+o(1)\) as allowed by (3).
Constant dimension and injectivity give the asserted compact family after choosing orthonormal frames.
Classwise projection of every admitted free term lies in (6), so restricting (5) supplies the required first inverse.

**Source scope.** I checked the scalar concentration and symmetrization uses against the recorded [BCH24 v2, Sections 4.1 and 4.2](../literature/BCH24/Yin_U001.md#section-by-section-verification) and the normalized scalar limit against [Chi21 v1, Theorem 3](../literature/Chi21/Yin_U001.md#lindeberg-array).
I accept these inputs at those scopes and found no missing substantive source for the reviewed steps.
I did not re-audit the original source proofs or the later recovery stages of F0680.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0700_v1.md#statement) | (1)–(6), simultaneous lists and partitions, omission spans and coupling across sizes. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0700_v1.md#argument) | Whole proof through both specializations, including measurability and all parameter choices. |
| [Finding](#finding) | [Largest sites](../../claims/Yin_C_F0700_v1.md#cap) | Output class, translated rectangle, normalization and arbitrary exceptional values. |
| [Finding](#finding) | [Old projection](../../claims/Yin_C_F0700_v1.md#old) | Weighted rank budget and drift estimate for class-dependent channels. |
| [Finding](#finding) | [Cross rows](../../claims/Yin_C_F0700_v1.md#cross) | Real covariance, coupling, erasures and exponential union bound. |
| [Finding](#finding) | [Singular evaluations](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the rational-evaluation application only. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, (L-off), (D-trunc) and arbitrary coupling. |
| [Finding](#finding) | [Two types](../../claims/Yin_C_F0494_v1.md#statement) | Original two-type hypotheses and conclusions. |
| [Finding](#finding) | [Initial recovery](../../claims/Yin_C_F0680_v1.md#first) | Recovery with enlarged omissions and projected translations. |
| [Finding](#finding) | [Additional spans](../../claims/Yin_C_F0680_v1.md#statement) | Formula (1), auxiliary data and omitted columns in both orientations. |
| [Finding](#finding) | [Uniform estimates](../../claims/Yin_C_F0399_v1.md#proof) | Items 1 and 3 for the zero-diagonal arrays and principal restrictions. |
| [Finding](#finding) | [Two-type normalization](../../claims/Yin_C_F0494_v1.md#cap) | Passage from a large input count to capped coordinates. |
| [Finding](#finding) | [Independent rectangle](../../claims/Yin_C_F0428_v1.md#rows) | Copied rows, hyperplane count and order of choices. |
| [Finding](#finding) | [Scalar estimate](../../claims/Yin_C_F0398_v1.md#proof) | (6) on a single zero-diagonal color, uniformly in the center. |
| [Finding](#finding) | [Two-type planes](../../claims/Yin_C_F0494_v1.md#ranks) | Covariance selection, compression and projected trace. |
| [Finding](#finding) | [Two-type comparison](../../claims/Yin_C_F0494_v1.md#cross) | Realification and erasure argument. |
| [Finding](#finding) | [Row coupling](../../claims/Yin_C_F0399_v1.md#cross) | Fixed accuracy and singular covariance limits. |
| [Finding](#finding) | [Inverse rows](../../claims/Yin_C_F0494_v1.md#inverse) | Gaussian count for the selected input blocks. |
| [Finding](#finding) | [Finite maps](../../claims/Yin_C_F0680_v1.md#criteria) | Compactness, joint kernel and projected spaces of the second system. |
