---
author: Yin
---

# The planar average test for a single shift at an inverse pole

<a id="statement"></a>
## An exact boundary for radial growth

Let \(G:[0,\infty)\to[0,\infty)\) be continuous, nondecreasing and unbounded.
For \(u>0\) write \(g(u)=1+G(1/u)\).
The following condition is necessary and sufficient for the universal perturbation assertion below.
\[
       \sup_{0<h<1}\frac{\int_0^h u\,g(u)\,du}{h^2g(h)}<\infty .       \tag{1}
\]
For powers \(G(t)=t^\gamma,\ \gamma>0\), this gives exactly \(\gamma<2\).
All positive powers of \(\log^+t\) pass, taking zero at \(t=0\).

Use the [single input and matching convention](Yin_C_F0480_v1.md#statement).
Thus \(P_n\) have eigenvalue probabilities \(\lambda_n\) converging weakly almost surely to the Brown probability \(\nu\) of a nonconstant scalar nested expression \(p\).
Take \(a\in\mathbb C\), \(0<h_n\le1,\ h_n\to0\) almost surely.
Use any mode among almost sure convergence, convergence in probability and convergence in absolute mean of order \(r\) for any \(0<r<\infty\).

**Universal assertion.**
The following are equivalent, in the same mode, with finite targets.

* The original laws pass the distance test
\[
   \int g(\max(h_n,|z-a|))\,d\lambda_n(z)
                          \longrightarrow\int g(|z-a|)\,d\nu(z).       \tag{2}
\]
* There is a measurable complex shift \(|t_n|\le h_n\), possibly chosen from the matrices, such that \(P_n+(t_n-a)I\) is invertible at every size and the eigenvalue probabilities of its inverse converge on every continuous real test of growth \(O(1+G(|y|))\) to the Brown law of \((p-a)^{-1}\).
  Use a common event on the class in the almost sure mode.

Necessity of (1) for this equivalence already holds on [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off) and (D-trunc), under any coupling.
When (1) fails the counterexample satisfies (2) in every mode for deterministic radii, yet the inverse radial integrals diverge almost surely uniformly over the allowed shifts.
One may use Drazin inversion with value zero on a generalized zero eigenspace in the divergence statement.
The pole is outside a fixed disk containing the entire free spectrum.
The normalized diagonal entries can be centered with vanishing average of each fixed positive absolute moment.

<a id="strong"></a>
## Failure at every speed

Suppose further that \(\int_0^1u g(u)\,du=\infty\).
Some arrays have **zero diagonals**, strict uppers identically distributed at each size in each color, a deterministic bound tending to zero on their normalized magnitudes, and a constant \(r_0>0\) with
\[
     \lim_{n\to\infty}\inf_{|t|\le r_0}
           \frac1n\sum_{z\in\operatorname{spec}P_n}
                     G\bigl(|z+t-a|^{-1}\bigr)=+\infty
                                         \quad\text{almost surely}.  \tag{3}
\]
Count multiplicities and take value \(G(0)\) at a zero denominator.
The example also admits a variant with a joint density, uniformly vanishing raw diagonals and exact unshifted evaluation almost surely at every size.
Both have the pole outside the free spectral disk.
For both, (2) holds in every mode at some deterministic radii decreasing to zero.
Conversely if \(\int_0^1u g(u)\,du<\infty\) and the limiting input probability gives zero mass to a neighborhood of the pole, there always exist some such radii and successful shifts giving all the stated modes.
This distinguishes existence at some speed from equivalence for a prescribed speed.
These results concern the [growth tests in F0012](../tasks/Yin_T_F0012_v4.md#axis-c-modes).

<a id="proof"></a>
## Characterization by the disk average

By the [affiliated inverse law](Yin_C_F0480_v1.md#proof), the free target is the image of the atomless \(\nu\) under the scalar inverse at the pole.
The finite laws have the corresponding image description by triangularization.
Exact shifts tending to zero give weak convergence almost surely, since the shifted inputs have the same weak limit and the pole is a null point.
Convergence on the test class is therefore equivalent to convergence of the means of \(g(|z+t_n-a|)\) on the original eigenvalues.
Indeed use the radial test itself for necessity, and for sufficiency use the [tail criterion](Yin_C_F0480_v1.md#tails) and a continuous radial cutoff on the output.
Every fixed truncation of the distance test or the shifted radial test has the required convergence by continuity through the pole after upper clipping.
The bounded tests converge in all the modes and on a common weak convergence event.

Suppose (1) holds.
Then \(g(u/2)\le C g(u)\) for all \(u>0\) by integrating up to \(u/2\) in (1) for \(u<1\), and boundedness away from zero distance for the other \(u\).
Thus (2) is necessary by \(|z+t_n-a|\le2\max(h_n,|z-a|)\) and the same tail criterion.
For sufficiency put \(h=h_n\).
Average over \(|t|<h\) with normalized area.
For every eigenvalue at distance at most \(2h\) from \(a\),
\[
     \mathbb E_t g(|z+t-a|)\le 2 h^{-2}\int_0^{3h} u g(u)\,du
                                      \le C' g(2h),
\]
using (1) and doubling, with an enlarged constant for \(3h\ge1\).
Avoid forbidden shifts and select a shift for which the sum over these eigenvalues is at most twice this bound times their count.
A countable dense search works as in the [simultaneous selection](Yin_C_F0480_v1.md#shift).
The resulting contribution divided by \(n\) tends to zero in the desired mode by (2), since the fraction concerned tends to zero almost surely and is bounded by one.
Indeed the clipped test on these indices is at least \(g(2h)\), so first subtract a fixed upper truncation and then let that truncation increase.
Beyond distance \(2h\), doubling gives pointwise domination by a constant times the original clipped test.
This proves sufficiency.
For powers and log powers the assertions follow by substituting \(u=hv\) in (1), using the finiteness of \(\int_0^1v|\log v|^\alpha\,dv\) for each \(\alpha>0\).

If only planar integrability holds, consider a pole with an open disk of zero limiting mass.
Take fixed \(h=1/k\) small enough that the closed disk of radius \(2h\) about \(a\) is contained in the open disk.
The last expectation bound still holds with a finite constant depending on \(k\).
Use a fixed closed disk of positive radius strictly inside that open disk, containing the disks of radius \(2/k\) for all sufficiently large \(k\).
The fraction of eigenvalues in the fixed closed disk tends to zero almost surely for each such \(k\), and in all positive finite moments.
Use [deterministic stages](Yin_C_F0480_v1.md#slow) so the fraction times this bound tends to zero in all those modes for \(k=k(n)\to\infty\).
Increase the bound to include \(g(1/k)\) for the rest of that fixed disk.
Select a shift as above, so the entire contribution there vanishes.
Outside the fixed disk the test is bounded uniformly for all sufficiently large \(k\), so the tail criterion proves the converse in the assertion about speeds.
Under just (2)'s finite target condition, without planar integrability, the deterministic stage argument for (2) alone still works by boundedness at each fixed clip and monotone convergence of the clipped targets.

<a id="failure"></a>
## Concentration near a pole at prescribed radii

Suppose (1) fails.
There are \(H_k\downarrow0\), \(H_k<1\), and continuous nonnegative radial functions \(f_k\) on the plane, supported in \(0<|z|<H_k\), such that
\[
   f_k(z)\le g(|z|)\quad(z\ne0),\qquad
        \frac1{4\pi H_k^2}\int f_k(z)\,d^2z\ge k^4 g(H_k).
\]
Indeed the ratio in (1) becomes arbitrarily large near zero, and continuous cutoffs away from both endpoints exhaust the integral.
For \(u\) uniform on the disk of radius \(2H_k\), the mean of \(f_k(u+t)\) has this same lower bound for all \(|t|\le H_k\).
By uniform continuity on compact sets we can replace this uniform law by an equally weighted list \(u_{kl}\) of finitely many points of that disk while retaining half the lower bound simultaneously.
Partition into small cells and approximate their weights by rational numbers with a common denominator.

Use two colors, \(P_n=(W_1+iW_2)/\sqrt2\) and \(a=100+100i\).
The free input has norm at most \(2\sqrt2\), so the inverse target is bounded.
At stage \(k\ge2\) put \(\theta_k=(k g(H_k))^{-1}\).
Assign \(\lfloor n\theta_k/L_k\rfloor\) separate sites to each listed point, with \(L_k\) the length including repetitions.
On such a site take the diagonal entries to be the real and imaginary parts of \(\sqrt2(a+u_{kl})\) multiplied by two independent fair signs respectively.
Use zero diagonals elsewhere.
At every strict upper entry meeting any assigned site use a signed magnitude \(e^{n/2}/\sqrt n\) with probability \(e^{-n}\), zero otherwise.
On all other strict uppers use fair signs times \(1/\sqrt n\).
Make all upper triangle entries independent across sites and colors and use Hermitian reflection.
The strict upper second absolute moments are \(1/n\), and exceptional pairs have fraction \(O(\theta_k)\).
Thus (L-off) holds as the stage tends to infinity, and the bounded normalized diagonals on this same vanishing site fraction give (D-trunc) and the claimed moments.
The [affine weak limit](Yin_C_F0455_v1.md#statement) gives the required convergence to the Brown probability of \((s_1+i s_2)/\sqrt2\).

At a fixed stage, outside probabilities summable over sizes, all exceptional strict uppers are zero and at least one eighth of the sites for **each** listed point have both signs positive.
The estimates are \(2n^2 e^{-n}\) and \(L_k e^{-c\lfloor n\theta_k/L_k\rfloor}\), by independence and the elementary exponential bound for sums of independent Bernoulli variables.
Each such site supplies an eigenvalue \(a+u_{kl}\).
Hence for large enough \(n\) at that stage, uniformly for \(|t|\le H_k\), the mean of \(f_k(z+t-a)\) over all eigenvalues is at least
\[
                  \frac{\theta_k}{32}\, k^4g(H_k)=k^3/32 .
\]
As \(f_k(0)=0\), even replacing every undefined inverse by zero in the list loses at most one in passing from this lower bound to the mean of \(G\).

For (2), on the event of zero exceptional edges the entire assigned block contributes at most \(\theta_k g(H_k)=1/k\).
On its complement in the site set both Hermitian compressions have norm at most 20 outside probability \(Ce^{-c'n}\) with numerical \(c'>0\).
Indeed for each real unit vector the quadratic form is a signed sum with sum of squared coefficients at most \(2/n\).
The product bound obtained from \(\cosh x\le e^{x^2/2}\) gives probability at most \(2e^{-25n}\) of absolute value greater than ten.
A \(1/4\)-net of size at most \(9^n\) exists by disjoint balls and volume comparison.
The form error from changing the vector to a net point is at most half the norm, proving the estimate.
Thus the corresponding eigenvalues of \(P_n\) are in \(|z|\le30\).
Choose one bounded continuous function agreeing with \(g(|z-a|)\) there, also agreeing on the free spectrum, by clipping the distance below at one.
On the good events the difference between its empirical mean and the clipped mean is \(O(1/k)\) by the bound on the assigned block.

Choose deterministic stage starts increasing to infinity so failure probabilities at each stage sum over its sizes to at most \(2^{-k}\), also after multiplying by \((1+g(H_k))^k\).
This is possible by the fixed stage bounds, taking the starts large enough also for the rounding estimates.
Use \(h_n=H_k\) on that stage.
Initial sizes can use ordinary independent signs with zero diagonal.
Summability, the uniform clip bound and weak convergence prove (2) almost surely and in all positive finite moments.
The lower bound proves divergence almost surely under every coupling, including for shifts chosen after observing the matrix.

<a id="stars"></a>
## Isolated stars give an obstruction at all radii

Now suppose the planar integral is infinite and take
\[
        P_n=(W_1+e^{i\pi/4}W_2)/\sqrt2,\qquad
                       a=\sqrt{(100+100i)/2}
\]
using the square root with positive real part.
Again \(|a|>2\sqrt2\).
For a star with zero diagonals and \(b\) leaves of each color, each edge carrying just its own color, write \(S_j\) for the sum of the squared real weights of color \(j\).
On this component \(P_n\) has eigenvalue
\[
                            z=\sqrt{(S_1+iS_2)/2}
\]
when \(S_1,S_2>0\), as is seen by squaring the center to leaf row against its transpose.

At stage \(k\), fix an integer \(b\ge 120k^2\).
Take independent strict upper entries in both colors, zero except with probability \(b/(100 n)\).
On occurrence take a fair sign times the square root of an independent uniform variable on \([80/b,120/b]\).
Use real reflection and zero diagonals.
The second absolute moments are \(1/n\), and strict uppers are bounded by \(1/k\).
Conditional on the unweighted colored support, each isolated such star has independent squared edge magnitudes with the displayed uniform law.
Each \(S_j\) has a continuous strictly positive density in \((80,120)\), by convolving interval densities, since every interior sum is obtained with all terms strictly interior.
The pair has independent coordinates.
The inverse transformation is \(z\mapsto(\operatorname{Re}(2z^2),\operatorname{Im}(2z^2))\) with Jacobian \(16|z|^2\).
Consequently the conditional law of the indicated eigenvalue dominates \(c_k\,d^2z\) on \(|z-a|\le 3r_0\) for some \(c_k>0\), with \(r_0>0\) fixed independently of \(k\) by keeping the inverse image in \((90,110)^2\) and the chosen branch.

The number of these isolated stars is at least \(d_k n\), \(d_k>0\), outside events of probability at most \(C_k e^{-c'_k n}\) for all sufficiently large sizes at the fixed stage.
Use the [component count argument](Yin_C_F0464_v1.md#count) on the support indicators.
Indeed each injection of the \(2b+1\) vertices needs \(2b\) specified edges of probability \(b/(100n)\) and \(O_b(n)\) zeros with joint probability bounded below.
The number of labellings of a component is bounded by \((2b+1)!\).
This gives an expected count at least \(2d_k n\) for small enough \(d_k\).
A changed indicator affects at most two components in either configuration.
The conditional expectation differences are therefore bounded by two, with sum of conditional variance bounds \(O_k(n)\) by comparison with the absent edge.
The exponential estimate there gives the stated probability.

Take a continuous nonnegative function \(F_k\) on the plane supported in \(0<|z|<r_0\), bounded above by \(G(1/|z|)\) there, with
\[
                       c_k d_k\int F_k\,d^2z>4k .
\]
This is possible by the divergent integral.
For each \(|t|\le r_0\), conditional on any good support, sum \(F_k(z+t-a)\) over the selected eigenvalue of each isolated star.
The conditional mean exceeds \(4kn\).
The summands are independent given this support and bounded by a stage constant.
The exponential estimate for bounded independent sums gives a lower bound \(3kn\) outside conditional probability \(C'_k e^{-c''_k n}\).
For instance center the summands and use \(e^v\le1+v+2v^2\) for \(|v|\le1\) at a sufficiently small fixed negative parameter, depending on \(k\).
A finite net of shifts with oscillation at most \(k\) per summand exists by uniform continuity of \(F_k\).
Taking the union over it and extending to all shifts gives a lower bound \(2kn\) with the same form of probability estimate.

Use deterministic stage starts large enough for all requirements, with the failure probabilities summing to at most \(2^{-k}\) over sizes of each stage.
The affine weak limit applies and the lower bound proves (3) since all summands are nonnegative and \(F_k(0)=0\).
For the density variant use the [continuous perturbation](Yin_C_F0464_v1.md#smoothing) by independent bounded entries and rescale to preserve the strict upper variances.
At each fixed size, the closed bounded support of the original matrices is compact.
The empirical mean of \(F_k(z+t-a)\) over **all** eigenvalues is continuous jointly in the matrices and \(t\) by continuity of polynomial roots as a multiset.
On the product of a compact enlargement with the shift disk this is uniform.
Take the noise amplitude sufficiently small, also at most \(1/n\), to lose at most \(k\) in that mean.
The new entries have a joint density and the determinant is a nontrivial polynomial by zero substitution, hence nonzero almost surely by one-variable root counting and Fubini.
All the stated bounds persist, including the limit (3).
The finite-target stage argument above gives the final assertion about (2).

## Current assessment

[Selected decision](#decision-average-reviewed)

## Assessment history

### Decision average-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:40 |
| status | open |
| reason | The mean on disks bounds the cost of a shift. Concentration at a chosen radius proves necessity, and isolated stars test whether any radius sequence works. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Disk average test](#statement) | Universal equivalence of clipping and a scalar shift, including prescribed radii and failure with centered entries. |
| argument | [Averaging](#proof) | Radial reduction, doubling, power boundary, integral tests at some slow radii. |
| support | [All sufficiently small shifts](#strong) | Zero diagonals, joint density variant and converse outside the limiting support. |
| support | [Prescribed speeds](#failure) | Small exceptional fractions at many nearby points and all convergence modes. |
| support | [Obstruction for every speed](#stars) | Uniform lower bound for every sufficiently small shift using two continuous sums and many disjoint components. |
| dependency | [Single input and matching convention](Yin_C_F0480_v1.md#statement) | Mode conventions and one-letter input class. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and two negligibility tests. |
| dependency | [Growth tests in F0012](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Continuous tests and rational functions. |
| dependency | [Affiliated inverse law](Yin_C_F0480_v1.md#proof) | Spectral formula for the inverse of an affiliated scalar letter. |
| dependency | [Tail criterion](Yin_C_F0480_v1.md#tails) | Upper truncation and tail comparison in all modes. |
| dependency | [Simultaneous selection](Yin_C_F0480_v1.md#shift) | Measurable choice of successful shifts by countable search. |
| dependency | [Deterministic stages](Yin_C_F0480_v1.md#slow) | Deterministic stages under almost sure weak convergence. |
| dependency | [Affine weak limit](Yin_C_F0455_v1.md#statement) | Input limits for the two specific complex affine forms. |
| dependency | [Component count argument](Yin_C_F0464_v1.md#count) | Concentration estimate for support components. |
| dependency | [Continuous perturbation](Yin_C_F0464_v1.md#smoothing) | Bounded density perturbation and variance rescaling. |

### Decision average-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:47 |
| status | proved |
| reason | Independent inspection confirms the average criterion and the two distinct failures, including the simultaneous lower bound over a full disk of shifts when the planar integral diverges. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Disk average test](#statement) | Universal equivalence of clipping and a scalar shift, including prescribed radii and failure with centered entries. |
| argument | [Averaging](#proof) | Radial reduction, doubling, power boundary, integral tests at some slow radii. |
| support | [All sufficiently small shifts](#strong) | Zero diagonals, joint density variant and converse outside the limiting support. |
| support | [Prescribed speeds](#failure) | Small exceptional fractions at many nearby points and all convergence modes. |
| support | [Obstruction for every speed](#stars) | Uniform lower bound for every sufficiently small shift using two continuous sums and many disjoint components. |
| dependency | [Single input and matching convention](Yin_C_F0480_v1.md#statement) | Mode conventions and one-letter input class. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and two negligibility tests. |
| dependency | [Growth tests in F0012](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Continuous tests and rational functions. |
| dependency | [Affiliated inverse law](Yin_C_F0480_v1.md#proof) | Spectral formula for the inverse of an affiliated scalar letter. |
| dependency | [Tail criterion](Yin_C_F0480_v1.md#tails) | Upper truncation and tail comparison in all modes. |
| dependency | [Simultaneous selection](Yin_C_F0480_v1.md#shift) | Measurable choice of successful shifts by countable search. |
| dependency | [Deterministic stages](Yin_C_F0480_v1.md#slow) | Deterministic stages under almost sure weak convergence. |
| dependency | [Affine weak limit](Yin_C_F0455_v1.md#statement) | Input limits for the two specific complex affine forms. |
| dependency | [Component count argument](Yin_C_F0464_v1.md#count) | Concentration estimate for support components. |
| dependency | [Continuous perturbation](Yin_C_F0464_v1.md#smoothing) | Bounded density perturbation and variance rescaling. |
| review | [Independent review](../audits/reviews/Yin_R_F0485_v1.md#finding) | All modes, prescribed radii versus existence of radii, the exceptional block, the two-color stars, density perturbation and the affine inputs. |
