---
author: Yin
---
# Independent review of the two graph costs at varying and fixed weights

## Finding

At 2026-12-30T17:00 UTC an isolated agent for Yin reviewed the entire statement and argument of C2576 v1 independently of proof development.
The initial inputs were that proof, the relevant mathematical sections of C2144 v1 and the A0006 v2 contract.
No earlier findings, development discussion or author defenses were supplied or used.
The argument establishes (1)–(4) and the stated consequences in their respective domains.
There is a local cross-reference slip in the scalar test after the identification of \(V_\infty\).
Its upper bound is the one in (4), although the sentence says (1).

**Projection estimate.**
Since \(B_s B_s^*=Q_s\) is invertible, \(P_s\) is a projection of trace \(k\) even if \(A\) has a kernel.
Thus the integrand in (1) is \([P_s]_{t_s}^2\), measurable by coefficient continuity in \(s\) and countable summation.
It vanishes for \(L=0\) or at any \(s\) with \(t_s=0\).
For \(L>0\) the affine argument of the Chebyshev polynomial maps the stated spectral interval onto \([-1,1]\), while the denominator is at least \(e^{j\delta}/2\) since \(2\operatorname{arsinh}\delta\ge\delta\) on \([0,1]\).
The propagation bounds for \(F_u,F'_u,J_u\) after substitution are \(2(j-1)L,(4j-2)L,(2j-1)L\), respectively.
For the derivative the relative residual \(2R_j-R_j^2\) has norm at most \(8e^{-j\delta}\), also sufficient for the two single inverses.
Taking \(j=\lfloor r/(4L)\rfloor\) and using the trivial tail for \(j=0\) bounds the squared tail by \(64e^2 e^{-\delta r/(2L)}|U|_0^2\).
Integration gives (5) since \(2t/(\delta/(2L)-2t)\le (16/3)tL/\delta\) when \(tL\le\delta/16\).

For either choice of \(T\), the identity \(-F'_u=2F_u(I-F_u)\) gives \(-\tau F'_u=2|J_u|_0^2\) by polar decomposition, with zero contribution from the kernel.
Integrating yields \(\int |J_u|_0^2\,du\le k/2\), and squaring the positive contraction \(F_u(I-F_u)\) gives \(\int|F'_u|_0^2\,du\le 2k\).
At \(u\le s\) the factor in (5) is at most \(ae^{u-s}\).
The diagonal estimate follows first on finite coefficient sets, then by monotone convergence.
By Cauchy–Schwarz and Tonelli, the integral of the squared convolution is at most \(4\int_0^\infty |F'_u(T)|_0^2\,du\), since the exponential kernel has integral two.
The initial term contributes at most a constant times \(ak\), and (5) at \(u=s\) controls both off-diagonal blocks by the integral of \(|J_s|_0^2\).
All constants here are absolute.

**Optimizer and logarithm.**
For the injective square on a word-hyperbolic group, C2144 gives a boundedly invertible \(X_s^*X_s\) and normalization \(k\) at each admissible positive weight.
When the right side of (2) is finite, the last block of \(P_j\) makes \(Y=B_j^*Q^{-1}\) admissible for C2144 (13), which requires no lower bound on \(Y^*Y\).
Cyclicity converts its left side to \(\tau(D_jH^{-1})\).
Pairing \(H+H^{-1}\ge 2I\) with \(D_j\ge0\) and using the two sums equal to \(k\) gives
\[
        -[P_2]_t^2\le h_s(t)-p_s\le [P_1]_t^2 .
\]
The infinite right side of (2) poses no restriction.
This proves (3) for every measurable selection under (1) without requiring an optimizer norm bound uniform in the weight.
The indicated step weights satisfy the scale constraint throughout each interval, and C2144's two comparison inequalities before (14) give monotonicity of \(|X_s|_t^2\) there.
For a positive singular value \(x\) the scalar integral is \(\tfrac12\log(1+x^2)-\log x\).
By injectivity and finiteness of the trace, neither \(A^*A\) nor \(AA^*\) has a spectral atom at zero, so Tonelli gives the asserted formula even for an infinite integral.
At bounded order and coefficient sum the first trace term is uniformly bounded, and (3) transfers finiteness and uniform bounds in both directions.

**Fixed weight and distant support.**
The tangent inequality and the integral identity of C2144 apply with the same weight throughout.
For a finite convolution inverse the test \(Y=A^{-1}\) has \(Y^*Y=(AA^*)^{-1}\) and finite weighted norm.
Its lower estimate and the upper estimate from \(\tau\log H_s\le0\) squeeze \(V_\infty\) to \(-2\mathcal P(A)\).
The middle of (4) is therefore \(-V_s/2\).
Since \(|A|_t\le De^{tL}\), the scalar test gives
\[
       -V_s/2\le (k/2)\log(1+D^2e^{2tL}/k)
                  \le ktL+(k/2)\log(1+D^2/k).
\]
For the lower bound use \(d(x,y)=|xy^{-1}|\) as in C2144.
Left multiplication by a word of length at most \(r\) moves a point by at most \(r\) in this metric.
Distinct components have distance greater than \(2r\), and \(L-(2M-1)r\ge r\), including \(L=r=0\).
The column projection thus isolates the truncated product.
Restoring the tail costs at most \(2D\sqrt{k}e^{s-tr}\) since \(|X_s|_t\le\sqrt{k}e^s\), with the trace inequality valid also for countably many output labels.
Integrality gives \(M\le D\) and \(\tau(E)\ge D^{-2}\).
The two logarithmic tangents against \(E\) and \(I-E\) contribute at most \(9k+k\) in their linear terms by (6) and \(\tau(C_s)\le ke^{2s}\).
Their remaining terms sum to \(-k+2ks-2tr\tau(E)\), yielding (4) without commutation.
The bounds on \(\mathcal P(A)\) from the two operator norms then give the claimed equivalence at \(s=0\).

**Template and scope.**
The two coprime exponents realize a fixed two-generator template in \(\mathbb Z\) with length measured in the fixed generator \(z\).
Fourier transformation gives determinant one pointwise, and signed monomial row and column changes preserve the singular distribution, \(D=4\), \(M\le3\), and the separation \(m+1\) in one entry.
Hence (4) gives a lower bound \(\sqrt m/384-2m^{1/4}-9\) for the weighted tail, while the inverse norm bound of three gives the true tail at most \(9e^{-2m^{1/4}}\).
The weights are eventually admissible for this fixed metric.
The excluded uniform estimate concerns the integrals or an integrable majorant, since \(h_s(t)\le k\) pointwise.
The example has \(\mathcal P(A_m)=0\), and (3) supplies no general bound on the variable-weight integral.
Neither assertion settles the full lower-bound contract.

**Sources.**
The direct mathematical input is C2144 v1 at the interfaces checked above.
The polynomial and trace estimates are local calculations.
The attribution to BMM26 is consistent with the optimizer construction cited by C2144.
This review did not re-audit the underlying existence and geometric results, external sources or background searches.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2576 statement](../../claims/Yin_C_A2576_v1.md#statement) | All hypotheses, quantifiers, inequalities and consequences at varying and fixed weights. |
| [Finding](#finding) | [C2576 argument](../../claims/Yin_C_A2576_v1.md#argument) | Whole proof, including both tests, propagation, integration, the distant coefficient and translated template. |
| [Finding](#finding) | [C2144 statement](../../claims/Yin_C_A2144_v1.md#statement) | Metric, admissible weights, optimizer normalization, lower norm and fixed-weight integrability. |
| [Finding](#finding) | [C2144 logarithmic comparison](../../claims/Yin_C_A2144_v1.md#the-logarithm-left-after-the-change-of-rows) | Applicability of (13), tangent tests, monotonicity, integral identity and (14). |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted-zero convention, coefficient sum and limits of the conclusions for the original questions. |
