---
author: Yin
---

# Independent review of generic rank and analytic multiplicity for holomorphic matrix curves

## Finding

At 2026-12-20T03:30 UTC I found the full [statement](../../claims/Yin_C_A0852_v1.md#statement) supported by the [argument](../../claims/Yin_C_A0852_v1.md#argument) in the revision registered by the [initial decision](../../claims/Yin_C_A0852_v1.md#decision-initial) at 2026-12-20T03:26 UTC.
I was the separate reviewing agent for Yin and took no part in developing the proof.
For this initial review I received the fixed claim, its named inputs, the applicable rules and the scope of [the argument principle test](../../tasks/Yin_T_A0009_v1.md#flexible-milestones).
I saw no development dialogue, author defense or prior review of this claim.
I checked the cited arguments at their uses and consulted the existing findings for [C832](Yin_R_A0786_v1.md#finding), [C836](Yin_R_A0790_v1.md#finding) and [C844](Yin_R_A0798_v1.md#finding) only for the corresponding inputs.
This review covers C852 through the square pencil specialization and makes no Task completion assessment.

### Potential and nullity

The positive shift keeps the Gram matrices in a compact positive spectral interval locally at fixed scale, so C832's cyclic trace differentiation applies.
In (7) the residual factor is \(\epsilon^2 K^{-1}\) on the output space, and the mixed derivative is \(\epsilon^2/2\) times the squared \(L^2\) norm of \(K^{-1/2}A'H^{-1/2}\).
The derivative in \(\log\epsilon\) dominates the pointwise nullity.
C844's spectral argument therefore gives both the decreasing limit after subtracting \(\beta\log\epsilon\) and the raw logarithmic slope even when the positive spectrum has divergent negative logarithm.

For a finite value at one point, the local upper bound and submean inequality control the negative part on disks centered there.
Overlaps propagate integrability, and comparison with smaller disk averages bounds each positive-radius mean from below.
The local \(L^1\) limit gives convergence against smooth tests, with positive masses uniformly bounded on compacta by cutoff tests.
Thus the continuous kernel in (8) is admissible even with mass on either circle.
After division by \(-\log r\) it stays bounded on the fixed closed disk and tends to the indicator of the center.

In the division step the constant coefficient of an image vector in the next kernel lies in both \(1-p\) and \(p\), so vanishes.
The remaining coefficients are free precisely subject to the shorter system.
The shift is isometric off its kernel, and injectivity of the projected new kernel suffices for the dimension inequality by polar decomposition even with nonclosed image.
For the stacked column the first \(k\) coefficients of the added block vanish and all divided matrices are bounded below off zero.
Restoring each factor \(I-p+zp\) adds \(2\mathrm t(p)\log|z|\) to the trace logarithm of the Gram matrix before halving.
The total constant \(b_k\log R\) then matches the boundary value \(F_1\) in (2).

Division of (2) by \(k\log(|z|/R)<0\) gives the pointwise lower bound by the limiting increment.
For (9), circle multiplication realizes the identity action with zero trace at each nonzero degree.
C836's row Schur complement increases under extension by zero, and the normalized totals converge by finite propagation and polynomial approximation for fixed scale.
Hence each increment is bounded above by the circle value.
Reversing the two block orders preserves singular laws, and the correction from \(G_\epsilon\) to \(F_\epsilon\) is \(n\log\epsilon\) on each side.
Uniform Taylor approximation at fixed scale precedes division by \(\log\epsilon<0\), which gives the reverse bound on mean nullity by dominated convergence.
Each prescribed closed disk admits a slightly larger one, and the angle null set may depend on the circle.
Polar integration and overlap on positive area yield the same infimum everywhere.
In the exhaustion argument the partial sums eventually decrease on each compact set, with finite limit at the chosen point and divergence to \(-\infty\) at every excess nullity.
This works even if \(f\equiv-\infty\).
Otherwise the negative denominator in (3) turns the upper estimate on means into the lower bound for the atom.

### Equality and the contour

Along the two-sided rescaling, differentiation introduces the output weight positively and the input weight negatively.
The two contractions in (10) give a fixed integrable bound on every bounded time interval.
The kernel term is constant in time, so finite differences at positive regularization control passage from one finite omitted logarithm to every rescaling.
The spectral cutoff at \(\eta\) preserves the dimension of its subspace under each invertible rescaling and gives the stated \(r/\eta\) estimate before \(\eta\) decreases.
This accounts for the closure of the coordinate image without assuming closed range.
The first \(l\) output blocks see \(T_l\), and the last \(l\) adjoint blocks see \(T_l^*\).
Their weights yield the two copies of \(-\sum_{l<j}R_l\) in (11).

In (9) the residue difference at \(p+1\) is exactly \(\beta\).
A divergent second adjusted term would force the right side to \(+\infty\) against the uniform upper bound \(F_1\).
Thus the difference is legitimate and yields a finite lower bound on the mean.
Dividing by negative \(\log r\) gives the upper bound \(p(n-\beta)-R_p=b_p-p\beta\), equal to the full excess since all later increments equal \(\beta\).
This includes \(p=0\) with the empty matrix.
The finite test uses the given generic nullity.
The grid condition at one center forces eventual constancy because the increments lie in \([0,n]\cap(n+h\mathbb Z)\).
For instance \(\operatorname{diag}((z-a)^q,0)\), \(q\ge1\), has \(\beta=1\), \(b_k=k+\min(k,q)\) and atom \(q\), with (4) at \(p=q\).

Boundary invertibility forces \(\beta=0\) and gives an open harmonic collar.
The limiting measure vanishes there, so the masses converge on \(V\).
Stokes gives the factor \(1/(\pi i)\) for \(\partial_z F_\epsilon\), and the limit contributes the further half in (6), with reversed orientations around holes.
For the resolvent the outer contour winds once about points of the inner contour, while the inner contour has winding zero at the outer contour.
The resulting idempotent and its range projection have equal trace by the block decomposition.
The last coefficient of a truncated solution determines all preceding ones by powers of \(B-aI\), and normality gives the dimension of the closure of the increasing union of kernels.

I checked the HS07 author edition at the passages below.
Lemma 2.8 uses the shift \(\epsilon^2\) in the notation of C852, and Lemma 2.12 gives the same kernel for the whole plane.
The rectangular and local versions are derived directly in C852.
I accept Theorem 2.7 at its stated scope since bounded \(B\) has finite positive logarithmic part for the state \(\mathrm t/n\).
Changing the sign of \(B-zI\) preserves its modulus, and restoring the summed trace multiplies the probability measure by \(n\).
I did not re-audit the full external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0852_v1.md#statement) | All centers and circles, the exceptional set, potential, atom, plateau and grid criteria, contour and pencil assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0852_v1.md#argument) | Whole proof of (1)–(11), all limiting arguments, the square specialization and the cited interfaces. |
| [Finding](#finding) | [C832](../../claims/Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Summed matrix trace, lower triangular convention and trace differentiation on positive invertible paths. |
| [Finding](#finding) | [C836](../../claims/Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Formula (2) for the triangular increment at fixed positive scale and identity action. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Residue and omitted logarithm by spectral integration at the input width. |
| [Finding](#finding) | [HS07](../../literature/pdf/HS07--author.pdf#page=8) | Author edition pp. 1, 3 and 7–10, Definition 2.1, (2.15), Theorem 2.7 and the affine calculation in Lemma 2.8. |
| [Finding](#finding) | [HS07, Lemma 2.12](../../literature/pdf/HS07--author.pdf#page=12) | Author edition pp. 11–12, circular mean convention and formula (2.34). |
