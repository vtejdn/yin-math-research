---
author: Yin
---

# A disk witnessing failure of the first singular estimate

<a id="finding"></a>
## Independent finding

At 2026-12-15T20:39 UTC I reviewed the full [F0444 v1 candidate of 2026-12-15T20:38 UTC](../../claims/Yin_C_F0444_v1.md#decision-failure-candidate) for Yin in a separate Codex context.
I took no part in proof development and received no development dialogue or proposer defense.
I formed my initial findings from the candidate, the relevant Task scope, the mathematical inputs and the applicable rules before comparing earlier reviews of the inputs.

The implication holds for each fixed tuple and coupling satisfying the stated assumptions.
It supplies deterministic disks and single-size events with the asserted uniform estimates.
Whether the first singular loss vanishes remains open in this argument.
This review makes no Task completion judgment.

### Loss and common compression

On the common event for integer disks and integer powers the first normalized loss is bounded by the total normalized loss.
Interpolation with any higher integer power therefore reduces failure to positive \(L^1\) limsup on some integer disk.
With a pathwise \(L^2\) bound \(B\), deleting the inner disk costs at most \(B\sqrt{\pi}r\) in integral and the part below threshold costs at most \(5a\pi R^2\).
A remaining integral at least \(b>0\) forces area at least \(b^2/B^2\).
Countable choices of the radii, threshold, area bound and eventual half-power bound \(K\) retain positive probability.
Multiplying F0433 (4) by the fixed disk area gives (6) uniformly at dimension fraction \(3\theta\), even for sample-dependent spaces fixed throughout the integration.

For fixed \(k\) the selected disjoint disks lie within radius \(R+1\) for large \(n\).
The set \(J=E\setminus S_*\) fits within \(\lfloor\theta n\rfloor\), and the same \(J,V\) work for every triple in that disk.
The extra dimensions from F0434 total at most
\[
 O_R\big((\log n)^{600} n^{1/10+\log_4 3}\big)=o(n).
\]
The common projection error is at most \(\exp(-n/k+O_k((\log n)^2))\).
The discarded component lies off all large diagonal axes, so the polynomial norm bound there and division by projected length at least \(1/2\) give residual at most \(e^{-n/(3k)}\).
Thus half of each disk contributes at least \(1/(3k)\) per unit area to one compression integral.
The doubles cover the bad centers, costing at most \(24k\) times that integral in area.
Choosing \(\theta\) after \(k,K,R,\delta\) gives the required loss since \(e_n\to0\).

Projecting \(V\) off \(E\) preserves the sum and can only decrease its dimension.
For the resulting compact parameter set of projections the minimum over unit vectors is continuous.
After rescaling, the closed sublevel indicator is upper semicontinuous and bounded by one, so its area is upper semicontinuous as well.
Projecting the closed half-area test over this compact set and taking the finite union over \(E\) gives a Borel bad-center test without selecting any witnesses measurably.

### Uniform disk and center estimates

For \(h_n=(\log n)^{-300}\) the radial average dominates each \(g_j\).
Moving the averaging onto a smooth cutoff bounds the integrated excess by \(O(h_n^{1/4})\), and variation of the average over distance \(h_n\) costs \(O(h_n h_n^{-3/4})\).
Excluding excess above \(h_n^{1/10}/2\) costs \(O(h_n^{3/20})\) in area.
The \(L^1\) bound also makes the \(\log n\) cutoff loss vanish.
Off the finite spectrum the positive part of \(g_2-g_1\) is exactly the normalized second negative log.
Hence at each fixed stage \(h\) its cutoff at any fixed \(0<\epsilon<\min(a,1/(4h))\) costs vanishing area.
The rounding error in \(v/n\) is at most \(1/(2\log n)\).
Together these errors fit the \(1/h\) bounds and the determinant margin from \(g_1-g_0\ge5a\).

Take a bottom unit right vector \(y\) by the first nonzero coordinate projection and put \(w=\overline{My/s_1}\).
The spectral projection is Borel, for example as the limit of \((I+t(M^*M-s_1^2 I))^{-1}\) as \(t\to\infty\).
Then \(M^{\mathsf T}w=s_1\bar y\), and the leading coefficient of the normalized adjugate is \(c=\det M/(L s_1)\).
Its log modulus is bounded in absolute value by \(n/(2\log n)\).
The remainder has norm \(|c|s_1/s_2\le |c|\exp((-5a+\epsilon)n)\), which together with \(2s_1\) fits (2).

### Visibility and event selection

For each fixed \(k\), F0432 supplies the simultaneous implication eventually almost surely by summability.
The principal test costs area at most the integral in (6) divided by \(\rho\), made sufficiently small by choosing the fraction after \(\rho\).
Empty \(T\) costs nothing.
Both \(y\) for \(M\) and \(\bar w\) for \(M^*\) have unit norm and the required residual.
The fixed scaled lower bound and scaling at most \(e^{4\rho n}\) give \(e^{-5\rho n}\ge e^{-n/k}\) eventually outside the indicated exceptions.
The union of \(T\), both lower exceptional sets and the upper exceptional set for \(y\) has fewer than \(n/k\) sites.
If the retained scaled moduli lie in \([b,B]\) with \(b>0\), one can use \(K_k=B/(b\sqrt{1-1/k})\).
Every such \(I\) intersects the visible sites at stage \(h\ge k\), so \(\|y_I\|\ge e^{-n/h}\) uniformly.

The remaining tests are Borel by finite site choices, continuous disk norms tested on dense sets and the center choices above.
At fixed stage the summed exclusions leave at least \(\delta\) area infinitely often with positive probability.
If the probabilities of these area events were eventually below \(n^{-2}\), the union bound on every tail would force their limsup probability to vanish.
For each qualifying size the integral over the annulus of the sum of success probabilities over lattice values is at least \(\delta n^{-2}\).
Division by the fixed annular area and \(O((\log n)^2)\) choices gives a deterministic pair with probability at least \(n^{-4}\) for all sufficiently large qualifying sizes.
One increasing size per stage gives the uniform small errors and eventual tests for every fixed \(k\).
Only the diagonal enters the remaining random normalization.
Neither independence across sizes nor independence under restriction to the selected event enters the argument.

### Sources and limits

I found no missing substantive source for the new deductions.
I checked the project inputs at their used interfaces and compared the independent findings on [normalization](Yin_R_F0436_v1.md#finding), [the second singular estimate](Yin_R_F0437_v1.md#finding), [variable exceptions](Yin_R_F0438_v1.md#finding) and [integral and smoothing bounds](Yin_R_F0440_v1.md#finding).
I retained their unchanged coverage without repeating the underlying source audits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0444_v1.md#statement) | Full implication, fixed data, Borel events, uniform rates and quantifiers in (1)–(4). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0444_v1.md#loss) | Entire proof beginning with positive area, common path bounds and (6). |
| [Finding](#finding) | [Confinement](../../claims/Yin_C_F0444_v1.md#localization) | Covering, simultaneous subspace, projection, area and measurability. |
| [Finding](#finding) | [Exterior products](../../claims/Yin_C_F0444_v1.md#exterior) | Smoothing, rounding, determinant and adjugate with transpose convention. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_F0444_v1.md#vectors) | Principal test, both singular vectors, exceptional counts and relative cap. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0444_v1.md#selection) | Fixed stages, probabilities, deterministic pairs and subsequence. |
| [Finding](#finding) | [Model](../../claims/Yin_C_F0436_v1.md#statement) | Active colors, coupling, diagonal condition (1) and ordering. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Affine planar reduction only. |
| [Finding](#finding) | [Array assumptions](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization, (L-off) and (D-trunc). |
| [Finding](#finding) | [Compression](../../claims/Yin_C_F0433_v1.md#compression) | Pathwise bounds (3) and uniform estimate (4) at fixed dimension fractions. |
| [Finding](#finding) | [Full logarithms](../../claims/Yin_C_F0436_v1.md#bounds) | Disk norms in (4) and interpolation. |
| [Finding](#finding) | [Common set](../../claims/Yin_C_F0434_v1.md#random) | Size, large axes and simultaneous exterior hypotheses. |
| [Finding](#finding) | [Variable exceptions](../../claims/Yin_C_F0434_v1.md#statement) | Family data, dimension and precision for the disjoint subdisks. |
| [Finding](#finding) | [Subharmonic bounds](../../claims/Yin_C_F0433_v1.md#disk) | Fixed exterior indices, adjacent increments and disk integrability. |
| [Finding](#finding) | [Smoothing](../../claims/Yin_C_F0436_v1.md#mesh) | Cutoff and gradient estimates used for (7). |
| [Finding](#finding) | [Second index](../../claims/Yin_C_F0433_v1.md#statement) | Almost-sure area loss at each fixed positive tolerance. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_F0432_v1.md#statement) | Width one, both orientations, tests, scaling and fixed coordinate bounds. |
