---
author: Yin
---

# Independent review of the Gaussian correction on the kernel

## Finding

At 2026-12-27T21:21 UTC an isolated agent for Yin reviewed the complete [comparison and its applications](../../claims/Yin_C_F0830_v1.md#statement) in the working version identified by the [candidate decision](../../claims/Yin_C_F0830_v1.md#decision-compressed-gaussian-candidate).
The reviewer took no part in development and received the fixed candidate, the scope of the Task and the necessary mathematical inputs.
No development discussion, author defense or prior review finding was used.

**Verdict.** The proof establishes (11), the two-level equivalence and both applications under the stated hypotheses.
The almost sure assertions are for each fixed choice of parameters and each coupling satisfying the hypotheses.
In particular (10), (12) where required, and the sublinear rank bound are pathwise assumptions on a set of full probability.
There is no outstanding mathematical gap at this scope.

### Determinant and probability estimates

Condition throughout at a single size on the original data, including the isometry \(U\).
A normalized GUE pair gives circular entries of variance \(1/n\) in the proposed combination.
For a reflected off-diagonal pair the covariance vanishes by circularity and the pseudocovariance vanishes because the two second absolute moments agree and \({\rm i}^2=-1\).
Joint real Gaussianity then gives independence, and the diagonal pair uses independent real normals of variance \(1/n\).
The fixed number of additional letters satisfies the two array conditions by the finite second moments of the unscaled variables.
Extending \(U\) to a unitary identifies \(Z\) in law with a \(k\)-square corner of \(G\).
In particular, two \(1/4\)-nets give
\[
  \Pr\{\|Z\|>2s\mid \text{data}\}\le 9^{4k}\exp(-ns^2).
\]
This gives both the summable bound at scale \(\sqrt{(k+\log n)/n}\) and the exponentially small failure at a large constant for \(k\le n\).

Outside the spectrum of \(A_n\), taking the determinant first in the output dimension and then in the \(k\) coordinates gives \(\det(I-M(T+PZR))\).
Conjugation by \(R\) on the left gives exactly \(B_0+B_1Z\), with the last \(R\) canceled.
For every contraction \(D\), \(s_i(I-MD)\le1+s_i(M)\) by the singular value variational principle.
With \(M=V\Sigma W^*\), the choice \(-WV^*\) gives \(I+V\Sigma V^*\), attaining the product bound even when \(M\) is singular.
Its log lies between \(J_k(M)\) and \(J_k(M)+k\log 2\).
At \(Z_*=P^{-1}(D-T)R^{-1}\) the invertible output forces the row block to have full rank.
After left normalization the row block is a contraction, so the volume of the columns of \(\binom I{Z_*}\) bounds the normalized determinant.
The log cost is at most
\[
  \tfrac{k}{2}\log 2+J_k(P^{-1})+J_k(R^{-1})+k\log(1+C)
\]
by submultiplicativity of each exterior power, including order zero in the maximum.
This controls \(\det S\) without demanding bounds on the largest inverse singular values separately.
The direct upper estimate follows from \(1+bs\le(1+b)\max(1,s)\) for \(b=C+\|Z\|\) and \(s\ge0\).

In the left singular basis of the normalized \(B_1\), the other normalized block has orthogonal rows of lengths \(\sqrt{1-(D_1)_{ii}^2}\).
Completing the zero rows to a unitary basis allows either endpoint \(0,1\) for the diagonal of \(D_1\).
Right multiplication by this basis preserves the determinant modulus, and the two unitary actions on \(Z\) preserve its law.
Crucially the norm event used for the \(k-d\) small-coefficient rows involves only those rows.
Their smallest row singular value is at least \(\sqrt{1-\delta^2}-\delta C_0\).
Conditional on these rows the orthogonal complement has dimension \(d\), and the other rows, projected and rescaled, retain independent circular noise of variance \(1/n\) with deterministic shifts.

At residual dimension \(j\) in the latter orthogonalization the next row is independent of the preceding rows.
The Laplace integral in the proof bounds its conditional negative moment by \(n^{\alpha/2}\Gamma(j-\alpha/2)/\Gamma(j)\), at most \(C_\alpha(n/j)^{\alpha/2}\) including \(j=1\).
Iteration gives the factorial in the denominator.
Restoring both row groups costs at most \(2^{\alpha(k-d)}\delta^{-\alpha d}\) in this moment on the revealed good event.
Since \(d!\ge(d/e)^d\), the log moment there is bounded above by a constant times \(k\log(en/k)\) for \(1\le k\le n\).
Markov's inequality at the stated threshold therefore gives the claimed summable tail, including \(d=0\) and \(d=k\).
At \(k=0\) the ratio is one.

The failure estimate at each regular level is uniform in the original data.
Restricting to \(k\le n\), the expected bad area on a disk is \(O_D(n^{-12})\), so the probability of area exceeding \(n^{-2}\) is \(O_D(n^{-10})\).
The finite spectral sets are null.
On a countable exhaustion by disks the first Borel–Cantelli lemma applies without cross-size independence.
Almost surely \(k\le n\) eventually and \(k\log(en/k)=o(n)\) with the empty term zero.
Together with (10) and the upper estimate this proves (11) at scale \(N=mn\).

### Limits and realizations

An error vanishing in area also vanishes after differencing on a disk squared, since the exceptional pairs lie in two strips of vanishing area.
For the actual eigenvalue probabilities the normalized log determinant is the potential with algebraic multiplicities.
The centered kernel in the cited two-level argument is continuous into every finite disk \(L^v\) by local translation continuity and tends uniformly to zero on bounded disks as the pole escapes to infinity.
Its uniform \(L^2\) bound turns convergence in product area of potential differences into \(L^1\) convergence there.
Averaging one variable removes a constant, and the distributional Laplacian gives vague convergence with full limiting mass.
Conversely weak convergence gives convergence in each centered disk norm by kernel continuity, also after subtracting the unit disk average.
The uniform norm bounds give all the stated positive moments, and bounded continuous tests give the asserted mean limit.

On the reference paths apply (6) at the realized \(h=k\).
The other factors in \(M\) have exactly the nonzero singular values of \(\pi Y\) and \(X\pi\), so exterior powers and (12) remove \(J_k(M)/N\).
For (13) the inverse logarithms cost at most \(2k\log 2+2J_k(X\pi)+2J_k(\pi Y)\).
Each outside factor after normalization has singular values \(x/(1+x^2)\le1/2\), giving the factor \(1/4\) even for unbounded original norms.

In the row metric, \(\Theta\Theta^*\) on \(L\) is the compressed projection minus its square and vanishes on \(L^\perp\).
Thus its support is precisely the retained part, giving \(\pi=\Theta\Theta^\dagger\).
The weighted residual in the cited row formula contributes with a plus sign in \(F_t-F_1\), and \(1+(t-1)\lambda\ge\min(1,t)\) on that part.
Compressing the two ambient inverses in the correction gives \(P,R\) exactly.
Free injectivity of the square denominator gives zero left kernel by equality of the two support traces, and rank convergence gives \(k=o(n)\).
The same facts apply to \(L_0\) in (7).

For (7) minimizing over the first component leaves \(\|\pi(v-b)\|^2+t^{-1}\|v\|^2\), giving \(v=u\pi b\).
In the extra summand the first pair instead enforces \(v=\pi b\) because \(b-v\in\operatorname{ran}L_0\) and \(v\in\ker L_0^*\).
The second pair repeats this with \(Gv\).
Both pairs are consistent, so the Moore–Penrose solution has the required last component even for singular \(L_0\).
The output row \(-X\) supplies the positive correction in the realization.
Ordering the coordinates and equations as \(2,1,4,3\) makes this extra denominator lower triangular with freely injective diagonal blocks.
The unnormalized correction has norm at most \(\|X\pi\|\|Z\|\|\pi Y\|\), yielding the stated bounded-factor case.
This application uses the separate logarithmic bounds (12), stronger than a bound on the product alone.

### Sources and limits

The linked local proofs supply the projection identities, centered kernel argument and centered Gaussian estimates at the scales used here.
The [array model](../../tasks/Yin_T_F0013_v2.md#input-model) and [rank theorem](../../claims/Yin_C_F0477_v1.md#arrays) were checked at their stated interfaces through the weighted realization.
I found no missing substantive source input for this comparison.
This review takes the rank theorem as established and does not re-audit its earlier proof chain or the examples of sufficient references.
No scalar summability or exceptional-set theorem is needed.
The conclusion concerns the corrected outputs only.
It leaves the unmodified nonnormal outputs and the full Axis B contract open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0830_v1.md#statement) | Complete comparison, normalization and fixed-parameter scope. |
| [Finding](#finding) | [Compressed correction](../../claims/Yin_C_F0830_v1.md#compressed) | Conditions (10) and (12), conclusion (11), two-level equivalence, moments and norm bound (13). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0830_v1.md#argument) | Full translated determinant estimate and passage to almost sure local area convergence. |
| [Finding](#finding) | [Applications](../../claims/Yin_C_F0830_v1.md#application) | Nested row correction and affine direct summand, finite and free evaluations. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized singular evaluations and trace convention only. |
| [Finding](#finding) | [Weighted setting](../../claims/Yin_C_F0827_v1.md#statement) | Coupling, array laws and Moore–Penrose evaluation. |
| [Finding](#finding) | [Reference](../../claims/Yin_C_F0827_v1.md#reference) | Weak limit, pathwise resolvent tails (6) and separate factor bounds. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_F0827_v1.md#rows) | Effective projection, sublinear rank and weighted row formula (1). |
| [Finding](#finding) | [Scalar comparison](../../claims/Yin_C_F0827_v1.md#transfer) | Identification of the omitted series assumption (2) only. |
| [Finding](#finding) | [Weighted block](../../claims/Yin_C_F0827_v1.md#realization) | Realization and scope of (7). |
| [Finding](#finding) | [Two-level criterion](../../claims/Yin_C_F0510_v1.md#centering) | Equivalence for probability potentials, centering and bounded disk norms. |
| [Finding](#finding) | [Gaussian estimates](../../claims/Yin_C_F0627_v1.md#gaussian) | Net bound and centered residual moments with variance \(1/n\). |
| [Finding](#finding) | [Array laws](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, (L-off) and (D-trunc) for the added letters. |
| [Finding](#finding) | [Rank convergence](../../claims/Yin_C_F0477_v1.md#arrays) | Application to square freely injective denominators under the qualitative array hypotheses. |
