---
author: Yin
---

# How small can a perturbation be at the finite poles of a matrix rational function?

<a id="statement"></a>
## One scalar input and a prescribed perturbation radius

Let \(p\) be any nonscalar element obtained as a one by one output of a [nested Moore–Penrose expression](Yin_C_F0477_v1.md#statement) at a free standard semicircular tuple in a finite von Neumann algebra with faithful normal tracial state.
Nonscalar means \(p\notin\mathbb C1\).
Allow an unbounded affiliated output.
Suppose the eigenvalue probabilities \(\lambda_n\) of random complex \(n\)-square matrices \(P_n\) converge weakly almost surely to the Brown probability \(\nu\) of \(p\).
Count all eigenvalues with algebraic multiplicity.
For example one may take [an independent additive color and a nested expression](Yin_C_F0478_v1.md#statement) under (L-off) and (D-trunc), including the allowed modifications.

Use the [single-letter rational evaluation](Yin_C_F0463_v1.md#statement)
\[
     S(t)=A(t)/d(t),\quad D=\{a:d(a)=0\},\qquad
         \det(wI_m-S(t))=w^m+\sum_{j=1}^m e_j(t)w^{m-j}.
\]
Here \(A\) is a fixed \(m\)-square polynomial matrix and \(d\ne0\) a scalar polynomial.
There is no adjoint on this single letter.
Use the [orders of the characteristic coefficients](Yin_C_F0463_v1.md#offset)
\[
      d_a=\max_j d_{aj},\qquad
      \kappa_a=\max_j d_{aj}/j,\qquad B=\{a:d_a>0\}\subset D\cup\{\infty\},
\]
where \(d_{aj}\) is the pole order of \(e_j\) at \(a\), zero if regular.

With this \(p\), all the free and finite spectral formulas, corrections and [test equivalences](Yin_C_F0463_v1.md#growth) of the single-letter result hold, including Drazin inversion with value zero on the generalized zero space of the denominator.
For the scalar input to \(S\) one may use any measurable \(Z_n\) whose eigenvalues can be matched to those of \(P_n\) within \(h_n\), where \(0<h_n\le1\) and \(h_n\to0\) almost surely.
The unshifted choice \(Z_n=P_n\) is included.
In particular, the weak Brown limit through all sizes is the Brown probability \(\mu\) of \(S(p)\) with normalized matrix trace.
The corrected potentials converge almost surely in all finite local \(L^q\) norms, \(q\ge1\), with every positive finite moment of each disk norm error tending to zero.
All free log power targets are finite.

We ask when one can obtain **exactly invertible** \(d(Z_n)\) and unadjusted convergence in [F0012](../tasks/Yin_T_F0012_v4.md#axis-c-modes).
For the growth \(G\) of continuous tests of the output use the following radial functions \(g_a\) of distance to a finite \(a\in B\), and a function \(g_\infty\) of the input modulus if \(\infty\in B\).

| \(G(t)\) | \(g_a(u)\) for \(u>0\) | \(g_\infty(u)\) |
| --- | --- | --- |
| \((\log^+t)^\alpha,\ \alpha>0\) | \((\log^+(1/u))^\alpha\) | \((\log^+u)^\alpha\) |
| \(t^\beta,\ \beta>0\) | \(u^{-\gamma_a},\quad\gamma_a=\beta\kappa_a\) | \(u^{\beta\kappa_\infty}\) |

Use \(\log^+0=0\) and allow infinity in a target integrand at a finite pole.
Use any one mode from almost sure convergence, convergence in probability, and convergence in absolute mean of any specified order \(0<r<\infty\).
The desired conclusion is convergence in that mode for every continuous real test of growth \(O(1+G(|y|))\) to its finite integral against \(\mu\), simultaneously on the class in the almost sure mode.
For \(\alpha=1\) one can equivalently ask just for convergence of ordinary log potentials to the free potential in one or all fixed positive disk \(L^q\) norms as above.

<a id="radius"></a>
## Sharp test on the original eigenvalues

For the given radius sequence require
\[
\begin{aligned}
  \int g_a(\max(|z-a|,h_n))\,d\lambda_n(z)
                    &\longrightarrow \int g_a(|z-a|)\,d\nu(z)
                                          &&(a\in B\cap D),\\
  \int g_\infty(|z|)\,d\lambda_n(z)
                    &\longrightarrow \int g_\infty(|z|)\,d\nu(z)
                                          &&(\infty\in B).
\end{aligned}                                                          \tag{1}
\]
Require finite targets and the same mode.

* Condition (1) is necessary and sufficient for a measurable change with eigenvalues matched within \(h_n\), exact denominator inversion at **every** size and the desired conclusion.
  For sufficiency one can change only the diagonal in a unitary triangularization, by a matrix of operator norm at most \(h_n\) and rank \(o(n)\) almost surely.
  The necessity concerns the eigenvalue matching constraint.
* For every log power and for powers with \(\gamma_a<2\) at **each finite pole**, (1) is also necessary and sufficient when restricted to a **single complex shift** \(Z_n=P_n+t_n I,\ |t_n|\le h_n\).
  The shift may depend on the matrix.
* In each assertion one and the same rule achieves all the conclusions for which (1) holds in the corresponding range, independent of the test, exponent and mode.
  The rules may perturb already successful inputs.
  With no prescribed speed, deterministic radii decreasing to zero can always secure the finite-pole part of (1) for all exponents with finite targets almost surely and in every positive finite absolute mean.
  They may depend on the input laws and coupling.
  The test at infinity remains necessary.

These are perturbations at the scalar **output** before applying \(S\).
The diagonal rule makes no assertion about replacing entries of the original Hermitian tuple, and a bound in operator norm alone need not imply the eigenvalue matching constraint.

<a id="proof"></a>
## Passing from a polynomial to an affiliated input

For every \(a\in\mathbb C\), the [free realization and division argument](Yin_C_F0477_v1.md#proof) puts \(p-a\) and \((p-a)^{-1}\) in the affiliated logarithmic class.
Indeed \(p-a\) is a nonzero element of the resulting division ring, and both elements have realizations with free injective affine denominators.
By the [affiliated logarithm identities](Yin_C_F0394_v1.md#proof),
\[
      -\infty<\tau\log|p-a|=\int\log|z-a|\,d\nu(z)<\infty .
\]
Thus \(\nu\) has no atoms and the argument by factorization, elementary shears and distributional Laplacians in the [free formula](Yin_C_F0463_v1.md#proof) applies unchanged.
It uses only the two-sided logarithmic class of the nonzero scalar rational evaluations and this identity.
In particular the Brown law of \((p-a)^{-1}\) is the image under \(z\mapsto1/(z-a)\).
Apply the [fixed-law rational theorem](Yin_C_F0394_v3.md#statement) to the affine realizations of \(p\) and \((p-a)^{-1}\), using an auxiliary fixed-law model.
This gives all positive log powers at infinity and all finite poles for \(\nu\), with no boundedness requirement on \(p\).
The matching yields weak convergence for \(Z_n\) by bounded Lipschitz tests.
The finite formula by generalized eigenspaces, [scalar correction](Yin_C_F0463_v1.md#correction) and [root and growth tests](Yin_C_F0463_v1.md#tests) use only this weak convergence and the preceding properties of \(\nu\).
For (1) exact denominator inversion means the actual scalar eigenvalues avoid \(D\), so their finite tests always use positive distances.

<a id="tails"></a>
## Comparing the tests before and after a change

For a nonnegative list \(J_{ni}\), \(1\le i\le n\), use the following tail criterion.
Suppose its mean after each fixed upper truncation \(M>0\) converges almost surely to the corresponding truncated target integral, with finite untruncated target.
The latter is the limit of the means in the desired mode exactly when
\[
                   \frac1n\sum_i (J_{ni}-M)^+
\]
is negligible in that mode as \(n\to\infty\) first and \(M\to\infty\) second.
Use a pathwise limsup, the limsup of probabilities of exceeding any fixed \(\epsilon>0\), or the limsup of absolute moments of order \(r\).
This follows by subtracting the bounded truncations, which converge in all these modes, and sending the deterministic target tail to zero, as in the growth tests.
One can equivalently use \(J_{ni}\mathbf1_{J_{ni}>M}\) since this is bounded by \(2(J_{ni}-M/2)^+\).

Write \(z_i,y_i\) for matched eigenvalues of \(P_n,Z_n\).
For each fixed upper truncation, the integrals in (1) and their analogues on the \(y_i\) without clipping distance have the required convergence.
Indeed the truncated functions extend continuously through the poles with value \(M\), and clipping the distance at \(h_n\) changes their values by uniformly vanishing amounts there.
At infinity both lists have equivalent tail tests since their moduli differ by at most one.
For each finite pole, \(|y_i-a|\le2\max(|z_i-a|,h_n)\).
Thus its term on the left of (1) is bounded by a constant times \(1+g_a(|y_i-a|)\).
Such pointwise domination transfers tail negligibility since for \(u\le C(1+v)\) and \(M\ge2C\) one has \((u-M)^+\le C(v-M/(2C))^+\).
This gives necessity for all matched changes.

For sufficiency with a change of diagonal, choose \(0<c<1/4\) with distances between distinct points of \(D\) greater than \(8c\).
Set \(h=\min(c,h_n)\).
The tests are unchanged by this reduction, up to a bounded error tending to zero almost surely and in all positive finite moments since \(h_n\to0\).
Whenever \(|z_i-a|<h\) for \(a\in D\), replace \(z_i\) by the radially corresponding point on the circle about \(a\) of radius \(h\), using direction one at the center.
Leave the other points unchanged.
Distances at the pole in question now give exactly the clipped test, and the other poles stay a fixed positive distance away on the changed points.
This proves sufficiency by the tail criterion.
Make the replacements on the diagonal of a unitary upper triangular form.
One can choose it measurably by successively selecting the lexicographically first eigenvalue and a unit eigenvector by elimination, then completing the orthonormal basis by projections of coordinate vectors in order and continuing in the compression.
The unordered roots vary continuously as multisets and the selection is Borel, for example by sorting real parts then imaginary parts within each fixed multiplicity pattern of real parts.
The rank bound follows from weak convergence and \(\nu(D)=0\), first bounding the changed fraction by the mass of a fixed closed neighborhood.
If \(D\) is empty, no change is needed.

<a id="shift"></a>
## A single shift for all subcritical powers

Keep \(h\) as above and, for \(a\in D\), let \(I_a=\{i:|z_i-a|\le2h\}\).
For \(u>0\) put
\[
      H(u)=1+\frac{\max(1,u^{-1})^2}{(1+\log^+(1/u))^2},
                       \qquad H(0)=+\infty .
\]
Its integral with planar area on the disk of radius three is finite by the substitution \(v=\log(1/u)\) at zero.
For \(t\) uniform in \(|t|<h\) and each \(i\in I_a\),
\[
       \mathbb E_t H(|z_i+t-a|/h)\le C
\]
where \(C\) is that disk integral divided by \(\pi\).
Thus some \(|t|<h\) avoiding all forbidden shifts has
\[
          \sum_{i\in I_a}H(|z_i+t-a|/h)
                 \le 2C(1+|D|)\,\#I_a\qquad(a\in D).                  \tag{2}
\]
Indeed sum the averages over the nonempty sets, use a strict inequality on this sum and discard a finite exceptional set.
A countable dense search in the unit disk scaled by \(h\) works by continuity around any admissible point with strict inequalities for nonempty sets.
Use the first success for a measurable choice \(t_n\).

For \(g=g_a\) in the specified range, \(g(hu)\le C_g(1+g(h))H(u)\).
This follows from domination of \(u^{-\gamma}\) for \(0<\gamma<2\) and of every fixed power of \(\log^+(1/u)\) by a constant times \(H\).
For \(i\notin I_a\), the new distance is at least half the old one, giving the sufficient tail comparison there.
By (2), the sum over \(I_a\) divided by \(n\) of the new test is bounded by a constant times
\[
                  (1+g(2h))\,\#I_a/n
\]
since \(g(h)\le C_g'(1+g(2h))\).
This bound tends to zero in the specified mode.
Indeed \(\#I_a/n\) vanishes almost surely and in every positive finite moment by weak convergence and absence of an atom at \(a\).
The original clipped values on \(I_a\) are at least \(g(2h)\).
Bound their means over these indices with normalization \(1/n\) by \(M\#I_a/n\) plus the clipped tail, and use (1) with the tail criterion.
This proves sufficiency including the single common rule.

<a id="slow"></a>
## Choosing the radius from weak convergence alone

For each finite \(a\), take all integer logarithmic powers and a countable cofinal list of powers \(\gamma>0\) with finite target, including the greatest such power if attained.
Such a list exists since integrability at a power implies it at every lower positive power.
For every fixed radius \(1/k\) the clipped means converge almost surely and in all positive finite absolute means to the clipped targets.
Enumerate the tests just chosen.
Choose deterministic strictly increasing starts \(N_k\) such that for the first \(k\) tests the probability that any clipped integral error from its clipped target exceeds \(1/k\) at any \(n\ge N_k\) is at most \(2^{-k}\).
Also require all integer absolute moments through order \(k\) of each such error at each \(n\ge N_k\) to be at most \(1/k\).
Use radius \(1/k\) until the next start, and one initially.
Summability and monotone convergence of the clipped targets prove the finite part of (1) on the list in all stated modes.
Lower exponents follow from the tail criterion by domination.

## Current assessment

[Selected decision](#decision-radius-reviewed)

## Assessment history

### Decision radius-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:36 |
| status | open |
| reason | After transfer to the affiliated input, clipping the original distances gives a necessary test. A change of triangular diagonal or an average over the complex disk gives sufficiency in the respective ranges. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Affiliated input](#statement) | Spectral and growth transfer, matched changes and convergence modes. |
| argument | [Free target](#proof) | Division ring, eigenvalue formula and all log powers. |
| support | [Radius test](#radius) | Exact criterion for matched perturbations, scalar shifts in the indicated range and existence of sufficient radii. |
| support | [Comparison of tails](#tails) | Necessity, matching in triangular form, rank and measurability. |
| support | [Complex shift](#shift) | One choice for all finite log powers and subcritical powers. |
| support | [Deterministic radii](#slow) | Choice for the integrable finite pole tests by diagonal extraction. |
| dependency | [Nested Moore–Penrose expression](Yin_C_F0477_v1.md#statement) | Allowed expressions and free realizations. |
| dependency | [An independent additive color and a nested expression](Yin_C_F0478_v1.md#statement) | Example with an almost sure scalar weak limit. |
| dependency | [Single-letter rational evaluation](Yin_C_F0463_v1.md#statement) | Convention at denominator zeros and finite and free formulas. |
| dependency | [Orders of the characteristic coefficients](Yin_C_F0463_v1.md#offset) | Characteristic orders, normalization and ordinary potential equivalences. |
| dependency | [Test equivalences](Yin_C_F0463_v1.md#growth) | Growth tests and mode conventions. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Question on convergence against unbounded functions. |
| dependency | [Free realization and division argument](Yin_C_F0477_v1.md#proof) | Division ring and logarithmic class of inverse realizations. |
| dependency | [Affiliated logarithm identities](Yin_C_F0394_v1.md#proof) | Brown identity and multiplicativity for affiliated inputs. |
| dependency | [Free formula](Yin_C_F0463_v1.md#proof) | Proof for the single letter with the stated logarithmic class. |
| dependency | [Fixed-law rational theorem](Yin_C_F0394_v3.md#statement) | Free log integrability from an auxiliary model. |
| dependency | [Scalar correction](Yin_C_F0463_v1.md#correction) | Coefficient correction and its error modes. |
| dependency | [Root and growth tests](Yin_C_F0463_v1.md#tests) | Root bounds and tail comparisons. |

### Decision radius-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:40 |
| status | proved |
| reason | Independent inspection confirms the extension to affiliated inputs and the sharp radius criterion. The disk averaging rule works for the indicated subcritical exponents and the diagonal change for all finite targets. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Affiliated input](#statement) | Spectral and growth transfer, matched changes and convergence modes. |
| argument | [Free target](#proof) | Division ring, eigenvalue formula and all log powers. |
| support | [Radius test](#radius) | Exact criterion for matched perturbations, scalar shifts in the indicated range and existence of sufficient radii. |
| support | [Comparison of tails](#tails) | Necessity, matching in triangular form, rank and measurability. |
| support | [Complex shift](#shift) | One choice for all finite log powers and subcritical powers. |
| support | [Deterministic radii](#slow) | Choice for the integrable finite pole tests by diagonal extraction. |
| dependency | [Nested Moore–Penrose expression](Yin_C_F0477_v1.md#statement) | Allowed expressions and free realizations. |
| dependency | [An independent additive color and a nested expression](Yin_C_F0478_v1.md#statement) | Example with an almost sure scalar weak limit. |
| dependency | [Single-letter rational evaluation](Yin_C_F0463_v1.md#statement) | Convention at denominator zeros and finite and free formulas. |
| dependency | [Orders of the characteristic coefficients](Yin_C_F0463_v1.md#offset) | Characteristic orders, normalization and ordinary potential equivalences. |
| dependency | [Test equivalences](Yin_C_F0463_v1.md#growth) | Growth tests and mode conventions. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Question on convergence against unbounded functions. |
| dependency | [Free realization and division argument](Yin_C_F0477_v1.md#proof) | Division ring and logarithmic class of inverse realizations. |
| dependency | [Affiliated logarithm identities](Yin_C_F0394_v1.md#proof) | Brown identity and multiplicativity for affiliated inputs. |
| dependency | [Free formula](Yin_C_F0463_v1.md#proof) | Proof for the single letter with the stated logarithmic class. |
| dependency | [Fixed-law rational theorem](Yin_C_F0394_v3.md#statement) | Free log integrability from an auxiliary model. |
| dependency | [Scalar correction](Yin_C_F0463_v1.md#correction) | Coefficient correction and its error modes. |
| dependency | [Root and growth tests](Yin_C_F0463_v1.md#tests) | Root bounds and tail comparisons. |
| review | [Independent review](../audits/reviews/Yin_R_F0484_v1.md#finding) | The inverse Brown formula, clipped distance test, triangular perturbation, simultaneous shift, matching constraint and slow radii. |
