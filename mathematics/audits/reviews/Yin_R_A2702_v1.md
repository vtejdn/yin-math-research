---
author: Yin
---

# Independent review of the integrated logarithm for two analytic columns

## Finding

At 2026-12-31T09:47 UTC an isolated agent who had no part in developing the proof checked the full statement and argument of C2718 v1.
The agent read the fixed mathematics and the two cited calculations in C2560 v1 and C2715 v1 without prior findings, development discussion or author defenses.
Both estimates and the claimed sharp order in the first moment follow as stated.

After division by \(L>0\), Cauchy–Schwarz bounds the joint norm of the columns by \((1-|z|^2)^{-1/2}\).
The radicand has real part at least \(2-(\rho+\rho^{-1})/2>0\) for \(2-\sqrt3<\rho=|z|<2+\sqrt3\).
Thus the multiplier converges uniformly at the unit circle, and square summability gives the asserted \(L^2\) boundary convergence for the product and sum.
For fixed \(\delta>0\) the regularized logarithm is \(1/(2\delta)\)-Lipschitz in the vector, so its means converge without requiring pointwise boundary limits.
The positive part is bounded by \((\|h\|^2+\delta^2)/2\) on the boundary.
Differentiation of the Hilbert inner product gives the displayed mixed derivative, whose sign follows by Cauchy–Schwarz in any dimension.

For the smooth regularization, the second derivative of its circular mean in \(\log\rho\) is the mean of \(\rho^2\Delta u_\delta\), verifying the convexity used from C2560.
In the limit with outer radius one the weight of the boundary mean is at least \(\log(11/8)/\log(5/2)>0\) on the smaller annulus.
Integration there and nonnegativity of \(C_2-u_\delta\) give the claimed lower bound on some disk of the fixed finite cover after division by the cover size.
For its center \(c\) and \(x\in B(c,b)\), one has \(B(c,b)\subset B(x,2b)\subset B(c,3b)\).
The supermean inequality therefore bounds \(C_2-u_\delta(x)\) below by the integral on the selected disk divided by \(4\pi b^2\).
Exponentiating gives (3) uniformly even though the selected disk may depend on \(\delta\).

The radicand factors as \(-(z-(2-\sqrt3))(z-(2+\sqrt3))/(2z)\).
The circle at \(r=3/5\) encloses one simple zero and one simple pole, so a traversal preserves the branch.
A small loop about the inner zero joined to \(r\) by a path and its reverse changes the sign, leaving the single-valued columns unchanged.
The finitely many compact paths allow a common disk radius \(8a\) avoiding both singularities in the disk and the unit boundary, with one common bound \(D\) for either continuation of \(H\).
Testing against unit functionals gives the C2715 coefficient estimate \(\sqrt{D\varepsilon}(\sqrt8 a)^{-j}\) in norm from a bound \(\varepsilon\) on radius \(a\).
At radius \(2a\) the geometric sum costs less than \(4\), so a bounded number \(N\) of steps of arc length at most \(a\) retains at least the fraction \(2^{-N}\) of the exponential rate in (3).
On the original branch at radius \(r\), \(\Re\sqrt{2-(z+z^{-1})/2}\ge\sqrt{13/15}\).
Hence \(|F-F^{-1}|\ge 2\sinh\sqrt{13/15}\), and subtraction controls both columns with numerical constants.
Undoing the scaling yields \(0<L_r/L\le C_7 e^{-c_5 I_\delta}\), with strict positivity by the radial coefficient formula.
As \(\delta\) decreases to zero the negative parts increase to the desired integrand, including at zeros, proving (1).
Since this integrand is infinite wherever \(h=0\), the boundary zero set has measure zero.

For \(M=(|A|^2+|B|^2)^{1/2}\), normalization forces \(ML\ge1\).
The weights \(\|w_j\|^2\) form a probability law, so convexity of \(r^{2x}\) and the coefficient bound give \(ML_r\ge r^m\) for finite mean \(m\).
Thus \(\log(L/L_r)\le\log^+ L+\log^+ M+m|\log r|\), and removing the normalization costs at most \(\log^- L\le\log^+ M\).
This proves (2) also when one scalar vanishes, and an infinite mean makes its right side infinite.
In the polynomial example the shift leaves only nonnegative exponents, Parseval bounds \(\|q\|_2\) by \(\|F_0\|_2\), and the two Laurent contours in the above annulus give a uniformly exponentially small tail.
Consequently the integral is at least \(c n-O(1)\) with \(m=n\) and both other size parameters bounded.

Both internal locators supply the precise calculations used.
The remaining steps are direct estimates and elementary analytic facts, with no unresolved substantive source input identified.
This review covers only those calculations in the two earlier Claims and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2718 v1 statement](../../claims/Yin_C_A2718_v1.md#statement) | All hypotheses, both inequalities, boundary zeros and sharp growth. |
| [Finding](#finding) | [C2718 v1 argument](../../claims/Yin_C_A2718_v1.md#argument) | Entire proof including the Hilbert space bounds, continuation, uniform constants, limits and example. |
| [Finding](#finding) | [C2560 v1 circular means](../../claims/Yin_C_A2560_v1.md#negative-logarithms-on-real-intervals) | Convexity in log radius for the smooth subharmonic function. |
| [Finding](#finding) | [C2715 v1 disk estimate](../../claims/Yin_C_A2715_v1.md#recovering-the-two-coefficients) | Taylor coefficient interpolation and iteration over overlapping disks. |
