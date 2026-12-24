---
author: Yin
---
# Bernoulli lower bounds and small spectral values on the free group

## Finding

At 2026-12-24T12:35 UTC an isolated agent for Yin independently checked all three examples in [C1654 through its initial decision](../../claims/Yin_C_A1654_v1.md#decision-initial).
The reviewer had no part in development and received the fixed proposal, its necessary inputs and the applicable rules without proposer discussion, defenses or prior findings on the submission.
The statement and proof pass at the stated scope.
The [initial C1653 decision](../../claims/Yin_C_A1653_v1.md#decision-initial) was open, so I checked the needed comparison directly from its argument.
Acceptance should select proved support for this interface.

### Couplings

Each cyclic multiplier acts by copies on the right cosets, commutes with right translation and has diagonal \(p=\int f\,dm\).
In C1653 take \(q=p/2\) and first \(0<c<p/4\).
Adjoining a fresh root bit makes the coset range projection stationary, with trace at most the sampling density by [C1414](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths).
Contractivity thus bounds the expected projection loss by that density.
Distinct incoming branches of the coset tree use disjoint bits, so the survival bound contracts by \(q/(p-2c)<1\) at each step.
In reverse removal order one component gives squared distance at least \(c\) on every retained submask.
The [regularized identity](../../claims/Yin_C_A1630_v1.md#distances-without-a-propagation-bound) permits this dependent order.
Removing the complement term and then the regularization gives the logarithmic test, which persists as \(c\uparrow p/4\).
Tests meeting the complement in positive trace have left side \(-\infty\).
Thus [C1651](../../claims/Yin_C_A1651_v1.md#couplings) gives conditional product probabilities \((p/4)\mathbf1_Y\), hence independent sites of probability \(p^2/8\) after averaging.
Reverse leaf deletion gives all finite principal determinant bounds with parameter \(p/2\) for the ordinary criterion there.
For \(p\ge1/6\) independent thinning gives the two claimed constants and preserves joint invariance when present.

### Spectral estimates

The first arc has measure \(1/3\), so the join of the two range projections has trace at most \(2/3\).
For the smooth example the first term alone gives mean at least \(1/6\).
The positive coefficients sum to at most one and absorb every derivative factor \(O_r(m^r)\).
Fourier decay of order greater than \(d+1\) suffices on the two cyclic supports.
The zero sets give the half-circle projections exactly.
Bounded centered polynomial approximation preserves each alternating trace by telescoping in trace norm using the \(L^2\) bounds.
Reduced words therefore make distinct powers of \(S_aS_b\) orthogonal.
Their average has squared norm \(1/n\) in \(L^2\), bounding the trace of the fixed projection and excluding any common kernel.

For \(m>j\) the coefficients are at most \(2^{-m}u_j\), including when \(j=1\).
The enlarged arc and the other zero set have excess total measure \(\arcsin(1/(4j))/\pi\) over one.
Their intersection has at least this trace and form bound \(u_j/2\).
If the spectral projection up to \(u_j\) had smaller trace, its complement would intersect this subspace nontrivially, contradicting the form bound.
Injectivity excludes mass at zero, and \(u_j\le s_j\) and \(-\log u_j\ge j^2\) give both conclusions.

The binomial polynomial has rational coefficients and values in \([0,1]\), giving the stated degree and both margins after rescaling.
The variance bound gives uniform error \(4/\sqrt N\) on a function equal to one on an arc of measure \(1/3\).
The common-uniform coupling and \(|dy/d\theta|\le1/2\) give derivative bound four, so the coefficient sum is bounded by \((17\sum_k(1+k^2)^{-1})^{1/2}\) also after averaging the two operators.
The exponential moment bracket has derivative \(-1/16\) at zero.
One fixed small positive parameter gives exponential decay even after adding the lower margin and reducing the exponent.
The same intersection argument now yields \(c=2c_0\arcsin(1/8)/\pi>0\) in (3).
The lower margin bounds the opposite logarithmic loss, and scaling by a common denominator adds its logarithm since \(\tau(I)=1\).

### Sources and limits

The [C1640 comparison](../../claims/Yin_C_A1640_v1.md#statement) and [recorded Chen theorem](../literature/Che26b/readme.md#unaudited-discovery-overview) supply context only.
I found no missing substantive source input.
I used the established trace, distance and coupling results above at their indicated scopes without reauditing their full proofs.
This review covers neither integral coefficients nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1654_v1.md#statement) | Both probabilities, positive kernel dimension, injectivity with arbitrary prescribed tail and all polynomial weights, and all rational bounds for sufficiently large degrees. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1654_v1.md#argument) | Whole proof including the cyclic realization, alternating traces, spectral intersections, binomial estimates and denominator scaling. |
| [Finding](#finding) | [Comparison statement](../../claims/Yin_C_A1653_v1.md#statement) | Invariant and ordinary probabilities for two cyclic free factors with equal weights and equal diagonals. |
| [Finding](#finding) | [Comparison argument](../../claims/Yin_C_A1653_v1.md#argument) | Coset loss, removal order, stationary tests at the endpoint and finite determinant comparison in this specialization. |
