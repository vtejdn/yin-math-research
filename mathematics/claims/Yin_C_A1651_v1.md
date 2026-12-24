---
author: Yin
---
# Optimizing stationary Bernoulli comparisons by the logarithms of compressions

For an invariant determinantal process one can prescribe separate product probabilities on different types of sites.
A sufficient test uses the logarithm on each union of types.
With a stationary background, the corresponding tests range over its covariant diagonal projections.
The largest violation equals the least total positive shortfall in logarithmic probabilities over the weighted comparisons of C1640.
The duality holds for the weighted construction and does not assume that it exhausts all invariant couplings.

I developed this argument for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For a finite set it gives a proof of [Chen's product comparison, Theorem 1.1](../audits/literature/Che26b/readme.md#unaudited-discovery-overview) by varying a diagonal matrix.
The optimization uses a trace of a squared logarithm.

## Statement

### Exact deficit for the weighted construction

Use the stationary setting of [C1640](Yin_C_A1640_v1.md#statement) with \(n\) types over a countable group, expected summed trace \(\mathrm t\) and a positive contraction \(K\) given in the background.
Throughout, diagonal parameters and diagonal projections are covariant and given in that same background.
Use \(\ell_E(K)=\mathrm t_E\log(EKE|_E)\) with the restricted trace, counting zero in this logarithm.
In particular \(\ell_0(K)=0\), and \(\ell(K)\) denotes the value at the identity.
Take bounded real diagonal \(z\le0\) and put
\[
    b_K(W)=\operatorname{diag}\log(W^{1/2}KW^{1/2})-\log W
\]
for each bounded positive diagonal \(W\) with bounded inverse.
The diagonal of the logarithm is taken by spectral integration and may be \(-\infty\).
Then
\[
 \boxed{\quad
   \inf_W\mathrm t\big((z-b_K(W))_+\big)
       =\sup_{E\text{ diagonal projection}}\{\mathrm t(Ez)-\ell_E(K)\}.
       \quad}                                                       \tag{1}
\]
Both sides may be infinite.
The infimum is unchanged by requiring \(W\ge I\).

### Couplings

For any diagonal \(0\le p\le1\) assume
\[
                \mathrm t(E\log p)\le\ell_E(K)                       \tag{2}
\]
for every diagonal projection \(E\), integrating the logarithm only on \(E\) and allowing \(-\infty\) on both sides.
Then there is a jointly stationary coupling with
\[
                      Y\subseteq X\quad\text{almost surely},
\]
where given the background, \(X\) has determinantal kernel \(K\) and \(Y\) has independent bits with probabilities \(p\).
For \(p=e^z\) with \(z\) bounded, even without (2) one can bound the expected number of root bits of \(Y\) missing in \(X\) by the right side of (1).

In particular for a deterministic group kernel and target constant on each of the \(n\) types, it suffices to check (2) for the \(2^n\) unions of types.
For a finite set with trivial group this tests every principal determinant against the corresponding product of probabilities.
These finite tests are necessary and sufficient for an ordinary monotone coupling on any countable set, without asserting invariance in the countable conclusion.
Complementation gives the reverse comparison.

## Argument

### Necessity for the logarithmic optimization

For \(B=W^{1/2}KW^{1/2}\) and any diagonal \(E\),
\[
             \mathrm t(E b_K(W))\le\ell_E(B)-\mathrm t(E\log W)
                                          =\ell_E(K).                \tag{3}
\]
For the inequality, compression of the logarithm is bounded above by the logarithm of the compression.
This follows by integrating the inverse inequalities at positive shifts, since the inverse quadratic form of the compression uses fewer competitors.
First add a strictly positive scalar to \(B\), then take decreasing limits.
The equality follows by [bounded multiplicativity in the corner](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation), as \(W\) commutes with \(E\).
Thus the left side of (1) is at least the right side.
If \(\ell(K)=-\infty\), taking \(E=I\) proves equality.

### Varying all diagonal parameters

First suppose \(K\ge\eta I\) for \(\eta>0\), and denote the supremum in (1) by \(d\).
For a bounded real diagonal \(y\ge0\) put \(W=e^y\) and
\[
           F(y)=\tfrac12\mathrm t\big((\log B)^2-y^2\big)
                                                -\mathrm t(zy).
\]
We claim
\[
           F(y)\ge -d\|y\|,\qquad
           \partial_v F(y)=\mathrm t\big(v(b_K(e^y)-z)\big)           \tag{4}
\]
for bounded real diagonal directions \(v\), using the formula for \(F\) also off the nonnegative cone.

Indeed for each \(s\ge0\) put \(E_s=\mathbf1_{(s,\infty)}(y)\).
The high spectral counts of \(E_s B E_s\) on \(E_s\) do not exceed those of \(B\), by intersecting the high space with the complementary low space of \(B\).
Integrating above \(e^s\) gives
\[
 \begin{split}
       \mathrm t((\log B-s)_+)
       &\ge\ell_{E_s}(B)-s\mathrm t(E_s)\\
       &\ge \mathrm t(E_s(y-s+z))-d .
 \end{split}
\]
The second inequality uses the equality of (3) and the definition of \(d\).
Integrate from zero to \(\|y\|\).
On the left the integral is at most \(\tfrac12\mathrm t((\log B)^2)\).
On the right the terms involving \(E_s\) integrate to \(\tfrac12\mathrm t(y^2)+\mathrm t(yz)\), proving the lower bound.
For the derivative, \(B'=(vB+Bv)/2\).
Inside the trace, differentiating the scalar function \((\log t)^2/2\) gives the pairing with \((\log B)B^{-1}\).
This holds for polynomials by cyclicity and passes to this function by approximating its derivative uniformly on the compact positive spectral interval of a short segment and integrating the approximants.
The derivative along that segment converges uniformly, giving the second formula of (4).

Fix \(\delta>0\) and evolve a diagonal \(y\) by
\[
    y(0)=0,\qquad
    y'(s)=\min\left(1,\frac{(z-b_K(e^{y(s)}))_+}{\delta}\right) .
\]
This has a norm differentiable solution for all positive times.
Indeed the right side is Lipschitz on norm bounded diagonal sets.
The logarithm has this property here by the integral of the shifted inverse differences, since the argument has a uniform positive lower bound on each such set.
The remaining operations are bounded linear maps or Lipschitz on bounded sets of the commutative diagonal algebra.
Successive substitution in the integral equation is contractive on sufficiently short intervals in the uniform norm and preserves a ball of radius one about the initial value on each interval of length at most one.
The bound \(0\le y(s)\le sI\) permits continuation on every compact interval.
Equation (4) holds along this curve by the same trace differentiation.
For each scalar \(u\ge0\), \(u\min(1,u/\delta)\ge u-\delta\), so
\[
       \frac{d}{ds}F(y(s))\le
             -\mathrm t\big((z-b_K(e^{y(s)}))_+\big)+n\delta .
\]
Integrating through time \(l>0\) and using (4) bounds the average shortfall by \(d+n\delta+F(0)/l\).
Let \(l\) tend to infinity and \(\delta\) to zero to get the reverse bound in (1), even for \(W\ge I\).

For general \(K\) of finite logarithm use \(K_\eta=(1-\eta)K+\eta I\), \(0<\eta<1\).
Its deficit supremum is at most the one for \(K\) by monotonicity of the logarithm.
For every \(W\), \(b_{K_\eta}(W)\ge b_K(W)\) by the same monotonicity, and the trace of the difference is
\[
                  \ell(K_\eta)-\ell(K)\longrightarrow0
\]
by multiplicativity and decreasing convergence.
All terms under this trace are integrable since the unweighted logarithm is finite and \(W,W^{-1}\) are bounded.
This gives (1) by an error estimate independent of \(W\).

### Producing the comparison

For bounded \(z=\log p\), use [C1640](Yin_C_A1640_v1.md#statement) for each weight to put a conditional product law of probabilities \(\exp(b_K(W))\) below \(X\).
The entries of \(b_K(W)\) are nonpositive since \(B\le W\).
Join this product law with the desired one using the same independent uniforms for the two threshold rules.
This is a stationary joining over the intermediate product sample by [the conditional joining construction in C1640](Yin_C_A1640_v1.md#general-kernels-and-simultaneous-sampling).
The expected number of root violations is at most
\[
             \mathrm t((e^z-e^{b_K(W)})_+)
                           \le\mathrm t((z-b_K(W))_+).
\]
Pass to a minimizing sequence and a limit of the joint laws.
As in C1640 one can take a common weak \(L^2\) subsequential limit of conditional cylinder probabilities over the fixed background.
Testing against indicators preserves positivity, the marginal laws, consistency and covariance, and testing against one preserves the violation bound in the limit.
This proves the quantitative conclusion, with no restriction in the infinite deficit case.
Under (2) zero root violations imply inclusion everywhere almost surely by stationarity and countability.

For arbitrary \(p\) satisfying (2) use \(K_\eta\) and \(p_\eta=\max(p,\eta)\).
These also satisfy (2).
Indeed for a test \(E\) split \(E=E_1+E_2\) according as \(p\ge\eta\) or \(p<\eta\).
On \(E_1\) use the original bound and \(K_\eta\ge K\).
Eliminating that corner leaves a Schur complement on \(E_2\) bounded below by \(\eta E_2\), by minimizing the quadratic form over the first coordinate.
Its logarithm contributes at least \(\mathrm t(E_2)\log\eta\), since the trace logarithm adds in this factorization by [the triangular formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) and multiplicativity.
This also covers empty corners by omitting them.
Now let \(\eta\downarrow0\).
The same conditional limit works since the marginal pattern probabilities converge by the finite formulas and bounded convergence.
This proves the coupling for all \(p\).

With trivial background the covariant diagonal projections are exactly the unions of types.
For a finite set use the trivial group with one type per site.
The necessity of the principal determinant tests is just the comparison of inclusion probabilities.
On a countable set use them first on every finite restriction, taking the marginal kernels by compression.
Couple the two restrictions there and extend by the two conditional laws on the other sites.
Compactness of countable products, or successive subsequences of all joint cylinder probabilities along an exhaustion, gives a monotone coupling on the full set.
Finite pattern probabilities give the complement law as in [C1631](Yin_C_A1631_v1.md#finite-probabilities), completing the proof.

## Current assessment

[Selected decision](#decision-reviewed-log-deficits)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:20 |
| status | open |
| reason | The exact duality, the flow and the limiting conditional couplings await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Logarithmic deficit duality on stationary diagonal projections, product domination in an invariant coupling and the ordinary countable criterion. |
| argument | [Argument](#argument) | Compression inequalities, a flow for the squared logarithm, uniform passage to finite logarithm and comparison by regularization. |
| dependency | [C1640](Yin_C_A1640_v1.md#decision-reviewed-invariant-product-comparison) | Weighted product parameters and stationary conditional joinings. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite inclusion probabilities and complementary law. |
| dependency | [FK52 U1](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity in corners with the full logarithm. |
| dependency | [HS07 U1](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Trace logarithm of the two triangular shears in the Schur factorization. |

### Decision reviewed-log-deficits

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:24 |
| status | proved |
| reason | I accept the proof after independent inspection of the corner estimates, the flow, singular regularization, conditional limits and the proof of the ordinary criterion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Logarithmic deficit duality on stationary diagonal projections, product domination in an invariant coupling and the ordinary countable criterion. |
| argument | [Argument](#argument) | Compression inequalities, a flow for the squared logarithm, uniform passage to finite logarithm and comparison by regularization. |
| dependency | [C1640](Yin_C_A1640_v1.md#decision-reviewed-invariant-product-comparison) | Weighted product parameters and stationary conditional joinings. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite inclusion probabilities and complementary law. |
| dependency | [FK52 U1](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity in corners with the full logarithm. |
| dependency | [HS07 U1](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Trace logarithm of the two triangular shears in the Schur factorization. |
| review | [R1611](../audits/reviews/Yin_R_A1611_v1.md#finding) | Independent inspection of both directions of the duality and all coupling statements, including the finite set comparison and its attribution. |
