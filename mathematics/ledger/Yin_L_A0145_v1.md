---
author: Yin
---

# Which classical conditional expectation theorems survive with intersection dimensions?

On 20 December 2026 UTC the main research agent for Yin tested [S82](../strategies/Yin_S_A0082.md#route) for [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones).
For a positive integrable affiliated matrix \(Y\) and a projection \(W\) in the coefficient ring, integrate the dimensions of intersections of its image with the upper spectral subspaces of \(Y\).
Call the result \(m_Y(W)\).
For a rank-preserving algebra map the image of \(W\) here means the range of the resulting idempotent.
At level \(t>0\) the largest maximizer of \(m_Y(W)-t\dim W\) defines the upper cut of a positive element \(D_B(Y)\).

## The test that fails

[C984](../claims/Yin_C_A0984_v1.md#decision-reviewed-conditional-refinement) and [R942](../audits/reviews/Yin_R_A0942_v1.md#finding) recover ordinary conditional expectation of nonnegative functions in the scalar setting and give the sharp refinement estimate.
In the usual inclusion of finite von Neumann algebras with bounded \(Y\), agreement of the second moment with that of the ordinary conditional expectation is equivalent to commutation of that expectation with \(Y\).
The tower identity fails even with diagonal trial algebras in dimension three.
For the projection onto the line through \((1,1,0)\), direct conditioning to diagonal matrices with last two entries equal gives \(I/3\).
Passing first through the full diagonal gives \(\operatorname{diag}(1/2,1/4,1/4)\) at the same endpoint.
Thus maximal and convergence estimates must retain the original intersection functional along a chain.

## Two tests that survive

[C985](../claims/Yin_C_A0985_v1.md#decision-reviewed-doob) and [R943](../audits/reviews/Yin_R_A0943_v1.md#finding) give the sharp Doob power and entropy bounds on the spectral supremum for a chain with endpoints.
For the ratio \(r\) of its first moment to the common positive mass, \(r-1-\log r\) is bounded by the entropy increase divided by that mass.
Both this estimate and the power bound retaining the initial term are attained on scalar chains.
[The classical inequalities](../audits/literature/ABP%2B13/readme.md#yin) use ordinary conditional expectations.

[C986](../claims/Yin_C_A0986_v1.md#decision-reviewed-two-directions) and [R944](../audits/reviews/Yin_R_A0944_v1.md#finding) prove convergence in both directions along monotone sequences, including almost uniform convergence and integrated rank convergence of the cuts.
Except at the possible nonunique limiting levels, the meet of the tail joins and the join of the tail meets agree with the limiting projection.
This recovers the [ordinary scalar limits](../audits/literature/Kni09/readme.md#yin) in the commutative test.

## Why this matters for the graph rank

In [L144](Yin_L_A0144_v1.md) the two optimization problems can differ on the same tracial graph.
For one analytic optimizer at an edge of width \(b_e\), let \(g_c\) be the gain in the second moment of its conditional operator on passing from the edge coefficients to the vertex coefficients at incidence \(c\).
[C987](../claims/Yin_C_A0987_v1.md#decision-reviewed-incidence-defect) and [R945](../audits/reviews/Yin_R_A0945_v1.md#finding) bound the gap by half the sum of \(\sqrt{b_e g_c}\) over all incidences.
The gain vanishes everywhere on a specified extreme optimizer precisely when that optimizer belongs to the edge rank closures.
This gives rank equality in that case, with no converse from equality of numerical ranks alone.
On a group graph with integral vertex ranks every incidence system of widths at most one has integral regular rank.
The increase of width in linearization is a real restriction.
[L146](Yin_L_A0146_v1.md) gives a sharp width-two example with a different tracial law.
