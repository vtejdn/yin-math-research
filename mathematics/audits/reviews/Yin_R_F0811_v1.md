---
author: Yin
---

# Two exceptional sites, diagonal couplings and disk moment thresholds

## Finding

On 2026-12-27T19:28 UTC a separate agent for Yin independently reviewed the full [candidate of 2026-12-27T19:25](../../claims/Yin_C_F0807_v1.md#decision-block-threshold-candidate).
The reviewer took no part in development and inspected the fixed candidate, the task and model provisions and the mathematical inputs bound below in isolation, without prior findings or proposer discussion.
**Verdict.** The argument establishes all the stated conclusions for each fixed \(\rho>0\).
No proof gap remains at this scope.
The review checks the use of the polynomial limit and the centered kernel at the indicated interfaces, without reauditing the earlier general theorems or assessing completion of F0012.

### Independence and the two extensions

The linked model requires independence across colors and upper triangular entries at each size.
Independence of whole paths of the different colors would exclude the second extension.
The exceptional variances are \(p w_n^2=1/n\) and \(2^{-2n}2^{2n}/n=1/n\).
Only \(O(n)\) positions per color can contribute to the Lindeberg average for large \(n\), each by at most one before averaging in raw units.
The average raw diagonal second moment equals the sum of the normalized diagonal second moments, bounded by \(a^2+1\) even without centering.

The two ways a given size can be marked have probabilities \(\delta=(m-1)s_n\) and \((1-\delta)/L=s_n\).
In the second extension the probability of \(J_n=1\) given a mark is therefore \(s_n/(ms_n)=p\), exactly its probability without a mark.
Independent auxiliary signs and other entries recover the full product law at that size.
The prescribed diagonal path reveals which blocks have a single mark.
Since \(\sum_k\delta<\infty\), eventually each block has a single mark and hence exactly one \(E_n\) in this extension.
Under the conditional restriction the probability given the path of any \(E_n\) with \(n\ge N\) is at most \(\min(1,\sum_{n\ge N} S_n p)\).
This tends to zero almost surely because the eventual single marks contribute a geometric series.
The bound by one permits taking expectations even though \(\sum_n\Pr(E_n)=\sum_n s_n=\infty\).
Sampling the upper data independently of the path and across sizes gives one such restricted extension.

### Spectral and exceptional estimates

The bulk quadratic form has exponential moment at most \(\exp(t^2/n)\) since \(2\sum_{i<l}u_i^2u_l^2\le1\).
At \(t=5n\) the two tails at 10 cost \(2e^{-25n}\), which absorbs the net of size \(9^n\).
The net error is at most half the norm by symmetry.
The remaining rare positions cost \(O(n4^{-n})\), so \(G_n\) holds eventually in every extension and \(\Pr(E_n\cap G_n)=s_n+O(e^{-cn})\).

On \(G_n\) the two-site determinant is \((1-S_n)a^2+(S_n-J_n)w_n^2+ja\epsilon_n\).
For \(S_n=0\) it is at least \(a^2-w_n^2\), and for \(S_n=1,J_n=0\) it is at least \(w_n^2\).
On \(E_n\) the larger eigenvalue lies in \([a,2a]\) by the second coordinate and the trace.
The other eigenvalue is zero for \(j=0\) and lies in \([\epsilon_n/2,\epsilon_n]\) for \(j=1\).
Thus the Moore–Penrose convention removes the zero mode while the exact second inverse has one eigenvalue with logarithm \(M_n\log 2+O(1)\).
Every other inverse mode grows at most linearly.
The bulk spectra of the denominators lie in \([40,160]\), containing their free spectra by the norm bound of two on each semicircular variable.
Both denominators vanish on the finite input \((a,0,0)\).

The estimate outside \(G_n\) also covers singular matrices.
Write \(B=an2^{M_n}\) and \(H=M_n+n+\log n\).
For a minor of order \(h\) the scaled determinant is \(B^h\) times the original minor, with each formal evaluation bounded by \(h!\exp(ChH)\).
Sign invariance makes the coefficients of the four-factor polynomial integer polynomials in the two squares, hence integers upon substitution of \(n,m\).
If the actual evaluation is nonzero, the coefficient of lowest nonzero degree bounds the product of all nonzero evaluations away from zero by one in modulus.
This works for repeated evaluations, dependent radicals and vanishing formal evaluations.
Bounding the other at most three factors from above and dividing by \(B^h\) gives the claimed \(\exp(-C'nH)\) lower bound.
At rank \(h>0\) a nonzero minor of order \(h\) is bounded above by \(\|Q_j\|^{h-1}\sigma_h(Q_j)\) by the exterior power norm, with singular values in decreasing order.
The unscaled norm is at most \(\exp(O(n))\), so \(\log^+\|Q_j^\dagger\|=O(nH)\), also valid at rank zero.
Since \(M_n=O_\rho(n^{1+1/\rho})\), exponential rarity absorbs every fixed power of this logarithmic bound.

### Limits and endpoints

For a bounded continuous test \(f\), extend \(t\mapsto f(1/t)\) from \([40,160]\) by its endpoint values on the two complementary half-lines.
On \(G_n\) the two sites give an error of at most \(4\|f\|_\infty/n\) for this comparison.
The polynomial weak limit thus applies to both inverse laws, with bounded convergence for their means.
The centered kernel is continuous in every finite disk norm by local integrability of all finite powers of the logarithm and continuity of translation, and tends uniformly to zero on the disk as the pole escapes to infinity.
Compact approximation and the uniform norm bound give almost sure convergence and all finite positive moments for the centered error.
Integer radii and exponents suffice on one event by restriction and Hölder's inequality.

The free and good bulk inverse spectra have vanishing positive logarithm.
On \(G_n\) the only nonnegligible scalar term is \(\mathbf1_{E_n}M_n\log 2/n\) for the second output, with remaining scalar error \(O((1+\log n)/n)\).
This gives divergence of the unit disk average exactly along the eventual singular sizes of the first pencil in the second extension.
The preceding bounds control the entire potential error off \(G_n\) in every fixed moment, including when a singular second pencil is assigned zero error.
The main term has \(r\)-th disk norm moment asymptotic to \((\pi b^2)^{r/q}s_n^{1-r/\rho}\).
The outer triangle inequality for \(r\ge1\) and subadditivity of the \(r\)-th power for \(0<r<1\) preserve all three limits.
Dividing inside the ceiling by \(\log n\) multiplies the asymptotic by \((\log n)^{-r}\), leaving divergence above the endpoint and along the exceptional sizes while giving zero at \(r=\rho\).

For the original ceiling, \(s_n^{-1}/n\) stays bounded above and away from zero across the block boundaries.
Thus on good exceptional sizes the test of power \(\alpha>0\) contributes an amount comparable to \(n^{\alpha(1+1/\rho)-1}\).
At exponent zero this stays away from zero along the infinitely many exceptional sizes.
Its \(r\)-th moment has exponent \(r(\alpha(1+1/\rho)-1)-1\), again with a positive lower bound at equality.
All other terms vanish in the claimed modes, giving the strict cutoffs in the candidate and the mean criterion at \(r=1\).
The eventual absence of exceptional sizes under the conditional restriction works simultaneously for every fixed positive power.
In every extension \(\Pr(E_n)\to0\) suffices for convergence in probability.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0807_v1.md#statement) | Both fixed pencils, prescribed diagonal law, full-sequence conclusions and both moment endpoints. |
| [Finding](#finding) | [One-size laws](../../claims/Yin_C_F0807_v1.md#laws) | Block probabilities, input hypotheses and the two distinguished sites. |
| [Finding](#finding) | [Coupling and singularities](../../claims/Yin_C_F0807_v1.md#argument) | Whole-path conditioning, alternative extension, good event and two-site spectra. |
| [Finding](#finding) | [Disk argument](../../claims/Yin_C_F0807_v1.md#plane) | Weak limits, disk decomposition, all ranks and signs in the minor estimate, endpoint and its variant. |
| [Finding](#finding) | [Logarithmic powers](../../claims/Yin_C_F0807_v1.md#powers) | Almost sure, probability, absolute moment and mean limits at every positive power. |
| [Finding](#finding) | [Coupling question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of arbitrary cross-size couplings. |
| [Finding](#finding) | [Potential modes](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Disk norm moments and unbounded test conventions. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, variance normalization, Lindeberg and diagonal conditions. |
| [Finding](#finding) | [Extension conventions](../../claims/Yin_C_F0806_v1.md#statement) | One-size marginals and condition (1) given the entire diagonal path. |
| [Finding](#finding) | [Polynomial limit](../../claims/Yin_C_F0592_v1.md#statement) | Applicability of the almost sure weak law to both selfadjoint affine polynomials. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0510_v1.md#centering) | Bounded continuous disk-norm kernel and integration under weak convergence. |
