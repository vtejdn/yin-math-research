---
author: Yin
---

# Independent review of the finite deletion test for matrix quadratics

## Finding

At 2026-12-27T21:13 UTC an isolated agent independent of proof development reviewed the complete [candidate of 2026-12-27T21:11](../../claims/Yin_C_F0825_v1.md#decision-matrix-deletions-candidate) for Yin.
The agent inspected the fixed statement, proof and examples with the specified Task and input model, the cited mathematical inputs and the linked definition of centering.
No development discussion, author defense or prior review finding entered the review.

**Verdict.** The argument establishes the stated per-letter equivalence under (1), including both examples and all claimed modes.
I found no outstanding mathematical gap or further condition for acceptance at this scope.
This covers the necessity question for the specified class within Axis A.1.
It leaves open the use of this finite deletion test beyond (1) and makes no sufficiency assertion from a single letter's tail condition.

### Preservation of the weak law and second moments

Apply (D-trunc) first to split the diagonals at a fixed small norm cutoff.
The expected fraction above the cutoff tends to zero.
The bound on expected normalized squares used to cut the other factors applies to the off-diagonal matrices and requires no raw diagonal moments.
Every changed word involving a rank error costs at most a fixed multiple of its rank, including channel multiplicity.
The remaining factors can be bounded before telescoping, so normalized Hilbert–Schmidt errors tending to zero in probability are also harmless by singular value truncation.

A persistent band of entries gives the cited positive lower expected rank fraction above each fixed \(L\).
For the compression of \(W_j^2\) to rows of bounded squared norm, the diagonal terms are bounded and the off-diagonal squares have total expectation at most \(n\) by independent centered edges.
No fourth moment assumption is required.
For a nonzero \(H_j\) choose a channel vector with nonzero real compression.
Conditional on \(W_j\), the expected trace of the compression of \(\sum_{k\ne j}W_k^2\) is at most the number of letters times the rank of the high spectral projection.
With conditional probability at least \(1/2\), at least half the dimension survives the cutoff on the compressed sum.
On the resulting tensor subspace the signed square dominates all terms of at most linear growth in \(\|W_jv\|\).
The variational lower bound on mean mass beyond the target costs only the further factor \(m\).
Thus all fixed bands vanish on square letters, which suffices for the stated common cutoff by bounding the normalized count above amplitude \(K\) by \(K^{-2}\) in expectation.
This step allows variance to escape to infinity.

A real orthonormal basis of Hermitian matrices stays orthonormal over the complex numbers since the trace of the product of two Hermitian matrices is real.
Each scalar component has conjugate coefficients on reversed words.
Thus the component calculation gives exactly (2) by Parseval, including both orders of each mixed pair.
Alternating two-color traces cost \(O(1/n)\) even for arbitrary pseudovariances.
Only square letters need repeated-edge fourth moments, controlled by the cutoff.

### Balance and deletion

Bounded second moments pass the first moment to the limit, giving only \(\operatorname{tr}_m H(a)\to0\).
The contribution of the deterministic means to \(2F_n\) is
\[
  4\langle M,H(a)\rangle-2\mathbb E_i\|H(d(i))\|_2^2.
\]
The two-site decomposition and conditional Jensen bound the subtracted quantity above by \(\sum_J\lambda_J^{(n)}\|H_J\|_2^2+\|H(a)\|_2^2\).
This accounts for both \(-\sum_J\lambda_J\|H_J\|_2^2\) and \(-\|H(a)\|_2^2\) in (1).
The square coefficient multiplier is \(4a_j-2\mathbb E_i d_j(i)^2=3a_j-a_j^2+r_j\).
Each fixed mixed split gives a lower bound since \(1-v_jv_k\) dominates either deficit.
Weights assigned outside \(S\) may be dropped.

Concavity and opposite-sign pairing apply to a single common split on the scalar balance hyperplane, including when every subset trace vanishes.
Apply this at subsequential limits of the subset laws.
Lower semicontinuity of the second moment gives \(\limsup F_n\le0\), so the lower bound forces \(F_n\to0\) and every square slack to vanish.
Indeed \(r_j\) is the sum of the averages of \(D_j(1-D_j)\) and the squared residual after removing the two endpoint effects.
Two independent limiting row deficits would have at least three sums in their support if the marginal were nonconstant, whereas the sum minus the mean is supported on \(\{0,1\}\).
The constant must itself be zero or one.
Simultaneous extraction is valid for finitely many letters, including the vacuous case \(S=\varnothing\).
Vanishing deficit bounds the original discarded second moment, and unit limiting deficit makes the retained input negligible in normalized mean square.
Only this last input can be dropped on that basis.

### Recovering the surviving letters

The second moment equality concerns the full output before deletion.
For the channel isometry \(Vv=u\otimes v\), the difference \(V^*P^2V-(V^*PV)^2=V^*P(I-VV^*)PV\) is positive.
The normalized trace of the compressed positive remainder tested by any projection is bounded by \(m\) times the full normalized trace of that remainder.
This gives (3) without assuming convergence of any compressed spectral law.

For a surviving letter \(j\) without a square, a nonzero linear compression suffices by conditional Jensen with a bounded diagonal offset.
Otherwise complex polarization detects a surviving mixed coefficient, even a skew-Hermitian one.
Write \(U=X_j,\ Y=X_k,\ D=\mathbb E Y^2\) for the corresponding pair.
In the projection onto centered functions of \(Y\) conditional on \(U\), the expected normalized squared Hilbert–Schmidt norm of \(YUQ\) loses at most
\[
 \mathbb E\operatorname{tr}_n (I-D)UQU
 \le \operatorname{tr}_n(I-D)=o(1)
\]
relative to \(\mathbb E\operatorname{tr}_n QU^2\), since \(UQU\preceq U^2\) and \(\mathbb E U^2\preceq I\).
Only the chosen partner needs this small deficit.
The cross term costs \(O(1/n)\) by the conditional Hilbert–Schmidt bound on \(\mathbb E_Y YUY\).
The terms depending on \(Y\) alone have bounded second moment matrix, using its bounded fourth moment matrix only if it has a square.
Thus (8) applies even with discarded letters still in \(P(X)\).
The large spectral projection absorbs the rank term in (3) and (8).
Vanishing spectral tail energy excludes fixed bands and bounds entries above \(2L\) by the cited row estimate.
This proves (L-off) exactly where required in \(P_J\).

### Comparison, quantifiers and examples

The surviving original inputs now meet the selfadjoint weak comparison hypotheses along the extracted subsequence, with no condition needed on inactive letters.
This identifies the limit with the law of \(P_J(s)\), also for constant \(P_J\).
Starting on a subsequence of fixed positive tail loss forces the offending letter to be absent in that deletion.
For the finite comparison both models have one class, with zero variance implementing substitution.
The path Jacobian stays invertible also for a constant model.
If the trace difference has finite order \(k\), its powers times \(1,t,\ldots,t^{k-1}\) have distinct orders.
Taking the lowest degree in the perturbation variables preserves independence after multiplication by monomials in the defining equations, using that Jacobian.
The degree-four count gives \(k\le4^d\), where \(d\) counts the entries of both path systems.

Conversely, variance zero on \(J\cup\{j_*\}\) leaves the same deleted polynomial even when \(j_*\) disappeared solely through mixed terms.
The rare replacements restore exact variances and yield tail one there, with the two tail normalizations differing by \((n-1)/n\).
The probability \(O(n^{-3})\) of any replacement is summable under every coupling and its cost in any fixed positive power \(b\) of a disk norm is \(O(n^{-3}(1+\log n)^b)\).
The bounded sign model has an exponentially small exceptional norm probability.
The bounded continuous centered kernel and eventual compact spectral bound therefore give both potential conclusions, with integer disks and powers sufficient for almost sure simultaneity.
Zero diagonals meet even the additional raw moment hypothesis.
In the other direction any positive moment convergence implies convergence in probability, as does almost sure convergence in just one coupling.
Local \(L^q\) controls local \(L^1\), and the Laplacian annihilates the subtracted scalar.
Bounded spectral tests then pass to expectations and full limiting mass upgrades vague convergence to weak convergence.

For a common direction of nonzero trace, scalar balance kills \(H(a)\), and the four-square sign bounds apply after multiplying by \(\|H\|_2^2\).
Every nonempty balanced deletion loses a strictly positive square contribution with the same deterministic mean.
For the tensor example, each distinct pair anticommutes on exactly one factor.
Trace orthogonality gives (1) equal to \(2\sum_j a_j(1-a_j)\).
For each of the \(h\) surviving letters the centered square has fourth moment \(14-4\cdot5+6\cdot2-4+1=3\).
The two noncrossing pairings of distinct letters contribute \(2h(h-1)\) in total.
Adding the deleted constant through the square gives fourth moment \(3h+2h(h-1)+2kh+k^2=g^2+h^2+h\), strictly below \(2g^2+g\) for \(k>0\), including full deletion.

**Source scope.** The fixed local arguments and the linked kernel definition cover the substantive inputs used here.
I found no unresolved source attribution in this use.
The general hierarchy outside (1) was checked for the stated comparison of scope only.
This review makes no priority claim or Task completion decision.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_F0825_v1.md#statement) | Entire per-letter equivalence, all modes and diagonal restrictions. |
| [Finding](#finding) | [Coefficient test](../../claims/Yin_C_F0825_v1.md#condition) | Common splits, scalar trace balance and concavity. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_F0825_v1.md#argument) | Erasures, band contradiction, raw moments, slack and subsequential deletion. |
| [Finding](#finding) | [Survival](../../claims/Yin_C_F0825_v1.md#mixed) | Both compression inequalities, conditional estimates and recovery of tails. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0825_v1.md#finish) | Identification, reverse construction and mode implications. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_F0825_v1.md#examples) | Common direction and anticommuting family, including fourth moments. |
| [Finding](#finding) | [Axis A.1](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Necessity question only. |
| [Finding](#finding) | [Arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, (L-off) and (D-trunc). |
| [Finding](#finding) | [Order](../../claims/Yin_C_F0824_v1.md#statement) | Finite moment bound for two one-class models. |
| [Finding](#finding) | [Bounded signs](../../claims/Yin_C_F0824_v1.md#argument) | Tree counts and norm bounds for the one-class realization. |
| [Finding](#finding) | [Series](../../claims/Yin_C_F0824_v1.md#paths) | One-class path equations and Jacobian. |
| [Finding](#finding) | [Order count](../../claims/Yin_C_F0824_v1.md#order) | Independence and the degree-four count. |
| [Finding](#finding) | [Hierarchy](../../claims/Yin_C_F0538_v1.md#statement) | Comparison of scope outside (1) only. |
| [Finding](#finding) | [Scalar test](../../claims/Yin_C_F0823_v1.md#statement) | Weight normalization for ordered pairs. |
| [Finding](#finding) | [Two sites](../../claims/Yin_C_F0823_v1.md#argument) | Balanced mixtures, two-endpoint identity and independent draws. |
| [Finding](#finding) | [Erasure](../../claims/Yin_C_F0397_v2.md#weak) | Mean weak comparison before imposing (L-off). |
| [Finding](#finding) | [Bands](../../claims/Yin_C_F0537_v1.md#tails) | Expected rank lower bound from fixed bands. |
| [Finding](#finding) | [Squares](../../claims/Yin_C_F0537_v1.md#squares) | Conditional subspace and centered cutoffs. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_F0537_v1.md#moments) | Component formula (5) with truncated letters. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_F0537_v1.md#mixed) | Conditional estimate (8) and both tail regimes. |
| [Finding](#finding) | [Weak limit](../../claims/Yin_C_F0397_v1.md#weak) | Selfadjoint comparison for remaining active letters. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0824_v1.md#realization) | Exact variances, every coupling and positive moments. |
| [Finding](#finding) | [Modes](../../claims/Yin_C_F0537_v1.md#modes) | Laplacian and convergence of the means. |
| [Finding](#finding) | [Signs](../../claims/Yin_C_F0823_v1.md#four) | Up to four nonzero scalar multiples. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Centering convention and bounded continuity in disk norms. |
| [Finding](#finding) | [Centered errors](../../claims/Yin_C_F0510_v1.md#centering) | Positive logarithmic scalar and Laplacian. |
