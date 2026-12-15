---
author: Yin
---

# Independent review of fixed compression for two analytic columns

<a id="finding"></a>
## Finding on the deterministic implication

At 2026-12-15T19:46 UTC an isolated Codex reviewer outside proof development checked the full argument of Yin_C_F0431_v1, including the sufficient condition for the two row sets.
The reviewer used the candidate, the F0012 v4 contract for scope and the F0430 v1 incidence interface, without prior verdicts, development discussion or proposer defenses.
The implication through (4) and the separate row selection assertion both hold for fixed parameters and sufficiently large \(n\).
This finding covers neither production of the input data in the random model nor completion of F0012.

**Row selection.**
For unit directions \(x,y\), the squared distance of their line projections is \(2(1-|\langle x,y\rangle|^2)=2|x\wedge y|^2\).
The cell diameter bound thus puts every row in a cell within the strict wedge test against any one normalized direction in it.
Each coordinate loses a given point with probability \(2/1000\), so the expected loss over eight coordinates is at most \(0.016n\).
After losing at most \(0.02n\), the first group takes at most \(0.21n\) rows by the cell cap, leaving at least \(0.67n\).
Cross-group wedges have modulus at least \(\sqrt2 c^2h/1000\), which suffices for (2).

**Analytic estimates.**
I checked the area submean step directly for scalar holomorphic \(f\).
For \(s>0\), the Laplacian of \(\frac12\log(|f|^2+s)\) is \(2s|f'|^2/(|f|^2+s)^2\ge0\).
The radial derivative of its circular mean is the integral of this Laplacian over the enclosed disk divided by the circumference.
Radial averaging and passage down to \(s=0\) give the required inequality, with locally integrable logarithms at isolated zeros and the identically zero case immediate.
This verifies the elementary analytic input without relying on an external theorem about the random model.

Each admissible edge has constant coefficients and hence a holomorphic numerator bounded by \((1+n^{B+\delta})e^{2\xi n}\le e^{3\xi n}\).
The wedge of the transformed rows is \(b_{il}\det C\), with \(e^{-2\xi n}\le|\det C|\le e^{2\xi n}\).
The edge's good fraction is at least \(0.999\cdot0.99>0.98\) in the normalized disk.
On each radius-\(1/2\) disk used in (5), the bad fraction is therefore at most \(0.08\).
The upper bound on the mean log modulus divided by \(n\) is \(-0.23\alpha+2.08\xi\le-\alpha/5\).
This holds separately for every edge, with no intersection of good sets.

**Cover and projection.**
For either anchor set, a deficient set of size at least \(\eta n\) would receive strictly fewer than \(n\cdot n^{1-\chi}\) edges.
For \(m\ge\eta n\) remaining nondeficient sites, the number of pairs counted with site multiplicity is at least \(m n^{2-2\chi}\).
Averaging over at most \(n^2\) pairs and deleting the covered sites yields at most \(\eta^{-1} n^{2\chi}\) groups.
The two exceptional sets and the final remainder together cost less than \(3\eta n\) axes.

For a fixed unit vector in a group span's orthogonal complement, the conjugated coefficients in \(w\) annihilate both coefficient families exactly.
The two wedge bounds follow from (5) and \(\|v\|_1\le\sqrt n\), even if anchors or pool sites occur in the group.
The identity \(d_{ik}w=(P_i\wedge w)P_k-(P_k\wedge w)P_i\) gives (6) since \(\xi<\alpha/30\).
At \(z_0\), (2) and the determinant upper bound give \(|d_{ik}|\ge e^{-3\xi n}\).
The radius-\(3/4\) disk there lies in the unit disk and contains \(D_{1/2}\).
Submean bounds the average nonnegative deficit there by \(5\xi n\), hence by \(45\xi n\) on any of the smaller radius-\(1/4\) disks by the area ratio.
Subtracting \(\log|d_{ik}|\) almost everywhere in (6) and applying submean to each component of \(w\) gives the claimed exponent even at determinant zeros.

Each group contributes at most \(2|U|\) dimensions.
The component bounds are uniform in the fixed test vector, so taking the dual supremum for each column and summing over the disjoint groups bounds the residual Hilbert–Schmidt norm by
\[
    (2\eta^{-1}n^{2\chi})^{1/2}e^{(-\alpha/6+45\xi)n}\le e^{-\alpha n/10}.
\]
A full group span has zero residual.
Adding the unused axes gives the stated dimension bound with error at most \(2\eta^{-1}n^{\delta+2\chi}\).

**Source and interface scope.**
The incidence assumption is explicit in F0431, so its proof is independent of the proof of F0430.
With normalized area on \(\Omega\), F0430 (4) has the required form for \(\zeta\le0.01\) and common admissible \(\eta,\delta,\chi,\alpha\).
The signed ratios in its fixed lists have size at most \(n^{2C}\), allowing coefficient exponent \(2C+1\) even after combining a bounded number of terms.
Its almost-everywhere good rows can be selected at a point of \(D_{1/16}\cap\Omega\) since \(1/256>0.001\).
Applying that result still requires its graph, probability, polynomial row bounds and move hypotheses, and the analytic factorization and bounds of F0431 must be supplied separately.
I found no unsupported source input to the deterministic implication.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Compression](../../claims/Yin_C_F0431_v1.md#statement) | All hypotheses, quantifiers and both bounds in (4). |
| [Finding](#finding) | [Separated rows](../../claims/Yin_C_F0431_v1.md#panels) | Projection metric, translated cells, sizes and uniform separation. |
| [Finding](#finding) | [Numerators and pairs](../../claims/Yin_C_F0431_v1.md#proof) | Area estimate (5), incoming counts, greedy assignment and exceptions. |
| [Finding](#finding) | [Denominators](../../claims/Yin_C_F0431_v1.md#division) | Orthogonality, (6), zeros, disk estimates, dimension and simultaneous norm bound. |
| [Finding](#finding) | [Change test](../../claims/Yin_C_F0430_v1.md#statement) | Conditional match of (1), (2) and (4) to the row and incidence hypotheses only. |
