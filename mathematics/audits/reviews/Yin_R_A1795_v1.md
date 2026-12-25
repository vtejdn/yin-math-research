---
author: Yin
---

# Endpoint derivatives of the mean logarithmic quantile

## Finding

At 2026-12-25T02:12 UTC I found the full [C1832 v1 proposal through its initial decision](../../claims/Yin_C_A1832_v1.md#decision-initial) valid for Yin.
I reviewed it in an isolated agent context with no role in proof development.
I read the fixed statement and argument and the necessary mathematical inputs, then checked the existing coverage of those prerequisites.
I received no proposer discussion, defense or earlier review of this proposal.

### Volume and integration

The rearrangements work with open or closed cuts and also with isolated points, which add zero length.
The finite bound on the number of cuts applies again to each new semialgebraic family after elimination.
Nesting of fibers preserves all earlier downward closures.
Taking suprema of box volumes therefore gives the lower bound even for an unattained supremum.
Integrating the product sublevel bound over a last coordinate split at \(w\) gives the truncated exponential sum in (2), and the zero sublevel is null.
The bounded chart densities and finite cover give both bounds up to constants, including on the product with an interval.

For integrable \(F\), the estimate \(\Pr(F>1/t)/t\le\mathbb E[F\mathbf1_{\{F>1/t\}}]\to0\) gives \(w=o(t)\).
The one-variable power gain on \(w/t\) absorbs all the logarithms in (2), leaving a tail exponent strictly above one.
The same argument on \(w\) alone gives a positive exponent under almost sure finiteness.
For the subgraph of \(p^jH/C\), the lower estimate gives \(p^{-j}w(p)\le C'\mathbb E H\).
Any strictly positive or infinite limit on the left would contradict the assumed \(o(t)\) integral.
Semialgebraicity gives existence of that limit and then \(w=O(p^{j+\gamma})\).
Taking \(0<\epsilon<\gamma/(j+\gamma)\) in the upper estimate proves pointwise decay of the mean, even though the mean itself need not be semialgebraic.

### Resolvent and endpoint limits

The finitely generated subgroup of labels is free abelian, and the basis characters push Haar measure to the full torus by orthogonality.
The null exceptional fibers can be dropped simultaneously for all \(p\).
On every other fiber the singular square has spectral probability on \((0,\infty)\).
Implicit differentiation gives \(s'/s=-1/\tau_N(Y(1-Y))\).
Subtracting \(1/(p(1-p))\) from the positive reciprocal in (3) gives the variance numerator there, strictly positive exactly on nonscalar fibers.
Separate normalization rescales \(D,s\) together and leaves \(Y\) unchanged.
The compact family has full rank throughout, so weak continuity, strict resolvent monotonicity and continuity of the bounded tests give local uniform derivative bounds.
The semialgebraic maximum gives the asserted polynomial bound at zero.
This justifies differentiation of the mean and continuity of \(h\) in the interior.

The monotone limit \(sY\uparrow D\) gives both moment limits, and subtracting the integrable \(f_{1/2}\) justifies the mean limit.
When \(m=\infty\), \(Y/p\) tends to zero at each finite spectral value while the part above \(1/2\) carries at least half the first moment.
Its second moment thus diverges by Cauchy–Schwarz.
For \(m<\infty\), the second moment is \(\tau_N((sY)^2)/(ps)^2\to M\), allowing infinity.
In either case a divergent second moment forces (3) to diverge since the positive denominator there is bounded above by two.
For finite \(M\) that denominator tends to two.
Fatou covers every infinite expected slope.
On the fibers with \(m=\infty\), a zero limit for \(pH\) would give \(H=O(p^{-1+\gamma})\) and a finite limit for \(f_p\).
Thus positive measure of these fibers suffices for the strict lower bound on \(\liminf p h(p)\).

For \(\mathbb E M<\infty\), Jensen under the tilted spectral probability gives \(ps\ge m(1-pM)\).
On \(pM\le1/8\) this bounds the normalized second moment by \(2M\), keeping the factor \(1-p\tau_N((Y/p)^2)\) at least \(3/4\).
Dominated convergence applies to the restricted integrand, whose indicator tends to one almost everywhere.
On the complementary set, Tonelli and the fiber derivative integral bound the integral up to \(t\) by the tail expectation in the proposal.
The \(1+\eta\) moment of \(M\) and exponential tails of the endpoint observables give the exponent \((1+\eta)(1-1/q)>1\) for the stated choice of \(q\).
The restriction is semialgebraic and retains the power bound, so the subgraph argument removes this contribution pointwise.

### Endpoint observables and reversal

When \(m\) is finite almost everywhere, positive moments of \(m\) and \(1/m\) give the exponential tail of \(f_0\).
The two bounding observables give \(L^2\) convergence and uniform tails.
Strict upper levels increase to the limiting strict upper levels, including at a threshold with positive mass, so the translation estimate persists.
At frequency radius \(R\), truncating at \(O_q(1+\log R)\) and using the subgroup kernel gives \(L^q\) error \(O_q((1+\log R)R^{-1/q})\) including truncation.
Centering preserves a positive power rate with the same labels.
C1829 therefore applies to varying \(p\) up to zero, including zero variance and the block scaling of C1831.
The reciprocal singular law sends \(s\) to \(1/s\), \(p\) to \(1-p\) and \(f_p\) to its negative.
This preserves the absolute slope, nonscalarity and variance.
The endpoint limits are strictly positive or infinite by strict second-moment inequality on the nonscalar fibers, which with interior positivity and continuity gives the claimed positive infimum.

### Source scope

I found the cited inputs sufficient at the scopes below.
I used the recorded statement of Coste's Theorem 2.6 in the October 2002 text, printed p. 28, for real formulas with parameters, including limits, derivatives and suprema.
I did not re-audit its proof.
I checked the cited project arguments at their uses and the corresponding coverage in [R1704](Yin_R_A1704_v1.md#finding), [R1705](Yin_R_A1705_v1.md#finding), [R1763](Yin_R_A1763_v1.md#finding), [R1788](Yin_R_A1788_v1.md#finding), [R1792](Yin_R_A1792_v1.md#finding) and [R1794](Yin_R_A1794_v1.md#finding).
This finding concerns the fixed claim only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1832_v1.md#statement) | All hypotheses, both endpoints, extended limits, positive infimum and uniform approximation and Gaussian conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1832_v1.md#argument) | Entire proof including rearrangement, uniform differentiation, infinite moments, exceptional contribution and reciprocal law. |
| [Finding](#finding) | [C1831](../../claims/Yin_C_A1831_v1.md#decision-reviewed-inverse-square) | Fixed action, quotient and quantile conventions, interior tails, approximation method and block scaling. |
| [Finding](#finding) | [C1825](../../claims/Yin_C_A1825_v1.md#decision-reviewed-free-weights) | Nonzero weights, full rank of normalized free polynomials and uniform strict level translation estimate. |
| [Finding](#finding) | [C1801](../../claims/Yin_C_A1801_v1.md#decision-reviewed-three-per-level) | Kernel degree and mean displacement in the approximation argument of C1831. |
| [Finding](#finding) | [C1829](../../claims/Yin_C_A1829_v1.md#decision-reviewed-cumulant-sums) | Uniform approximation with fixed labels, continuity of variance and joint Gaussian limits under varying observables. |
| [Finding](#finding) | [C1744](../../claims/Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Positive-scale resolvent trace with variable coefficients and affiliated inversion. |
| [Finding](#finding) | [C1745](../../claims/Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Weak continuity of singular laws on the domain and both one-variable power estimates. |
| [Finding](#finding) | [Coste, Theorem 2.6](../literature/Cos00/readme.md#ordered-real-field) | Semialgebraicity of first-order tests over the reals with parameters. |
