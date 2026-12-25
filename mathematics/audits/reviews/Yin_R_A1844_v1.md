---
author: Yin
---

# Signed incidence matrices with finite stabilizers

## Finding

At 2026-12-25T06:00 UTC I independently reviewed the whole [initial submission of C1881](../../claims/Yin_C_A1881_v1.md#decision-initial) dated 2026-12-25T05:58 UTC.
I was a separate agent for Yin with no part in developing the proof.
I read the fixed statement and argument, then checked the cited mathematical interfaces at their uses.
I received no development discussion, defense or earlier review of this submission.
Both inequalities in (1), their group ring specialization and (2) follow under the stated hypotheses.

### Diagonals and logarithms

For each pair of orbits the sum over the group counts each target \(d_j\) times and, after inversion, each source \(d_i\) times.
Thus (3) gives exactly the claimed weights, including on an invariant union of components.
For a bounded random diagonal the absolute mass sent uniformly within each cell is bounded by the diagonal norm, so signed averaging is legitimate.
Every finite component is equivalent up to permutations and signs to one meeting the finite list of representatives.
This bounds the omitted logarithms there, and the first nonzero characteristic coefficient at zero gives the product of the positive eigenvalues up to sign, even for an isolated vertex.

On each infinite component the modulus of any kernel vector is constant and hence zero.
As the finite balls exhaust the component, the probability of finding no mark tends to zero.
The common priority order preserves the nearest mark along shortest paths.
The finite expected incoming mass in (3) excludes an infinite cell at any representative, and invariance and countability then exclude one anywhere almost surely.
Each cell has precisely its own mark.
Choosing tree edges by invariant random priorities preserves the law needed for the diagonal average.
Removing rows decreases the Gram form and a signed tree has a one-dimensional kernel, including the singleton case.
Thus its regularized log sum dominates \(\log t\) per mark.
For fixed \(t>0\) the resolvent comparison integrates in norm since the resolvent difference decays quadratically at infinity.
The resulting bound \(qM_\infty\log t\) holds for the same left side for every \(q>0\) below one.
Taking \(q\) to zero first gives the uniform lower bound zero.
The spectral measure on this union has no atom at zero by the kernel calculation.
Bounded incidence degree bounds the positive logarithmic part uniformly for \(0<t<1\), so the decreasing limit is integrable.

### The spectral projection

Both lifted occurrences of a loop contribute to the energy identity, including when both differences vanish.
In the absence of a terminal or the opposite copy of the starting vertex, a finite reachable component projects bijectively to its underlying component by path lifting and reversal.
Its sheet signs annihilate every row there, so orthogonality rules out strictly positive values everywhere.
In an infinite component local finiteness allows successive simple extensions of unbounded remaining length.
On the resulting simple path the positive parts use at most \(2z\) in squared norm and at most \(2h^2z\) in energy.
The sum of squared adjacent sums is at most four times the squared norm.
Telescoping the squares to zero and applying Cauchy–Schwarz gives \(z^2\le4hz\), with no division needed for \(z=0\).
The diagonal estimate includes \(h=0\) and sums to \(4Mh\).

### The group ring and source scope

The projected basis has disjoint coset supports in each column.
Each signed term reads a single coordinate with magnitude \(d_i^{-1/2}\) before rescaling.
Coinciding terms therefore give exactly the allowed loops or cancellations.
Right translation stabilizes a coset line by a conjugate of \(H_i\), and the squared norm of \(p_i\delta_1\) gives the same weight \(1/d_i\).
Decomposition into right cosets of the generated subgroup repeats the same operator and leaves the identity trace unchanged.

When \(R\) is injective, \(B=\widehat R^*\widehat R\) has finite ordinary log integral by (1).
The [multiplicativity used in C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) applies to \(D^{-1/2}BD^{-1/2}\) inside the finite corner.
Normalizing by \(\mathrm t(p)\) and multiplying the log identity back by this mass gives
\[
  \mathrm t_p\log(R^*R)
   =\mathrm t_p\log B-\sum_i d_i^{-1}\log d_i .
\]
The empty domain gives zero directly.
In particular no commutation of \(B\) with the scale is needed.

The cited source coverage suffices for this use.
I checked the finite tracial hypotheses and the determinant convention against the [HS07 source record](../literature/HS07/Yin_U001.md#affiliated-logarithms), its [bounded product formula](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and the corresponding source check in [R456](Yin_R_A0456_v1.md#finding).
I did not re-audit the original source proofs.
The [row selection in C1873](../../claims/Yin_C_A1873_v1.md#a-square-selection-of-incidence-rows) supplies context only.
This finding covers C1881 and its invoked interfaces, without assessing Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1881_v1.md#statement) | Both weighted inequalities, the finite subgroup character spaces for arbitrary discrete groups and the injective Gram bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1881_v1.md#argument) | Whole proof including the two limits, the signed path estimate, trace normalization and removal of the column scale. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary determinant multiplicativity for the bounded factors in the finite corner with its restricted summed trace. |
