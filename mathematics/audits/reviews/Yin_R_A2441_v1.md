---
author: Yin
---

# Independent review of singular values and flows in networks with feedback

## Finding

At 2026-12-29T22:14 UTC I completed an independent mathematical review for Yin of the whole statement and argument in [C2469 v1, initial decision](../../claims/Yin_C_A2469_v1.md#decision-initial).
I found the proof valid, including the distinction between relays chosen for one flow value and the estimates simultaneous in that value.
I worked in a separate agent context with no role in developing the proof.
I received the fixed proposal, read the necessary dependency texts and formed my findings without prior reviews of this argument, development discussions or author defenses.

### Flow duality and the fixed relays

The residual reachability argument applies to real capacities, including zero.
An edge leaving the reachable side is saturated and one entering is empty, so conservation gives equality with the cut capacity.
Each edge leaving the source side contributes its own entire matrix to the corresponding cut of C2459 v2, and loops contribute to no cut.
This proves the claimed rank conclusions.

In (8) the hypograph projected to imbalance and height is closed by compactness in the flow variables.
Strict separation survives a sufficiently small increase in the height coefficient since the rewards are bounded above.
Thus even an infeasible value or a forced infinite loss gives infimum \(-\infty\).
The sign of the edge shift is head minus tail, and the sink term subtracts \(s\phi_w\).
The positive part integrates exactly over an initial interval, which identifies \(B_s^+\) with \(D(s)\).
The row factors for general \(d_i\) add precisely the shifts at the heads.
C2468 gives the claimed \(60(M+N)\) allowance, or \(27(M+N)\) for the weighted \(H\).
Subtracting at zero costs at most twice the allowance since the zero flow and bounded rewards give finite \(D(0)\).
The acyclic expansion and the integral border of C2459 v2 apply at \(d_i=1\).

Averaging finitely many maximum flows preserves positive slack simultaneously on all edges of infinite loss that can each be left slack.
Strictly shorter positive prefixes have finite loss.
In (4) taking suprema of \(us+F_s\) preserves the uniform errors at both scales, and the common denominator cancels.
For contractions the best unrestricted reward is zero.
If the minima stay bounded as \(u\to\infty\), the penalty forces the minimizing flow values to tend to \(r\).
Compactness gives a limiting maximum flow along a subsequence realizing the lower limit of the minima, and lower semicontinuity bounds its loss by that limit.
Together with testing full flows this gives the infinite endpoint and the uniform criterion, including rank zero.

For (5) the logistic fractions realize every interior mass by strict monotonicity and dominated convergence.
At full mass the shifted integrand after subtraction decreases to the edge logarithm from an integrable upper bound, even for infinite loss.
The zero endpoint follows by convergence to zero, and zero rank contributes nothing.
At finite optimum the integrated deficit bounds the squared \(L^2\) distance by the curvature of half the entropy.
Conservation cancels the potential terms except \(s\phi_w\), giving the asserted uniqueness and convergence for every minimizing sequence.

### Arbitrary contractions and realization

An admissible inverse has finite positive logarithm.
Applying HS07 in a normalized corner and restoring its trace mass justifies elimination even for a singular compressed transfer, since the full determinant counts its kernel.
The shears and their inverses lie in the logarithmic ring, and sign conjugacy gives logarithm zero.
Polar identification and central splitting allow leading projections of the required trace whenever the leading integral is finite.
For other equivalent projections compression can only decrease each singular value.

Scaling the border adds \(s\phi_w\), since all internal trace contributions cancel.
The contraction composing the scaled edge matrix cannot increase \(L_+\).
The horizontal factor has singular value \(\sqrt2\) on \(M\) units of trace and no other singular value above one.
For the vertical factor, \(W+jj^*\) dominates both the squared modulus and the identity.
After factoring out \(W\), the added positive contraction has rank at most \(M\), costing at most another \(M\log(2)/2\) in the half trace logarithm.
C2452 permits adding the two costs.
The identity loop with relay \(-I\) attains the full allowance at zero flow.
In a topological ordering every edge acts once and bypass spaces carry identities, giving the sharper acyclic estimate.

For the lower bound equal scalar traces alone need not give equivalence in the original algebra.
The two cuts for the single fresh relay have exactly those traces, so the polar part of its compression gives equivalence in the enlarged group.
The successive extensions preserve torsion-freeness.
With the final independent circle the denominator has nonnegative full logarithm by the regularized mean inequality.
The rows on \(I-P\) permit identity elimination.
After the unitary change on \(P\), the constant term between the remaining spaces is the direct sum of selected edge maps followed by the internal isometry.
Its full logarithm is \(D(s)\).
Conjugating the circle parameter preserves its measure.
The regularized logarithms decrease from a common upper bound, giving the mean inequality without a bounded inverse assumption.
This proves realization at each finite optimum.

The path and parallel formulas follow from conservation and selection at a common threshold, allowing ties.
For (7) the base enlargement precedes the wreath product, preserving the original lamp law.
The two middle projections are scalar of trace \(s\), so C2449 gives full rank on those spaces and loss at most \(\log 2\).
Multiplication of the selected maps gives the outer compression, and the acyclic bound covers also an infinite loss.

### Sources and limits

I checked the cited interfaces against the indicated Claims and source records.
HS07 supplies the logarithmic ring and multiplicativity, and APS17 supplies only a planar comparison under additional hypotheses.
The initial text proves the max-flow min-cut theorem locally but lacks an attribution for this known result.
A checked reference for the finite directed case with real capacities remains a bibliographic follow-up for that text.
There is no unresolved mathematical reliance on such a citation.
I did not re-audit the underlying Claims or original papers, assess novelty or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2469 statement](../../claims/Yin_C_A2469_v1.md#statement) | All network hypotheses, quantifiers, flow values, estimates, endpoints and specializations. |
| [Finding](#finding) | [C2469 argument](../../claims/Yin_C_A2469_v1.md#argument) | Whole proof including (8), both bounds, fixed relays, losses, entropy and the scalar lamp. |
| [Finding](#finding) | [C2468](../../claims/Yin_C_A2468_v1.md#decision-reviewed-trace-balance) | Potential objectives, row weights and uniform constants. |
| [Finding](#finding) | [C2459 v2](../../claims/Yin_C_A2459_v2.md#decision-reviewed-network-cuts) | Cuts, admissibility, transfer rank, border, elimination, circle mean and fresh relay equivalences. |
| [Finding](#finding) | [C2452](../../claims/Yin_C_A2452_v1.md#decision-reviewed-scalar-pivots) | Composition of positive logarithms and splitting before the wreath extension. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#maps-between-subspaces) | Trace normalization on equivalent corners and the shear argument. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Propositions 2.5 and 2.6 for finite positive logarithms including vanishing determinant. |
| [Finding](#finding) | [C2449](../../claims/Yin_C_A2449_v1.md#decision-reviewed-random-rows) | Two scalar projections of equal trace and a single origin lamp. |
| [Finding](#finding) | [APS17](../literature/APS17/readme.md#yin) | Contextual comparison with (3), (6)–(8) and Proposition 2 only. |
