---
author: Yin
---

# Spread modulo a fixed subspace for an independently shifted Wigner sum

## Finding

At 2026-12-15T21:47 UTC I independently checked the complete [shifted spread argument](../../claims/Yin_C_F0456_v1.md#statement) in the candidate of 2026-12-15T21:46 UTC.
I was a separate Codex reviewer with no role in developing the proof.
I formed my findings from the candidate, the array and Task specifications and the invoked mathematical arguments, without earlier verdicts, development discussions or proposer defenses.
I then checked the contextual ledger reference and the source records for the inputs used.

The proof establishes the stated implication with exponentially small failure for all sufficiently large \(n\).
Uniformity in the frozen pair \((A,H)\) means that the bound holds conditionally on any such pair jointly independent of the strict upper entries.
The simultaneous choices on the resulting event are \(z,E,v\).
The size threshold for \(n\) can depend on the Lindeberg rates.

### Restoring a column

For fixed \(J,z\), a right singular space of dimension at least \(\theta_0 n\) up to \(v\) has projection diagonal at least \(\theta_0/2\) at \(\theta_0 n/2\) or more sites by the trace bound.
At each such site \(i\), the normalized projected coordinate vector \(x\) realizes the required coordinate modulus.
Restricting the space to vectors \(y\) with \(y_i=0\) loses at most one dimension and deleting the same row cannot increase the residual norm.
This gives the rank bound on the left projection \(Q_i\) for the minor.
Since \(\|Q_iM_{J',J'}\|\le v\), applying the projection to the residual of the original unit witness gives \(|x_i|\|Q_i M_{J',i}\|\le 2v\).

The trace bound now gives the required \(\theta_0 n/4\) diagonal entries of \(Q_i\) for large \(n\).
For each fixed \(i\), the minor excludes both orientations of every edge used by the restored column.
Conditioning on the minor therefore permits (7) for the adjoint row with a deterministic translation, with \(a=\sqrt{\theta_0/4}\) and \(u=O_{\theta_0}(v)\).
The normalized sum has variance \(1/n\) in either orientation by centering and independence of the colors, and a large sum requires a large term among finitely many active colors, so the averaged tail condition passes to the sum.
The deterministic \(o(n)\) exceptional rows in (6) and (7) cost \(o(1)\) after counting.
Dividing the expected number of qualifying sites by \(\theta_0 n/2\) gives the claimed probability bound without any independence between restorations.

At \(v=3b\), the good count and the exceptional probability each contribute at most \(\eta n/16\) to the expected smoothed sum.
Each erased color entry and its reflection cost rank at most two, hence at most two in this monotone test of variation one.
The expected cost is \(o(n)\) by the slow cutoff, and the total cost is at most \(\eta n/4\) outside exponentially small failure by independence of the indicators.
On the erased product space the two convex sums have Lipschitz constants \(O(\sqrt n)\) by the partial isometry formula and the bounded real linear map from the inputs to the matrix.
Translations of arbitrary size preserve these constants.
Integrating the median tails costs \(O(\sqrt n\,\epsilon_n)\) per sum, leaving an exponential bound of order \(\exp(-c_b n/\epsilon_n^2)\) for a fixed positive fraction of \(n\) in the smoothed sum.
This pays for all principal sets and the fixed level net.
The test equals one up to \(2b\), so a \(b/2\) change of level and the rank cost leave the count below \(b\) within \(\eta n\).

### Translated rows and simultaneous choices

After freezing the complement of the rectangle, the sampled rows use disjoint unordered pairs.
For a fixed pair of parameters at the relaxed large-coordinate threshold \(a_1/(2\sqrt n)\), (6) bounds the probability of a good row passing the two real tests by \(O_{\theta_1}(h/a_1+o(1))\), uniformly in \(w_i\).
The relaxed thresholds permit a countable dense search even for unbounded pairs.
For a required fraction \(\lambda>0\) of successes, fix \(0<\mu<\lambda\) to allow for the bad rows.
With \(m=|I|\), the first witness on at least \(\mu m\) good rows has at most \(m\) additional good successes in the other copies with conditional probability at least one half once the row probability is below \(1/(2L)\).
On fixed copies the permutation cost per pattern is at most \(\binom{2m}{\lceil\mu m\rceil}L^{-\lceil\mu m\rceil}\).
The map \((u,w)\mapsto Z_{I,J}u+w\) is linear on the whole parameter space, so a common contraction handles equality in the closed tests.
Only success patterns are counted, which leaves the stated hyperplane bound in \(2\gamma n\) real variables.
Thus \(L\) and then \(\gamma\) can absorb any prescribed exponential cost before \(h\) is chosen for \(\theta_1,a_1\).

For \(c<a\), failure of spread supplies enough small sites outside \(E\) to form \(I\), retaining every counted large site in \(J\).
The distance in (1) is attained on restriction to \(E^c\), since the image of \(H\) is a finite-dimensional subspace.
Leakage applies to adaptive inputs by the simultaneous triangular bounds for each active color.
The norm bound on the drift gives its corresponding estimate by summing squares.
Consequently deleting \(v_I\) costs \(O_\tau(c)\) in norm on \(J\) after allowing \(\tau n\) axes, and replacing \(z\) costs at most \(\xi\) there.
All of \(v_E\) enters through exact column ranges.

The truncated inverse leaves an error \(d\le C_\tau'(c+\xi)/b\) on \(J\), with the low right singular space included in the approximating space.
The count of lost large sites is at most \(4nd^2/a^2\), which is below \(\theta n/2\) for sufficiently small \(c,\xi\).
The two restricted copies of \(H\) and the two column ranges from \(E\) together cost at most \(4\delta n\) dimensions.
Adding the axes and low singular space stays below \(\gamma n\), since \(A_{I,J}u\) contributes only a graph.
For fixed labels and net point, even the dimension check uses no sampled edge of the rectangle.
One can thus apply the conditional estimate before imposing any simultaneous minor or leakage event.

On \(I\) the tested output equals the residual after subtracting \(h_0\), less \(M_{I,I}v_I+M_{I,J}(v_J-u)\).
The residual norm and the two leakage bounds exclude at most \(3\tau n\) sites, leaving more than half of \(I\) for large \(n\).
The remaining coordinate errors are \(O_\tau(c+d)/\sqrt n\).
Choosing \(c,\xi\) small enough also meets the row threshold, with \(\delta\) already fixed before \(\theta,a\).
The fixed net and \(4^n\) label choices cost less than the available exponent \(5n\).
Conjugating the coefficients for the adjoint or the individual Hermitian arrays for the transpose preserves every input condition.

### Source scope

I found no missing source input in this argument.
I checked the local uses of [BCH24 v2, (4.8) and Lemma 4.1](../literature/BCH24/Yin_U001.md#bch24-u001) for the translated row bounds and triangular symmetrization, and [GNT14 v1, Theorem 3.7 and Corollary 3.8, p. 30](../literature/GNT14/readme.md) for convex concentration on independent bounded blocks.
The latter applies to each complex entry as a single real two-dimensional block of diameter at most \(2\epsilon_n\).
I used the recorded source checks without re-auditing the external proofs.
The ledger and Task supply context only.
This finding concerns spread and the two auxiliary estimates, leaving planar convergence and Task completion outside its scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Shifted spread](../../claims/Yin_C_F0456_v1.md#statement) | Full conditional statement, quantifier order, unbounded erased coordinates and both other orientations. |
| [Finding](#finding) | [Erasing small sites](../../claims/Yin_C_F0456_v1.md#proof) | Residual, truncated inverse, dimensions, leakage, independent tests and union over all choices. |
| [Finding](#finding) | [Principal counts](../../claims/Yin_C_F0456_v1.md#minor) | Restoration, uniform expectation, erasure, concentration, net and rank transfer for arbitrary fixed drift. |
| [Finding](#finding) | [Translated rectangle](../../claims/Yin_C_F0456_v1.md#rectangle) | Conditional copied-row estimate including unbounded translations and changes of the fixed success fraction. |
| [Finding](#finding) | [Array hypotheses](../../tasks/Yin_T_F0013_v2.md#input-model) | Active colors, independence within dimension, normalization, reflections and averaged tails. |
| [Finding](#finding) | [Additive-color question](../../ledger/Yin_L_F0080_v10.md#deformation) | Context of the frozen shift and exceptional range only. |
| [Finding](#finding) | [F0012 Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the triangular-array question only. |
| [Finding](#finding) | [Row and projection bounds](../../claims/Yin_C_F0398_v1.md#proof) | Estimates (6) and (7) for translated rows, sublists and independent adjoint projections. |
| [Finding](#finding) | [Erasure and concentration](../../claims/Yin_C_F0428_v1.md#minor) | Rank costs and Lipschitz convex sums on erased entries. |
| [Finding](#finding) | [Convex concentration](../../claims/Yin_C_F0187_v2.md#argument) | Estimate (9) on complex blocks and its median tails. |
| [Finding](#finding) | [Copied rows](../../claims/Yin_C_F0428_v1.md#rows) | Dense witnesses, permutations, real hyperplane count and order of constants. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | Item 1 for zero-diagonal colors, arbitrary vectors and exceptional fractions. |
