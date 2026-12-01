---
author: Yin
---

# Three original sign entries move each critical pulse root away from a fixed horizontal line

<a id="statement"></a>
## Imaginary displacement at the prescribed point

In the [original critical product](Yin_C_F0373_v16.md#statement) at \(i\), let \(t_*\) be the negative real root of the [vacuum cubic](Yin_C_F0380_v1.md#statement).
Let \(A_x,A_y\) be the two color matrices in its six-dimensional affine representation and \(M\) its free vacuum inverse.
For the simple root \(\rho(u)\) of \(\det(I+(tA_x+uA_y)M)=0\) starting at \(\rho(0)=t_*\),
\[
                 \operatorname{Im}\rho'(0)<-1/4 .
\]

Fix the original conditional-small first-color background at the small fixed cutoff \(K\sqrt N\) used in the [bounded reference](Yin_C_F0373_v13.md#uniform-pair), both sign colors, and a uniform physical pair independent of this background.
Condition on the pair, on the full first-color background, on \(Z\), and on all entries of \(Y\) except the two diagonal signs and the one upper sign on that pair.
For either one of the two reflected real roots \(q t_*\), \(q=\pm1\), and all eight choices of the hidden signs, let \(m_q\) denote the nearby root in the raw signed-integer coordinate of the proposed first-color replacement.
The root is defined on events measurable in the conditioning data of probability tending to one.
On those events, uniformly over horizontal lines of arbitrary height \(h\) measurable in the same data,
\[
 \Pr\{|\operatorname{Im}m_q-h|<\sigma/10\mid\text{conditioning data}\}\le1/4,
 \qquad \sigma=\sqrt{15}/\pi .
\]
This is a per-root bound on the independent background before restoring other flagged amplitudes.
It does not estimate a root conditioned on a surviving shell or on the successful restoration of a whole history.

<a id="argument"></a>
## Mixed derivative of the vacuum determinant

Write \(p(t,u)=\det(I+(tA_x+uA_y)M)\).
In one-based order the three nonzero rows of \(A_x\) are \(1,2,3\) and select columns \(3,2,1\), respectively.
The nonzero rows of \(A_y\) are \(1,4,6\) and select columns \(4,1,6\).
The trace-class determinant formula in the [six-coordinate representation](Yin_C_F0380_v1.md#argument) gives this polynomial directly from the two finite-rank color perturbations at the vacuum.
Expanding multilinearly in its rows, the coefficient of \(t^ku\) comes from choosing \(k\) distinct \(x\)-rows and one different \(y\)-row, using identity rows elsewhere.
For each such choice with index set \(S\) the contribution is the determinant of the selected rows of \(M\) restricted to columns \(S\), kept in the original order of \(S\).
There are at most \(3\binom3k\) terms.

Let \(W\) be the [rational vacuum witness](../computations/programs/Yin_J_F0011/readme.md) and \(\varepsilon=2\cdot10^{-5}\).
The certified bounds are \(\|W\|<2\) and \(\|M-W\|<\varepsilon\).
Row telescoping followed by Hadamard bounds gives an error at most \((k+1)(2+\varepsilon)^k\varepsilon\) per minor, including choices with repeated source rows.
Consequently the uniform uncertainty in \(\operatorname{Im}\partial_u p(t,0)\) for \(-1.72\le t\le-1.68\) is at most
\[
  \sum_{k=0}^3 3\binom3k(k+1)(2+\varepsilon)^k\varepsilon\,1.72^k<0.018.
\]
At \(W\) the four imaginary coefficients in increasing powers round to \(0.561025,1.089811,0.688003,0.072576\).
The [exact rational check](../computations/programs/Yin_J_F0011/verify_transverse.py) translates this cubic to the midpoint \(-1.70\), bounds each remaining term on radius \(0.02\), and includes the preceding error.
It gives \(0.30<\operatorname{Im}\partial_u p(t,0)<0.38\) throughout the interval.
The enclosures for the three real coefficients of \(p(t,0)\) give \(1<\partial_t p(t,0)<1.2\) there.
Implicit differentiation proves the first assertion.

<a id="pair-signs"></a>
## The eight true configurations on a single pair

Let \(n=\sqrt N\), let \(D\) be the two-dimensional real exchange, and put \(H=\left(\begin{smallmatrix}a&c\\c&b\end{smallmatrix}\right)\), where \(a,b,c\in\{-1,1\}\) are the three independent original signs.
Set the three corresponding second-color entries to zero temporarily and write \(G_N\) for the \(12\)-coordinate compression of the ordinary inverse of the resulting six-channel background pencil onto the two sites.
On the original base guards the six-channel inverse is bounded by the two-channel inverse bound and polynomial pivot multipliers in the bounded inputs.
Removing \(H/n\) changes the affine pencil by \(O(n^{-1})\) in norm, hence its inverse by \(O(n^{-1})\) on the guards.
A fixed-accuracy polynomial approximation to the inverse on the compact singular-square interval and the [site word estimates](Yin_C_F0373_v13.md#uniform-pair) give convergence of the two original diagonal blocks to \(M\) in probability.
These estimates apply to each of the finitely many six-channel blocks by polynomial pivot elimination, or by polynomial approximation to the whole inverse.
At distinct uniform endpoints the off-diagonal blocks tend to zero in probability by the Hilbert-Schmidt bound for each bounded operator on the guard.
Thus \(G_N\to M\otimes I_2\) in probability in channel-first order, with singular cases assigned any sentinel.
This compressed matrix and the existence of its inverse background depend only on the disclosed data.

In the normalized first-color increment \(t\), and second-color update \(uH\), the exact determinant ratio with the zero-sign background is
\[
 f_N(t,u)=\det\{I_{12}+(tA_x\otimes D+uA_y\otimes H)G_N\}.
\]
Putting back the signs means \(u=1/n\).
Division by the true second-color-only determinant, if the ratio is taken against the original baseline instead, changes no root on these guards.
In the limit at \(u=0\) use the eigenbasis of \(D\); its two signs give the diagonal blocks \(I+qtA_x M\), \(q=\pm1\).
At \(t=qt_*\) only block \(q\) is singular.
For a first derivative in \(u\) the off-diagonal channel couplings between the two site modes make zero contribution to the determinant by multilinearity at a block diagonal matrix.
The diagonal entry of \(H\) on the \(q\)-mode is \((a+b)/2+qc\).
Consequently the derivative in \(u\) of the physical normalized root at \(qt_*\) is
\[
                     q\,\rho'(0)\big((a+b)/2+qc\big).
\]

Choose separate fixed disks around the two simple roots containing no other complex root.
The implicit function theorem at each simple root with matrix entries and \(u\) as parameters supplies a common smaller neighborhood with uniformly bounded second derivative in \(u\), for the eight fixed matrices \(H\).
Continuity of the first derivative and \(G_N\to M\otimes I_2\) show, uniformly over these configurations for each \(q\), that the corresponding raw root equals
\[
 m_q(a,b,c)=M_e^0+\sigma n\,t_{q,N}(0)
       +\sigma q\,\rho'(0)\big((a+b)/2+qc\big)+o_{\Pr}(1).
\]
Here \(M_e^0\) is the disclosed original conditional-small integer on that pair and \(t_{q,N}(0)\) is common to the eight roots.
All error moduli may be bounded on events measurable before the three signs are revealed because there are only eight possible configurations.
For fixed \(q\) the five distinct values of \((a+b)/2+qc\) are \(-2,-1,0,1,2\), with multiplicities \(1,2,2,2,1\).
The distinct groups therefore have imaginary parts separated by more than \(\sigma/5\) on disclosed events of probability tending to one.
A horizontal interval of radius \(\sigma/10\) meets at most one group, which proves the conditional estimate.

## Current assessment
[Selected decision](#decision-transverse-reviewed)

## Assessment history

### Decision transverse-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:25 |
| status | open |
| reason | The mixed derivative of the actual vacuum polynomial and all three supported sign shifts are available for an independent check. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One free direction and three original signs](#statement) | Two simple reflected roots, tested individually on the conditional-small background. |
| argument | [Imaginary mixed derivative](#argument) | Exact rational minor coefficients, uniform resolvent uncertainty and the implicit slope. |
| support | [Physical pair](#pair-signs) | Three original signs, conditional roots, both reflections and their five imaginary displacement groups. |
| dependency | [Certified univariate cubic](Yin_C_F0380_v1.md#statement) | Simple real root, coefficient enclosures and the vacuum approximation. |

### Decision transverse-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:27 |
| status | proved |
| reason | Independent exact interpolation verifies the transverse imaginary displacement. The five displacement groups bound conditional concentration for each root on the original conditional-small background. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Conditional single-root bound](#statement) | One reflected root at a time and the three original signs at a fresh pair. |
| argument | [Free derivative](#argument) | Exact rational coefficients and their propagated uncertainty. |
| support | [Original three signs](#pair-signs) | Five displacement groups and a bound of one quarter for any disclosed horizontal interval of the stated width. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0386_v4.md#transverse-pair-signs) | Independent interpolation, implicit root, genuine sign multiplicities and conditional scope. |
