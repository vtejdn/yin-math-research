---
author: Yin
---
# The largest distance between two unitary orbits of selfadjoint functionals

For every tracial functional, the sum of the distances from the two given functionals to it bounds their distance after any unitary conjugation.
The best such bound is exact for selfadjoint functionals, even on a unital \(C^*\)-algebra with no trace state.

I developed this application of the comparison of two weights on 22 December 2026 UTC for Yin's [calibration of A0009](../tasks/Yin_T_A0009_v2.md#flexible-milestones-for-calibration).
For matrix states the answer agrees with [Markham, Miszczak, Puchała and Życzkowski, Theorem 4](../audits/literature/MMPZ08/readme.md#unaudited-discovery-overview), after doubling their trace distance.
For the single-orbit consequence compare the [published abstract of Ber, Huang and Sukochev](../audits/literature/BHS23/readme.md#unaudited-discovery-overview) on selfadjoint integrable densities in a semifinite algebra.
Only the scope and formula in that abstract were inspected.
The proofs below use neither comparison as a premise.

## Statement

### Orbit separation and the commutator

Work in either of the following settings.

* \(A\) is a von Neumann algebra and \(E=A_*\).
* \(A\) is a unital complex \(C^*\)-algebra and \(E=A^*\).

Let \(T\subset E\) consist of all selfadjoint functionals \(\gamma\) with \(\gamma(xy)=\gamma(yx)\) for \(x,y\in A\).
Allow arbitrary mass and sign.
Write \(\beta^u(x)=\beta(u x u^*)\) for unitary \(u\in A\).
For selfadjoint \(\rho,\beta\in E\) we have
\[
  \sup_{u\in\mathcal U(A)}\|\rho-\beta^u\|
     =\min_{\gamma\in T}\big(\|\rho-\gamma\|+\|\beta-\gamma\|\big).     \tag{1}
\]
For positive \(\rho,\beta\) one may minimize just over positive \(\gamma\).
In the von Neumann case the value for positive inputs is
\[
                   2D(\rho,\beta)-\rho(1)+\beta(1),                 \tag{2}
\]
using the [comparison error for weights](Yin_C_A1265_v1.md#two-weights-and-an-intervening-trace).
If there are no nonzero **positive** functionals in \(T\), the left side in (1) is \(\|\rho\|+\|\beta\|\) even for arbitrary complex functionals in \(E\).
In general the extension to complex inputs fails even for two by two matrices and even if arbitrary complex tracial functionals are allowed.

For the commutator pairing \(\delta_\rho(x)(y)=\rho(xy-yx)\) at a selfadjoint functional,
\[
              \|\delta_\rho:A\rightarrow E\|
        = \sup_{u\in\mathcal U(A)}\|\rho-\rho^u\|
        = 2\min_{\gamma\in T}\|\rho-\gamma\|.                        \tag{3}
\]
For matrices let \(a_1\le\cdots\le a_n\) and \(b_1\ge\cdots\ge b_n\) be the eigenvalues of the two selfadjoint densities relative to the usual trace.
Then (1) equals \(\sum_i|a_i-b_i|\), attained in a common eigenbasis with those orders.

## Argument

The inequality from left to right in (1) follows from the isometry of conjugation and invariance of \(\gamma\).
We first prove the reverse inequality for normal functionals on a von Neumann algebra.

### The positive case

For any selfadjoint bounded functional \(\ell\) on a von Neumann algebra,
\[
                \|\ell\|=2\sup_{p=p^*=p^2}\ell(p)-\ell(1).
\]
Indeed a scalar phase and the real part allow one to test the norm on selfadjoint contractions.
These are \(2h-1\) for \(0\le h\le1\), and such \(h\) are norm limits of averages of spectral projections by equal subdivisions of the unit interval.
Taking the supremum also over unitaries, [C1265 (1)](Yin_C_A1265_v1.md#decision-reviewed-trace-comparison) gives (2).

Choose a minimizing triple in that same result.
Then \(\rho\le\sigma+\omega,\ \sigma\le\beta+\eta\) and \(\omega(1)+\eta(1)=D(\rho,\beta)\).
Since \(\beta\) is bounded, \(\sigma\) is a bounded normal positive trace.
Here and below identify a bounded weight with its linear extension, obtained by differences on the selfadjoint part and complex linearity.
Traciality of the extension follows by polarization.
The norm formula gives
\[
 \|\rho-\sigma\|\le 2\omega(1)-\rho(1)+\sigma(1),\qquad
 \|\sigma-\beta\|\le 2\eta(1)-\sigma(1)+\beta(1).
\]
The sum is at most (2), proving (1) with a positive minimizer.

### Where positive traces vanish

Express any two normal functionals as [finite complex linear combinations of normal states](../literature/pdf/Bla06--author-2017-02-08.pdf#page=270), using Blackadar III.2.1.3.
Call the sums obtained by taking absolute values of the coefficients \(\varphi,\psi\) respectively.
If there is no nonzero bounded normal positive trace, (2) and the positive case give \(D(\varphi,\psi)=\varphi(1)\).
For every \(\epsilon>0\) the projection formula gives a projection \(p\) and a unitary \(u\) with
\[
                     \varphi(1-p)+\psi^u(p)<\epsilon .
\]
Thus \(\rho\) is close in norm to its compression to \(p\), and \(\beta^u\) is close to its compression to \(1-p\).
For example
\[
           |\rho(x-pxp)|\le2\|x\|\sqrt{\varphi(1)\varphi(1-p)}
\]
by writing \(x-pxp=(1-p)x+px(1-p)\) and applying Cauchy–Schwarz to the positive functionals and to the sum.
The norm of the difference of the two compressed functionals is the sum of their norms.
Indeed contractions in the two corners can be chosen independently, with phases adjusted, and their direct sum is a contraction.
Letting \(\epsilon\) tend to zero proves the sum formula, with zero minimizing for selfadjoint inputs.

### Where positive traces exist

First suppose a faithful normal tracial state \(\tau\) exists.
A normal positive functional is a norm limit of positive normal functionals dominated by multiples of \(\tau\).
Indeed the [truncations of C1256, (2)](Yin_C_A1256_v1.md#bounded-density-coordinates) increase to it and convergence of the masses gives norm convergence.
Writing selfadjoint functionals as real linear combinations of normal states, approximate the two given functionals by selfadjoint ones which both become positive upon adding the same \(K\tau\), for some finite \(K\) depending on the approximations.
The shift leaves the left side of (1) unchanged, and translating the minimizing positive trace back gives (1) for the approximants.
The supremum and the infimum in (1) are each Lipschitz for the sum norm on pairs, by the triangle inequality.
Thus equality with the infimum follows for the given pair.

In general take a maximal disjoint family of nonzero central projections on each of which a faithful normal tracial state exists.
The residual summand admits no nonzero bounded normal positive trace.
Indeed the support of such a trace is central by unitary invariance and supports a faithful restriction.
For instance in a sum of vector functionals the support is the join of the vector supports, so vanishing on a positive element forces it to annihilate the support, as in [C1264](Yin_C_A1264_v1.md#exhaustions).
Over this central decomposition normal functionals are sums of their restrictions with summable norms.
This follows first by additivity for positive functionals and then by linear combination.
The norm equals the sum of the norms by independent contractions on finite sets of summands.
The left side of (1) is therefore the sum of the separate suprema, because one may use independent unitaries.
The infimum on the right is at most that sum by using approximate minimizers on any finite set of summands and zero on a tail with arbitrarily small total norm.
This proves the equality.

### Attainment and passage to a unital algebra

For a von Neumann algebra take a minimizing sequence of selfadjoint normal tracial functionals.
The sequence is norm bounded by the triangle inequality.
Take a pointwise limit along an ultrafilter containing the cofinite sets, obtaining a bounded selfadjoint tracial functional \(\gamma_0\).
Here one can extend the cofinite filter by maximality and take the unique ultralimit in a compact disk for each evaluation.
The sum of the two norms at \(\gamma_0\) is at most the infimum over normal traces, by testing at two independent contractions and taking limits.

Use the [normal summand of the bidual](../audits/literature/Bla06/Yin_U002.md#direct-conversion-to-the-normal-summand).
For a bounded functional \(\ell\) let \(\widetilde\ell\) denote its unique normal extension to \(A^{**}\).
This is isometric, respects adjoints and preserves positivity.
For positivity one can also use equality of the norm and value at the unit for a positive functional, and test the selfadjoint extension on \(1-h\) for \(0\le h\le1\).
A tracial functional extends tracially by separate ultraweak continuity and weak* density of \(A\).
With \(j:A\rightarrow A^{**}\) the normal homomorphism to the normal summand, the map
\[
                            \ell\mapsto\widetilde\ell\circ j
\]
is contractive, preserves the trace identity and fixes normal functionals.
Applying it to \(\gamma_0\) proves attainment in the predual.

Now let \(A\) be any unital complex \(C^*\)-algebra.
Apply the result in \(A^{**}\) to the normal extensions, using the [universal representation and predual identification](../audits/literature/Bla06/Yin_U002.md#exact-source-interfaces).
Restriction gives exactly the desired candidates on the right, with distances unchanged.
The absence of nonzero bounded positive traces passes to the absence of nonzero normal positive traces in \(A^{**}\).

For the left side it suffices to approximate every unitary \(u\) of \(A^{**}\) strongly* in the universal representation by unitaries in \(A\).
Take \(u=\exp(i h)\) with \(h=h^*,\ \|h\|\le\pi\) by bounded Borel functional calculus.
The selfadjoint radius \(\pi\) ball of \(A\) is weak* dense in the corresponding ball of \(A^{**}\).
Indeed a separating weak* continuous real functional on the selfadjoint part is evaluation by a selfadjoint element of \(A^*\), by taking real parts.
Its supremum is the same on both balls by the norm identity above.
For any finite list of vectors, the tuples of images under the smaller ball form a convex set whose weak closure contains the tuple for \(h\).
Its norm closure is the same by separation.
Taking all lists and tolerances approximates \(h\) strongly by a bounded selfadjoint net.
The exponential series then gives strong* approximation of \(u\).
At each fixed element of \(A^{**}\) the conjugates converge strongly on a norm bounded set, hence ultraweakly by [Blackadar III.2.1.4](../literature/pdf/Bla06--author-2017-02-08.pdf#page=270).
Testing at each contraction of \(A^{**}\) therefore bounds the value for \(u\) by the supremum for the unitaries of \(A\), as required.

### Consequences and limits

Left and right multiplication preserve normality in the predual case by Blackadar III.2.1.3.
For unitary \(u\), testing \(\delta_\rho(u)\) at \(yu^*\) gives \(\rho^u(y)-\rho(y)\).
The norm of the commutator pairing is at most \(2\|\rho-\gamma\|\) for every \(\gamma\in T\), since \(\gamma\) vanishes on commutators.
Equation (1) with \(\beta=\rho\) yields (3).

For a matrix density \(X\) the functional norm is the sum of its singular values.
This follows by testing in singular vector bases and using the adjoint polar partial isometry for equality.
All tracial functionals are scalar multiples of the usual trace, by testing matrix units.
For the two ordered lists in the statement, the closed intervals with endpoints \(a_i,b_i\) meet pairwise.
For \(i<j\), the first interval cannot lie strictly above the second since \(a_i\le a_j\), or strictly below it since \(b_i\ge b_j\).
Hence there is a number belonging to all of them.
Taking this scalar as trace density gives the asserted sum by equality in the scalar triangle inequalities.
A unitary matching the ordered eigenbases realizes it.
Restricting to tracial states even for two states could fail.
For two copies of a pure state in \(M_3(\mathbb C)\) the orbit diameter is \(2\) but the sum at the unique tracial state is \(8/3\).

Finally use densities \(X=\operatorname{diag}(1,-1)\) and \(iX\) in \(M_2(\mathbb C)\).
For every unitary \(u\) the squared sum of the singular values of \(X-i u^*X u\) is at most twice the sum of their squares, hence at most \(8\), since the trace of the commutator is zero.
Equality holds at the identity.
In contrast, for any scalar \(c\in\mathbb C\), each of the two trace norm distances to \(cI\) is at least \(2\) by the scalar triangle inequality, with both equal to \(2\) at zero.
This proves the failure for complex inputs.

## Current assessment

[Selected decision](#decision-reviewed-orbit-supremum)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T09:39 |
| status | open |
| reason | The trace comparison gives a candidate variational formula for the farthest orbit distance. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two orbits, attained tracial minimum, commutator norm, no-trace case, matrix formula and complex obstruction. |
| argument | [Argument](#argument) | Positive case, central splitting, approximation, normal projection, unitary approximation and matrix tests. |
| dependency | [C1265](Yin_C_A1265_v1.md#decision-reviewed-trace-comparison) | Conjugate projections and optimal corrections through a trace. |
| dependency | [C1256](Yin_C_A1256_v1.md#decision-reviewed-bounded-densities) | Approximation by positive functionals dominated by multiples of the given trace. |
| dependency | [C1264](Yin_C_A1264_v1.md#decision-reviewed-corner-convergence) | Vector supports and faithfulness on the support. |
| dependency | [Bla06 U002](../audits/literature/Bla06/Yin_U002.md#bla06-u002) | Universal representation, isometric extension, central normal summand and multiplication. |
| dependency | [Blackadar III.2.1.3–4](../literature/pdf/Bla06--author-2017-02-08.pdf#page=270) | Normal functionals as linear combinations of normal states, continuity on bounded balls and stability under multiplication. |

### Decision reviewed-orbit-supremum

| Field | Value |
| --- | --- |
| date | 2026-12-22T09:45 |
| status | proved |
| reason | I accept R1217 and its [attribution checks](../audits/reviews/Yin_R_A1217_v1.md#inputs-and-attribution), including the subsequent comparison of single-input theorem statements in the publisher preview. The orbit distance is a supremum in general, with attainment asserted for matrices. The tracial minimum is attained in both settings. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two orbits, attained tracial minimum, commutator norm, no-trace case, matrix formula and complex obstruction. |
| argument | [Argument](#argument) | Positive case, central splitting, approximation, normal projection, unitary approximation and matrix tests. |
| dependency | [C1265](Yin_C_A1265_v1.md#decision-reviewed-trace-comparison) | Conjugate projections and optimal corrections through a trace. |
| dependency | [C1256](Yin_C_A1256_v1.md#decision-reviewed-bounded-densities) | Approximation by positive functionals dominated by multiples of the given trace. |
| dependency | [C1264](Yin_C_A1264_v1.md#decision-reviewed-corner-convergence) | Vector supports and faithfulness on the support. |
| dependency | [Bla06 U002](../audits/literature/Bla06/Yin_U002.md#bla06-u002) | Universal representation, isometric extension, central normal summand and multiplication. |
| dependency | [Blackadar III.2.1.3–4](../literature/pdf/Bla06--author-2017-02-08.pdf#page=270) | Normal functionals as linear combinations of normal states, continuity on bounded balls and stability under multiplication. |
| review | [R1217](../audits/reviews/Yin_R_A1217_v1.md#finding) | Independent check of both settings, absence of traces, normal projection, commutators, matrix formulas, limitations and all inputs. |
