---
author: Yin
---

# Independent review of terminal readings under the weighted direction law

## Finding

At 2026-12-27T15:10 UTC an isolated agent reviewing for Yin found the complete argument of [Yin_C_F0772_v1](../../claims/Yin_C_F0772_v1.md#statement) valid at its stated scope.
The reviewer had no part in development and received the fixed candidate, its input locators and scope instructions before forming this finding.
No development discussion, defense or earlier review was consulted.
The review covers the statement and all six argument sections in the revision dated 2026-12-27T15:05, including the adaptations of the cited inputs.
I found no mathematical gap requiring repair.

The conclusion is simultaneous at a prescribed regular level for the observations allowed in the first-power comparison.
It gives (2) at the weighted directions and (3) at every regular final site under (1), with the stated column and root losses.
It leaves the last ordinary noise in place.
It gives neither a bound at a bare terminal nor completion of the singular sample problem.

### Candidate distribution and the observation

On the matrix scale the second moment is \(1/n\).
The averaged Lindeberg condition permits a slowly decreasing cutoff with tail second moment \(o(1/n)\) outside \(o(n^2)\) pairs, by first taking fixed cutoffs and then discarding pairs above a decreasing tolerance for the normalized tails.
Increasing that cutoff to at least \(n^{-1/4}\) preserves the estimate.
For \(|y|\le R/\sqrt n\) the upper truncation of \(1/n+|y|^2\) costs at most four times the individual tail second moment and the lower one costs at most \(n^{-2}\).
This gives (4), hence \(K(y,\cdot)\le 8n\gamma_n^2\mu\) there.
For other \(y\) the sum of the two tilted endpoint marginals gives the required domination and the farther endpoint gives separation at least \(1/(2n)\).

Every positive iterate of the kernel has the same domination by using its last step.
The absolute contribution beyond order zero in the signed series is therefore \(O(\Lambda\gamma_n^2)\mu\), which tends to zero at each fixed largest intensity.
Summing the masses gives one and cancellation in the mixture gives the physical law exactly.
The lower bound on \(\nu\) also compares the tilted joint mass on the small first endpoint with the internal joint law by a factor bounded in terms of \(R\).
Swapping the endpoints preserves the ratio.
When both endpoints are large, independence and \(\Pr(|U|>R/\sqrt n)\le R^{-2}\) bound the unnormalized mass by \(4/(nR^2)\).
Division by the good-pair mass gives the additive loss in (5), also after conjugation on reversal.

The [successive row bases](../../claims/Yin_C_F0688_v1.md#count) use the actual normalized directions and the cutoff on the increments.
They impose no angular density or upper bound on the solution.
For each fixed rectangle the [interpolation test](../../claims/Yin_C_F0688_v1.md#interpolation) still sees independent Bernoulli selectors after exposing the candidates and forced marks.
The prescribed column and any incident centers are outside the fresh rectangle.
The changed kernel retains these properties and the same marginal law for the physical inverse estimates.
The three site relations can thus be used in this experiment without conditioning the variation on a selected solution.

### Absolute errors, rank and drift

For fixed basis arguments, apply the unsigned rectangle test with row weight \(v_i(A_jC,T)\) and column weight \(\sigma_j u_k(C,TB_j)\), reversing the overall sign of the discrepancy if needed.
The diagonal drops out and the resulting ratio is exactly \(q^0_{ik,j}\).
The gauge comparison has absolute error independent of the two norms.
Its sublinear-exception implication suffices for fixed positive tolerances by contradiction along decreasing pair losses, since the error factor is absolute.
Under (1) division by the given phases and use of common neighbors give the same conclusion directly.
Taking finitely many basis tests gives common good sites and a bilinear \(d_j\).

In the positive-rank adaptation a violation of the deterministic cost \(\lambda n\) forces a conditional sum of hit probabilities at least \((\lambda-2b)n/2\) outside each proposed cover.
Choose \(b\) so the entropy of the covers is smaller than this exponent per site.
On the prescribed matching the trace of the row projection permits at most \(2\lfloor\alpha n\rfloor\) additional free bits beyond the pivots.
The pivot enumeration and bits cost \(\exp(O(\alpha\log(1/\alpha))n+o(n))\), while the matching has at least \(bn\) fair bits.
The polynomial count of row tests therefore leaves exponential decay for sufficiently small \(\alpha\).
This only gives \(O_g(\lambda n)\) erasures and failed endpoints, sufficient for the rank bound.

For the small cutoff letters, the expected squared discrepancy summed over retained entries and divided by \(n\) has limsup at most \(O_g(\lambda\gamma^2)\) for every fixed \(\gamma>0\).
The part above \(\gamma\) uses \(|F_{j,ik}^{\rm diff}|\le 2|W_{j,ik}|\) and (L-off), and the representatives on failures contribute \(O_g(\lambda)/n\) after division.
Letting \(\gamma\) decrease and using centering gives the required \(o(n)\) sum of squared Hilbert–Schmidt norms of the representatives.
A further sublinear singular-value cutoff suffices for \(u_n\to0\) in the coefficient construction.
The ball radius \(B_n\) still diverges, so truncating the fitted diagonals costs a fixed multiple of the rank allowance and leaves \(C_j=o(1)\).
The bounded-ball argument controls all coefficient vectors after taking the limit at fixed size, including zero directional cutoffs.
The separate large-cutoff coordinates and both sign groups have the stated rank and norm bounds.
No inverse of the limiting \(P\) is used.

Writing \(D(w)_i=\sum_j(\sigma_j-1)h_j(i)w_{j,i}d_j\), the scalar relation is
\[
  \operatorname{diag}(b-D(w))\doteq\sum_j d_j F_j^{\rm diff}.
\]
Indeed the reflected term uses the phase at the column and the original term the phase at the row.
Bad sites cost row and column ranks, while the good-site errors multiply matrices of polynomial norm.
The fit subtracts \(\sum_j d_j(\sigma_j-1)H_j C_j\) from this diagonal.
Thus the remaining expression is \(b-D(c)\) with the **sum** \(c_j(i)=w_{j,i}+(C_j)_{ii}\).
A diagonal singular-value bound discards just the allowed number of sites.
The initial reassignment under (D-trunc) costs only sublinear rank and preserves the physical solutions on the retained equations.

### Moving the path and prescribing its sites

The noise multiplier sends \(h_j(k)\) to \(h_j(i)\), the marker contraction is \((Pd)_b\), and the shifted drift discrepancy is \(b_i-D(c)_i\).
These give (10) on exactly the two stated domains.
For the plus substitution \(U\) and its shifted version \(U_i\), the ratio \(U^{-1}U_i\) and its inverse lie in the amplified input algebra.
Consequently \(U_i^{-1}(U\mathscr J_1)\subseteq\mathscr J_1\) at that amplification.
The primed right multiplication takes \(\mathscr R'\) into \(\mathscr T'\) by the same ratio calculation.
Inserting the two inverse substitutions into the amplified bilinear identity therefore uses only bounded arguments on the allowed domains.
A remaining suffix ending in \(A_j\in\mathscr Q_1\) keeps the unprimed argument in the first power at each return to the input.
The last relation is \(v_i(A_j,T^-_{ri})=-q^{\rm int}_{il,j}y'_l(T^-_{ri}B_j)\) up to the stated error.
Together with the root observation this gives the plus sign between the two readings in (2).

The crossing lets the root and final occurrence vary independently before specialization.
Clearing a bounded power of the local determinant at one occurrence leaves bounded-degree monomials in the site data.
Their span is chosen independently of level and of the upper draws, even though its coefficients can include all the measured rows.
Maximum-volume extension applies one variable at a time with the same exceptional-site budget.
The fixed root profiles \(1,\bar h_j\) are included in this span up to a common scalar, which can also be absorbed in the second observing row.
For other permitted lists the root must remain good for the retained column.
Repeated sites can be specialized after extension.
Under (1) absolute continuity of both candidates with respect to the entry law gives the exact signed ratio on the passing strict pairs.
Summing the exceptional pair counts leaves \(o(n)\) extra exceptions per column outside \(o(n)\) columns.
The final occurrence can then be extended using \(h_j(i)\bar h_j(l)\), including at equality.

### Uniformity in the direction and order of choices

For fixed \(l,j\), normalize a violating threshold to one.
Approximating the two lists uniformly to total error below \(1/2\) by countably many choices preserves the observed upper count and the population lower count at threshold \(3/2\).
This works for atomic laws because the original thresholds are separated.
A fresh independent column then exceeds \(\tau n/2\) with probability at least \(1/2\) by the variance bound.
Given unordered pairs of draws, each fixed pattern produces a sum of independent fair signs and zeros for the count difference.
The gap \(3\tau n/8\) costs an exponential probability, uniformly over the polynomially many patterns of the squared moduli in fixed real dimension.
A common sufficiently small perturbation of both signs of each threshold comparison records equalities as well.
This proves (12) simultaneously over the lists and columns without any independence assumption on the selected coefficients.
The two samples need independence only across the tested rows of a fixed column and between the copies.

First allocate losses for the bounded sums and for omitted columns, roots and sites.
Choose \(R\), then \(\tau\), so the two terms in (5) after (12) fit the phase budget.
The final site loss can be below \(\tau/8\) and the profile extension allowance, whose dimension bound precedes the fit.
Choose the output rank fraction for those losses, then its input fraction, then the smaller comparison losses and finally the missed observation fraction.
The menu rate and prediction dimension enter the later interpolation count.
The deterministic profiles can be formed after the fit because only their dimension was used earlier.
All estimates can be intersected by marginal probability bounds on the same experiment.
The bounded sums follow by the union bound and triangle inequality with coefficients independent of the final site and direction.

**Source scope.**
I checked the cited local inputs at the uses below, including the direct finite-dimensional proof of the polynomial sign estimate.
The latter supplies the required count without an external cohomology bound.
I found no missing substantive source at these interfaces.
This review takes the earlier comparison results as inputs and does not re-audit their full ancestry, the original attribution sources or a convergence theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0772_v1.md#statement) | Both conclusions, quantifiers, sums, root restrictions and last ordinary noise. |
| [Finding](#finding) | [Internal kernel](../../claims/Yin_C_F0772_v1.md#kernel) | Candidate marginals, comparison of direction laws, and applicability of the variations. |
| [Finding](#finding) | [Scalar forms](../../claims/Yin_C_F0772_v1.md#forms) | From the three site relations to (6)–(9), including the signs. |
| [Finding](#finding) | [Fixed allowances](../../claims/Yin_C_F0772_v1.md#allowance) | Both rank assertions, representative norms and diagonal truncation. |
| [Finding](#finding) | [Movement](../../claims/Yin_C_F0772_v1.md#move) | All generators, inverse blocks, domains and (11). |
| [Finding](#finding) | [Site extension](../../claims/Yin_C_F0772_v1.md#profiles) | Independent occurrences, profile dimensions, fixed roots and exact ratios. |
| [Finding](#finding) | [Weighted estimate](../../claims/Yin_C_F0772_v1.md#weighted) | Uniform count, sample coupling, exceptional fractions and choice order. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting only. |
| [Finding](#finding) | [Array definitions](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, (L-off) and (D-trunc). |
| [Finding](#finding) | [First-power observations](../../claims/Yin_C_F0766_v1.md#statement) | Physical systems, admissible tests, masks, phase lists, predictions and uniformity. |
| [Finding](#finding) | [Site relations](../../claims/Yin_C_F0766_v1.md#first) | Full rank comparison, observations and single-noise relations. |
| [Finding](#finding) | [Variations](../../claims/Yin_C_F0766_v1.md#steps) | Candidate requirements, exposed sites, losses and menu quantifiers. |
| [Finding](#finding) | [Weighted phases](../../claims/Yin_C_F0762_v1.md#separation) | Truncation, median before signing and reversed pairs. |
| [Finding](#finding) | [Complex fit](../../claims/Yin_C_F0762_v1.md#fit) | Matching on complex entries and signed symmetry. |
| [Finding](#finding) | [Gauge choice](../../claims/Yin_C_F0756_v1.md#gauges) | Deterministic phase selection and absolute comparison. |
| [Finding](#finding) | [Joint fit](../../claims/Yin_C_F0756_v1.md#statement) | Exact signs and scope of (2) and (3) there. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0756_v1.md#matching) | Entropy, fair swaps, cutoffs and deterministic erasures. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_F0756_v1.md#coordinates) | Coefficient bounds, limits at fixed size and rank charges. |
| [Finding](#finding) | [Conditioned diagonals](../../claims/Yin_C_F0722_v1.md#diagonal) | Further subsequences and initial omissions only. |
| [Finding](#finding) | [Paired maps](../../claims/Yin_C_F0767_v1.md#statement) | Path convention, bounded shifts and substitutions. |
| [Finding](#finding) | [Candidate selector](../../claims/Yin_C_F0631_v1.md#fresh) | Signed series, independence and splitting the largest intensity. |
| [Finding](#finding) | [Rectangle validation](../../claims/Yin_C_F0671_v1.md#validation) | Arbitrary scalar weights, rank tolerance and simultaneous thresholds. |
| [Finding](#finding) | [Unsigned validation](../../claims/Yin_C_F0674_v1.md#sites) | Use of the unsigned median without phase closeness. |
| [Finding](#finding) | [Inverse movement](../../claims/Yin_C_F0683_v1.md#move) | Amplified pairing and substitution of inverse blocks. |
| [Finding](#finding) | [Shifted substitutions](../../claims/Yin_C_F0707_v1.md#paths) | Uniform bounds and preservation of individual spaces. |
| [Finding](#finding) | [Profile extension](../../claims/Yin_C_F0757_v1.md#profiles) | Loss of at most the dimension times the input allowance. |
| [Finding](#finding) | [Polynomial signs](../../claims/Yin_C_F0409_v2.md#signs) | Direct count for fixed-dimensional parameters. |
| [Finding](#finding) | [First ideal](../../claims/Yin_C_F0688_v1.md#algebra) | Definitions of the amplified individual spaces. |
| [Finding](#finding) | [Row bases](../../claims/Yin_C_F0688_v1.md#count) | Separation cutoff and normalized directions. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0688_v1.md#interpolation) | Conditional selector requirements and order of intensity choices. |
| [Finding](#finding) | [Substitution ratio](../../claims/Yin_C_F0653_v1.md#flip) | Membership of the inverse ratio in the amplified input algebra. |
