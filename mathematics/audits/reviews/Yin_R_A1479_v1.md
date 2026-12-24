---
author: Yin
---
# Independent review of the passage from integral directions to successive scalar tests

## Finding

At 2026-12-24T00:42 UTC a separate agent uninvolved in proof development inspected the full [C1520 proposal](../../claims/Yin_C_A1520_v1.md#decision-initial) and then the invoked formulas and closure assertions of [C1519](../../claims/Yin_C_A1519_v1.md#decision-initial).
The agent received no development discussion, defense or earlier review.
The argument establishes (2) given those scalar premises.
Their proof and acceptance remain outside this finding.

**Means and rates.**
The two ratios of the unit-radius maxima with centers \(a,b\) are bounded by \(1+|a-b|\), and the pointwise comparison follows from the same triangle inequality.
The one-sided forms of these estimates and of the logarithmic radius bound survive integration even on slices identically equal to \(-\infty\).
Compact upper bounds allow successive integration by subtracting from a constant.
Comparison with the finite mean at zero therefore gives finite means everywhere.
Scaling an integral direction by a positive rational rescales both its slope and the bound in (1).
The functions \(-f_a(tv)/t\) have a common modulus \(\sum_i D_i|v_i-w_i|\) for \(t>0\), so approximation by rational directions gives convergence and (4), including at zero.

**Successive limits.**
Changing \(a'\) changes \(f_a(t,0)\) by a bounded amount uniformly in \(t\), hence leaves \(q\) unchanged.
For fixed \(y\) the upper comparison with \(f_a(t,0)\) also has error independent of \(t\).
Division by \(-t\) gives the claimed lower bound \(q\) on the atom of each nonexceptional first slice.
Thus each corrected mean decreases, since the atom removes at least \(q\) per unit time and the rest of the mean is nonincreasing.
The exceptional slice stays at \(-\infty\).
Integer times suffice to obtain the Borel limit in (5).
For each fixed time the averaged family has the required compact upper bounds, and the time-zero bound dominates the entire decreasing sequence.
The two closure assertions consequently preserve every remaining mass bound.

In (6) the absolute value of \(p_a(t,s')-qt\) is at most \(\sum_{j>1}D_js_j\).
Rescaling \(t\) in the supremum gives homogeneity, and \(p'_{a'}(0)=0\).
The term at \(t=0\) gives a finite upper bound for \(g_{a'}\).
The homogeneous lower bound gives \(\liminf_{R\to\infty}g_{a'}(Rv')/R\ge-p'_{a'}(v')\).
Testing \(Rt\) separately for each \(t\) gives the opposite upper limit even if no optimizer exists.
This verifies all directional hypotheses for induction, including directions with zero components.

**Integration.**
For every \(a_1\) induction gives a finite lower bound for the integral of (5), with the empty product case supplied by \(g(0)\ge0\).
The compact upper bound at time zero permits decreasing passage under \(\mu'\), and compact support permits interchanging the circle integral and the average defining \(u\).
The finite corrected limit excludes \(u\equiv-\infty\).
Dividing by time forces its atom at \(a_1\) to be exactly \(q\), so the limit equals the reduced value in C1519 (2).
The weights sum to one, preserving the common lower bound for these values before subtracting \(D_1c_1\).
This proves the stated total cost without evaluating \(F\) at any grid point.

**Sources and scope.**
C1519 supplies the indicated scalar interfaces at the stated hypotheses.
The remaining steps use elementary estimates and integration of upper-bounded measurable functions.
I found no missing source or mathematical correction in this inference.
The finding does not assess any proposed application to compression or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1520 statement](../../claims/Yin_C_A1520_v1.md#statement) | All slice, grid, probability and directional hypotheses and the additive bound (2). |
| [Finding](#finding) | [C1520 argument](../../claims/Yin_C_A1520_v1.md#argument) | Whole induction, including exceptional slices, directional extension, reduced means and integrated atoms. |
| [Finding](#finding) | [C1519 initial decision](../../claims/Yin_C_A1519_v1.md#decision-initial) | Applicability of the scalar premises alone. |
| [Finding](#finding) | [C1519 statement](../../claims/Yin_C_A1519_v1.md#statement) | Class (1), closure, limiting slopes and formulas (2) through (4) as stated. |
| [Finding](#finding) | [C1519 circle formula](../../claims/Yin_C_A1519_v1.md#circular-means) | Use of (5) for center comparisons, radius bounds and monotonicity after partial compensation. |
