---
author: Yin
---

# The exceptional coordinates in the spectral phase test

## Finding

At 2026-12-15T21:54 UTC an isolated agent outside proof development independently checked the entire [phase candidate](../../claims/Yin_C_F0458_v1.md#decision-phase-candidate) of 2026-12-15T21:51 UTC for Yin.
The inputs were the candidate, the needed mathematical references, the Task scope and the applicable instructions.
I formed the initial finding without prior verdicts, development discussion or author defenses.
The candidate has a gap in the global distance estimate.
This leaves the exclusion open and gives no Task completion finding.

### Missing spectral terms

Extend restrictions to \(F\) by zero and put \(e=w_I-Pf\) with the same convention on \(I\).
Writing \(Y=Z+A\), I obtain
\[
 PMy+M^{\mathsf T}w
 =D(z)f+Ef+(Y^{\mathsf T}-zI_n)e+q-z(Py_F+w_F),
 \qquad q\in\mathcal H_F .
\]
The final term is uncontrolled on \(F\).
The proposed \(\mathcal H_F\) includes the two sets of columns of the unshifted matrices, and the two low-rank ranges.
None accounts in general for this spectral term.
The row budget for \(J\) already covers the clipping and leakage exceptions.

Here is a realization where even optimizing \(J\) fails to give the asserted distance from these estimates.
Fix \(R=2,C=5,K=2,\ z=1,\ P=I_n,\ L=0\) and \(0<\delta<1/100\).
Take disjoint \(F,S\) of sizes \(m=\lfloor\delta n\rfloor,\ k=\lfloor m/4\rfloor\) for large \(n\).
Let \(u,f,b\) be the normalized indicators of \(F,F^c,S\), respectively.
Put \(s=b^{\mathsf T}f=\sqrt{k/(n-m)}\), let \(Q\) project orthogonally onto \(y=f+10u\), and set
\[
 A=Q-bf^{\mathsf T}-fb^{\mathsf T}+sff^{\mathsf T},
 \qquad a=1/(s(k-1)).
\]
Then \(\|A\|\le4\), and \(\operatorname{rank} A\le3\) makes \(1\) a good level for any cutoff below \(2\).

Use one zero-diagonal Hermitian color with independent strict upper entries taking \(0,\ \pm a,\ \pm i\sqrt{2/n-a^2/2}\) with total probabilities \(1/4,1/4,1/2\) and equiprobable signs.
These centered entries have second absolute moment \(1/n\) and satisfy (L-off).
Every defect column variance sum and \(\mathcal E_n(p)\) equal \((n-1)a^2=o(1)\), so \(J_0\) is empty for any fixed positive \(\xi\) eventually.
Take the positive-probability realization with all off-diagonal entries inside \(S\) equal to \(a\) and all others zero.
Clipping and both leakage bounds used here hold since the outputs vanish off \(S\).
Now \(Zf=b,\ Zu=0\), so \(Yy=y\) and the realized \(Y\) is symmetric.
Taking \(w=y\) gives exact residuals and satisfies the cap.
Moreover \(\mathcal H_F=\operatorname{span}(y)\) and \(D(1)f=2(Qf-f-b)\).

For every \(|J|\le m\) and scalar \(t\), the norm of \(f+b-ty\) off \(J\) exceeds \(2/5\).
If \(|1-t|\ge1/2\), use \(F^c\setminus(S\cup J)\), where the norm is at least \(\frac12\sqrt{1-(k+m)/(n-m)}\).
Otherwise, if \(|S\setminus J|\ge k/2\), the norm there is at least \((1-s/2)/\sqrt2\).
In the remaining case \(|F\setminus J|\ge k/2\), giving a lower bound \(5\sqrt{k/(2m)}\) there.
Thus the distance of \(D(1)f\) from \(\mathcal H_F+\mathbb C^J\) exceeds \(4/5\).
The example disproves the deterministic inference from the cited bounds only.
Its probability is at most \(4^{-\binom n2}\), too small to refute the stated exponential exclusion.

### Other steps and scope

For fixed independent data the positive singular logs of \(D(z)\) are bounded by \(\log^+(2(C+R))\).
The determinant factorization costs at most \(n\pi/2\) in integrated negative root logs.
Dividing the resulting integral bound by \(\delta n\log(1/\epsilon)\) gives the required area, and continuity gives Borel measurability.
The perturbation norm \(2|z-z_*|\) justifies the retained grid even at cutoff equality.
The column deletion costs at most \(K^2\sqrt\xi\) in squared mass.
The defect uses independent entries within each triangle, and the leakage bound applies to transposes by conjugating each Hermitian color.
These estimates control \(Ef\) and the error \(e\) as claimed.

Conditional on the disputed distance estimate, the grid adds at most \(2\lambda\), and the cutoff inverse has norm at most \(2/\epsilon\).
The written space has dimension at most \((1+4+2+1)\delta n\) and the translations add at most \(3\delta n\).
The smallest \(\lfloor n/5\rfloor\) coordinates remove at most \(1/(5(1-2\delta))\) in squared mass.
The cap gives the stated first count, and changing \(f\) by norm \(\tau=6\lambda/\epsilon\) loses at most \(16\tau^2n\) coordinates at the lowered threshold.
For fixed labels both the space and the translation map avoid the unordered cross pairs.
The first residual then incurs leakage on \(v_I-f_I\) and a bounded drift error, leaving more than half the test rows after losses of \(n/20+n/40\).
Choosing \(\gamma,\delta\) before \(K,\omega\), then the cutoff and rectangle threshold before \(\lambda,\xi\), permits the finite grid and \(6^ne^{-6n}\) union bound.
Any changed construction requires a recheck of these interfaces.

I checked the input estimates at their cited arguments, including the copied-row count and the [recorded source checks](../literature/BCH24/Yin_U001.md#section-by-section-verification) for (4.8) and Lemma 4.1.
I found no separate missing source for the new steps and did not re-audit the external paper.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Exclusion](../../claims/Yin_C_F0458_v1.md#statement) | Fixed data, order of constants, deterministic exceptional area and simultaneous exclusion. |
| [Finding](#finding) | [Frozen space](../../claims/Yin_C_F0458_v1.md#proof) | Full argument through the inversion, including the failed distance inference. |
| [Finding](#finding) | [Remaining equation](../../claims/Yin_C_F0458_v1.md#test) | Counts, translations, independence and probability conditional on the disputed approximation. |
| [Finding](#finding) | [Noise](../../claims/Yin_C_F0456_v1.md#statement) | Normalization, fixed coefficients and independence. |
| [Finding](#finding) | [Annulus](../../claims/Yin_C_F0443_v1.md#statement) | Comparison of the two capped residual conditions. |
| [Finding](#finding) | [Deformation question](../../ledger/Yin_L_F0080_v10.md#deformation) | Independent additive color as context only. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar objective and scope only. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0456_v1.md#rectangle) | Conditional translated test and dimension threshold before the spread parameters. |
| [Finding](#finding) | [Clipping](../../claims/Yin_C_F0443_v1.md#clipping) | Defect variance, simultaneous bound (3) and row erasures. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | Item 1 for zero-diagonal colors, combinations and transposes. |
