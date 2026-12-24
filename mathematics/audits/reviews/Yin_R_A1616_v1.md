---
author: Yin
---
# Inverse diagonal moments and the low spectrum on Bernoulli sites

## Finding

At 2026-12-24T12:39 UTC I independently checked the full statement and argument of [C1656 v1 through its initial decision](../../claims/Yin_C_A1656_v1.md#decision-initial) for Yin.
I was an isolated reviewing agent with no role in developing the proof.
I received the fixed proposal and consulted its mathematical prerequisites at the invoked scope, without proposer discussions, defenses or prior findings on the proposal.
The proof establishes (1), almost sure injectivity and (2), including the application to the smooth examples.

### The two independent costs

For a selected \(g\) and \(B=A+sI_Y\), the minimum under \(w(g)=1\) is attained at \(B^{-1}\delta_g/\langle B^{-1}\delta_g,\delta_g\rangle\) by Cauchy–Schwarz.
Finite coordinate truncations preserving \(g\) approximate its energy since \(B\) is bounded.
Each fixed finite competitor bounds the limiting minimum from above by its unshifted energy, and the unshifted infimum bounds every shifted minimum from below.
This proves the reciprocal formula even when the limit of inverse diagonals is infinite.

Spectral truncation gives the stated lower form on the two families of cosets with positive weights \(\beta_i\).
In the [coset tree](../../claims/Yin_C_A1653_v1.md#ordering-by-removal-times), a cycle would give a nonempty reduced alternating word for the identity.
Deleting \(g\) therefore splits the vertex sum into the two costs in (4), each with the same prescribed entering coefficient.
The infima are measurable by countable approximation with rational complex coefficients.
The two sets of available bits are disjoint and exclude \(g\), so conditioning on its selection preserves independence.

### The one-coset bound

For each other incident edge \(h\), the bit of \(h\) and all bits strictly beyond it form a block disjoint from the corresponding blocks for the other neighbors.
Right translation preserves the coset projections and the laws of these blocks, so membership in \(F\) is independent across neighbors with common probability \(x=q\mathbb P(U_{g,3-i}<a)\).
This argument also works at vertices of infinite degree.
For the [loss estimate](../../claims/Yin_C_A1653_v1.md#one-coset), adding a fresh root bit gives a stationary mask \(J\).
The projection onto the closure of the range of \(R_iJ\) lies under \(R_i\) and has expected diagonal at most \(x\) by polar decomposition and the [stationary trace](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths).
Deleting the root can only reduce the loss.

Since \(R_i^{1/2}=R_i\), loss at most \(\epsilon_i\) leaves squared distance at least \(p_i-\epsilon_i=d_i\), with \(p_i\) now the trace of the cutoff projection.
Neighbor coefficients outside \(F\) of norm \(b\) reduce the residual norm by at most \(b\).
Their entering coefficients scale the disjoint branch costs by their squared moduli, giving at least \(ab^2\) in total.
Minimizing over \(b\ge0\) gives (5) at \(b=\beta_i\sqrt{d_i}/(\beta_i+a)\).
Markov's inequality then yields (6), including the strict lower-tail convention.

### Moments and trace

The strict inequality \(\gamma<\eta\) gives \(\theta^2((r_1-\epsilon_1)(r_2-\epsilon_2))^{-\gamma}<1\), so increasing the cutoff traces to the support traces permits (3).
Here \(0<D,\theta<1\).
Two iterations of (6) cost the factor \(\theta\), while the reciprocal thresholds obey \(a_{2k+2,i}^{-1}=D^{-1}a_{2k,i}^{-1}+C_i\) with \(C_i=(D\beta_{3-i})^{-1}+(d_i\beta_i)^{-1}\).
Thus \(D^k/a_{2k,i}\le 1+C_iD/(1-D)\), giving a common \(c>0\).
The event \(V_g>c^{-1}D^{-k}\) forces both costs below their respective thresholds.
Their independence gives the square \(\theta^{2k}\), and the contribution from successive intervals to the conditional moment is bounded by
\[
 c^{-\gamma}D^{-\gamma}\sum_{k\ge0}(\theta^2D^{-\gamma})^k.
\]
The part below the first threshold is bounded as well.

A kernel component at a selected coordinate contributes its squared norm divided by \(s\) to the shifted inverse diagonal.
Countability therefore excludes a nonzero kernel almost surely.
For \(0<\gamma\le1\) with \(\gamma<\eta\), concavity on the unit spectral measure gives the diagonal bound by \(V_g^\gamma\).
The restricted trace includes the root selection indicator, hence is bounded in the limit by \(q\) times the conditional moment by monotone convergence.
Integration of \(\mathbf1_{(0,u]}(\lambda)\le u^\gamma\lambda^{-\gamma}\) on the positive spectrum gives (2).

### Example and sources

In the [smooth construction](../../claims/Yin_C_A1654_v1.md#half-circles-and-injectivity), the rapidly decaying series is positive precisely on the open right semicircle, giving both support traces \(1/2\).
The centered symmetries have product with vanishing nonzero moments by bounded trigonometric approximation and reduced words.
The average of its first \(n\) powers has squared \(L^2(\tau)\) norm \(1/n\), excluding a common kernel by faithfulness.
Intersecting one kernel with the other factor's spectral region \(\Re z\le1/(4j)\) gives trace at least \(1/(4\pi j)\) and form bound \(e^{-j^2}/2\) for the weighted sum there.
The spectral mass up to \(e^{-j^2}\) is at least this trace by the projection dimension inequality, so the negative logarithmic integral diverges.
For every \(0<q<1/2\), choosing \(q<\epsilon_i<1/2\) gives a positive admissible exponent.

The cited project arguments supply the required inputs, and I found no missing substantive source attribution.
This review covers the invoked interfaces and the full new argument only, with no conclusion on the other comparison results or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1656_v1.md#statement) | All parameters, inverse diagonal moments, injectivity, restricted trace estimates and smooth examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1656_v1.md#argument) | Full proof from spectral truncation through the two branch estimates, iteration, spectral integration and example. |
| [Finding](#finding) | [C1653 v1](../../claims/Yin_C_A1653_v1.md#decision-reviewed-free-factor-comparison) | Factor conventions, right cosets, tree and one-coset loss bound for the cutoff projections. |
| [Finding](#finding) | [C1654 v1](../../claims/Yin_C_A1654_v1.md#decision-reviewed-free-group-examples) | Smooth cyclic multipliers, support traces, injectivity and divergence of the full-group logarithm. |
| [Finding](#finding) | [C1414 v1](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) | Expected root trace and range projection dimensions used in the loss estimate. |
