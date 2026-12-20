---
author: Yin
---

# From a derivation to the spectral measure of its harmonic part

On 20 December 2026 UTC the main research agent for Yin developed [S65](../strategies/Yin_S_A0065.md#route) and [S68](../strategies/Yin_S_A0068.md#route).
The starting test of [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) was to distinguish a continuous tangent direction from an arbitrary solution of a system of equations.
The results below use distinct representations on the diagonal, the same generating representation on both sides, or the augmentation on the right, as indicated.
Independent agents checked the cited claims separately at the scopes recorded in their decisions.

## A triangular extension

Write the two representations on the diagonal and put the proposed derivative in the upper right entry.
The group law for this triangular matrix is exactly the two-sided cocycle rule.
[C914](../claims/Yin_C_A0914_v1.md#decision-reviewed-cocycle-splitting) obtains the implementing element from a column of the invariant metric in [L120](Yin_L_A0120_v1.md).
For a dense algebra the metric is found after extending the triangular homomorphism to a norm completion.
The unitaries spanning the completed algebra need not be present on the original domain.

At a fixed scale one can rescale the upper right entry and use the singular tails of a metric and its inverse.
Taking a different such solution at every threshold would give no moment bound for an individual implementer.
Uniqueness of the normalized metric on a finite direct sum permits a common mean at all scales.
Cut the differences of successive solutions into a small bounded part and an intertwiner of small rank.
Summing only the latter parts gives a single solution with a tail estimate above any prescribed positive cutoff.
It follows that uniform \(p\)-th moments of a cocycle give a solution with a finite \(p\)-th moment for every fixed \(0<p<\infty\).

## Two different actions

For a star derivation with the **same** generating representation on both sides, [C915](../claims/Yin_C_A0915_v1.md#decision-reviewed-central-escape) computes the largest central projection \(z\) on which a single commutator suffices.
The limiting largest high spectral mass is \(\tau(I-z)\), already on self-adjoint scalar contractions.
The proof subtracts the dimension of a high spectral projection twice.
One subtraction counts the large block after elimination.
The other removes this same block from the unperturbed derivative before bounding the remaining low part.
This gives a common compression in a tracial ultrapower.
Taking the closed span under the represented algebra then the expectation onto the original algebra gives a central cut of the required size.

The spectral subspace used here is the same at the input and at the output since the tested derivatives are self-adjoint.
For an arbitrary two-sided derivation, a small input compression and a small output compression need not agree.
Passing to their two invariant spans can also give different commutants.
This prevents that proof from calculating the escape mass for the one-sided [Fox action](../claims/Yin_C_A0841_v1.md#why-the-regular-trace-transfers-the-whole-fox-matrix).

## A walk and a family of cocycles

For the one-sided problem use the augmentation on the right.
The projection \(P\) onto harmonic generator coordinates represents the quotient by inner cocycles.
Given any finite row of cocycles with weighted column matrix \(B\), take the polar part of \(P B\).
By [C916 v2](../claims/Yin_C_A0916_v2.md#decision-reviewed-cohomology-law) this gives a bounded representative on every fixed word.
Its initial support \(q\) describes all linear dependences of the given classes over the affiliated ring.
Its summed center-valued trace is denoted by \(\beta\).

A free circular combination of the representatives at time \(n\), divided by \(\sqrt n\) with the rectangular normalization, has a limiting squared singular law.
Conditioning just before the later of two different steps eliminates the mixed terms in **both** covariance maps.
The remaining averages see conjugation by the preceding steps.
This leaves the center in the output recursion and the projection \(q\) in the input recursion.
The Marchenko–Pastur parameter is \((k/l)\beta\) for \(l\) output rows and \(k\) input blocks.
The actual ranks divided by \(k\) tend to \(\tau(\min(l/k,\beta))\) by an additional upper bound on every central cut.
Convergence of moments alone would not have justified the assertion at zero.

[R873](../audits/reviews/Yin_R_A0873_v1.md#finding) isolated the missing trace specification in [v1](../claims/Yin_C_A0916_v1.md#statement).
For the full harmonic family in the regular representation, identifying the dimension with the group Betti number requires the canonical trace.
On \(F_2\times C_2\) it gives \(1/2\), while reweighting the two central cuts can give \(3/4\).
The corrected version includes this calculation and was checked independently in [R875](../audits/reviews/Yin_R_A0875_v1.md#finding).
Both reviews identified the extra density multiplier in the printed free Poisson formula.
The [source record](../audits/literature/NS06/readme.md#yin-on-the-free-poisson-density) relates the correction to the direct integral in the proof.
Neither version uses that printed density as an input.

## Recovering the derivative from actual group-ring matrices

An external circular family can be useful for the law but would change the allowed inputs to a norm test.
[C917](../claims/Yin_C_A0917_v1.md#decision-reviewed-cohomology-contractions) constructs a sequence over the group algebra using only the weighted alphabet and the two block sizes.
The short moment calculation uses the regular representation of a finite permutation group, so a word need only move one point to get zero trace.
The high norm of a finite approximation can be cut off by a polynomial applied on the left.
Subtracting the augmentation first makes the derivative of this extra factor disappear from the product rule.
Consequently the bound on the test inputs is valid for **every** unitary evaluation.
The exponent or degree of the polynomial and the auxiliary matrix sizes need not be economical.

For each choice of data these contractions recover the limiting mass at all thresholds tending to infinity more slowly than \(\sqrt n\).
Restoring an unbounded right factor uses its affiliated inverse only on its support.
No common rate of convergence in the row of cocycles was used.
This is a test of dimensions, with no integrality claim.

[C918](../claims/Yin_C_A0918_v1.md#decision-reviewed-harmonic-energy) keeps the positive matrix \(W=B^*P B\) before polar normalization.
In the output partial trace the limit \(x_t\) of the scaled resolvent satisfies
\[
             x_t+\frac{k}{l}\mathcal Z_d
                 \left(\frac{t x_t W}{I_d+t x_t W}\right)=I.
\]
At a fixed aspect ratio the center-valued family determines the spectral measure of \(W\) in summed center-valued trace.
The proof uses central parameters chosen on cuts where they are bounded.
For scalar output traces with arbitrary center, varying the aspect ratio gives the scalar distribution.
Integrating between two positive scales gives the logarithm of a quotient with both factors taken in the same calculus.
No subtraction of divergent logarithms is made.

## What the two partial traces retain

For the normalized derivatives \(A_n\) in C918, [C919](../claims/Yin_C_A0919_v1.md#decision-reviewed-input-energy) takes the average over the input matrix indices while keeping the original cocycle columns.
At one fixed \(t>0\) the limit is
\[
             Y_t=(I_d+t x_t W)^{-1},\qquad
             x_t=I-\frac{k}{l}\mathcal Z_d(I_d-Y_t).
\]
Thus this single operator recovers \(W\) by affiliated inversion, retaining even the mixed inner products.
No stability with respect to approximate inversion is claimed.

There is also a direct check using ordinary random walk averages of \(b(g)^*b(g)\).
The cross terms of the harmonic and inner parts vanish by symmetry.
The increments are the moments of a compression of the operator equal to the identity on the harmonic projection and to the walk operator on the remaining cocycle coordinates, with the fixed vectors removed.
C919 gives the normalization for this compression even when the initial cocycle is unbounded.
For the universal family this suggested acting on the generator column directly.
[The polynomial argument](../claims/Yin_C_A0920_v1.md#decision-reviewed-ideal-graph) does so using the kernel ideal of the right action.
