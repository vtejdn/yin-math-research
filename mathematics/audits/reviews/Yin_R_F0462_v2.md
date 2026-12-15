---
author: Yin
---

# Skew phases for an independently deformed Wigner sum

<a id="finding"></a>
## Independent finding

At 2026-12-15T21:55 UTC I independently checked the entire [F0458 v2 candidate](../../claims/Yin_C_F0458_v2.md#decision-phase-candidate) dated 2026-12-15T21:53 UTC for Yin.
I was a separate Codex reviewer who took no part in developing or repairing the proof.
I formed my findings from v2, the relevant Task and the mathematical inputs without prior review conclusions, development discussions or proposer defenses.
I then compared the [v1 argument](../../claims/Yin_C_F0458_v1.md#proof) and its [reported gap](Yin_R_F0462_v1.md#finding), the contextual ledger passage and the existing checks of the inputs.

The proof establishes the exclusion in (1).
At each size the triple \((A,L,P)\) is independent of the noise, with the energy computed under the original noise law.
The bounds are uniform in those data, and the exceptional set can vary with \(A,P\) at that size.
The event is simultaneous in \(z,F,y,w\) for the frozen data.
No norm bound on \(L\) or on the discarded coordinates is needed.

### Spectral levels and the repaired distance estimate

Unitary multiplication by \(P\) and invariance of the norm under transposition give \(\|A'\|\le C\).
The positive singular logs of \(D(z)\) are bounded by \(\log^+(2(C+R))\).
In the determinant the factor \(2^n\) reduces the negative log contribution, and each root with multiplicity costs at most \(2\pi\int_0^1 r\log(1/r)\,dr=\pi/2\).
For \(0<\epsilon<1\) the bad area is thus at most
\[
 \frac{\pi R^2\log^+(2(C+R))+\pi/2}{\delta\log(1/\epsilon)} .
\]
The count condition is Borel by continuity.
A change to \(z_*\) costs \(2|z-z_*|\) in operator norm, so even singular values exactly at \(\epsilon\) remain at least \(\epsilon/2\) on the indicated mesh.
This also covers \(z=0\) whenever it is good.

For the defect, the column variance budget is at most \(n\xi\).
On deleting \(J_0\) each triangle applied to a fixed permitted unit input has expected squared norm at most \(\sqrt\xi\).
At any fixed clipping threshold \(a/\sqrt n\) the expected clipped supremum is \(O((\xi^{1/4}+\sqrt\xi)/a)\) by the column bound and the triangle's Hilbert–Schmidt second moment.
Independent rows within each triangle give exponential concentration by bounded differences.
The ordinary leakage estimate applies simultaneously to all vectors by summing the fixed colors, and to the transpose by conjugating the adjoint.
Only the zero-diagonal parts of these estimates are needed.
The enlargement of \(F\) loses at most \(K^2\sqrt{\xi}\le1/8\) in squared mass.

Write \(e\) for the zero extension of \(w_I-P_I f_I\), and extend \(y_F,w_F\) by zero as well.
The exact expansion is
\[
\begin{aligned}
 PMy+M^{\mathsf T}w
 &=D(z)f+Ef+(Y^{\mathsf T}-zI_n)e\\
 &\quad+PYy_F+Y^{\mathsf T}w_F-z(Py_F+w_F)+PLy+L^{\mathsf T}w .
\end{aligned}
\]
The entire second line lies in the revised \(\mathcal H_F\).
In particular \(\mathbb C^F\) absorbs the unbounded spectral terms identified in v1 without consuming any of \(J\).
Both low-rank contributions are exact, including the action of \(L^{\mathsf T}\) on the error.
Off the two exceptional sets of at most \(\delta n/2\) rows each, the distance error is at most \(\lambda/4+(1+C_\delta+C+R)\xi\).
The net adds at most \(2\lambda\) since \(\|f\|\le1\).
As \(GD(z_*)\) projects onto \(V^\perp\) and \(\|G\|\le2/\epsilon\), the approximation error is at most \(d=6\lambda/\epsilon\).
The dimensions of \(\mathcal H_F\) and \(\mathcal V\) are at most \(8\delta n\) and \(10\delta n\), respectively.

### Conditional test

Removing the smallest coordinates leaves squared mass at least \((7/8)(1-1/(5(1-2\delta)))>1/2\) on \(B_0\).
The cap forces at least \(n/(4K^2)\) sites there with modulus at least \(1/(2\sqrt n)\).
At most \(16nd^2\) such sites can fall below \(1/(4\sqrt n)\) in \(v\).
Thus \(d^2\le1/(128K^2)\) suffices.

For fixed labels the two column ranges in \(\mathcal H_F\) use edges incident to \(F\), and the extra random block in the translation uses only edges within \(I_0\).
The map from \(v\) to the pair with \(w_0=0\) is linear.
Allowing \(w_0\) costs at most \(|F|+\operatorname{rank}L\) more dimensions, so \(13\delta n<\gamma n\) suffices.
The entire space is measurable off the unordered rectangle.
The sampled rows use independent pairs and the fixed translations preserve the concentration estimate on all but \(o(n)\) deterministic rows.
The copied-row count in \(2\gamma n\) real parameters permits exponent \(6n\) before the large-coordinate thresholds are chosen.

With the specified \(w_0\) and \(q\) equal to \(v_I-f_I\) extended by zero, the tested output is exactly
\[
 (My)_{I_0}+(z-z_*)f_{I_0}+\big((Y-z_*I_n)q\big)_{I_0}.
\]
The mesh error involves only the bounded vector \(f\).
Off \(n/20\) leakage exceptions the norm is at most \(\xi+\lambda+(C_{1/20}+C+R+1)d\).
Making this less than \(h/\sqrt{40}\) leaves fewer than \(n/40\) further failures, hence at least half of \(\lfloor n/5\rfloor\) successes for large \(n\).
One can take \(\delta\) before \(K,\omega\), then fix \(\epsilon,h\), then \(\lambda\) and finally \(\xi\).
Applying the conditional bound before imposing any other noise event pays for \(6^n\) label choices and a grid of bounded size.
Including the simultaneous clipping and leakage exceptions still gives a failure bound of \(e^{-cn}\) for all sufficiently large \(n\).
The starting size may depend on the Lindeberg rates.

### Source and application scope

I found no missing source input.
The [translated test](Yin_R_F0460_v1.md#finding), [clipping](Yin_R_F0447_v1.md#finding) and [leakage](Yin_R_F0403_v1.md#finding) reviews apply at the interfaces above.
I used the [BCH24 v2 audit](../literature/BCH24/Yin_U001.md#section-by-section-verification) for (4.8) and Lemma 4.1 on pp. 9–11 without re-auditing the external proofs.
The earlier annulus conclusion, ledger and Task give context only.
This finding leaves the choice of a useful level in the wider deformation argument and F0012 completion outside its scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Exclusion](../../claims/Yin_C_F0458_v2.md#statement) | All hypotheses, orders of choice, conditional uniformity, area and exponential failure. |
| [Finding](#finding) | [Frozen space](../../claims/Yin_C_F0458_v2.md#proof) | Complete proof including the spectral axes, low-rank ranges, exceptional rows and truncated inverse. |
| [Finding](#finding) | [Independent test](../../claims/Yin_C_F0458_v2.md#test) | Large coordinates, translation, dimension, residual, independence and union bound. |
| [Finding](#finding) | [Noise](../../claims/Yin_C_F0456_v1.md#statement) | Zero-diagonal sum, fixed normalized coefficients and independent data. |
| [Finding](#finding) | [Annulus](../../claims/Yin_C_F0443_v1.md#statement) | Comparison of cap, energy and fixed phase only. |
| [Finding](#finding) | [Deformation](../../ledger/Yin_L_F0080_v10.md#deformation) | Context for the phase obstruction only. |
| [Finding](#finding) | [F0012 Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Triangular-array objective only. |
| [Finding](#finding) | [Translated rectangle](../../claims/Yin_C_F0456_v1.md#rectangle) | Fixed labels, arbitrary translations, dimension before the cap and success fraction. |
| [Finding](#finding) | [Defect clipping](../../claims/Yin_C_F0443_v1.md#clipping) | Estimate (3) with fixed allowed row fraction and exceptional variance columns. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | Item 1 for all vectors, both orientations and fixed exceptional fractions. |
| [Finding](#finding) | [Input arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence within size, reflected pairs, centering, variances and active (L-off). |
| [Finding](#finding) | [Copied rows](../../claims/Yin_C_F0428_v1.md#rows) | Conditional counting and choice of dimension before row thresholds. |
| [Finding](#finding) | [Row concentration](../../claims/Yin_C_F0398_v1.md#proof) | Estimate (6) on sublists with translations. |
| [Finding](#finding) | [Triangle bounds](../../claims/Yin_C_F0398_v1.md#spread) | Clipping, contraction and independent row differences within each triangle. |
| [Finding](#finding) | [BCH24](../literature/BCH24/Yin_U001.md#bch24-u001) | Recorded source verification for the concentration, clipping and pattern bounds. |
