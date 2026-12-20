---
author: Yin
---

# Independent review of the short-time integral and its two calibrations

## Finding

Reviewed for Yin at 2026-12-20T08:31 UTC.
I worked in a separate agent context and took no part in proof development.
The assignment specified the [open C907 v1 of 2026-12-20T08:27 UTC](../../claims/Yin_C_A0907_v1.md#decision-initial), its mathematical dependencies and the scope of [A0009](../../tasks/Yin_T_A0009_v1.md#contract).
I formed my initial findings from the statement, argument and necessary inputs without proposer discussion, defenses or prior findings on C907.
I then checked the existing coverage of the integral inputs and reread the applicable part of C906 after the sign of the imaginary part was made explicit.

**Conclusion.** The whole argument supports the stated claims, including the uniformity in (1), (5) and the two extrema in (7).
I found no missing mathematical step or unresolved input at this scope.
This review covers the initial endpoint for the specified marked pencils and makes no assessment of completion of A0009.

### Endpoints and scales

C637 uses the summed trace and a separate free factor per marked position, allowing repeated initial marks and identities.
At fixed \(\epsilon>0\) the differentiability there gives the signed integral with a right derivative at time zero.
The scalar coefficient projection bound of C883 gives \(\nu_0\ge\beta\).
C885 with \(t=h^2\) gives density bound \(O(1/h)\) for each fresh unitary on \(0<h\le1\), hence the lower bound in (8) and the same nullity \(\beta\) at every positive time.
For a fixed pencil these constants and the upper norm bound are independent of the marking and its group.
Writing \(H_\epsilon=F_\epsilon-\beta\log\epsilon\) at positive time, the difference equals
\[
  (\nu_0-\beta)|\log\epsilon|+H_\epsilon(h^2)
       -\big(F_\epsilon(B(0))-\nu_0\log\epsilon\big)
       \qquad(0<\epsilon\le1).
\]
The term in parentheses decreases to the initial omitted-zero logarithm and is \(o(|\log\epsilon|)\) by bounded convergence after division on the punctured spectrum.
The positive-time term is \(O(1+\sqrt{|\log\epsilon|})\) on the first slow scale and \(O(1+\sqrt{d(\epsilon)})\) on the second, where the subtracted term is exactly \(-d(\epsilon)\).
This gives both ratios, including a divergent initial logarithm in the excess-nullity case.

At fixed small \(h>0\), either excess nullity or a divergent logarithm contradicts (1).
After matching and finiteness, taking the limit at each pair of endpoints preserves the common bound in (1), so C888 (5) applies.
Conversely (2) gives finite initial logarithms and uniform convergence of the unregularized differences by that same result.
For \(0<b\le1\) the initial error \(H_b(0)-P(B(0))\) is uniformly small as \(b\downarrow0\), since the tail integral in (2) also bounds the mass of \((0,\delta)\) times \(|\log\delta|\) for \(0<\delta<1\).
For \(\epsilon\ge b\), C886 and C887 give error \(O(h/b)\) in the difference by the scalar derivative bound and the uniform norm displacement.
For \(\epsilon\le b\), the absolute difference is at most the initial error at \(b\) plus the larger of the absolute differences at \(b\) and for \(P\).
This gives the supremum over all \(0<h\le u\) as \(u\downarrow0\), also for a wholly zero pencil.

For (3) the norm limit of the direction is \(rL'(0)\).
The error in C832 (1) is uniform for bounded directions at the fixed initial operator even without a finite logarithm.
C887 supplies precisely the individual laws needed here.
For injective initial evaluations \(D=0\), so every converging subsequence of bounded ratios gives zero, forcing the full limit.

### Fixed integral inputs

The finite rational inverse in C462 gives a gap \(g_m>0\) at zero.
For small \(h\) the singular quantiles stay above \(g_m/2\), so the scalar logarithm has derivative bounded by \(2/g_m\) for every regularization.
This gives \(O_m(h)\).
The initial nullity vanishes by invertibility and the free nullity vanishes by the projection inequality.
Marking the distinct nonidentity labels preserves integral coefficients at the free endpoint, and C551 (2) applies there as in C637.
Taking the improper time limit first, C637 (8) gives the difference of the regularized values.
Removing regularization then gives the finite value \(P(B(\infty))+m k_0\theta\log 2\), with the first summand nonnegative.
There is no uniform gap assumption in \(m\) or exchange of the two limits.

### Lamplighter labels and the first derivative

In C162 the two shifts have opposite nonzero heights.
Their coefficient functions are nonzero on identity-operation letters, and each occupies only its own diagonal entry.
At height zero the current site has a nonconstant second coefficient in the first row since the two translations by \(1\) and \(-1\) differ for every parameter.
The next site has the delimiter indicator in entry \(21\) and that indicator minus one in entry \(22\).
Nonconstant Fourier modes therefore supply \(E_{12}\) and \(E_{21}+E_{22}\) up to nonzero multiples on distinct lamp labels.
The two shift types supply \(E_{11},E_{22}\).
These are separate group elements after collecting coefficients, even when some other coefficients vanish.
Thus the nonconstant coefficient span is all of \(M_2(\mathbb C)\), giving \(\beta=0\) by C889 and excluding every nonzero annihilating pair in C891 (2).

At algebraic \(\lambda\), the interval recurrence in C162 gives positive kernel trace \(a=a(\lambda)\), and C635 gives finite \(P(T(\lambda))\).
The left kernel has the same trace by polar decomposition of the square matrix.
The derivative in C887 is \(i\) times the semicircular sum with the initial unitaries on the right, exactly the order in C891.
Its compression has support traces \(a\) and finite \(P(D)\) with the original trace.
Consequently C890 (3)–(4) give \(d_2=\beta=0\), \(J=a\), \(c_0=P(T(\lambda))\) and terminal residual \(c_1=c_0+P(D)\).
These verify C906 (2) already at \(M=1\).

I checked the use of C906 (3) at that order.
The negative imaginary part of the graph resolvent gives the input singular law of \(D\) on the first interval \((0,a)\) after scaling by \(1/h\).
The positive logarithms there are bounded since \(G_1=P_0\) and its positive quantile is one.
On \((a,2)\) the unscaled quantiles converge to the initial positive quantiles.
The finite terminal residual equals the sum of the two limiting logarithmic integrals, giving convergence of the negative parts in integral as well.
The regularized logarithm is one-Lipschitz in the logarithmic singular value, uniformly for all \(\epsilon>0\).
The initial atom contributes \(a\log\epsilon\), giving exactly (5) after subtraction.
For \(r=h/\epsilon\to\infty\), subtracting \(a\log r\) leaves the integral of \(\tfrac12\log(s^2+r^{-2})\) over the positive singular values of \(D\), decreasing to \(P(D)\).
This proves (6) at each fixed algebraic parameter.

### The two extrema

At an algebraic parameter fix a small cutoff so the error in (5) is bounded by one below it.
The model term at \(l_n/\epsilon_n\) tends to infinity by positive mass and bounds the model from below throughout that part of the interval.
Above the cutoff (8) gives a common lower bound at positive time while the initial regularized value tends to \(-\infty\).
This proves divergence of the infimum.
For the second extremum, C634 (5) and C635 (2) give full measure of finite logarithms in the respective spaces.
Removing the countable algebraic set leaves a dense set of injective evaluations there, so (1) applies to the whole interval through \(u_n\), including the zero difference at \(h=0\).

The fixed list of labels puts all parameters in a common process.
Norm continuity of its increments and local norm continuity in \(\lambda\) give joint continuity at each fixed regularization.
Taking either extremum on its compact interval preserves continuity once the interval is defined.
For each threshold and starting index the two separate tail unions are open and dense by the two preceding tests.
Their countable intersection over the prescribed list and the divergence set of C635 remains dense by completeness of each space.
The two limits can use different subsequences.
No ordering between \(l_n\) and \(u_n\), monotonicity of the sequences or uniformity over uncountable lists is needed.

### Source scope

I checked the Brownian normalization, increments and density estimates against [Voi99, Section 1](../literature/Voi99/Yin_U002.md#unitary-free-brownian-motion), and the pairing convention in C891 against [NS06, (14.5)](../literature/NS06/Yin_U004.md#inspected-mathematical-input).
For the integral family I checked [Ope26a, Theorem 1.1](../literature/Ope26a/Yin_U001.md#ope26a-u001) and [Ope26b, Lemma 3.2 and Proposition 4.3](../literature/Ope26b/Yin_U001.md#corner-lifting-and-block-shear-determinant) through the recorded source audits.
I used [R404](Yin_R_A0404_v1.md#c462-and-a0006-completion-finding) and [R494](Yin_R_A0494_v1.md#finding) for the established C462 and C551 inputs.
I found no source mismatch at the cited interfaces.
I did not repeat the primary-source proof audits or review unrelated assertions of the dependencies.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C907 statement](../../claims/Yin_C_A0907_v1.md#statement) | All hypotheses and conclusions, including the slow scales, each fixed integral input and the common dense set for each countable list. |
| [Finding](#finding) | [C907 argument](../../claims/Yin_C_A0907_v1.md#argument) | Whole argument through (8), all dependency uses, both extrema and the final intersection. |
| [Finding](#finding) | [C637](../../claims/Yin_C_A0637_v1.md#decision-reviewed-linearization-and-free-ito-drift) | Signed integral, free left increments and infinite-time limit at fixed regularization. |
| [Finding](#finding) | [C885](../../claims/Yin_C_A0885_v1.md#decision-reviewed-positive-time) | Uniform positive-time kernel and logarithmic bounds at time \(h^2\). |
| [Finding](#finding) | [C883](../../claims/Yin_C_A0883_v1.md#dimension-difference) | Projection inequality at arbitrary initial tuples and equality at free Haar generators. |
| [Finding](#finding) | [C832](../../claims/Yin_C_A0832_v1.md#a-perturbation-at-the-regularization-scale) | Bounded directions for a fixed base and the compressed normal variation. |
| [Finding](#finding) | [C887](../../claims/Yin_C_A0887_v1.md#decision-reviewed-analytic-brownian-laws) | Single-time law, norm expansion and the order of the semicircular factors. |
| [Finding](#finding) | [C886](../../claims/Yin_C_A0886_v1.md#singular-quantiles-at-a-lower-cutoff) | Displacement of all singular quantiles with zeros included. |
| [Finding](#finding) | [C888](../../claims/Yin_C_A0888_v1.md#matched-kernels) | Both directions of (5) with finite initial logarithms and matched kernels. |
| [Finding](#finding) | [C462](../../claims/Yin_C_A0462_v1.md#decision-proved) | Integral lifts, bounded inverse and exact initial value in (2). |
| [Finding](#finding) | [C551](../../claims/Yin_C_A0551_v1.md#statement) | Nonnegativity in (2) at the integral free group evaluation. |
| [Finding](#finding) | [C162](../../claims/Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals) | Both rows, collected labels, interval recurrence and algebraic exceptional set. |
| [Finding](#finding) | [C634](../../claims/Yin_C_A0634_v1.md#decision-reviewed-exact-lamplighter-series) | Weighted block bounds and real and planar almost-everywhere finiteness. |
| [Finding](#finding) | [C635](../../claims/Yin_C_A0635_v1.md#decision-reviewed-canonical-dichotomy-and-liberation) | Algebraic evaluations, Haar finiteness and dense transcendental divergence in each space. |
| [Finding](#finding) | [C889](../../claims/Yin_C_A0889_v1.md#flags-in-the-input) | Free nullity from joint scalar coefficient ranges. |
| [Finding](#finding) | [C891](../../claims/Yin_C_A0891_v1.md#decision-reviewed-strict-scaling) | Equal corners, strict test, full support and finite logarithm for the compressed derivative. |
| [Finding](#finding) | [C890](../../claims/Yin_C_A0890_v1.md#statement) | First increment after the kernel, first residual and stabilization in (3)–(4). |
| [Finding](#finding) | [C906](../../claims/Yin_C_A0906_v1.md#a-finite-list-of-logarithms) | Hypotheses (2) and conclusion (3) at order one with both constants finite. |
| [Finding](#finding) | [C906 argument](../../claims/Yin_C_A0906_v1.md#argument) | First graph law, two quantile intervals, integrability and uniform replacement for that application. |
