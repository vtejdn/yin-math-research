---
author: Yin
---

# Independent review of stationary principal submatrices with a lower spectral bound

## Finding

At 2026-12-30T08:56 UTC an independent agent for Yin checked the entire statement and argument of [C2525 v1](../../claims/Yin_C_A2525_v1.md#statement) as submitted for review.
The reviewer had no part in developing the proof and read the fixed claim, the relevant trace argument of C512 and the finite comparison in Rav20 in isolation from development discussions and earlier findings.
The argument establishes (1) simultaneously for all the stated densities, (2) at each fixed density and the full positive contraction corollary (3).

### Trace and deletion

The [trace calculation in C512](../../claims/Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) applies directly on the space of entries with its translation invariant law, also after adjoining fresh independent marks.
In each root diagonal of a product, the row and column norms give absolute summability.
Translating the second site to the root and summing over both types interchanges the factors, with the same divisor \(k\) on every corner.
Vanishing trace of a positive field forces every root diagonal to vanish almost surely, hence every diagonal by countability and stationarity, and then the field itself by positivity.
In particular \(d/M\le f_0\le d/\epsilon\), even when individual realizations have an empty corner.

The shift \(\Delta=h/f\) is deterministic and at most \(hM/p_*\).
The conditional probabilities are therefore admissible and their normalized expected sum at the root is \(h\).
In (4) the subtracted term is positive, the difference is supported on \(E'\), and multiplication by the compressed operator gives \(E'\) because \(E'D=0\).
All inversions here are justified by the gap \(\eta\) for the compression and the lower bound \(1/M\) on both deleted corners.
For distinct sites the probability of joint deletion is bounded conditionally by \((\Delta/\eta)^2\).
Summing the squared column entries gives \(\|D(R-J)D\|_2\le\Delta/\eta^2\).
After cycling the trace, the inverse difference identity and Cauchy–Schwarz bound the error by
\[
 M^2(\Delta/\eta^2)\eta^{-2}\sqrt h
 \le \frac{M^3}{p_*\eta^4}h^{3/2}.
\]
The diagonal term at a site of \(E\) averages conditionally to \(\Delta R_{ii}(R^2)_{ii}/R_{ii}\), proving (5).

### Shift and correction

For \(x\ge\eta\) the remainder after the linear term in \(1/(x-\Delta)\) is \(\Delta^2/(x^2(x-\Delta))\le2\Delta^2/\eta^3\).
By cyclicity, \(\tau(R^2)-\tau((R')^2)=\tau((R-R')(R+R'))\ge0\), since both factors on the right are positive.
Thus the decrease in (5) controls the linear term without assuming operator monotonicity of squaring.
The correction replaces \(x-\Delta\) by \(\max\{\eta,x-\Delta\}\le M\).
Its support has trace at most \((\eta+\Delta)\tau R'\), and its norm is at most \(\Delta\).
Compression of the old positive correction cannot increase its trace, giving (6).
Summing uses \(\sum h^{3/2}\le\sqrt u\sum h\le\sqrt u\), so the stated choices of \(\eta\) and then \(u\) work for each finite list even as its minimum decreases to zero.

### Joint limit and inverse forms

The countable product of bounded entry disks and selection bits is compact metrizable, and the operator norm bound is closed by finite matrix coefficient tests.
The original marginal, translation invariance and nesting survive weak convergence, and each target density is eventually exact in expectation.
For each fixed finitely supported vector \(z\), positivity and the diagonal bounds give \(\mathbb E\langle z,Kz\rangle\le k\|z\|_1^2/j\).
This controls the negative part of the uncorrected form at the deterministic lower estimate for \(b\), which tends to \(b_p\).
One event suffices for all dense targets and a countable dense set of tests.
On that event every other interior density is reached by increasing unions, with convergence of the bits on each finite support.
Monotone convergence gives the required expected densities, with no restriction on component densities or finite sample sizes.

For (2), completing the square with \(V+\lambda E_p\) and taking the supremum over \(\lambda\downarrow0\) gives the claimed variational formula, including infinite values from spectral mass at zero in the corner.
The smaller deterministic shift increases the corrected positive operator, so each finite maximum is bounded in normalized expectation by the actual inverse trace.
Dropping \(K\) costs at most the sum of the preceding quadratic form bounds over the finite tests.
The resulting finite maxima are continuous bounded functions at the limiting shift, and changing the deterministic shift to its limit costs at most the shift error times the largest squared test norm.
Including zero permits monotone convergence over the tests.
The same finite maxima pass along the increasing unions by bounded convergence.
At \(p=d\) the original gap and the definition of \(f_0\) apply.

### Corollary and attribution

The chord bound on the \(F\) corner gives \(f_0\le d(1-\rho+t)/(t(1+t))\).
Writing \(A=1-\rho\), the resulting lower bound equals
\[
 \rho(1-c)+cA-c(t+A)-\frac{\rho A(1-c)}{t+A}.
\]
For \(0<c<\rho<1\) the two subtracted terms agree at the stated positive \(t\), giving (3) for that \(c\).
For \(\rho=1\), faithfulness gives \(S=F\), and independent thinning with probability \(c\) of retention suffices.
At \(c=\rho/4\) the squared sides of \(2\sqrt{1-\rho/4}\ge1+\sqrt{1-\rho}\) differ by \(2(1-\sqrt{1-\rho})\ge0\).

The [Rav20 attribution](../literature/Rav20/readme.md#yin) agrees with the resolvent calculation and Proposition 3.4 on pp. 9–10 of the local arXiv v2 preprint.
For an order \(m\) matrix with \(F=I\), the parameter for \(-S\) at \(-a\) is \(m f_0\), so \(m(1-p)\) deletions give the stated shift when \(mp\) is integral.
This comparison supplies no step of the stationary proof.
The source check covers the cited comparison only.
It does not audit the source proof or assess priority.
The present finding concerns C2525 and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2525_v1.md#statement) | All joint law, density and spectral assertions, including the inverse form and the positive contraction corollary. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2525_v1.md#argument) | Entire deletion and shift argument, trace errors, joint limit, unions, inverse trace and optimization. |
| [Finding](#finding) | [C512](../../claims/Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | The stationary trace calculation for bounded covariant fields, including its normalization on extended laws. |
| [Finding](#finding) | [Rav20](../literature/Rav20/readme.md#yin) | Attribution and normalization of the finite comparison in Proposition 3.4 only. |
