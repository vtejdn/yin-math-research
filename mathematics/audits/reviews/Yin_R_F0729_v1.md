---
author: Yin
---

# Independent review of the signed array theorem with unrestricted supports

## Finding

At 2026-12-27T09:35 UTC an isolated agent for Yin reviewed the complete [candidate of 2026-12-27T09:29](../../claims/Yin_C_F0725_v1.md#decision-failed-pairs-candidate).
The reviewer took no part in developing the proof and received the fixed candidate, its specified mathematical inputs and the review instructions without prior findings or proposer discussion.

**Verdict.** The argument proves the statement under the signed array, conditional fluctuation and diagonal hypotheses given there.
I found no mathematical gap requiring repair.
I checked the six parts together, using the earlier fixed results at the scopes below.
In particular the proof uses the full equations and the conditional estimates from F0724 without presuming its spectral conclusion for the enlarged class.
The claim concerns each fixed realization and leaves the general questions of F0012 open.

### Quotients and restoration

On the amplified equal pair, the substitution is injective and the source and image spaces have the same dimension.
Thus every inverse block takes \(V\) into \(H\), and their images span \(H\) by surjectivity of the inverse on the amplifications.
The input rows annihilating the common noise kernel are precisely \(\sum_{j>0}HA_j\).
This is \(V\mathcal B\) since all generators preserve \(V\) and a longer word ends in one such generator.
The output rows annihilating the drift image of that kernel have the same dimension, by injectivity of the drift there.
Consequently iteration gives \(V\mathcal B^s\) from the starting \(V\), even if the reduced row spaces mix different copies.

The unreduced coefficients and the inverse blocks preserve each physical block of order \(d=m+3q\).
The span of the positive-length words is an ideal in the unital algebra.
On a simple subquotient with nonzero action, its images of any nonzero vector span that subquotient.
A singular element of maximal rank would force all these images of a kernel vector into its proper range by the first-order minors test.
The level field is infinite, so the minors test applies and the determinant product gives one element \(B\) invertible on every nonzero action.
The characteristic polynomials in the candidate annihilate the corresponding restrictions of \(B^{d+1}\) and have nonzero constant terms.
Hence \(e\in\mathcal B^{d+1}\) and \(T(I-e)\) lowers each composition series for \(T\in\mathcal B\).
Products of \(d\) such lowering maps vanish, including when every action is zero.
This verifies stabilization with the physical bound, independently of \(h\).

Zeroing an exceptional diagonal changes the equations only on its site, in either orientation.
The arbitrary extra right sides there are supported on the enlarged \(P\), while the prescribed primary drives on available sites remain intact.
The first exterior test uses bounded ordinary diagonals on the good square and only off-diagonal entries across the cut.
It bounds the full Gaussian term before the smaller sets are tested.
On the final quotient, the contribution from sites already bounded by \(H_*\) is \(O_h(\sqrt n L_n^2 H_*)\).
Thus the second exterior test outside \(F\cup P\) at \(L_n^4H_*\) gives the next bound \(L_n^6H_*\) by joint injectivity, with at most \(O_h(|F|n^{-\delta/2})\) exceptions.
The empty quotient needs no iteration.
Restoring each group uses at most one more letter, so the common scalar list has at most \(|P|\sum_{s=0}^d g_0^s\) entries, regardless of the right-side weights and level count.

### Failures and columns

Fix the primary list and one bad assignment per bad site.
For the number of failed pairs divided by \(hn\), the mean is at least \(2\theta\) and the upper bound is one.
The probability of reaching \(\theta\) is at least \(\theta/(1-\theta)\).
On that event the fraction of sites with at least \(\theta h/2\) failures is at least \(\theta/(2-\theta)\).
Neither estimate requires common failing levels across sites.

The initial span deletions and each quantile exception fit the observation and restoration tolerances before any centers are set aside.
The annihilator test puts \(\mathscr U\) inside \(B\), and row replacement gives a Gram lower bound of order \(n\) after any \(o(n)\) further deletions.
Each nonzero single-axis target has nonzero noise image since otherwise the drift also vanishes there, contradicting invertibility of the substitution.
The direct sum gives \(r_0\ge h b_0>K\) in the nontrivial case.
Projecting off all \(\operatorname{ran}T_j\) costs at most \(K\) dimensions and preserves the lower bound on the projected space.
The determinant with identity added stays at least one, so at most \(O_h(n^{1-\kappa'}(\log n+n^\nu))=o(n)\) leverage deletions occur.

After whitening, the variance in a fixed unit direction under sampling without replacement is at most \(2g_0 n^{-1+\kappa'}\).
A fixed net suffices for the Gram test.
By Markov's inequality, the probability that more than \(\theta n/4\) assigned centers have themselves or a leaf in \(J_1\) is at most \(8(k_0+1)\lambda_0/\theta\).
For small \(\lambda_0\) the two requirements therefore overlap, even for heavily shared leaves.
After removing \(P\), greedy independent selection loses at most a factor \(2k_0+1\), leaving the specified \(\tau\) independent of \(h\).

### Conditional equations and probability

At fixed sets, all selected leaf edges lie within \(I\).
The supported primary values and common conditions may be counted as free variables, so the count requires no conditioning on how a primary list was chosen.
The nominal covariance and column cap apply after projection.
In the real decomposition the largest scaled summand is \(O_h(n^{-3a})\), since \((\kappa'-\delta)/2+2a=-3a\).
The conditional variance records are independent across the fresh pairs and supply the uniform table estimate with exceptional rows as in F0724.
No individual conditional variance lower bound is used.

Only the failed pairs are corrected, with all their leaves unchanged.
The resulting error in the old equations lies in \(\mathscr U\) and its image under \(A/\eta_n\) has norm at most \(e^{-\gamma n/200+o(n)}\).
The bounded right inverse of \(L\) gives the required proximity to the real centers.
The residual lies in \(\ker(A|_B)\), so unbounded \(t_i\) suffice without any norm estimate on \(S_0\).
The ranges of \(P_0,P_1\) together span \(B\).
Thus changes by \(v_i\) times arbitrary rows on each failed pair can be canceled in (6) while their normalized equations vary independently because \(\rho_i v_i=1\).

Write \(s'=s_0+m_0+s_1\).
The number of complex variables is at most
\[
 D|I|+D|J_1|+(R+k)|I_0|+(d_*-1+s')|\mathcal F|+R g_0|J_1|+o(n).
\]
The rank lower bound is \(D|I_0|-D(|T|+|J_1|)+b_0|\mathcal F|-o(n)\) by deletion from the full pencil and the preceding variations.
The interpolation error after logarithmic rescaling is \(O_h(n^{-2a})\), whose product with \(d_n''\) tends to zero.
The extra term \(P_1t_i\) is bilinear and common to the word equations.
Subtracting the rank and the \(R|I_0|\) contribution from the word count gives (7), with \(k|I_0|\le Kn\) on all good rows.
By (3) and (5) the saving \(a c_*|\mathcal F|/3\) exceeds \(2(k_0+1)n\) eventually.
It absorbs the leaf cost \(k_0|S|\log n\) in the probability exponent, since subsets of the fixed levels cost only \(O_h(n)\) in logarithms.

### Limit and scope

The measurable tuple test uses the same primary sources and finite choices of level subsets.
Fubini and dominated convergence at each fixed \(h\) give the disk prescription by the positive product-area lower bound above.
The packet length and primary support bound precede \(h\).
At the actual alternative the two drives use the same primary list and the border width agrees with the base.
Exceptional sites are determined from diagonals before the marks.
The inverse in both resolvent identities and the final determinant retains the original diagonal values.
Their auxiliary replacement affects the full rank bound by at most \(D\) times their count.
The stated average second moment condition gives a summable union bound \(O(e^{-2n^{\nu_1}})\) for normalized positive diagonals when \(\nu_1>0\).
The Bernoulli example uses \(Z=Y\), \(\eta_n=1\) and \(|Y|\le n^{(1-\delta)/2}\).

This gives the almost sure weak conclusion with algebraic weights \(1/(mn)\), the actual Moore–Penrose convention and arbitrary coupling between sizes.
The mean probabilities converge weakly by bounded convergence.
Potentials centered by their respective unit-disk means satisfy the finite-power conclusions of F0681.
For source coverage I checked the fixed mathematical inputs and their applications below and found no missing substantive source for the extension.
I took the underlying observation and determinant comparison results as established inputs and did not re-audit their full ancestry.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_F0725_v1.md#statement) | Conditional fluctuation, diagonal exceptions, signed arrays, Bernoulli example and all measure conclusions. |
| [Finding](#finding) | [Length](../../claims/Yin_C_F0725_v1.md#length) | Stabilization of the powers of the word algebra and identification of the row spaces after each quotient. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0725_v1.md#restoration) | Exterior estimates on the modified equations and common word list. |
| [Finding](#finding) | [Failed pairs](../../claims/Yin_C_F0725_v1.md#incidences) | Product area bound, common assignments and order of all fixed choices. |
| [Finding](#finding) | [Columns](../../claims/Yin_C_F0725_v1.md#columns) | Dimension lost in projection, Gram estimates and selection of centers after sampling. |
| [Finding](#finding) | [Rank and probability](../../claims/Yin_C_F0725_v1.md#count) | Corrected equations, differential rank, polynomial count and summability. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0725_v1.md#limit) | Disk test and return to the original inverse through all sizes. |
| [Finding](#finding) | [Fluctuation model](../../claims/Yin_C_F0724_v1.md#statement) | Independent records and deterministic scale in (A), without either additional alternative. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Finite normalization, singular evaluations and the affiliated free inverse. |
| [Finding](#finding) | [Measure conventions](../../claims/Yin_C_F0681_v1.md#statement) | Array assumptions, mean probabilities and unit-disk centered potentials. |
| [Finding](#finding) | [Full equations](../../claims/Yin_C_F0724_v1.md#system) | Common Gaussian prefixes, supported drives and scalar observation (2). |
| [Finding](#finding) | [Signed site equations](../../claims/Yin_C_F0715_v1.md#levels) | Ordinary omissions, target image and normalized failure corrections. |
| [Finding](#finding) | [Equal pair](../../claims/Yin_C_F0622_v1.md#statement) | Minimal row spaces and the restriction of the amplified substitution. |
| [Finding](#finding) | [Three groups](../../claims/Yin_C_F0681_v1.md#targets) | Physical block size, both signs, identity drives and drift containment. |
| [Finding](#finding) | [Kernel removal](../../claims/Yin_C_F0622_v1.md#reconstruct) | Domain and range quotients and reverse affine substitutions. |
| [Finding](#finding) | [Exterior sums](../../claims/Yin_C_F0724_v1.md#exterior) | Both tests on disjoint site sets, including arbitrary bounded source support. |
| [Finding](#finding) | [Successive bounds](../../claims/Yin_C_F0724_v1.md#shrink) | First noise quotient, Gaussian bound and shrinking exceptional sets. |
| [Finding](#finding) | [Word representation](../../claims/Yin_C_F0724_v1.md#integer) | Restoration before any use of integer entries. |
| [Finding](#finding) | [Prescriptions](../../claims/Yin_C_F0681_v1.md#width) | Common conditions, admissible leaves, deletions and disk quantifiers. |
| [Finding](#finding) | [Product area](../../claims/Yin_C_F0681_v1.md#area) | Measurability and passage from fixed tuples to the disk. |
| [Finding](#finding) | [Quantiles](../../claims/Yin_C_F0719_v1.md#gram) | Initial span, determinant-maximizing rows and leverage deletion. |
| [Finding](#finding) | [Translated levels](../../claims/Yin_C_F0681_v1.md#levels) | Simultaneous substitution and independent actions on nonconstant targets. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0719_v1.md#normalize) | Site sampling and covariance bounds in the projected space. |
| [Finding](#finding) | [Cross columns](../../claims/Yin_C_F0724_v1.md#normalization) | Input bounds (7) for sampling the projected list. |
| [Finding](#finding) | [Conditional tables](../../claims/Yin_C_F0724_v1.md#table) | Variance records, uniform occupancy, copy errors and real coordinates. |
| [Finding](#finding) | [Offset equations](../../claims/Yin_C_F0719_v1.md#count) | Oriented offsets in (O) and variables for the cross columns. |
| [Finding](#finding) | [Differential](../../claims/Yin_C_F0715_v1.md#equations) | Deleted-row rank estimate and independent target variations. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0715_v1.md#rank) | Perturbed real centers, evaluation rank and products with the equations. |
| [Finding](#finding) | [Words](../../claims/Yin_C_F0715_v1.md#probability) | Cancellation of the retained real dimension and cost of assignments. |
| [Finding](#finding) | [Full-solution comparison](../../claims/Yin_C_F0724_v1.md#comparison) | Fixed widths, ordered packets, actual alternatives and transfer to the signed determinant. |
