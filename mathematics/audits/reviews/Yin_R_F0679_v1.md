---
author: Yin
---

# Joint observations and prescriptions at arbitrary multiplicities

## Finding

At 2026-12-26T22:06 UTC an isolated Codex reviewer for Yin checked the full [statement](../../claims/Yin_C_F0675_v1.md#statement) and [argument](../../claims/Yin_C_F0675_v1.md#argument) of the version dated 2026-12-26T22:00.
The reviewer had no part in development and received the fixed candidate, the permitted inputs and the review scope without development discussion, author defenses or previous findings.
I checked the cited arguments at the interfaces below, taking the established estimates inside those inputs at their stated scopes.

**Verdict.** Both scalar counts and the simultaneous prescription, including the stated reverse exchange average, follow with the displayed powers and costs.
I found no mathematical gap requiring repair.
The conclusions concern these tests for the specified solutions in Axis B.
They leave the frequency of positive defect, a lower bound for it and convergence of the singular evaluations open.

### The two normalizations

For (3) the maximum on the basis of the input ideal makes the largest coordinate of \(s=\rho J_x\) equal to one in modulus after normalization.
Here one keeps the first orientation even if the second row is much larger.
The intertwining identity for each coefficient, including the drift, holds in the original coordinates of every copy.
The generating idempotent acts on every simple quotient of the ideal as a left module in the sense that its image there is nonzero.
Indeed killing its entire range would kill the module it generates.
Only type \(a\) sees this selector.
The one-sided count for this system measures the actual columns and makes no demand on the stretch of their forces.

For (5) the identity drives instead have the sparse support, availability and least stretch required in the trace calculation.
For a selected ideal \(\mathscr J\) and substitution \(U\), the space \(\mathscr J U^{-1}\) consists of all matrices with auxiliary blocks in the target, by the auxiliary units on both sides.
One auxiliary block column gives the amplified input on one axis.
Left multiplication by \(\mathscr J\) spans this input since \(\mathscr J^2=\mathscr J\) and extracting that column commutes with the left action.
In both constructions the substitution identifies the amplified input with all coefficient images.
The noise ideal already spans the input by its action, so the normalized drift identity in the cited proofs makes any row killing the noise images kill the drift image too.
This gives the equal pair and full noise span, also for the copies on different axes.
Each simple quotient in (5) receives the action of \(\mathscr J\) and therefore has noise.
On a noisy simple factor the image of the noise ideal is the full simple algebra, as is the image of every power.
This covers the whole stable power, including noisy constant factors.
If both targets vanish the zero right inverse suffices.

A nonzero opposite row can be unbounded even after normalization.
In the maximum-volume orbit coordinates the finite orbit still contains the coordinate rows at a limit, giving the minimality required for localized source control.
Restriction and projection of the two flags preserve equality of dimensions by the substitution.
Bounded word expressions for the matrix units on each surviving layer then give bounded changes in both directions, independently of the size of the original quotient maps.
The localized estimate fixes the small site fractions before the further level exclusions for one-sided recovery.
A zero opposite row needs only that one-sided recovery.

### Source and input comparisons

With the incident site left out of \(H_1\) when necessary, the second equations retained outside \(H_1\) define the projection without exposing the inside rectangle.
The observation on \(H_1\) is retained.
After the row pair maps and inverse repairs, the removed range lies in the observed second source range on \(H_1\) plus \(o(n)\) dimensions.
This includes the omitted sites, arbitrary forces on bounded supports, observation exceptions and the permitted independent Gaussian pools.
The argument takes the fixed sets and masks in the union bound and never conditions the fresh entries on their selection.

If a positive fraction of singular values in (6) exceed \(u_0\), the kernel of the repair error and vanishing of the abstract inputs on the omitted and fresh columns cost \(o(n)+O(|J_1|)\) dimensions for fresh columns \(J_1\).
For a sufficiently small fresh fraction this leaves linearly many independent observations.
Maximum volume on the left singular vectors costs at most a polynomial times \(1/u_0\) in source coordinates.
Canceling the projected errors on the selected rows exactly thus costs at most \(n^{O(1)}\theta/u_0=n^{O(1)}e^{-1024h}\).
In (3) the actual change of the equations is \(K_x\) of this source.
The images under the original \(K_x\) of a basis chosen from the noise images serve as fixed derivative directions even if the correction changes \(x_{l_0}\).
Their coefficients are below \(e^{-512h}\) and the fresh nodes stay fixed.
In (5) the inclusions give the same conclusion.
The one-sided threshold \(e^{-2h}\) before sampling suffices with derivative exponent \(32h\), and \(512>4\cdot32\).
The independent corrected observation rows save linearly many old variables after making the fresh fraction small.
Neither the norm of the evaluation maps nor a lower bound on \(\delta\) enters this interpolation.

The localized estimate permits inversion above \(1/n\) in the subset comparisons and Schur lifts, modulo sublinear rank.
For a singular value \(r\ge1/n\) the regularized inverse multiplier \(r/(r^2+u_0)\) is at most \(n\), and the residual multiplier is at most \(n^2u_0\).
The other directions cost only sublinear rank.
The complementary Moore–Penrose substitutions change rank by \(o(n)\) and give rational families with a fixed number of parameters, including \(u_0\).
In particular no large solution vector is fitted in the independent rectangle.
The observation and joint noise margin force a surviving disjoint cut at \(u\) into a noise stack at \(u e^{-2h}\).
The rectangle lower scale \(u e^{-3h}=e^{5h}u_0\) beats every polynomial loss in the comparison.
The two diagonal replacements therefore give (7).
The observation equation is site diagonal, so the lower bound on \(\|s\|\) and upper bound on \(\|t\|\) force a positive lower bound on \(\|R_i\|\) off \(o(n)\) sites.

### Strict factors and reversal

Selecting a row first against the whole restriction identifies a designated simple quotient.
A noiseless strict row would force both maps negligible by the full noise image and its invertible drift.
With that row noisy, the second selection also excludes a noiseless column by the joint noise kernel test.
The selected column could a priori be a different subquotient.
Both signings have the active set of the same strict row and phase distance tending to zero.
Opposite signs on any active letter would force the average of \(r_i\bar r_l\) for the phase ratios to tend to \(-1\), whereas the average including the diagonal is nonnegative.
Thus the selected column has the designated type.
The two noise margins, connected input-output graph and linear noise equations used in synchronization apply to noisy constant representatives as well.
The finite signing list now retains compatible constant pairs.

For (5) the exchange multiplies the observed scalar by a unit and replaces the phases by their inverses.
The union in (1) includes \(T\) whenever \(T^{\mathsf T}\) can occur as the first type in that order.
With conjugate gauges, transposing the reversed comparison and multiplying by the inverse transposes gives \(G=(S')^{-\mathsf T}\), \(S=(G')^{-\mathsf T}\).
These obey \(GT_j=T_jS\) and approach identity, so the original defect is tested with its prescribed neighborhood.
The two selections each retain the power \(1/(N+1)\) of the incoming precision.
Absorbing polynomial factors at fixed \(\alpha>0\) gives the final power \(1/L\).
Indeed the rank loss is eventually at most \(\lfloor\alpha n\rfloor\) and
\[
 d\le u^{1/L}=e^{-3064h/L}d<d
\]
for positive defect.
An empty list forbids the site relation outright, and zero thresholds in the weak scalar inequalities count every ordinary unreserved site.
The contradiction with vanishing fractions uses growing finite lists of the eventual tests at rational tolerances, so it yields a deterministic positive fraction with arbitrary coupling over sizes.
Removing the incident site permits the same choice before the extra record laws.

### Interpolation and exchanges

For each tested fresh row, apply (5) after a maximizing noise coefficient with the incident phase \(\bar d_{il,j}/d_{il,j}\).
The nonzero increment bound \(1/(2n)\), the bounded drift combinations and loss of \(o(n)\) missing positions on good rows permit the threshold \(e^{-8192h}\delta\).
Scaling just the derivative list by positive \(\delta\) leaves the common sampled spans unchanged.
After sampling the relative threshold \(e^{-8192h}/2\) suffices even at half the derivative exponent \(2^{16}h\).
A derivative of order \(k\) gains \(\delta^k\).
For fixed interpolation degree the comparison and weighted cardinal products therefore add one real variable of polynomial total degree in \(n\), costing \(O(\log n)\) in logarithmic dimension.
The unused tables are tested with the witness from the designated tables, allowing arbitrary positive scale in the relaxation.

Failure at cost (4) gives an exact target correction of size \(O(\delta e^{-2^{20}h})\) by the adjoint criterion.
The old equations change by coefficients at most \(e^{-2^{19}h}\) in the scaled directions, below the required \(e^{-4\cdot2^{16}h}\).
Their complementary projections kill all the changes.
The selected centers avoid their own union of additional supports and the fresh columns avoid both, so the extra rows are unchanged.
For \(b\) axes the saving is \(b-2q^2+1-s_0-m_0-s_1\ge1\) per selected center.
The complex square in the cardinal polynomial preserves the old complex variable count.
The degree can be chosen for any requested fixed exponential rate before shrinking the fresh fraction and choosing the sampling intensities.
The resulting conditional estimate concerns the relaxed witnesses for a prescribed assignment with old data exposed.

In the three-group application the two leaf conditions use at most \(2q^2\) scalar rows after the fixed channel multiplications.
For disjoint cuts, selected centers require distinct present edges even if leaves repeat.
The two ordered positions, present mark and sampling weight together cost at most \(n^2(b_n/n)C/(nb_n)=C\) per center.
This and the exponential subset count are covered by the preceding rate, with equal-member choices of mass \(O(1/n)\).
Sampling a positive fraction of failures from a bad average and integrating the uniform bound gives the asserted average on the nonsingular positive-defect levels.
It gives no simultaneous guarantee over arbitrary assignments chosen from the fresh responses.

**Sources and limits.** I found the direct mathematical inputs identified at their uses.
The [recorded real quantifier theorem](../literature/Cos00/readme.md#ordered-real-field) applies on regular semialgebraic patches with numerical parameters, including the compact minimization and finite rank tests.
The fixed project estimates are used at the interfaces below without a new audit of all their antecedents or of external proofs.
No prior review verdict was used.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0675_v1.md#statement) | All hypotheses, both counts, positive-defect cost, uniformity and exchange scope. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0675_v1.md#argument) | Whole proof including both restrictions, constant types and reversal. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0675_v1.md#transfer) | Both losses, uniform source correction and contradiction at the sample scale. |
| [Finding](#finding) | [Prescription](../../claims/Yin_C_F0675_v1.md#prescription) | Adaptive interpolation, rank saving, conditional estimate and average. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation setting only. |
| [Finding](#finding) | [Strict tests](../../claims/Yin_C_F0674_v1.md#statement) | Flags, gauges, defect and rank precision. |
| [Finding](#finding) | [Actual lists](../../claims/Yin_C_F0670_v1.md#statement) | Solution, support and normalization conventions. |
| [Finding](#finding) | [Identity drives](../../claims/Yin_C_F0643_v1.md#prescription) | Trace test and full noise span. |
| [Finding](#finding) | [Gaussian ranges](../../claims/Yin_C_F0631_v1.md#gaussian) | Availability, independence and sublinear losses. |
| [Finding](#finding) | [Selected ideal](../../claims/Yin_C_F0643_v1.md#fewer) | Idempotence and simple quotients. |
| [Finding](#finding) | [Common axes](../../claims/Yin_C_F0631_v1.md#statement) | Drive stretch, missing equations and simultaneous constraints. |
| [Finding](#finding) | [Extra rows](../../claims/Yin_C_F0631_v1.md#changes) | Support menus, avoidance and variables per center. |
| [Finding](#finding) | [Reverse exchanges](../../claims/Yin_C_F0664_v1.md#exchange) | Two leaves, weighted sampling and area restriction. |
| [Finding](#finding) | [Stable action](../../claims/Yin_C_F0643_v1.md#actions) | Multiplication by the inverse substitution before block extraction. |
| [Finding](#finding) | [Selections](../../claims/Yin_C_F0674_v1.md#layers) | Designated quotient, signing agreement and two precision powers. |
| [Finding](#finding) | [Strict row](../../claims/Yin_C_F0674_v1.md#sites) | Noise margins and extension to noisy constants. |
| [Finding](#finding) | [Synchronization](../../claims/Yin_C_F0674_v1.md#compare) | Use of strict expansion and active letters. |
| [Finding](#finding) | [Reversal](../../claims/Yin_C_F0674_v1.md#reverse) | Median gauge, exact projection, inverse transposes and singular count. |
| [Finding](#finding) | [Joint test](../../claims/Yin_C_F0631_v1.md#row) | Restriction norms and incident phase lists. |
| [Finding](#finding) | [Input ideal](../../claims/Yin_C_F0670_v1.md#module) | Fixed tuple and exact evaluation maps. |
| [Finding](#finding) | [Sparse observation](../../claims/Yin_C_F0626_v1.md#linear) | One-sided recovery with stretched drives. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0631_v1.md#balanced) | Bounded coordinates and minimality at limits. |
| [Finding](#finding) | [Input count](../../claims/Yin_C_F0670_v1.md#count) | Original directions at arbitrary force sizes. |
| [Finding](#finding) | [Localized sources](../../claims/Yin_C_F0631_v1.md#observability) | Tight inverse repairs and joint observation margin. |
| [Finding](#finding) | [Bounded flags](../../claims/Yin_C_F0671_v1.md#layers) | Matrix units on the projected and intersected layers. |
| [Finding](#finding) | [Precisions](../../claims/Yin_C_F0671_v1.md#transport) | Steps 1–3 with the two scales and rational filter. |
| [Finding](#finding) | [Real quantifiers](../../claims/Yin_C_F0583_v1.md#convention) | Measurability and selection on rank strata. |
| [Finding](#finding) | [Source transport](../../claims/Yin_C_F0631_v1.md#transport) | Projection, localized inversion and subset comparison. |
| [Finding](#finding) | [Subset comparison](../../claims/Yin_C_F0583_v1.md#transfer) | Disjoint pivot estimate and polynomial loss on each cell. |
| [Finding](#finding) | [Exact variation](../../claims/Yin_C_F0670_v1.md#transport) | Preserving the fresh columns with unbounded embeddings. |
| [Finding](#finding) | [First interpolation](../../claims/Yin_C_F0670_v1.md#interpolation) | Directional error, old variable saving and rank contradiction. |
| [Finding](#finding) | [Input transport](../../claims/Yin_C_F0631_v1.md#inputs) | Schur lifts, independent rectangle and site-diagonal assembly. |
| [Finding](#finding) | [Rectangle test](../../claims/Yin_C_F0583_v1.md#random) | Bounded rational products and volume estimate with the reduced loss. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_F0583_v1.md#diagonal) | Three-set selection and comparison between a cell and a pair of cells. |
| [Finding](#finding) | [Abstract comparison](../../claims/Yin_C_F0670_v1.md#graph) | Keeping the evaluation maps out of the rational families. |
| [Finding](#finding) | [Multiple types](../../claims/Yin_C_F0647_v1.md#prescription) | Fixed extension and repeated restricted systems. |
| [Finding](#finding) | [Fresh directions](../../claims/Yin_C_F0631_v1.md#fresh) | Two increments and the relative count. |
| [Finding](#finding) | [Variable scale](../../claims/Yin_C_F0671_v1.md#prescription) | One free scale in derivatives and old equations. |
| [Finding](#finding) | [Column sample](../../claims/Yin_C_F0631_v1.md#pilot) | Common sample and span containment. |
| [Finding](#finding) | [Adaptive tables](../../claims/Yin_C_F0631_v1.md#tables) | Designated witnesses, remaining tables and degree cost. |
| [Finding](#finding) | [Cardinal polynomials](../../claims/Yin_C_F0626_v1.md#weights) | Directional Taylor errors, cleared weights and the complex square. |
| [Finding](#finding) | [Target change](../../claims/Yin_C_F0626_v1.md#failure) | Adjoint criterion and exact coordinate correction. |
| [Finding](#finding) | [Rank comparison](../../claims/Yin_C_F0631_v1.md#rank) | Complementary equations, pivot count and order of choices. |
