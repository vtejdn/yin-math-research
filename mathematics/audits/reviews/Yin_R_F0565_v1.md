---
author: Yin
---

# Full one-sided projection at the least active rank

## Finding

At 2026-12-26T06:19 UTC an isolated agent for Yin independently checked the [statement](../../claims/Yin_C_F0562_v1.md#statement) and [entire argument](../../claims/Yin_C_F0562_v1.md#argument) of the 2026-12-26 candidate.
The reviewer had no part in developing the proof and received the fixed candidate, its mathematical inputs, the relevant Task scope and the applicable rules.
No development discussion, author defense or prior review finding was used.

**Verdict.** The proof establishes (1) and the residual comparison with either extra inclusion, under the stated separation, rank and invertibility hypotheses.
I found no outstanding mathematical gap or source correction in this argument.
I checked the fixed results at their uses and the steps adapted from their proofs, taking the established inputs at their stated scopes.
This review does not independently certify all the antecedent proofs or settle Axis A.
In particular the remaining logarithm at rank two still requires control.

### Ordering on a star

Order the sampled indices by nondecreasing score, breaking ties arbitrarily.
Every nonidentity permutation of \(d+1\) indices uses a strictly upper entry.
If all such entries fail the threshold, the sum of those permutation terms is \(O_d(e^{-\delta n+o(n)})\), smaller than the absolute diagonal product, contradicting rank at most \(d\).
Repetition of indices preserves the rank bound and also permits comparison by the diagonal bound.
On the set of mass \(p_0\) with permitted upper mass below \(\alpha\), each ordered pair of independent draws conditioned on this set succeeds with probability at most \(\alpha/p_0\).
Taking all \(d(d+1)\) ordered pairs before sorting proves the claimed bound.

The failing injections in the common-base argument have a common label after restriction.
Pullback to words, restriction to a cell and conditioning on the distinguished symbol all preserve the rank and entry bounds.
Take the packet parameter \(0<\gamma_{\rm p}<1/4000\) independently of the disk enlargement exponent.
For each of the two replacement laws the mass of bases with permitted probability below \(n^{-\gamma_{\rm p}}\) is \(O_d(n^{-\gamma_{\rm p}})\) after averaging over the symbol as necessary.
Restriction of a surviving law costs at most \(n^{\gamma_{\rm p}}\), leaving the record bound \(C n^{-(1-4\gamma_{\rm p})j}\) for \(j\) specified slots and the same distinctness estimate.
Only one packet changes, so both permitted edges start at the actual base and no transitivity is needed.
The pool variance estimate uses only this record bound and distinctness.
Applying the argument separately in the two directions of the partition gives the stated mark count with a common pool in the selected direction.

### Pivot and mixed determinants

For \(A_j'=B A_j C\) the form \(C^{\mathsf T}S B^{-1}\) gives congruence by \(C\) of each \(S A_j\), including the drift.
This is reversible for both values of the common sign, so normalization preserves the separation test.
The [ordinary correction ranges](../../claims/Yin_C_F0502_v1.md#statement) and their conjugates apply to the two Schur orientations.
Exposure fixes the principal change and the correction before the remaining marks are drawn.
The disk failure and the point tests can depend on the whole member.
The auxiliary projection tests qualify only the points where the conclusion is demanded, so their failure probabilities are unnecessary for selection.
Approximating the initial spaces on a fixed chart by rational spans of the same dimensions gives eventual pointwise success wherever the original inequalities held, thanks to the relaxed exponent.
Integrating the failure indicators gives the required upper limit on the exceptional area, and a countable near-minimization is measurable.

At a good specified point (3) implies \(s_r\le e^{-\alpha n+3w}\) and \(s_r/s_{r+1}\le e^{-\alpha n+6w}\).
The first bound permits the two leading-frame tests and the second makes the exterior remainder smaller than the leading pivot factor \(e^{-2b^3}\).
Deleting only the first \(r\) coordinates at the central site removes every primary increment from the complement.
Thus the common complementary minor fixes all corner heights \(v_r\) up to \(O_r(w)\).
The adjacent bordered minors bound \(d_*S\) using the minimum \(t\), and the same-order minors bound the scaled responses as in (6) of the central experiment.
Fixing a minimizing corner costs at most the constant factor \(2^m\) in probability.

For \(2r^2\) positive axes the padded lists have width \(2r^3\) in each orientation.
The disjoint forces on available sites give stretch at least \(1/(3n)\) on each flattened force list.
The zero residual away from those sites and the pivot allows the force estimate, giving stretch at least \(1/(3n^5)\) for each response list.
The determinant of the paired values is homogeneous of degree \(2r^2\) in distinct formal entries of the two blocks, up to the permutation transposing the second block.
Its coefficient norm is at least one.
Separate orthonormalizations preserve the residual supports and cost at most a polynomial in \(n\) in inverse substitution.
The joint test at this **one** member therefore gives the diagonal lower bound \(e^{-2b^3}\) for each determinant outside the prescribed fraction.
All lists and source counts are fixed before \(n\) varies.

On regular members the product in both orders expands into a fixed number of separated monomials in the two members.
The irregular block adds at most one to its rank.
All factors have upper bound \(e^{o(n)}\) by the scaled bounds at the specified point.
Thus (2) forces each mixed determinant separately to be at least \(e^{-\delta n-o(n)}\).
The selected exterior event has probability at least \(n^{-B_1-1}\), exceeding the packet exception with exponent \(B_1+5\) and the exponentially small observation exceptions together.
All possible weight ratios and signs for the fixed packet length form polynomial-size menus before the exterior marks.

### Recovering the full exponent

At a sampled point, scaling the two row blocks of a mixed determinant multiplies it by \(d_*^{r^2}(d_*')^{r^2}\).
The result is polynomial of degree \(O(n)\) in the generators, and the same is true with the members interchanged.
The annulus bounds for both deleted factors and these finitely many expressions recover the required estimates with \(o(n)\) logarithmic loss per comparison.
Ordering gives the bound \(e^{-t+o(n)}\) on both corner Schur matrices even for unbounded \(t/n\).

The inverse identity uses \(D_*'-D_*=\iota_i u_0+v_0\pi_i\) between the alternative row response and the base column response.
Each entry of \(Q=G_i'U+VF_i\) has symmetric quadratic rank at most \(4r\).
The corner differences and diagonal dominance argument therefore discard at most \(4r^3\) positive axes, leaving at least \(2r^2\) for the joint right inverse and retaining axis zero.
Its cofactor bound gives \(F_i(w_0)=0,\ G_i'(w_0)=I_r\) with \(\|w_0\|\le e^{\delta n+o(n)}\).
Consequently \(Q(w_0)=U(w_0)\) costs at most the square of this norm times the unit-ball bound.
Polarizing with \(w_0/\|w_0\|\) and a unit \(v\in\ker F_i\), then rescaling, costs only one power in the mixed term \(U(v)+G_i'(v)U(w_0)\).
This yields (4).
Exchanging members before transposition gives the pair \(G_i^{\mathsf T},(F_i')^{\mathsf T}\) and the map \(v_0^{\mathsf T}g_*^{\mathsf T}\) up to sign, so the second estimate also uses the base kernel.

The signed minors of the scaled base map annihilate it and have norm at most \(e^{o(n)}\) at the sampled points.
One pair of deletion lists works on an annulus event of fixed positive mass for each comparison.
The transfer to \(D_1\) uses polynomial expressions with an arbitrary real log threshold, hence adds \(o(n)\) uniformly in \(t\).
Each pair of alternatives retains at least \(m-2l_0\ge r^2\) common positive axes per orientation.
Fixing the two smaller lists loses at most a factor \(\binom m{r^2}^2\) in the mark count.
The same base direction now works at each center across its retained marks.
Subtracting and dividing by the distinguished weight costs at most \(6n\) including the triangle inequality, absorbed by the change from \(2\delta n+o(n)\) to \(3\delta n\).

### Variable points and comparison

The central coordinates control the unforced coefficients and the residual on the distinct leaves controls all other coefficients, giving stretch at least \(|d_*|n^{-6}\).
The signed minors defining a functional have disjoint monomials for distinct deleted columns.
With the submean lower bound on \(|d_*|\), inverse substitution loses at most \(r^2(g_0/(100(r^2+1))+6b)+O_r(1)\) in the logarithm.
Together with \(b^3\) this is below \(g_0/2\), as required by the marked observation.
Its exponent is \(t-3\delta n\), and the zero-coordinate predictions on a fixed positive fraction of leaves suffice for ordinary recovery.
The dimension per orientation is \(O_r(n^{2/100+2/100+1/10})\le n^{3/20}\) beyond the common axes.
The transposed observation uses the reversed weights.

The unprojected remainder \(Z_2\) is at most \(e^{-\alpha n+O_r(w)}\), small compared with \(|d_*|\), so the projected columns \(Z_1\) span the leading plane with lifting cost at most \(2/|d_*|\).
For the sharper estimate each inverse summand from \(r+1\) to \(h\) after the one projection has norm at most \(e^{2n/b^2}\).
Orthogonality of both singular bases bounds the remaining sum before projection by \(e^{O(b^2)}\).
Applying these bounds to \(LZ\) gives \(\|PZ_2\|\le e^{-t+o(n)}\), removing the \(u\) loss.
Recovery and lifting thus give \(e^{-t+3\delta n+o(n)}\) in each orientation, with slack for rational approximation.
Here \(w/g_0\to0\) and \(3\delta<\alpha/2\).

Outside disks of vanishing total area the good points and required site tests overlap on more than half of each eligible disk by bounded overlap and their area estimates.
On a failing disk this would give the specified-point event on more than half of it.
Integration at the specified point and summation over \(O(n^{1/100})\) disks use a summable \(O(n^{-6+1/100})\) bound.
The joint test costs vanishing area, and the common axes and initial spaces are counted once per chart.
The extra disk dimensions sum to \(o(n)\).
On the other good disks \(\ell_r-\ell_{r+1}\le\alpha n+6w\).
The initial projection through \(r+1\) suffices there, extending through the end of a tie or using the tail if the tie crosses \(h\).
Countable stages with \(2\alpha<a\) remove the area budget and allow the dimension fractions to decrease without a coupling restriction.

After the [principal change](../../claims/Yin_C_F0509_v1.md#ordinary), the error at most one and the bounded channel factors preserve both required scales.
The channel images use the conjugated transpose space on the right.
The single-size minimization keeps the two original \(h/n\) statistics at \(r+1\) and includes both \(1/n\) statistics at \(r\).
Continuity at fixed dimensions, truncation and the positive integrable density justify the same rational selection.
For either inclusion the compressed inverse \(C\) satisfies in area
\[
  0\le \frac{J_h(C)-J_{r-1}(C)}n
    \le \frac{\log^+s_r^\downarrow(C)}n
       +\frac hn\log^+s_{r+1}^\downarrow(C)\longrightarrow0 .
\]
Only the second term needs the factor \(h\).
The established minor bounds and local power argument apply at the unchanged degree and dimension allowances.
The [exact and projective events](../../claims/Yin_C_F0510_v1.md#statement) and the single-size summability argument are unchanged.
For the [prescribed input noises](../../claims/Yin_C_F0510_v1.md#noise) the pseudovariances are multiplied by \(c=(1+t_n^2)^{-1}\).
Each separation sum is then the convex combination with weights \(c,1-c\) of the original sum and \(g(1-1/n)\) for \(g\) active letters, preserving a positive lower bound also for the Taylor approximation sequence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0562_v1.md#statement) | Both full exponent estimates, either inclusion and single-size choices on the stated sizes. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0562_v1.md#argument) | Whole proof, including permitted comparisons and the following five sections. |
| [Finding](#finding) | [Disk](../../claims/Yin_C_F0562_v1.md#disk) | Qualified failure, weaker gap and pivot. |
| [Finding](#finding) | [Mixed pairs](../../claims/Yin_C_F0562_v1.md#mixed) | Joint diagonal tests and ordered comparisons. |
| [Finding](#finding) | [Polarization](../../claims/Yin_C_F0562_v1.md#division) | Both kernels, finite lists and annulus transfer. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0562_v1.md#recovery) | Unforced columns and trailing inverse estimates. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0562_v1.md#finish) | Area, measurability and residual logarithms. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of progress only. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Array, normalization and coupling conventions. |
| [Finding](#finding) | [Strict comparison](../../claims/Yin_C_F0540_v1.md#statement) | Events, minor and single-inclusion conventions. |
| [Finding](#finding) | [Joint test](../../claims/Yin_C_F0561_v1.md#statement) | Signs, fixed widths, sources, degree and area. |
| [Finding](#finding) | [Initial projections](../../claims/Yin_C_F0540_v1.md#ordinary) | Simultaneous one-sided estimates through the cutoff. |
| [Finding](#finding) | [Residual theorem](../../claims/Yin_C_F0542_v1.md#statement) | Target at one below the least active rank. |
| [Finding](#finding) | [Ordered changes](../../claims/Yin_C_F0523_v1.md#selection) | Mark count, alternatives and common pool. |
| [Finding](#finding) | [Fiber](../../claims/Yin_C_F0497_v1.md#fiber) | Single packet and word laws. |
| [Finding](#finding) | [Cells](../../claims/Yin_C_F0497_v1.md#cell) | Two tail restrictions and record bounds. |
| [Finding](#finding) | [Common base](../../claims/Yin_C_F0497_v1.md#base) | Restriction to failing injections. |
| [Finding](#finding) | [Pool](../../claims/Yin_C_F0497_v1.md#pool) | Joint hit for the retained records. |
| [Finding](#finding) | [Partition](../../claims/Yin_C_F0523_v1.md#packets) | Both directions and fixed probability exponent. |
| [Finding](#finding) | [Signs](../../claims/Yin_C_F0424_v1.md#statement) | Transformation by congruence. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_F0542_v1.md#disk) | Good fraction, points and height errors. |
| [Finding](#finding) | [Rational choice](../../claims/Yin_C_F0546_v1.md#argument) | Initial projections with slack. |
| [Finding](#finding) | [Central experiment](../../claims/Yin_C_F0542_v1.md#central) | Exposure through the scaled bounds (6). |
| [Finding](#finding) | [Ordinary tests](../../claims/Yin_C_F0523_v1.md#statement) | Force estimate and scalar recovery. |
| [Finding](#finding) | [Sparse substitution](../../claims/Yin_C_F0541_v2.md#use) | Inverse substitution after orthonormalization. |
| [Finding](#finding) | [Menus](../../claims/Yin_C_F0542_v1.md#labels) | Exterior exponents and graph observation choices. |
| [Finding](#finding) | [Inverse identity](../../claims/Yin_C_F0542_v1.md#division) | Order of factors, transposition and transfer. |
| [Finding](#finding) | [Annuli](../../claims/Yin_C_F0492_v1.md#statement) | Lower sampling and uniform transfer for arbitrary log thresholds. |
| [Finding](#finding) | [Corner reduction](../../claims/Yin_C_F0541_v2.md#argument) | Rank and number of deleted coordinates. |
| [Finding](#finding) | [Unforced recovery](../../claims/Yin_C_F0542_v1.md#recovery) | Common directions and both sets of columns. |
| [Finding](#finding) | [Marked observations](../../claims/Yin_C_F0522_v1.md#statement) | Spread, menus, errors and dimensions. |
| [Finding](#finding) | [Summation](../../claims/Yin_C_F0542_v1.md#area) | Disk budgets and separate normalization at the new index. |
| [Finding](#finding) | [Channel changes](../../claims/Yin_C_F0540_v1.md#projection) | Tail, true inverse and conjugation. |
| [Finding](#finding) | [Measurable choice](../../claims/Yin_C_F0540_v1.md#measurable) | Truncated statistics with both scales. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_F0540_v1.md#criterion) | Minor comparison, local powers and single-size events. |
