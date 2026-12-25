---
author: Yin
---

# Boundary exponents and the transition in the Brown annulus

## Finding

At 2026-12-25T02:29 UTC an isolated agent for Yin independently checked the full statement and argument of [C1837 v1](../../claims/Yin_C_A1837_v1.md#decision-initial) as submitted at 2026-12-25T02:28 UTC.
The reviewer had no part in developing the proof and read the proposal and its mathematical inputs without proposer discussion, defenses or prior findings on the submission.
The proof establishes (1)–(3) and both moment conclusions under the stated hypotheses.
There is no separate example in this version.

Before averaging, the negative quantile derivative in C1832 is a nonnegative semialgebraic function bounded uniformly in the torus variable by \(Cq^{-j}\).
At the lower end this follows by evaluating the negative derivative for the reciprocal quotient at \(q=1-p\).
In each rational chart the bounded Haar density can be included before forming the scaled subgraph, whose extra coordinate gives positive ambient dimension even for a trivial torus.
C1836 applies to these volumes and gives the proposed finite tests for the exponents.
The positive lower bound on the mean slope excludes both eventual vanishing and a positive leading power after removal of the scaling.
Finiteness of the endpoint excludes powers at most \(-1\) since the logarithmic degree is nonnegative.
There is no cancellation between the surviving charts.

In both orientations \(p'(q)=\sigma\), so \(d'=h\circ p\).
By the uniform quantile law in C1833, the mass within \(z\) of the endpoint is exactly the length of the initial interval \(d(q)\le z\).
For the trial inverse in the proof, \(\log(1/q)/\log(1/z)\to\beta\).
Consequently \(d(q)/z\to H\beta^{m+1}(cK)^{1/\beta}=c^{1/\beta}\), verifying the factor in \(K\).

For \(q=n_t w\), the absolute drift times \(s\) tends to \(c|w^{1/\beta}+\lambda|\) at either end.
The uniform moment and block estimates of C1832 allow the varying centered increments of C1831 in C1830, including changes of common sign and a degenerate Gaussian limit.
Beyond a fixed bounded range of \(w\), (5) absorbs the bounded displacement, so the majorant decays as \(w^{(1-l/2)/(2\beta)}\), integrable for the stated choice of \(l\).
On the bounded range the gain estimate stays bounded even at a zero of the drift.
For \(q>q_0\) the drift is eventually at least \(d(q_0)/2\).
C1831 (6) then gives integrated gain \(O(s^{-l/2})\) for arbitrarily large even \(l\), since every fixed power of the logarithmic factor is integrable.
The contribution after multiplication by \(t/n_t\) therefore tends to zero even if the opposite endpoint is infinite.

The substitution \(w=z^\beta\) and \(t/s\to1/c\) give the factor \(\beta/c\) in \(Q\).
C1831 (5) and (8) give the two shifted costs claimed, with the lower comparison using (8) at \(s+\sqrt s\).
Holding \(u_t,n_t\) fixed across the three thresholds gives
\[
 \frac{Q(1)-Q(1+\epsilon)}{\epsilon}
 \le \liminf_{t\to\infty}\frac{t^2}{n_t}F^0_{u_t}(s)
 \le \limsup_{t\to\infty}\frac{t^2}{n_t}F^0_{u_t}(s)
 \le \frac{Q(1-\epsilon)-Q(1)}{\epsilon}
 \qquad(s/t\to1,\ 0<\epsilon<1).
\]
The derivative kernel is bounded near \(z+\lambda=0\) and exponentially decreasing at infinity for positive variance, uniformly for \(c\) near one.
At zero variance it vanishes.
Thus both bounds converge to the integral in (2).
The relative comparison in C1833 preserves this limit since \(u_t\) is bounded and the exponential errors remain negligible after multiplication by \(t^2/n_t\).

At positive variance the series integrated against \(z^{\beta-1}\) gives \((2/V_*)\Gamma(\beta+2)(V_*/2)^{\beta+2}\sum_{j\ge1}j^{-\beta-1}\).
Multiplication by \(K\beta\) yields (3).
For finite slope, \(\beta=1\) and \(m=0\) give \(\pi^2 V_*^2/(12H)\), agreeing with the half-line constant in C1833.
The tail integral at order \(2+\beta\) converges precisely for \(m\beta>1\).
C1835 covers variance zero at the finite endpoint, which belongs to the support of the logarithmic radius by strict monotonicity and continuity.

The cited inputs suffice at the scopes below.
The recorded [real quantifier elimination theorem](../literature/Cos00/readme.md#ordered-real-field) allows the fixed parameters, and the [Brown probability uniqueness theorem](../literature/HS07/Yin_U002.md#hs07-u002) applies to the logarithmically integrable quotient used in C1833.
I found no missing source for the new deductions.
This review accepts the prerequisite results at their invoked scopes and does not re-audit all their antecedents or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1837_v1.md#statement) | Both finite endpoint choices, exponents, coefficients, all fixed displacements and the moment assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1837_v1.md#argument) | Full proof from the scaled subgraphs through inversion, dominated convergence, threshold comparisons, series and moments. |
| [Finding](#finding) | [C1836](../../claims/Yin_C_A1836_v1.md#decision-reviewed-volume-leading-term) | Eventual vanishing or a positive leading term and finite tests for both exponents on each chart. |
| [Finding](#finding) | [C1835](../../claims/Yin_C_A1835_v1.md#decision-reviewed-moment-test) | All positive logarithmic moments at a finite endpoint of zero variance. |
| [Finding](#finding) | [C1833](../../claims/Yin_C_A1833_v1.md#decision-reviewed-inverse-cube) | Uniform quantile law, derivative of the gain kernel, relative normalization and finite slope comparison. |
| [Finding](#finding) | [C1832](../../claims/Yin_C_A1832_v1.md#decision-reviewed-endpoint-slopes) | Semialgebraic derivative bound, positivity, reciprocal symmetry and moment and block estimates at finite endpoints. |
| [Finding](#finding) | [C1831](../../claims/Yin_C_A1831_v1.md#decision-reviewed-inverse-square) | Signed gains, large drift estimate, integrated spectral tail and shifted cost inequalities (5)–(8). |
| [Finding](#finding) | [C1830](../../claims/Yin_C_A1830_v1.md#decision-reviewed-interval-gain) | Moment upper bound and varying stationary block limit, including zero variance. |
