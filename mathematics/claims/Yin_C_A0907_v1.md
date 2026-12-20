---
author: Yin
---

# The short-time integral and two calibrations at the initial endpoint

We study the initial part of the signed integral in [S35](../strategies/Yin_S_A0035.md#route).
For an integral family with large finite losses the short-time cost tends to zero at each fixed input.
For a fixed transcendental lamplighter evaluation the cost can oscillate between two very different regimes on every prescribed countable list of time scales.

## Statement

### A uniform test at the initial time

Use the square affine pencil of [C637, (5)–(8)](Yin_C_A0637_v1.md#exact-partial-trace-free-itô-resolvent-drift-along-free-unitary-brownian-liberation) on marked group unitaries, with a faithful group trace summed on matrix diagonals.
Use left free unitary Brownian multiplication for each marked position separately.
Let \(B(t)\) be the matrix at time \(t\), \(\nu_0=\nu(B(0))\), and \(\beta\) the free Haar nullity.
Put
\[
        \Delta_\epsilon(h)
          =\int_0^{h^2}\Psi_\epsilon'(t)\,dt
          = F_\epsilon(B(h^2))-F_\epsilon(B(0)).
\]
Here \(F_\epsilon\) is the regularized logarithm with kernel included, and \(P\) denotes the omitted-zero logarithm.
Fix the pencil and take any nonempty collection of initial markings \(v\), possibly in different groups.
The following are equivalent.
\[
 \begin{split}
 &\lim_{u\downarrow0}\sup_{v,\ 0<h\le u,\ 0<\epsilon\le1}
                                    |\Delta_\epsilon(h)|=0,          \tag{1}\\
 &\nu_0=\beta\ \text{at every marking},\qquad
   \lim_{\delta\downarrow0}\sup_v
            \int_{(0,\delta)}|\log s|\,d\mu_{B(0)}(s)=0.              \tag{2}
 \end{split}
\]
The singular law \(\mu_{B(0)}\) uses the summed trace.

For one fixed marking the following also hold.

* If \(h,\epsilon\to0\) with \(h/\epsilon\to r\in[0,\infty)\), then
  \[
                 \Delta_\epsilon(h)\to
                   \tfrac12\mathrm t\log(I+r^2 D^*D),               \tag{3}
  \]
  where \(D=Q L'(0)P_0\), \(P_0,Q\) are the right and left kernel projections of \(B(0)\), and \(L(h)\) is the [analytic realization of the marginal at time \(h^2\)](Yin_C_A0887_v1.md#statement).
* If \(\nu_0>\beta\), then at \(h=\exp(-\sqrt{|\log\epsilon|})\) the ratio \(\Delta_\epsilon(h)/|\log\epsilon|\) tends to \(\nu_0-\beta\).
* If \(\nu_0=\beta\) and \(P(B(0))=-\infty\), put \(d(\epsilon)=\beta\log\epsilon-F_\epsilon(B(0))\).
  Then \(d(\epsilon)\to\infty\) and at \(h=\exp(-\sqrt{d(\epsilon)})\) one has \(\Delta_\epsilon(h)/d(\epsilon)\to1\).

### Fixed integral inputs

Write each \(A_m\) of [C462, (2)](Yin_C_A0462_v1.md#statement) as an affine pencil by marking each distinct nonidentity group label in its support separately.
With the parameters of C462,
\[
   \sup_{0<\epsilon\le1}|\Delta_{\epsilon,m}(h)|=O_m(h),\qquad
   \lim_{\epsilon\downarrow0}
         \int_0^\infty\Psi_{\epsilon,m}'(t)\,dt
                                \ge m k_0\theta\log 2 .             \tag{4}
\]
The first assertion makes no uniformity claim as \(m\) increases.

### A lamplighter pencil

Use the two-by-two pencil \(T(\lambda)\) of [C162](Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals) with **all** its nonidentity group labels marked as in (4), keeping the list fixed for the polynomial family and allowing zero coefficients.
Let \(a(\lambda)=\nu(T(\lambda))\).
The free nullity is zero for every \(\lambda\).
At each algebraic parameter \(a(\lambda)>0\) and
\[
  \Delta_{\epsilon,\lambda}(h)
     =\tfrac12\mathrm t\log\big(I+(h/\epsilon)^2 D^* D\big)+o(1),
                      \qquad h\downarrow0,                         \tag{5}
\]
uniformly over \(\epsilon>0\), where \(D\) uses that parameter.
In particular for \(h\to0,\ h/\epsilon\to\infty\),
\[
              \Delta_{\epsilon,\lambda}(h)
                 =a(\lambda)\log(h/\epsilon)+P(D)+o(1),
                          \qquad P(D)>-\infty.                     \tag{6}
\]

On any of \(\mathbb R,\mathbb T,\mathbb C\), prescribe any countable list of triples of sequences
\[
      0<\epsilon_n\to0,\quad 0<l_n\to0,\quad 0<u_n\to0,\qquad
                            l_n/\epsilon_n\to\infty .
\]
There is a dense \(G_\delta\) set of transcendental \(\lambda\) on which \(T(\lambda)\) is injective, \(P(T(\lambda))=-\infty\), and for **each** triple
\[
 \begin{split}
       \limsup_n\ \inf_{l_n\le h\le1}\Delta_{\epsilon_n,\lambda}(h)
                                                              &=+\infty,\\
       \liminf_n\ \sup_{0\le h\le u_n}
                             |\Delta_{\epsilon_n,\lambda}(h)| &=0. \tag{7}
 \end{split}
\]
In particular one can use \(l_n=u_n=\epsilon_n^q\) for any prescribed countable list of \(0<q<1\).
At every transcendental parameter (3) gives limit zero for bounded \(h/\epsilon\).
At almost every parameter for the respective Lebesgue or Haar measure, (1) holds for the single input.
The oscillation in (7) concerns subsequences and does not contradict divergence of the integral up to any fixed positive time at the chosen parameters.

## Argument

### Matching the endpoint

The integral identity is the fundamental theorem of calculus applied to C637 at fixed \(\epsilon\).
The [positive-time estimates of C885](Yin_C_A0885_v1.md#brownian-and-angular-paths) give nullity \(\beta\) and a finite logarithm for every positive time.
In particular for \(0<h\le1\) and \(0<\epsilon\le1\),
\[
         -C(1+|\log h|)\le P(B(h^2))
               \le F_\epsilon(B(h^2))-\beta\log\epsilon\le C.         \tag{8}
\]
The last bound follows from the uniform operator norm on the initial and perturbed unitary tuples, after removing the atom at zero.
At the original tuple \(F_\epsilon(B(0))-\nu_0\log\epsilon\) decreases to \(P(B(0))\) by integration off zero.
Also \(F_\epsilon(B(0))/\log\epsilon\to\nu_0\) by bounded convergence after dividing the scalar integrand by \(\log\epsilon\).
The free rank bounds the initial rank by the projection test of [C883](Yin_C_A0883_v1.md#dimension-difference), so \(\nu_0\ge\beta\).
These facts and (8) prove both assertions about the slowly decreasing choices of \(h\).

For (3) use the [first scale formula of C832](Yin_C_A0832_v1.md#a-perturbation-at-the-regularization-scale).
By C887, \((L(h)-L(0))/\epsilon\to r L'(0)\) in norm in the analytic model.
The first scale error is uniform on norm bounded sets and gives (3).
All logarithms used for the finite differences depend only on the two individual laws.

Suppose (1) holds.
For fixed small \(h>0\) a marking with excess nullity or a divergent original logarithm would give \(\Delta_\epsilon(h)\to+\infty\), by the preceding bounds.
Thus each marking has matched nullity and finite initial logarithm.
Taking \(\epsilon\downarrow0\) in (1) yields uniform convergence of the omitted-zero logarithms to their initial values.
The [necessity in C888, (5)](Yin_C_A0888_v1.md#matched-kernels) gives (2).

Conversely assume (2).
Put \(H_\epsilon(t)=F_\epsilon(B(t))-\beta\log\epsilon\).
It is increasing in \(\epsilon\) and bounded below by \(P(B(t))\).
At zero the difference \(H_b(0)-P(B(0))\) tends uniformly to zero as \(b\downarrow0\).
Indeed the integrand \(\tfrac12\log(1+b^2/s^2)\) is bounded by \(|\log s|+\log 2\) near zero for \(b\le1\), and tends uniformly to zero away from it.
At every fixed \(b>0\), \(H_\epsilon(h^2)-H_\epsilon(0)\to0\) uniformly over all markings and \(\epsilon\ge b\), by the \(O(h)\) norm perturbation in the analytic model and the [singular quantile bound](Yin_C_A0886_v1.md#singular-quantiles-at-a-lower-cutoff).
For \(\epsilon\le b\), use \(P(B(t))\le H_\epsilon(t)\le H_b(t)\) at both times and the uniform convergence of \(P\) from C888.
First choosing \(b\) small and then \(h\) small proves (1).

### The integral family

Each \(A_m\) has bounded inverse and initial logarithm \(-m k_0\theta\log 2\) by C462.
The free nullity must therefore vanish as well.
At fixed \(m\) all singular quantiles stay bounded below by a common positive number for small \(h\), by their \(O_m(h)\) displacement from the initial ones.
The regularized scalar logarithm has derivative at most the reciprocal of that lower bound in the singular variable.
This proves the first assertion of (4).
The infinite-time signed integral at fixed \(\epsilon\) is the difference of the regularized endpoints by [C637](Yin_C_A0637_v1.md#decision-reviewed-linearization-and-free-ito-drift).
The free endpoint has finite nonnegative logarithm since the pencil is integral there, by [C551](Yin_C_A0551_v1.md#statement) as applied to the free group in C637.
Removing regularization at both injective endpoints gives the second assertion.

### Why the first derivative suffices on the lamp model

The nonidentity coefficient matrices of \(T(\lambda)\) span the full two-by-two scalar matrix space at every parameter.
To check this use the [two output rows of C162](Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals) before the common factor eight.

* The shift on the first input in the first row contributes a nonzero multiple of \(E_{11}\) on some label of one shift height, since the identity operation occurs among nondelimiters.
  The opposite shift on the second input in the second row similarly gives \(E_{22}\).
* For terms of shift height zero the first row has constant first entry, and its second entry in the lamps at the current site is nonconstant because the \(+1\) and \(-1\) operations both occur.
  A nonconstant Fourier term at this site therefore gives \(E_{12}\).
* The second row at shift height zero uses the delimiter indicator at the next site on the first input and that indicator minus one on the second input.
  Each nontrivial Fourier term there gives a nonzero multiple of \(E_{21}+E_{22}\).
  The pure lamp labels at the two sites are distinct.

Every nonzero scalar input subspace therefore has full joint coefficient range.
The [free nullity formula](Yin_C_A0889_v1.md#flags-in-the-input) gives \(\beta=0\).
At an algebraic parameter [C635](Yin_C_A0635_v1.md#canonical-trace-transcendental-divergence-versus-haar-finiteness) gives positive initial nullity and finite omitted-zero logarithm.
The right and left kernel projections have the same trace since the pencil is square.
There is no pair of nonzero scalar projections annihilating the coefficient space between them.
Thus the [strict scaling theorem of C891](Yin_C_A0891_v1.md#decision-reviewed-strict-scaling) applies to \(D\), up to the common factor \(i\) of modulus one in C887.
This gives full support between the kernels and finite \(P(D)\).
By [C890, (3)–(4)](Yin_C_A0890_v1.md#statement), \(d_2=0\), \(M=1\) suffices in [C906](Yin_C_A0906_v1.md#a-finite-list-of-logarithms), and its two constants are finite.
Formula (3) there gives (5).
Integration on the positive singular values of \(D\) and monotone convergence after subtracting their mass times \(\log(h/\epsilon)\) give (6).

### The two subsequences

At a fixed algebraic parameter the infimum in the first line of (7) tends to infinity.
For small \(h\), (5) has a uniform error bounded by one after fixing a sufficiently small upper time cutoff, and the model term is increasing with \(h/\epsilon_n\).
Its lower bound at \(l_n/\epsilon_n\) tends to infinity.
For \(h\) bounded away from zero use (8) and the diverging negative kernel contribution \(a(\lambda)\log\epsilon_n\) at the initial endpoint.

At transcendental parameters with finite logarithm, (2) holds for the single input by integrability off zero and injectivity from C162.
Thus the supremum in the second line tends to zero there.
Such parameters have full measure and are dense by [C634, (5)](Yin_C_A0634_v1.md#statement) and the circle conclusion of C635.
For any transcendental parameter the initial kernel vanishes, so (3) gives zero on every bounded ratio sequence by taking subsequences of the ratios.

For each fixed \(n\), the two extrema in (7) are continuous as functions of the parameter for all sufficiently large \(n\).
The intervals of \(h\) are compact.
The regularized logarithms are jointly continuous there by norm continuity of the Brownian input and of the pencil in \(\lambda\), followed by bounded continuous functional calculus at the fixed regularization.
For norm continuity of the process use the norm bound on short increments in C637 and unitarity.
For each integer \(b\ge1\) and \(N\ge1\) take the union over \(n\ge N\) with defined intervals of the open conditions that the first extremum exceed \(b\).
It contains the algebraic parameters, which are dense also on the circle by roots of unity.
The corresponding union for the second extremum below \(1/b\) contains the dense full-measure set just identified.
Intersect all these open dense sets over the thresholds, the starting indices and the prescribed triples, and also the dense \(G_\delta\) divergence set of C635.
The [same completeness argument as in C635](Yin_C_A0635_v1.md#baire-comeager-divergence-and-haar-disintegration-on-the-lamplighter-group) gives a dense \(G_\delta\) set and proves (7).

## Current assessment

[Selected decision](#decision-reviewed-short-time)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T08:27 |
| status | open |
| reason | Check the short-time test and the quantifiers in the integral and lamplighter calibrations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Square affine Brownian pencil, equivalence uniform in all regularizations, moving scales, the fixed integral losses and the two subsequences on a common dense set of transcendental parameters. |
| argument | [Argument](#argument) | Uniform comparison with the omitted-zero logarithm, bounded inverse at each integral input, four independent lamp coefficients, strict scaling at algebraic parameters and the open dense sets for the two extrema. |
| dependency | [C637](Yin_C_A0637_v1.md#decision-reviewed-linearization-and-free-ito-drift) | Exact integral, increments in norm and the free endpoint. |
| dependency | [C885](Yin_C_A0885_v1.md#decision-reviewed-positive-time) | Nullity at positive time and logarithmic lower bound. |
| dependency | [C883](Yin_C_A0883_v1.md#dimension-difference) | Free upper rank. |
| dependency | [C832](Yin_C_A0832_v1.md#a-perturbation-at-the-regularization-scale) | Uniform first-order difference for bounded directions. |
| dependency | [C887](Yin_C_A0887_v1.md#decision-reviewed-analytic-brownian-laws) | Analytic model and derivative of the individual laws. |
| dependency | [C886](Yin_C_A0886_v1.md#singular-quantiles-at-a-lower-cutoff) | Uniform displacement estimate. |
| dependency | [C888](Yin_C_A0888_v1.md#matched-kernels) | Equivalence for the unregularized limit with matching nullity. |
| dependency | [C462](Yin_C_A0462_v1.md#decision-proved) | Individual bounded inverses and exact negative logarithms. |
| dependency | [C551](Yin_C_A0551_v1.md#statement) | Integral free endpoint. |
| dependency | [C162](Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals) | Actual support and the zero set of the lamplighter pencil. |
| dependency | [C634](Yin_C_A0634_v1.md#decision-reviewed-exact-lamplighter-series) | Lebesgue-almost everywhere finiteness. |
| dependency | [C635](Yin_C_A0635_v1.md#decision-reviewed-canonical-dichotomy-and-liberation) | Algebraic kernels, finite logarithms there, Haar finiteness and the Baire divergence set. |
| dependency | [C889](Yin_C_A0889_v1.md#flags-in-the-input) | Free nullity by the scalar coefficient ranges. |
| dependency | [C891](Yin_C_A0891_v1.md#decision-reviewed-strict-scaling) | First derivative of full support and finite logarithm. |
| dependency | [C890](Yin_C_A0890_v1.md#statement) | Stabilization and constant of the first derivative. |
| dependency | [C906](Yin_C_A0906_v1.md#a-finite-list-of-logarithms) | Uniform first-order approximation (3) when the two logarithms are finite. |

### Decision reviewed-short-time

| Field | Value |
| --- | --- |
| date | 2026-12-20T08:32 |
| status | proved |
| reason | At matched kernels uniform convergence for all regularizations is equivalent to uniform integrability at the original spectrum. The actual lamp coefficients span the full matrix space, giving the first-order formula on a dense set and the two opposed subsequences by category. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Square affine Brownian pencil, equivalence uniform in all regularizations, moving scales, the fixed integral losses and the two subsequences on a common dense set of transcendental parameters. |
| argument | [Argument](#argument) | Uniform comparison with the omitted-zero logarithm, bounded inverse at each integral input, four independent lamp coefficients, strict scaling at algebraic parameters and the open dense sets for the two extrema. |
| dependency | [C637](Yin_C_A0637_v1.md#decision-reviewed-linearization-and-free-ito-drift) | Exact integral, increments in norm and the free endpoint. |
| dependency | [C885](Yin_C_A0885_v1.md#decision-reviewed-positive-time) | Nullity at positive time and logarithmic lower bound. |
| dependency | [C883](Yin_C_A0883_v1.md#dimension-difference) | Free upper rank. |
| dependency | [C832](Yin_C_A0832_v1.md#a-perturbation-at-the-regularization-scale) | Uniform first-order difference for bounded directions. |
| dependency | [C887](Yin_C_A0887_v1.md#decision-reviewed-analytic-brownian-laws) | Analytic model and derivative of the individual laws. |
| dependency | [C886](Yin_C_A0886_v1.md#singular-quantiles-at-a-lower-cutoff) | Uniform displacement estimate. |
| dependency | [C888](Yin_C_A0888_v1.md#matched-kernels) | Equivalence for the unregularized limit with matching nullity. |
| dependency | [C462](Yin_C_A0462_v1.md#decision-proved) | Individual bounded inverses and exact negative logarithms. |
| dependency | [C551](Yin_C_A0551_v1.md#statement) | Integral free endpoint. |
| dependency | [C162](Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals) | Actual support and the zero set of the lamplighter pencil. |
| dependency | [C634](Yin_C_A0634_v1.md#decision-reviewed-exact-lamplighter-series) | Lebesgue-almost everywhere finiteness. |
| dependency | [C635](Yin_C_A0635_v1.md#decision-reviewed-canonical-dichotomy-and-liberation) | Algebraic kernels, finite logarithms there, Haar finiteness and the Baire divergence set. |
| dependency | [C889](Yin_C_A0889_v1.md#flags-in-the-input) | Free nullity by the scalar coefficient ranges. |
| dependency | [C891](Yin_C_A0891_v1.md#decision-reviewed-strict-scaling) | First derivative of full support and finite logarithm. |
| dependency | [C890](Yin_C_A0890_v1.md#statement) | Stabilization and constant of the first derivative. |
| dependency | [C906](Yin_C_A0906_v1.md#a-finite-list-of-logarithms) | Uniform first-order approximation (3) when the two logarithms are finite. |
| review | [R864](../audits/reviews/Yin_R_A0864_v1.md#finding) | Independent verification of the full statement, both calibrations with their native group labels, terminal and first-order inputs, and the prescribed countable list of triples. |
