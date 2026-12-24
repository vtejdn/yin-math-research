---
author: Yin
---
# Translating the Brown law along a triangular flag

For an upper triangular operator, each interval of a refining flag carries a piece of the Brown measure.
Together these pieces define a joint probability on paths through the flag and scalar values.
Adding a logarithmically integrable function of the path translates the second coordinate of this probability by that function.
The proof uses upper semicontinuity of the potential twice, including after the reverse translation.

I obtained the formula on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It allows variable diagonal entries when comparing logarithmic determinants of triangular systems.
Compare [DSZ17, Theorem 1.2](../audits/literature/DSZ17/Yin_U001.md#dsz17-u001) on decomposing a single operator in an enlargement.

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state.
Write \(L\) for the affiliated operators with \(\tau\log^+|X|<\infty\), \(\ell(X)=\tau\log|X|\) including the kernel, and \(\mu_X\) for Brown probability.
In a corner use the restriction of \(\tau\) and multiply the normalized Brown probability by the trace of the corner, giving zero measure for a zero corner.

Let \(\Omega=\{0,1\}^{\mathbb N}\) with cylinder sets \(C_v\) indexed by finite binary strings \(v\).
Let \(q_v\) be projections in \(M\), with \(q_\varnothing=I\) and \(q_v=q_{v0}+q_{v1}\) an orthogonal sum.
The projections of a fixed depth are listed in lexicographic order.
Let \(X\in L\) be upper triangular for these lists, meaning \(Xp=pXp\) for every initial sum \(p\) at every depth.
Then there is a unique probability \(\nu_X\) on \(\Omega\times\mathbb C\) satisfying
\[
                        \nu_X(C_v\times B)=\mu_{q_vXq_v}(B)
               \quad(B\subseteq\mathbb C\text{ Borel}).               \tag{1}
\]
Its marginals are the path law \(\rho(C_v)=\tau(q_v)\) and \(\mu_X\).
The projections give the diagonal functional calculus \(g\mapsto g_D\), sending cylinder indicators to \(q_v\).

For every Borel \(g:\Omega\to\mathbb C\) with \(\int\log^+|g|\,d\rho<\infty\) one has \(g_D\in L\) and
\[
                 \nu_{X+g_D}=(\Phi_g)_*\nu_X,\qquad
                    \Phi_g(s,w)=(s,w+g(s)).                          \tag{2}
\]
In particular, at every \(z\in\mathbb C\),
\[
                  \ell(X+g_D-zI)
                   =\int \log|w+g(s)-z|\,d\nu_X(s,w),                \tag{3}
\]
allowing negative infinity.
These assertions concern logarithms with the kernel counted.

## Argument

### Joint probability and approximation

The projections are nested or orthogonal.
They generate an abelian algebra \(D\) with the indicated calculus, for instance by taking the ternary variable with digits zero or two given by the successive bits.
Its spectral projections on the corresponding Cantor cylinders are precisely \(q_v\), so its law gives \(\rho\).
The spectral theorem then gives \(g_D\) and \(\tau\log^+|g_D|=\int\log^+|g|\,d\rho\).

By the [invariant corner formula](../audits/literature/HS07/Yin_U002.md#hs07-u002) the measure in (1) at \(v\) is the sum of the measures at its two children.
Indeed \(q_{v0}\) is invariant in the compression to \(q_v\) by triangularity.
All these measures are therefore dominated by \(\mu_X\).
Take their Radon–Nikodym derivatives with respect to \(\mu_X\).
Outside one null set they are nonnegative, the root value is one and each parent is the sum of its children.
They define a probability on paths at each such \(w\).
One construction is to split \([0,1)\) recursively into adjacent half-open intervals of these lengths and record the path followed by a uniform point.
All cylinder events are measurable in the point and \(w\).
Averaging with \(\mu_X\) gives (1), and the cylinder rectangles determine the measure.

If \(g\) is constant on the cylinders of a fixed depth, (2) follows on every cylinder of at least that depth by the Brown translation formula.
Adding the resulting measures gives it on the earlier cylinders as well.
For general \(g\), choose such functions \(g_j\) with
\[
                        \int\log(1+|g_j-g|)\,d\rho\to0 .
\]
This follows by bounded truncation and approximation in \(L^1(\rho)\) of the truncated functions by cylinder functions, using generation of the Borel sets.
Pass to a subsequence so that \(g_j\to g\) almost everywhere.
The functions \(\log(1+|g_j|)\) are uniformly integrable since they differ from \(\log(1+|g|)\) in absolute value by at most \(\log(1+|g_j-g|)\).

### Comparing potentials on paths

For any probability \(\nu\) with first marginal \(\rho\) and finite positive logarithmic moment on the second coordinate, use the signed potential on bounded scalar regions given by
\[
  \langle K_\nu,\varphi\rangle
     =\int_{\Omega\times\mathbb C}\int_{\mathbb C}
           \varphi(s,z)\log|w-z|\,d^2z\,d\nu(s,w).
\]
Here \(d^2z\) denotes planar Lebesgue measure and \(\varphi\) is bounded Borel with \(z\) in a bounded region.
This defines compatible finite signed measures on \(\Omega\) times each bounded disk.
Indeed for \(|z|\le R\) the positive part is at most \(\log(1+R)+\log(1+|w|)\), and the negative part has integral bounded by \(\int_{|u|<1}-\log|u|\,d^2u\), independently of \(w\).

We claim
\[
                            K_{\nu_{X+g_D}}
                               \ \ge\ K_{(\Phi_g)_*\nu_X}.           \tag{4}
\]
First take a test \(1_{C_v}(s)\psi(z)\) with \(\psi\) continuous, nonnegative and compactly supported.
In the corner \(q_v\) we have for every \(z\)
\[
 \ell\big(q_v(X+g_D-zI)q_v\big)
        \ge \limsup_j\ell\big(q_v(X+(g_j)_D-zI)q_v\big) .             \tag{5}
\]
In fact the operators converge in measure, and their positive logarithms are uniformly integrable.
For the latter claim, a sum has singular mass above \(2t\) at most the sum of the two masses above \(t\), by restricting to the common low subspace.
Apply this to the fixed compression of \(X\) and the diagonal shifts, whose positive logarithms are uniformly integrable even for \(z\) in the given compact set.
Thus [C1504 (2)](Yin_C_A1504_v1.md#truncating-the-positive-logarithm) gives (5) with the inherited corner trace, and the same bounds give a uniform upper bound for the logarithms on that compact set.

Integrate (5) against \(\psi\) and use reverse Fatou.
By the cylinder case, the integrals on the right before taking the limit are
\[
                \int_{C_v\times\mathbb C} F_\psi(w+g_j(s))\,d\nu_X,
       \qquad F_\psi(u)=\int\psi(z)\log|u-z|\,d^2z .
\]
This is a continuous function of \(u\) by local integrability and translation of the continuous test.
Its absolute value is bounded by a constant times \(1+\log(1+|u|)\).
The above integrands therefore converge in integral to the same expression with \(g\), by uniform integrability using both marginals of \(\nu_X\).
This proves (4) for these tests by (1) and the Brown formula in the corner.
It follows for every cylinder times any bounded Borel set by positivity of the corresponding scalar measure.
Finite disjoint unions and monotone limits give (4) on all bounded scalar regions.

The potential commutes with the translation in the sense that \(K_{(\Phi_g)_*\nu}=(\Phi_g)_*K_\nu\), where on the right the scalar variable being translated is \(z\).
This is a change of variables under the planar integral.
For unbounded \(g\) the preimage of a bounded scalar region may be unbounded, but the variation there is finite by the same integral bounds with \(w\) replaced by \(w+g(s)\).
Thus translation preserves the inequalities, by restriction first to bounded preimages and then exhaustion.

Apply (4) to \(X+g_D\) and \(-g\).
Translate that inequality by \(g\) to obtain the reverse of (4).
Equality of the potentials implies equality of the measures by taking the planar Laplacian on each cylinder and dividing by \(2\pi\).
This proves (2).
The Brown formula for the second marginal gives (3) at every point.

## Current assessment

[Selected decision](#decision-reviewed-flag-translation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:08 |
| status | open |
| reason | The extension of the potential comparison from cylinder shifts to unbounded diagonal functions awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Joint Brown law along a binary flag and its translation by an arbitrary diagonal function with integrable positive logarithm. |
| argument | [Argument](#argument) | Build the joint measure from the compressed Brown measures and compare the integrated potentials in both directions. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Upper semicontinuity under convergence in measure with uniformly integrable positive logarithms. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and corners. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Invariant measures on corners, the Brown potential and translation by a scalar. |
| support | [DSZ17 U001](../audits/literature/DSZ17/Yin_U001.md#dsz17-u001) | Comparison with the statement of Theorem 1.2 in an enlarged algebra. |

### Decision reviewed-flag-translation

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:11 |
| status | proved |
| reason | I accept the proof. Integrating over the scalar variable controls the negative singularity uniformly. Translation of the variation bounds justifies the reverse comparison even for unbounded diagonal functions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Joint Brown law along a binary flag and its translation by an arbitrary diagonal function with integrable positive logarithm. |
| argument | [Argument](#argument) | Build the joint measure from the compressed Brown measures and compare the integrated potentials in both directions. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Upper semicontinuity under convergence in measure with uniformly integrable positive logarithms. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and corners. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Invariant measures on corners, the Brown potential and translation by a scalar. |
| support | [DSZ17 U001](../audits/literature/DSZ17/Yin_U001.md#dsz17-u001) | Comparison with the statement of Theorem 1.2 in an enlarged algebra. |
| review | [R1468](../audits/reviews/Yin_R_A1468_v1.md#finding) | Independent review of the joint measure, cylinder approximation, both potential inequalities and the passage to unbounded shifts. |
