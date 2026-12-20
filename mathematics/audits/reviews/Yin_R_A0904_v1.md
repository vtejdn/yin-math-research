---
author: Yin
---
# Second moment of the Brown probability and the three integrals in C946

## Finding

At 2026-12-20T12:50 UTC I completed the initial independent review for Yin of the [open C946 v1 revision](../../claims/Yin_C_A0946_v1.md#decision-initial) registered at 2026-12-20T12:46 UTC.
I worked in a separate agent context and took no part in developing the proof.
I read the statement, argument, applicable rules and mathematical inputs, using the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I received no proposer discussion, defense or earlier review of C946.
After forming my findings I checked [R902](Yin_R_A0902_v1.md#finding) and [R903](Yin_R_A0903_v1.md#finding) for the unchanged inputs from C944 and C945.

**Mathematical assessment.**
The argument establishes (1)–(3) with the stated constants and equality cases.
The plane and scale identities require only \(T\in L^2(M)\) in the finite tracial setting.
The cutoff second moment formulas use boundedness.
This review concerns the classical comparison in C946 and makes no Task completion assessment.

### Logarithms and nonnegative integrals

The determinant formula includes the whole kernel and gives an integrable logarithm of each marginal for almost every \(z\), since the positive part is controlled locally by \(\|zI-T\|_2^2\).
At those points neither marginal charges zero.
C944 gives a measurable coupling and the same first moment for the segment.
Its identity (3) applied to \(\log^+(\delta/u)\) gives \(\int_0^\delta\log(\delta/u)\,du=\delta\), controlling the negative part at \(\delta=1\).
Thus the subtraction of the two logarithmic averages is legitimate almost everywhere, including when a translate has singular spectrum accumulating at zero.

For \(0<x<y\), the primitive \(t\log t-t\) gives the displayed segment gap.
In the integral of \(2(y-x)b_s/s^2\), the last two terms each integrate to \(-(y-x)\).
In the inverse formula the difference of the simple fractions integrates to \(\log(y/x)\), and each subtracted double pole with its numerator integrates to one.
This verifies (5), with a zero gap for equal positive endpoints.
The mixed integral of the two scalar inverses is the trace of their product by the rectangle formula and bounded spectral approximation.
Hence the average gap is both \(2(V_T-U_T)\) and \(\pi W_T\).
Integrating the nonnegative \(b_s\) first over the coupling and area divided by \(\pi\) gives \(L(s)\) by C945 (5).

For fixed \(u>0\) the segment mean of \((t+u)^{-2}\) equals the product of the two inverses even on the diagonal.
Its integral with area divided by \(\pi\) is \(1/u\) by C944 (3).
The exceptional spectral mass in the estimate for large \(|z|\) has area integral at most \(4\pi\tau(T^*T)\) by integrating the disks \(|z|<2|T|\) in the scalar spectral law.
On this mass the two tests are bounded by \(s\) and \(u^{-2}\), respectively.
On the remaining spectrum their tails are eventually zero and bounded by \(16|z|^{-4}\), respectively.
Thus one can expand the squared norm at each fixed \(u\) under the area integral.
The identical marginal terms and twice the mixed term give \(N_u-1\) after multiplication by \(u/(2\pi)\).
Tonelli applies to the nonnegative square before this expansion, avoiding subtraction of divergent scale integrals.

### The two logarithmic tails and the radial test

Scaling the translate by \(R\) multiplies the segment variable by \(R^2\).
The additive logarithm cancels against the reference at \(T=0\), leaving the factor \(1/(\pi\epsilon^2)\).
On the projection \(|T|\le d/\epsilon\) every unit vector has translated norm between \(r-d\) and \(r+d\).
Each strictly exterior spectral subspace has zero intersection with this projection, so its trace is bounded by the discarded trace by projection onto the complement and polar decomposition.
The upper tail can first be cut at a finite endpoint.
This proves (7), including the empty lower tail when \(d\ge r\).

For \(X=(b-r)/\epsilon\), integration of (7), including the boundary term \(A^2\Pr(|X|>A)\), gives
\[
  \mathbb E[X^2 1_{\{|X|>A\}}]
       \le 2\tau\big(|T|^2 1_{(A,\infty)}(|T|)\big).
\]
The right side tends to zero independently of \(r,\epsilon\).
When \(r\le2\) and \(b>4\), one has \(X>2/\epsilon\) and \(b^2\le4\epsilon^2 X^2\).
For a segment value \(u\), the discarded logarithm is bounded by
\((x1_{\{x>16\}}+y1_{\{y>16\}})/16\).
These estimates give \(o(\epsilon^2)\) uniformly on the fixed disk, sufficient after the area scaling.

For the negative test, \(\int_0^{16}|f(v)|\,dv=16\), so C944 (1) with \(0\le\chi\le1\) gives absolute integrability for both inputs \(\epsilon T\) and zero.
The bound at zero also follows from (4) and the bounded contribution away from zero.
For the spectral logarithm in each potential, the negative part is at most \(\log^-(v)\) and the positive part in trace is bounded by \(\tau H+16\) on this interval.
Consequently \(|f(v)|(1+|\log v|)\) suffices up to a constant on the support of \(\Delta\chi\).
Fubini is valid there and the centering term integrates to zero against \(\Delta\chi\).
The half logarithm and the normalized Laplacian give \(1/(4\pi\epsilon^2)\) in (8).

### Expansion on the annulus

For \(0<x<16\), \(xg'(x)=\int_0^x f(v)\,dv=x(\log(x/16)-1)\).
For \(x\ge16\), \(g(x)=-16\log x\), and at zero the logarithmic product is integrable.
These facts and Taylor expansion near \(b=r\) give the asserted uniform bound on \(k_r\) and its diagonal value \(2r^2g''(r^2)\).
In particular the remainder in the scalar formula is bounded by a constant times \((b-r)^2\).

Let \(Y_\epsilon=(\sqrt H-rI)/\epsilon\) and \(a=r^2\).
The inverse factor used to prove (9) tends to \((2r)^{-1}I\) in measure by (7) and the scalar inverse difference, with norm bounded by \(1/r\).
The other factor tends to \(-J_z\) in measure since \(T^*T\in L^1\).
Multiplication in measure yields \(Y_\epsilon^2\to J_z^2/(4r^2)\) in measure.
The quantile comparison in C944 applies to these positive variables, giving convergence of bounded continuous tests of their laws.
On \(|X|\le A\), \(k_r(r+\epsilon X)\) tends uniformly to \(k_r(r)\) for fixed \(r,A\).
On its complement the preceding tail estimate controls the error after multiplication by \(X^2\).
Thus the trace remainder divided by \(\epsilon^2\) after the linear term in \(H-aI\) tends to \(g''(a)\tau(J_z^2)/2\).
The uniform second moment bound and \(\|J_z\|_2\le2r\|T\|_2\) give the domination in (9) without a fourth moment.

Angular integration kills the linear term in \(J_z\) and the two pure squares in \(J_z^2\), leaving \(2a\tau(T^*T)\) from the mixed terms.
The resulting multiplier \(g'(a)+ag''(a)=\log(a/16)\) agrees with the logarithmic kernel up to a constant throughout the support of \(\Delta\chi\).
Its integral against \(\Delta\chi\) is \(4\pi\chi(0)=4\pi\), proving (6).

### Brown term and bounded cutoffs

The negative logarithmic kernel has uniformly bounded area integral under translation on compact sets, and the positive part is controlled by the Brown logarithmic moment there.
The scalar circle formula therefore gives the stated nonnegative angular mean for almost every radius.
Monotone convergence applies after angular averaging and separately to \(W_T\).
The factor \(4\) from \(2/\pi\) times the angular integral gives \(4\int_0^b r\log(b/r)\,dr=b^2\), including zero by continuity.
Both limiting masses are finite by (6), and their sum is \(\tau(T^*T)\).
Zero total excess forces \(L(s)=0\) for almost every \(s>0\), so C945 at one such scale gives normality.
Conversely normality gives diagonal coupling.

For bounded \(T\), the common disk of radius \(\|T\|+\sqrt{s}\) contains the supports of the probabilities and of the integrated counting function up to \(s\).
The Laplacian of the squared radius there cancels the factor four in C944 (4), yielding \(\int_0^s F(v)\,dv/v\) after the weak Brown limit.
The kernel trace vanishes almost everywhere, so dominated convergence on this disk gives \(F(v)\to0\) and \(0\le L(v)/v\le F(v)\) at the lower endpoint.
Integration of \(L'(v)/v\) consequently contributes \(L(s)/s+\int_0^s L(v)\,dv/v^2\).
The constant value of \(L\) on the high range makes \(L(s)/s\) precisely the missing tail in (2), including \(s=a^2>0\).
For scalar \(T\) this applies at every positive threshold.
Equality in the first lower bound requires \(L(s)=0\), and C945 gives exactly the asserted criterion.

### Source assessment

I checked [HS07, (2.15) and Theorem 2.7](../../literature/pdf/HS07--author.pdf#page=7) on pp. 7–8 against the finite tracial convention of U002.
The second moment supplies the required positive logarithmic moment, and reversing the translate leaves its modulus unchanged.
I checked the finite trace and multiplication statements in [FK86, Sections 1.2 and 1.4–1.5](../../literature/pdf/FK86.pdf#page=4), pp. 271–272, against U001.
I accept these inputs at statement and applicability depth without auditing their full source proofs.
[HS07, Theorem 2.19, (2.50)](../../literature/pdf/HS07--author.pdf#page=19) gives the comparison at \(p=2\) and serves only as a comparison here.
C858 (1) and [C860](../../claims/Yin_C_A0860_v1.md#two-tests-on-the-regularized-inverse) (5) use shifted moduli and match the half squared difference and the scalar area normalization, respectively.
I found no unresolved input or attribution issue at the inspected scope.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C946 statement](../../claims/Yin_C_A0946_v1.md#statement) | All of (1)–(3), fixed parameter finiteness, nonnegativity and both normality criteria under the stated hypotheses. |
| [Finding](#finding) | [C946 argument](../../claims/Yin_C_A0946_v1.md#argument) | Whole argument including (4)–(9), the area and scale integrations, angular means and bounded cutoff endpoints. |
| [Finding](#finding) | [C944](../../claims/Yin_C_A0944_v1.md#decision-reviewed-circle-probability) | Affiliated couplings, (1)–(4), quantile convergence, bounded support and Brown limit. |
| [Finding](#finding) | [C945](../../claims/Yin_C_A0945_v1.md#decision-reviewed-threshold-rigidity) | Linear gap (5), rigidity, continuity of the count and constancy of the excess on the high range. |
| [Finding](#finding) | [C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Tracial dimensions of spectral tails on projection cuts. |
| [Finding](#finding) | [C852](../../claims/Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) | Circular means and normalized Laplacian of the logarithm. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#affiliated-brown-probability) | Brown logarithmic potential and positive logarithmic moment. |
| [Finding](#finding) | [FK86 U001](../literature/FK86/Yin_U001.md#measure-topology-interface) | Continuity of affiliated products in measure. |
| [Finding](#finding) | [HS07 Theorem 2.19](../../literature/pdf/HS07--author.pdf#page=19) | Comparison with the moment inequality. |
| [Finding](#finding) | [C858](../../claims/Yin_C_A0858_v1.md#a-point-test-for-normality) | Comparison with the pointwise squared norm in (1). |
| [Finding](#finding) | [C860](../../claims/Yin_C_A0860_v1.md#consequences-at-all-matrix-levels) | Comparison with the bounded scalar test (5). |
