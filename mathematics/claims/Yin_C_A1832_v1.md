---
author: Yin
---

# Slopes at the endpoints of the mean logarithmic quantile

For two free group polynomial weights with abelian parameters the means of their logarithmic quotient quantiles describe a whole interval of drifts.
We determine the limiting slopes, which are given by a possibly infinite mean at each finite endpoint.
At a finite endpoint the centered observables retain uniform moment bounds and the Gaussian limits.
At an infinite endpoint the reciprocal slope decays fast enough to absorb powers of both logarithms of the quantile parameter.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the free resolvent test of C1744](Yin_C_A1744_v1.md#statement) and [the abelian action in C1831](Yin_C_A1831_v1.md#statement).
A volume estimate by successive rearrangements makes it possible to pass from the slopes on individual fibers to the derivative of their mean.

## Statement

Take fixed nonzero weights \(B,C\), the action, the quotient \(A(x)=B(x)^{-1}C(x)\), the real observables \(f_p\), their means \(\mu(p)\) and asymptotic variances \(V(p)\) as in [C1831](Yin_C_A1831_v1.md#statement).
Write \(\tau_N\) for the free group trace.
Assume that \(|A(x)|\) is nonscalar on a set of positive Haar measure.
Then \(\mu\) is continuously differentiable on \(0<p<1\), with
\[
                          h(p)=-\mu'(p)>0 .
\]
Use \(D=|A(x)|^2,\ m(x)=\tau_N D\), allowing infinity.
At the upper endpoint \(p\downarrow0\) the following formulas hold in the extended sense.
\[
 \begin{split}
 \mu(0+)&=\tfrac12\mathbb E_x\log m(x),\\
 h(0+)&=\tfrac12\mathbb E_x(M(x)-1),\qquad
 M(x)=
 \begin{cases}
     \tau_N(D^2)/m(x)^2 & m(x)<\infty,\\
     \infty & m(x)=\infty .
 \end{cases}
 \end{split}                                                         \tag{1}
\]

* If \(m<\infty\) almost everywhere, \(\mu(0+)\) is finite.
  With \(f_0=\tfrac12\log m,\ g_p=f_p-\mathbb E_x f_p\), the Fourier approximation hypothesis of [C1829 (1)](Yin_C_A1829_v1.md#statement) holds uniformly for \(g_p,\ 0\le p\le1/2\), with constants allowed to depend on the fixed data.
  We have \(g_p\to g_0\) in \(L^2\), hence continuity of \(V\) and the Gaussian block limits of C1831 also at zero.
* Otherwise \(\mu(0+)=+\infty\) and \(\liminf_{p\downarrow0}p h(p)>0\).

At the lower endpoint apply the same conclusions to \(A^{-1}\) and \(1-p\), negating the logarithmic quantile and its mean.
In particular \(\inf_{0<p<1} h(p)>0\).

## Argument

### Volume estimates

We first give the elementary semialgebraic integration facts used below.
We use [real quantifier elimination with parameters](../audits/literature/Cos00/readme.md#ordered-real-field).
For a nonnegative semialgebraic function of \(t>0\) tending to zero as \(t\downarrow0\), its value is \(O(t^\gamma)\) for some \(\gamma>0\) by [C1745](Yin_C_A1745_v1.md#two-choices-of-weight).
Any finite nonnegative semialgebraic function of one positive variable is bounded by an inverse integral power up to a constant near zero.
It always has an extended limit there since each strict superlevel set is a finite union of intervals and points.

Given a semialgebraic family of subsets \(E\) of the unit cube in dimension \(k\ge1\), there is a semialgebraic parameter function \(w\in[0,1]\) with
\[
           w\le |E|\le C_k w(1+|\log w|)^{k-1},                       \tag{2}
\]
interpreting the right side as zero at zero.
Here \(|E|\) is Lebesgue volume.
Indeed replace the fibers parallel to one coordinate by intervals starting at zero of the same length, using the strict upper inequality.
Their lengths are semialgebraic functions of all other coordinates and parameters.
In a fixed quantifier-free description the number of cuts in a line is bounded by the sum of the degrees of the nonzero specialized polynomials, discarding identically zero ones.
The ordered cuts and the lengths of intervals accepted between cuts are first-order definable with this finite bound.
Do this successively for all coordinates.
It preserves volume by Fubini, and the previous downward closure in each treated coordinate persists by nesting of the new fibers.
Take \(w\) to be the supremum of the product of the coordinates on the resulting downward closed set, using zero for the empty set.
Each point supplies a box of its product volume, while the whole set lies in the product sublevel at \(w\).
That sublevel has volume \(w\sum_{j=0}^{k-1}|\log w|^j/j!\) for \(w>0\), by integrating the last coordinate inductively.
This proves (2).

The estimates apply up to constants to volume on a fixed torus and on its product with a unit interval.
Cover each circle by finitely many rational semicircle charts with bounded positive densities bounded away from zero, using rotations of \((1-u^2,2u)/(1+u^2)\) for \(-1\le u\le1\).
Rescale the boxes and take the maximum of the finitely many functions \(w\), using a dummy coordinate in dimension zero if needed.

Here are two consequences for a torus with Haar measure.

1. An almost everywhere finite nonnegative semialgebraic function \(F\) has a positive moment.
   If \(\mathbb E F<\infty\), it has a moment of order strictly above one.
   Indeed at \(E=\{F>1/t\}\) the volume tends to zero, or is \(o(t)\) in the second case by integrability.
   Thus \(w\to0\), or \(w/t\to0\) respectively.
   The one-variable estimate gives a strict power improvement, retained with a smaller exponent in the upper bound (2).
   Integration of tails proves the assertions.
2. Suppose \(0\le H(x,p)\le C p^{-j}\) is semialgebraic on the torus times \(0<p\le1/2\), for some nonnegative integer \(j\), and
   \[
                   \int_0^t\mathbb E_x H(x,p)\,dp=o(t).
   \]
   Then \(\mathbb E_x H(x,p)\to0\) as \(p\downarrow0\).
   Apply (2) to the region below the graph of \(p^j H/C\), taking \(C>0\).
   The semialgebraic function \(p^{-j}w(p)\) must tend to zero by the lower bound, its extended limit and the hypothesis on the average.
   Hence \(w(p)=O(p^{j+\gamma})\) for some \(\gamma>0\).
   The upper bound in (2) proves the conclusion, since \(w(1+|\log w|)^{k-1}\le C_\epsilon w^{1-\epsilon}\) for each \(\epsilon>0\).

### Differentiation on each fiber

For the fixed supports of \(B,C\) the abelian coefficients can be viewed on a fixed torus.
Indeed their labels generate a finitely generated torsion-free abelian group, and evaluating its basis gives Haar torus coordinates by character orthogonality.
All free polynomial coefficients on this torus are Laurent polynomials.
Ignore the semialgebraic null set where a weight is zero, using value zero for any functions on this exceptional set.
The remaining weights are invertible in the affiliated algebra by [the single weight argument in C1825](Yin_C_A1825_v1.md#each-weight-separately).

For \(s=s(x,p)\) in C1831 put \(Y=D/(D+sI)\), with \(\tau_N Y=p\).
The trace defining \(s\) has derivative \(-\tau_N(Y(1-Y))/s\) in \(s\), by spectral calculus with a locally bounded derivative.
It follows that
\[
  H(x,p)=-\partial_p f_p(x)
     =\tfrac12\left(\frac1{\tau_N(Y(1-Y))}-\frac1{p(1-p)}\right)
     =\frac{\tau_N((Y/p)^2)-1}
             {2(1-p)(1-p\,\tau_N((Y/p)^2))} .                          \tag{3}
\]
The denominators are positive since \(0<Y<1\) in spectral distribution.
Thus \(H\ge0\), strictly positive whenever \(D\) is nonscalar by strict positivity of the variance of \(Y\).

The functions \(s,e^{2f_p(x)},H\) are semialgebraic by [C1744 (1)](Yin_C_A1744_v1.md#statement) for the quotient, using real quantifier elimination for the inverse relation and for derivatives defined by limits.
We explain why \(H\) is bounded uniformly in \(x\) on compact interior \(p\)-intervals and by \(C p^{-j}\) for \(0<p\le1/2\).
Divide each polynomial on its fiber by its largest coefficient modulus, which leaves \(H\) unchanged.
The normalized pairs range in the compact semialgebraic set of such coefficient vectors with both maxima one.
They have full rank, and the singular laws of the quotients are weakly continuous by [C1745](Yin_C_A1745_v1.md#continuity-on-the-domain).
Thus the resolvent and \(\tau_N(Y(1-Y))\) are continuous at positive scales by bounded continuous testing, locally uniform in the scale.
Strict decrease in the defining equation traps \(s\) between any two neighboring scales around its value when the coefficients and \(p\) vary slightly.
Hence \(s\) and (3) are continuous there.
The maximum of (3) over this compact set is finite and locally bounded, and is semialgebraic by quantifier elimination.
The one-variable bound gives the claimed power estimate.
Consequently differentiation of the mean gives \(h(p)=\mathbb E_x H(x,p)\), continuous and strictly positive.

### Pointwise endpoint behavior

As \(p\downarrow0\) we have \(s\uparrow\infty\), so
\[
             ps=\tau_N(sY)\uparrow m,\qquad
             e^{2 f_p(x)}=ps/(1-p)\to m.
\]
Also \(\tau_N((sY)^2)\uparrow\tau_N(D^2)\).
These limits, including infinity, are semialgebraic as extended functions by the first-order limit tests, since
\(\tau_N(Y^2)=p-\tau_N(Y(1-Y))\) is semialgebraic.
Thus \(M\) is also semialgebraic.
When \(m<\infty\), \(\tau_N((Y/p)^2)\to M\), so (3) tends to \((M-1)/2\), with divergence to infinity if \(M=\infty\).
When \(m=\infty\), \(Y/p\to0\) pointwise in the spectral variable while its first moment is one.
Its second moment must tend to infinity by Cauchy–Schwarz on the set where \(Y/p>1/2\), whose probability tends to zero.
Again (3) tends to infinity.

Monotone convergence after subtracting \(f_{1/2}\) proves the first formula in (1).
Fatou gives the second whenever its right side is infinite.
On a fiber with \(m=\infty\), \(pH(x,p)\) has an extended limit by semialgebraicity.
If it were zero, the strict power bound applied to \(pH\) would make \(H\) integrable at zero, contradicting \(f_p(x)\to\infty\).
Fatou therefore gives the asserted lower bound on \(p h(p)\) when those fibers have positive measure.

Suppose now that \(m<\infty\) almost everywhere.
Then \(m\) and its reciprocal have some positive moments by (2) and the first consequence.
Thus \(f_0\) has exponential tails.
So does \(f_{1/2}\) by [C1831 (3)](Yin_C_A1831_v1.md#approximation-at-each-quantile).
For \(0\le p\le1/2\), the functions \(f_p\) lie between these two and hence have the same type of uniform tail, with \(L^2\) convergence to \(f_0\) by domination.
Repeat the approximation proof of C1831 without dividing by \(L_p\), since the tails are now uniform.
The translation bound on level sets there is uniform in \(p>0\).
At \(p=0\) it still holds by monotone convergence of the indicators of strict upper levels as \(p\downarrow0\), including their translates almost everywhere.
One may keep the same abelian labels used for approximation in C1831.
This verifies the uniform hypotheses of C1829 and gives the claimed limits there.

### Integrating the endpoint derivative

It remains to show that \(h(p)\to\mathbb E_x(M-1)/2\) if \(\mathbb E_x M<\infty\).
The first consequence of (2) gives \(\mathbb E_x M^{1+\eta}<\infty\) for some \(\eta>0\).
On \(M\le1/(8p)\), Jensen with the probability density \(D/m\) in the spectral variable gives
\[
                  p\ge m/(s+mM),\qquad ps\ge m(1-pM) .
\]
Thus \(\tau_N((Y/p)^2)\le M/(1-pM)^2\le2M\), so \(H(x,p)\le C M(x)\) there by (3) for \(p\le1/2\).
Dominated convergence gives the required limit for this part.

For the other part,
\[
 \int_0^t\mathbb E_x\left[H(x,p)\mathbf1_{\{M>1/(8p)\}}\right]\,dp
 \le \mathbb E_x\left[(f_0-f_{1/2})\mathbf1_{\{M>1/(8t)\}}\right]=o(t)
 \qquad(0<t<1/2).
\]
Indeed the exceptional set has measure \(O(t^{1+\eta})\), and Hölder with any moment of \(f_0-f_{1/2}\) of order greater than \((1+\eta)/\eta\) suffices.
The second consequence of (2) applies by semialgebraicity and the power bound after (3).
It makes the remaining derivative contribution tend to zero, proving (1).

Finally \(A^{-1}\) interchanges the weights and has the reciprocal singular law on each fiber.
The resolvent variable \(Y\) becomes \(1-Y\) in law at scale \(1/s\).
This gives \(f_{1-p}(A^{-1})=-f_p(A)\) and proves the assertions at the lower end.
Both limiting derivatives in absolute value are strictly positive or infinite by the nonscalar hypothesis.
Interior continuity and positivity prove the infimum bound.

## Current assessment

[Selected decision](#decision-reviewed-endpoint-slopes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:11 |
| status | open |
| reason | The estimates near a singular endpoint and the interchange of derivative and mean await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positivity, continuity and endpoint limits of the negative derivative of the mean log quantile, including endpoint block limits. |
| argument | [Argument](#argument) | Semialgebraic volume bounds, resolvent differentiation, separation of small exceptional sets and integration of the endpoint slopes. |
| dependency | [C1831](Yin_C_A1831_v1.md#decision-reviewed-inverse-square) | Quotient, interior estimates and Fourier approximation from uniform tails and level changes. |
| dependency | [C1825](Yin_C_A1825_v1.md#decision-reviewed-free-weights) | Free polynomial rank and translation estimates. |
| dependency | [C1829](Yin_C_A1829_v1.md#decision-reviewed-cumulant-sums) | Variance continuity and limits for varying observables. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Semialgebraic description of the free resolvent. |
| dependency | [C1745](Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Measure continuity and one-variable power bounds. |
| dependency | [Coste, Theorem 2.6](../audits/literature/Cos00/readme.md#ordered-real-field) | First-order real definitions with parameters. |

### Decision reviewed-endpoint-slopes

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:13 |
| status | proved |
| reason | I accept the proof. The power bound for the rearranged volumes permits passage from the exceptional integral to pointwise decay. This gives the endpoint slope under the finite mean hypothesis on the normalized fourth moments, with the other cases covered by Fatou. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positivity, continuity and endpoint limits of the negative derivative of the mean log quantile, including endpoint block limits. |
| argument | [Argument](#argument) | Semialgebraic volume bounds, resolvent differentiation, separation of small exceptional sets and integration of the endpoint slopes. |
| dependency | [C1831](Yin_C_A1831_v1.md#decision-reviewed-inverse-square) | Quotient, interior estimates and Fourier approximation from uniform tails and level changes. |
| dependency | [C1825](Yin_C_A1825_v1.md#decision-reviewed-free-weights) | Free polynomial rank and translation estimates. |
| dependency | [C1829](Yin_C_A1829_v1.md#decision-reviewed-cumulant-sums) | Variance continuity and limits for varying observables. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Semialgebraic description of the free resolvent. |
| dependency | [C1745](Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Measure continuity and one-variable power bounds. |
| dependency | [Coste, Theorem 2.6](../audits/literature/Cos00/readme.md#ordered-real-field) | First-order real definitions with parameters. |
| review | [R1795](../audits/reviews/Yin_R_A1795_v1.md#finding) | Independent review of both endpoints, semialgebraic estimates, differentiation and the endpoint observables. |
