---
author: Yin
---

# Independent review of the support and tail criterion for nested evaluations

## Finding

On 2026-12-27T21:45 UTC an isolated agent for Yin independently checked the full [candidate of 2026-12-27T21:42](../../claims/Yin_C_F0834_v1.md#decision-support-geometry-candidate), including its deterministic inference, bounded-size test and three examples.
The reviewer had no part in development and received the fixed claim, the indicated Task scope and access to the cited mathematical inputs and sources, without development discussion or prior review conclusions.
The review checks the use of the fixed input results, without repeating their full proofs.

**The argument establishes the stated sufficient conditions and all claimed modes under their respective hypotheses.**
There is no outstanding mathematical gap in this implication.
The examples test the deterministic inference from singular limits.
They do not refute convergence in the array model, and the criterion leaves the unrestricted Axis B question open.
The attribution for the first example needs the distinction recorded below.

### The probability event and the scalar comparison

The [input model](../../tasks/Yin_T_F0013_v2.md#input-model) uses within-size independence, centered unit-variance raw upper entries and the two averaged conditions.
The [simultaneous singular limits](../../claims/Yin_C_F0477_v1.md#limits) apply on one event for the given coupling, including every scalar translate and the Hermitian dilation of the fixed expression.
No size selection or denominator success is needed.
The [free realization](../../claims/Yin_C_F0477_v1.md#proof) has an injective affine denominator with finite logarithm.
Its inverse and the output have finite positive logarithm in the normalized amplification.
[Theorem 2.7 of Haagerup and Schultz, pp. 7–8, (2.15)–(2.17)](../../literature/pdf/HS07--author.pdf#page=8), applies in this finite algebra with faithful normal tracial state.
I checked the statement and its applicability, taking the theorem as established.
It gives both the Brown log moment and the identity at every shift, which is finite almost everywhere by local integrability.

Including exterior order zero gives the maximum of the rescaled products even when all moduli are at most \(T\).
The resulting inequality \(D_n(T)\ge0\) holds with zeros and defective eigenvalues.
The event (1) is measurable since \(D_n(e^t)\) is uniformly Lipschitz in \(t\), so countably many rational \(t\) suffice for the tail suprema after taking the upper limit in \(n\).
The clipped difference \(H_T-H_{T^2}\) counts each modulus above \(T^2\) with weight \(\log T\).
In its upper estimate the omitted term is \(-D_n(T)\).
Weak singular convergence and (1) thus imply tightness, absorbing any finite prefix separately.

On a weakly convergent subsequence set \(a_T=L_T(\sigma_0)-L_T(\nu)\) and \(e_T=\limsup_n D_n(T)\) over the full sequence.
The lower and upper limits of \(D_n(1)\) on that subsequence lie between \(a_T\) and \(a_T+e_T\).
Since \(e_T\to0\) and \(a_T+e_T\ge0\), monotone convergence first bounds \(H_1(\nu)\) and then gives (3).
This avoids subtracting potentially divergent limiting tails.
For each shift the clipped function is \(1\)-Lipschitz and the discarded tail is \(1/T\)-Lipschitz in a singular value.
The singular value perturbation bound therefore gives finiteness of the limiting shifted positive moment and an error at most \(|z|/T\) in the finite shifted difference.
The remaining negative logarithm enters with a minus sign, so lower semicontinuity gives the required upper inequality even at singular finite evaluations.
In the determinant formula the scalar from (3) cancels \(H_1(\sigma_0)\), leaving the same \(-H_1(\nu)\) on both sides after passage to the limit.
The [continuous centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) gives local \(L^1\) convergence and hence a further subsequence converging almost everywhere on all integer disks.
This proves (4) for the chosen weak limit.

### Uniqueness and the potential modes

Away from the closed support the negative part of the reference kernel is locally bounded and the positive part is controlled by the log moment.
This gives harmonicity there.
The submean inequality for the other potential and (4) give \(w\ge0\) at every point of the complement, allowing \(+\infty\).
A zero forces vanishing on a neighborhood by the disk mean inequality and lower semicontinuity, and the zero set is relatively closed.
For a circle of radius \(R\ge1\) the mean negative part of a single factor is bounded by \(\log(1+R)+\log^+|y|-\log R\) by the single-factor mean formula, including a point on the circle.
This justifies integration for both measures.
The mean difference is \(H_R(\mu)-H_R(\nu)\).
A circle enclosing a compact \(K\) consequently forces a zero in the exterior component.

In a sector write \(a=(R_1/r)^\lambda\).
Both modes of \(h=a\sin\phi-a^3\sin(3\phi)\) are harmonic, including on the slit plane when \(\lambda=1/2\).
At \(r=R_1\) the sign of \(-2\sin\phi\cos(2\phi)\) permits a positive comparison constant from the minimum on the closed middle half alone.
At both edges, including their inner endpoints, the barrier tends to zero.
Thus \(w-ch+\epsilon\) has nonnegative lower boundary limits on every sufficiently large truncation, since \(h\) decays uniformly at infinity.
Letting \(\epsilon\) decrease yields the comparison.
For \(a^2\le1/4\) the middle half has \(h\ge a(1/\sqrt2-1/4)\).
Polar integration of (4) gives nonnegativity almost everywhere on the rest of almost every circle.
The fixed positive arc fraction forces \(H_R(\mu)\ge c' R^{-\lambda}\) first for almost every large radius and then for every large radius by continuity in \(\log R\).
This contradicts even the componentwise lower limit (2).

Translation changes only the center of the circle argument and preserves finite positive logarithms.
For a closed subset of a line each component contains a half-plane, and for a subset of a ray the connected slit plane lies in the sole component.
The tail moment of order \(\lambda\), divided by \(\lambda\), bounds \(R^\lambda H_R\), giving the two stated endpoints.
Area zero now gives equality almost everywhere in the plane and the distributional Laplacian gives equality of the probabilities.
Tightness then yields convergence along all sizes.
The bounded kernel gives all finite local powers by restriction and Hölder and all positive error moments by dominated convergence when (1) holds almost surely.
The same is true after subtracting the unit disk averages since averaging is continuous in the norm on a disk containing both disks.
For ordinary potentials pathwise uniform integrability transfers by \(0\le H_T(\nu_n)\le H_T(\sigma_{n,0})\), so weak convergence suffices to restore the missing scalar.

### Bounded sizes and examples

The radius test uses the size bound for the dilation with its own channel costs and the diagonal set for the selected class.
Its normalized law pairs the singular values with both signs, counting zeros twice.
The weak limit is available before any inference about the original eigenvalues.
Compactness of the free dilation law and faithfulness bound the free operator.
For positive growth exponent \(\gamma\), the logarithmic envelope meets both bounds in [the growth theorem](../../claims/Yin_C_F0805_v1.md#growth), in particular the array integral with weight \(t^{-1-2/\gamma}\).
Exponent zero gives a uniform radius bound.
Thus the positive logarithm integrals converge on almost every path.
Subtracting the bounded truncations proves uniform integrability, including the finitely many initial sizes.
The original radius is bounded by the norm, so its own growth conclusions apply after the geometric inference.
The projection \(I-L^\dagger L\) is contractive and vanishes at the injective free input.
The polynomial example uses \(\mathcal A=\{0\}\).
The unrestricted example follows from \(|x|/(1+x^2)\le1/2\) and invertibility of \(3-s_3\).

Rank-one interlacing survives every scalar translate and changes normalized singular counting functions by at most \(1/n\).
The cyclic and nilpotent shifts have bounded norms and distinct spectral limits.
For either real grid, evaluating the monic perturbed polynomial at \(x_j\) gives \(-v_jP'(x_j)=(x_j-\mathrm i)^n\), fixing it uniquely.
On the equally spaced grid including the endpoints, the entry corresponding to \(1\) has
\[
 |v_j|=2^{n/2}\big((2/(n-1))^{n-1}(n-1)!\big)^{-1}.
\]
Thus \(n^{-1}\log|v_j|\to1-\tfrac12\log 2>0\).
An off-diagonal entry already forces failure of (1) since the new eigenvalues have modulus one.
For the cotangent grid, \(|\cos((n-1)\theta_j)|=\sin\theta_j\) gives the claimed derivative and \(|v_j|=1/(n\sin^2\theta_j)\).
The changed norm is \(O(n^2)\), so the additional largest log contributes \(O(\log n/n)\) uniformly for \(T\ge1\).
The reference bound integrates to \(C/T\) for \(T\ge C\), proving uniform integrability after interlacing.
The limiting Cauchy density has every positive moment below one, and dominated convergence with \((\log u)/u^2\) yields the stated \(2/\pi\) limit.
This verifies failure at the claimed weaker moment assumption.

### Source scope

I checked [Śniady, arXiv:math/0105109v4, Section 2.6, pp. 5–6](../../literature/pdf/Sni02--arxiv-v4.pdf#page=5).
Lemma 2 gives the upper direction under star-moment convergence, with distinct almost sure and expectation statements.
The present comparison proves its own estimate and does not rely on the translated polynomial approximation in that proof.
Equation (1) of the source displays the nilpotent shift and compares it with a Haar unitary.
The finite cyclic reference and the rank-one deletion are the local realization of this comparison.
The attribution should identify the nilpotent shift and its Haar limit as the sourced example and reserve the finite cyclic construction for the local argument.
This is a wording clarification with no change to the proof or its inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0834_v1.md#statement) | Both geometric hypotheses, the pathwise event, normalization and all modes. |
| [Finding](#finding) | [Upper comparison](../../claims/Yin_C_F0834_v1.md#argument) | Tightness, scalar limit (3), shifted logarithms and inequality (4). |
| [Finding](#finding) | [Sectors](../../claims/Yin_C_F0834_v1.md#sectors) | Minimum principle, circle means, unbounded and translated cases, endpoints and potential modes. |
| [Finding](#finding) | [Bounded sizes](../../claims/Yin_C_F0834_v1.md#bounded) | Dilation, test (5), transfer to the output and both examples. |
| [Finding](#finding) | [Limitations](../../claims/Yin_C_F0834_v1.md#limitations) | All three deterministic comparisons, tail scales and limits of their implications. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the singular evaluation question and its normalization only. |
| [Finding](#finding) | [Nested expressions](../../claims/Yin_C_F0799_v1.md#statement) | Fixed nodes, Moore–Penrose conventions and traces. |
| [Finding](#finding) | [Singular limits](../../claims/Yin_C_F0477_v1.md#arrays) | Simultaneous laws, selfadjoint dilation and free logarithmic finiteness. |
| [Finding](#finding) | [Brown identity](../../claims/Yin_C_F0394_v1.md#proof) | Affiliated logarithms and the normalized potential identity. |
| [Finding](#finding) | [Śniady, Lemma 2](../literature/Sni02/readme.md) | Attribution and differences of hypotheses only. |
| [Finding](#finding) | [Centered kernels](../../claims/Yin_C_F0510_v1.md#centering) | Local continuity, uniform bounds, recentering and Laplacian. |
| [Finding](#finding) | [Radius test](../../claims/Yin_C_F0805_v1.md#statement) | Classes, bounded sizes and application to the dilation and output. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_F0805_v1.md#growth) | Compact support, pathwise limits and moment conclusions at their own exponents. |
| [Finding](#finding) | [Śniady, Section 2.6](../literature/Sni02/readme.md#unaudited-discovery-overview) | Nilpotent shift and Haar unitary, with the local cyclic realization distinguished. |
