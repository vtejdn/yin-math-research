---
author: Yin
---

# Independent review of the smallest singular value test for the longer chain

## Finding

On 2026-12-27T21:38 UTC a separate agent for Yin independently checked the complete [candidate of 2026-12-27T21:35](../../claims/Yin_C_F0833_v1.md#decision-one-singular-value-candidate), including the affine realization.
The reviewer had no part in development and received the fixed mathematics, its specified inputs and the review assignment in isolation.
No development discussion, author defense or prior review finding was used.

**The argument proves the stated claims** for each fixed \(t>0\), including \(t=1\), under every coupling of the prescribed laws across sizes.
For the correction the amplitude sequence is deterministic and fixed before the draws.
The probability-one event may depend on these choices.
The conclusion isolates one possible contribution on the normalized logarithmic scale in local area norms.
It gives no pointwise lower bound for the second singular value and leaves almost sure weak convergence of the unmodified output at a general specified weight open.
I found no mathematical or source gap requiring repair within this scope.

### Weighted reference

The normal equation uses \(S_t^*S_t\), so the residual belongs to the range of \(K+tV\).
In particular the multiplier in the left list is \(t\), and the matrix testing membership in the range of \(Q\) remains \(L_1^*\).
The column count and injectivity on the complementary columns give a common support of size at most \(2n^{1-\delta}\) for the kernel basis.
Thus \(\|\mathbf1^*U\|\le\sqrt{2n^{1-\delta}}\), while \(\|f\|=O(\sqrt n)\).
Their product times \(tap\) is \(O_t(n^{-\delta/2}\sqrt{\log n})\), and the correction has rank at most one.
Since \(H_t\succeq I\), the same perturbation estimate after multiplication by \(L_1^*\) gives \(s_{\min}(\widehat H_t)\ge1/2\) eventually for nonempty lists.
The displayed difference identity follows by using \(H_t-\widehat H_t=L_1^*(L_t-\widehat L_t)\).
Both corrected sources are in \(\operatorname{ran}Q\), where \(T_0\) gives the unique solution orthogonal to \(\operatorname{ran}K\).
The triangular equations and the bound on \(A^\dagger\) give \(\|T_0\|\le n^{o(1)}\), proving (4).
Empty lists give identical outputs.

For the complementary determinant, the columns of \(\widehat L_t-K\widehat H_t\) are annihilated by \(L_1^*\).
They can therefore be eliminated by denominator columns with zero lower border coordinate.
The two norm bounds give \(\big|\log|\det\widehat H_t|\big|=O_t(k)=o(n)\) for the resulting multiplier.
The Schur complement is \(A_n-zI\), so the bordered determinant has degree \(n\) and its normalized root measure is the eigenvalue probability of \(A_n\).

I checked the change to the proof of (14) in the sparse border argument.
The exposure computes \(K,\widehat V\) without testing the unobserved kernel identity.
Scaling the last three channels preserves their support inside the omitted set.
Although \(Y\) involves letter twenty-four, its action in the border is determined at exposure.
The two cross blocks still have zero components at the added coordinates, and the rank-one increments and phase estimate on the ordinary sites are unchanged.
The principal perturbation can be chosen again for fixed \(t\) by finiteness of the input space at each size.
The minors bordered by that block still have order at most \(9n+k\) and degree \(O(n)\) in \(z\).
The common determinant scale cancels in consecutive comparisons, and no estimate on the inverse of the principal block is needed.
The bounded full border changes the padded matrix by rank at most \(2k\), so both the fixed regularization comparison and the upper estimate survive.
These checks justify the weak and ordinary potential limits of this reference without assuming a weak limit for \(F_n\).

### Loss, clipping and moments

The bounded singular moments control the positive log tails uniformly on each disk.
Weak singular convergence, interlacing and the Brown potential identity then identify the local norm limit of \(D_{A_n}\).
It is the free negative log integral and belongs to every finite local power.
Truncation at height \(j\) costs at most \(jh/n\) on any \(h\) selected terms.
For fixed \(j\) the normalized excess converges in the disk norm by subtracting the bounded truncation from \(D_{A_n}\).
The limiting excess tends to zero by domination.
This order of limits works for every integer sequence \(h=o(n)\) on the same path.

Write \(d_i(M)=\log^-s_i^\uparrow(zI-M)\) and set \(d_{n+1}(A_n)=0\).
Rank-one interlacing gives \(d_{i+1}(A_n)\le d_i(F_n)\le d_{i-1}(A_n)\) for \(2\le i\le n\).
Summing loses at most the first two reference terms in the lower bound and gives (2) in the upper bound.
This proves (1) with the positive sign on \(e_n\).

The correlated comparison uses \(N=n\), \(k=1\), \(g_1=h_1=g_n\) and \(d_1=\alpha_n\) in its notation.
Its gain is \((e_n-b_n/n)^+\), leaving precisely \(\min(e_n,b_n/n)\).
The exponential tail of \(\|g_n\|^2\) is summable above a fixed sufficiently large constant.
The even-power trace inequality thus bounds every fixed eigenvalue moment along almost every path for all three matrices.
The centered kernel and \(0\le e_n\le P_{F_n}-U_n\) give higher disk norm bounds, upgrading convergence in area to (3) in each finite power.
The same moment bounds justify truncation for polynomial growth tests and continuity of the positive logarithmic moment under weak convergence.
The reverse implication uses the distributional Laplacian and full mass.
A cap tending to zero suffices directly, while a cap eventually bounded below by a positive constant detects vanishing in area in both directions.

For the sample law, (1) and the ordinary moment theorem first give convergence of \(e_n\) in probability in each disk norm.
Equation (3) gives the corresponding conclusion for the corrected error.
To check uniform integrability separately, write \(G=\Gamma^*\Gamma\).
The sum of positive log singular values of \(G^\dagger\) equals that for \(G\) minus \(\log\det_+G\), also when \(G\) is singular.
The high probability and all-sample volume bounds therefore give normalized costs \(O(1)\) and \(O(1+\log n)\), respectively.
Exterior powers including order zero and the fixed block sum factorization preserve these orders in every displayed solution map.
The exceptional probability \(O(n^{-2})\) absorbs all fixed powers of the logarithmic cost.
The Gaussian addition costs at most a constant plus \(n^{-1}\log^+\|g_n\|^2\) in the normalized bound.
The exterior power at the number of eigenvalues outside the unit disk controls their positive log moment even for nonnormal output.
The centered kernel now gives the required bounds at powers strictly above those tested.

### Realization and sources

For the one-site construction the exceptional edges affect only \(O(n)\) of the \(O(n^2)\) pairs in the Lindeberg average.
Their probability of any nonzero entry is \(O(n^{-3})\) or smaller.
The remaining continuous diagonals ensure invertibility on the complement almost surely.
The first diagonal of each new letter contributes at most \(1/n\) to the truncated average, and the remaining diagonals together contribute at most \(n^{-2}\).
Gaussian and normalized sign edges satisfy the off-diagonal condition.
On success a common independent phase makes the first entry of \(W_{27}e_1\) circular with the required Gaussian radius.
Conditional on the phase and first entry, the remaining coordinates retain their independent circular laws.
The outer product is unchanged, so extending the probability space causes no coupling restriction.
Even on failure the added norm is bounded by \(\|W_{27}\|_F^2\|W_{28}\|_F\).
The positive logarithm of this bound is \(O(1+\log n)\) in every fixed positive moment norm by the Gaussian moments and the deterministic bound on \(\|W_{28}\|_F\).
Hölder's inequality and the exceptional probability preserve the sample moment conclusion.

The two successive projection equations force \(v_1=\pi W_{27}y\) and \(v_2=\pi W_{28}v_1\) for every solution.
The negative output block in the Schur convention adds \(W_{27}v_2\).
Direct sum separates the least-squares problems even when the original source is inconsistent.
At the free point \(3-s_{26}\) is boundedly invertible, so the added block contributes zero.
Only the diagonal law varies with the amplitude.

The fixed project results below supply the substantive inputs at the stated interfaces.
I checked the relevant hypotheses and source locators, including the [array conventions](../../tasks/Yin_T_F0013_v2.md#input-model).
I found no additional substantive external theorem requiring attribution.
This review takes the established inputs at their indicated scopes and does not repeat their upstream source audits or assess completion of the broader Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0833_v1.md#statement) | All conclusions and quantifiers for the original and corrected laws. |
| [Finding](#finding) | [Reference](../../claims/Yin_C_F0833_v1.md#argument) | Weighted solution, rank and norm, sparse border comparison and ordinary limit. |
| [Finding](#finding) | [Loss](../../claims/Yin_C_F0833_v1.md#loss) | Truncation, interlacing, clipping, convergence modes and equivalences. |
| [Finding](#finding) | [Sample moments](../../claims/Yin_C_F0833_v1.md#expectations) | Probability limits and uniform integrability at all finite powers. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0833_v1.md#realize) | All three laws, exceptional events, fixed affine blocks and free value. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized finite evaluations for this boundedly invertible free denominator. |
| [Finding](#finding) | [Array conventions](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization, off-diagonal Lindeberg and diagonal truncation. |
| [Finding](#finding) | [Original chain](../../claims/Yin_C_F0821_v1.md#statement) | Input laws, weights, kernel width, free output and normalization. |
| [Finding](#finding) | [Solution maps](../../claims/Yin_C_F0821_v1.md#reference) | Both kernel bases, residuals and unique solution in the orthogonal complement. |
| [Finding](#finding) | [Sparse columns](../../claims/Yin_C_F0822_v1.md#argument) | Rank-one common term and its scaling. |
| [Finding](#finding) | [Column count](../../claims/Yin_C_F0820_v1.md#columns) | Bound on the exceptional column set. |
| [Finding](#finding) | [Injectivity](../../claims/Yin_C_F0820_v1.md#singular) | Support of the full kernel and positive volume. |
| [Finding](#finding) | [Inverse and moment estimates](../../claims/Yin_C_F0826_v1.md#tests) | Solution formulas, growth, pathwise singular moments and eigenvalue inequality. |
| [Finding](#finding) | [Sparse comparison](../../claims/Yin_C_F0822_v1.md#principal) | Fixed-weight extension of the two projections, minor estimates and limiting argument. |
| [Finding](#finding) | [Border determinant](../../claims/Yin_C_F0821_v1.md#polynomial) | Complementary columns, scalar factor, upper estimate and ordinary convergence. |
| [Finding](#finding) | [Exposure](../../claims/Yin_C_F0822_v1.md#exposure) | Revealed supports and remaining conditional law. |
| [Finding](#finding) | [Singular laws](../../claims/Yin_C_F0477_v1.md#arrays) | Shifted Moore–Penrose outputs for the given arrays. |
| [Finding](#finding) | [Correlated comparison](../../claims/Yin_C_F0832_v1.md#statement) | One identical pair, arbitrary deterministic positive amplitude at most one. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0510_v1.md#centering) | Local norm bounds, weak continuity and Laplacian. |
| [Finding](#finding) | [Ordinary moments](../../claims/Yin_C_F0821_v1.md#moments) | Fixed-weight probability and moment limits, exceptional probability and all-sample volume bound. |
| [Finding](#finding) | [One-site kernel](../../claims/Yin_C_F0827_v1.md#realization) | Prescribed first coordinate, entry laws and failure bound. |
| [Finding](#finding) | [Projection equations](../../claims/Yin_C_F0830_v1.md#application) | Two forced projections and the sign of the fixed affine output. |
