---
author: Yin
---

# Independent review of the paired tests with different denominator constraints

## Finding

**Verdict.** I find the full argument of [C0641 v1](../../claims/Yin_C_F0641_v1.md#statement) sufficient for (2) and (3), including the use of \(D\) in (3), the common exceptional areas and the order of the Gaussian choices.
No mathematical gap remains in these tests.
They concern a signed subclass with an active marked letter absent from \(Q\).
These estimates alone do not prove Brown measure convergence in Axis B.

I reviewed the candidate of 2026-12-26T17:45 for Yin at 2026-12-26T17:54 UTC as a separate agent outside proof development.
This was an initial isolated review of the statement and whole argument with the indicated Task scope and fixed inputs below.
I received no proof-development discussion, defense or earlier review conclusions.
I checked the cited mathematical interfaces and the adaptations to this proof.
I did not re-audit the entire chains behind those inputs or assess completion of the Task.

### The two constraints and the observed quotient

Write \(K=\ker Q\) and \(L_0=\ker Q^*\).
The middle equation gives \(M_z G-I\) with image in \(J L_0\).
Also \(G M_z-I\) vanishes on \((P^*K)^\perp\) by uniqueness, so the image of \(M_z^{\mathsf T}G^{\mathsf T}-I\) lies in \(P^{\mathsf T}\bar K\) by bilinear annihilation.
On every retained row, including its columns in \(T_0\), the sign assumptions give \(M_z^{\mathsf T}S^{\mathsf T}=\tau S M_z\) and \(\bar Q=Q^\sharp\).
Consequently the two last components in (4) have drives \(\mathcal R f\) and \(\tau\mathcal R f\) modulo the indicated crossing ranges.
Multiplying the entire second solution by \(\tau\) for the sparse prescription gives exactly the same drive as for the first.
Neither step identifies \(S J L_0\) with \(P^*\bar K\).

The diagonal omissions can be accommodated by choosing each stage late enough for the almost sure tail bounds on the omitted counts and \(k/n\), with a deterministic \(s_n\) intermediate between \(k+(\log n)^{24}\) and \(m_n\).
They use no fresh off-diagonal entries.
The square Gaussian distance estimate applies once on \(V\) of dimension at most \(4qk\), with the empty case giving the identity.
Thus \(\|\mathcal R\|\) costs at most a polynomial eventually, and \(\ker\mathcal R^{\mathsf T}\) contains \(\bar V=V\).
The border, both kernel spaces and the projection data stay fixed under the tested changes.

The common substitution exists since the three nonzero determinant conditions can be imposed at one common amplified size.
The simple last action is inequivalent to every constant simple action in the upper group.
The image of the noise ideal on the last simple is full and can be taken zero on the other simple types by simultaneous prescription.
After taking a high power the upper group vanishes and the selector has lower row \((E,I)\).
Its idempotence allows arbitrarily many noise factors, so the rows obtained by sandwiching survive all common-kernel removals.
The nonzero observation on the last component then recovers that component modulo channel images of the upper two, annihilated after restriction and \(\mathcal R^{\mathsf T}S^{\mathsf T}\).
Right multiplication by a normalized marked generator kills the earlier columns altogether.
The surviving factor \(M_z(U_0)^{-1}(d\otimes e_u)\) has rank \(r\), so one recovers every row of \(e^{\mathsf T}\) before projection.

For (5) let \(h_0\) be the maximum on its right before the exponential factor.
The final quotient has norm at least \(n^{-C}h_0\) on \(O\).
The masked Gaussian columns vanish on the first range of tested rows.
In the second range the mask removes only \(o(n)\) columns from the map applied to the Gaussian input in the singular value estimate, retaining a fixed positive fraction of the lower bounds.
The vector test on \(O_1\) uses only a fixed number of extra colors because the physical Gaussian columns, including all \(k_n\) probes, occupy \(O(s_n)\) slots.
The reserved sites lost here number \(o(n)\).
If \(h_0>0\), failure at \(n/100\) sites gives a squared tail at the fixed endpoint at most \(C n e^{-4(\log n)^3}h_0^2\).
Iteration back to index zero costs \(e^{O((\log n)^2)}\), contradicting the lower bound.
This tests arbitrary coefficients on the same Gaussian spans, including adaptive linear combinations.
For \(h_0=0\) the inequality already holds.

### Simultaneous prescription and mixed derivative

For the trace test on \(a_0=p_0+2q\) copies of (4), the input rows from the selector must be followed by \(U_0^{-1}\) to test the output.
Acting on \((d,d)\) in the last block therefore gives precisely the two identical column groups \((C,C)\) there as \(C\) varies.
Availability bounds the projection of bounded supports onto the omitted ranges, and least stretch separates the different scalar sources.
Hence the single-row estimate controls the restriction to this target independently for each source.
The noise images span the last output channels by dual strict expansion, or by active noise in order one.
Thus the drift image lies in the same span and the complementary old equations annihilate every target correction.

Off the finite spectrum the completion differs from \(M_z\) by rank at most \(3k\), and \(Q^\sharp-\bar Q\) has rank \(o(n)\) by the diagonal condition.
By triangularity the nullity of (4) is at most the sum of its diagonal nullities, hence \(o(n)\) on all levels used.
The interpolation count has \(d_0=2ra_0\) local coordinates per source and \(d_0 b\) stacked coordinates.
The saving in complex variables per failed site is \(b-d_0+1-s_0-m_0\ge1\), as needed in the old equation count.
The directional errors, the bound \(e^{128(\log n)^3}\) before fixed factors and the uniformity in common conditions thus apply to the paired target.
The tests count exceptional sites separately for each list and common constraint.
No common exceptional set over all extra rows is required.

For the difference use the entries of both small determinant representations and differentiate the difference of their cofactor polynomials.
The Boolean degree and number of entries remain bounded at width \(4r\).
The first derivative argument imposes both sets of vanishing conditions at the alternative.
The weighted matrix at the original member uses \(F\) and the difference only, so the selected first conditions control the mixed derivative on all second directions with that weight.
The pivot replacement gives a bounded list of polynomial choices, with degrees \(O(n)\) after clearing fixed denominators.
Since the first derivatives along \(x\) vanish at the base, division by \(F\) costs \(M_1+|P_{\rm cof}(0,0)|M_0\).
For either scalar pairing \(B_0\) the relevant combination is \(-\xi_0D_y B_0-D_xD_y B_0\).
Using \(Z_{t'}(L_{t'}-L_s)Z_s\) after \(\alpha_y\) and \(Z_s(L_{t'}-L_s)Z_{t'}\) before \(\beta_y\) cancels the terms with \(\alpha_y Z_{t'}v\) and \(u Z_{t'}\beta_y\) by the matching equations.
This needs no bound on the individual cofactors in the difference test.

Indeed \(S d=e T_1\) and \(T_1^{\mathsf T}=\tau\sigma T_1\) follow from the marked coefficient alone.
The response \(T_1^{-1} V_i^{\mathsf T} T_H\) uses \(T_1^{-1}d^{\mathsf T}=\tau\sigma e^{\mathsf T} S^{-\mathsf T}\), so both normalized responses have identical scalar weights \(\sigma a_j\).
This permits prescribing (6) and (7) separately at their own members.
The first equality of (6) gives \(U_i^{\mathsf T}T_1=T_H V_i\).
The second gives both matching equations with \(\gamma=b_{g',H}^{\mathsf T}T_H\) and \(\delta=d_{f,H}\), also for the exchanged pair.
Once (8) holds, \(\mathscr D_i\mathscr D_H^\dagger\) implements (6) at \(\xi_0=1\) with Hilbert–Schmidt norm at most \(2e^{g_1/100}\).
Adding the single extra homogeneous row and normalizing then gives (9).
For (10) the prescribed row descends through the same kernel by (8).
A maximum minor at the actual rank gives the bounded row replacement coefficients, including the zero formula at rank zero.
Finally
\[
  \sigma b_{g',l}^{\mathsf T}T_1 c\delta
   =\sigma\delta^{\mathsf T}T_H^{\mathsf T}a b_{g',l}
   =\tau(h^{\mathsf T}Af)(b_{g',l})_1 .
\]
Together with \(\gamma a d_{f,l}\) this gives exactly the observed scalar in (11).
The other coefficients keep the ordered products displayed before (11) and depend only on the original member for each fixed formula.

### Rank, area and probability

At a good point factor the full stack of generic rank \(l>0\) as an isometry times a full \(l\)-row matrix.
For any unit direction in the isometry coordinates one can lift through the second factor.
The maximum in (5) for the lift is at least \(1/\sqrt 2\).
Testing a direction annihilating the previously selected rows gives the next row distance at least \(e^{-2(\log n)^3}/\sqrt{2r}\).
This succeeds in each successive primary interval since \(1/16-4/100>0.015\).
The product of distances bounds the normalized minor from below.
The full \(l\)-row factor cancels in the ratio of exterior norms, even with dependent original columns.
As \(0.015^4-10^{-12}>10^{-9}\), the quadruple count survives.
Submean at the good point costs relative area \(O(w/g_1)\), and a largest surviving restricted minor bounds all row replacements by \(C e^{g_1/500}\).
The polynomial cost of stacking the rows fits (8).
There is no lower bound on the smallest nonzero singular value in this argument.
At generic rank zero the full stack vanishes identically.

On each fixed region cleared minor vectors have degree \(O(n)\).
The integrated deficit after averaging over quadruples and dividing by \(w\) is \(O(n^{-3/2000})\), still vanishing after multiplication by \(1+k_n\).
The candidate cut and degree estimates apply to the retained available sites.
In particular \(0.4(0.05)>1/100\) supplies the primary eligibility test.
After fixing candidate and exterior data, the four rows have disjoint leaf sets and the two cut products are independent before requiring success.
Averaging fixes the quadruple, and the independent uniform injections after exposing ordered tails permit the box bound \(n^{-9\cdot 2^{m'}}\) before collisions.
The loss \(m'n^{-k'/3}\) is negligible.
Grouping within each row preserves disjoint nonempty changes and scalar least stretch at least \(1/(3n)\).

The primary increment has rank at most \(8r\) for every substitution.
The grouping proof applies to the combined list with \(\Delta\) and \(\Delta B\) in the difference case, even if \(\Delta B\) vanishes identically.
The determinant maximizer on the retained cube controls the first height as well.
After submean the two bounds in (14) follow, since the difference cofactor uses \(2\Delta (g^{\mathsf T}B q_j)\) before normalization.
No factor involving \(N/D\) occurs.

The common second conditions and all allowed deletions can be tested at each alternative using only that member and the fixed primary axes.
Integration loses fewer than \(n/100\) centers.
The secondary event has mass at least \(n^{-12\cdot2^{m'}-1}\), exceeding the sum of the packet and prescribed-coordinate error probabilities.
At least \(n b_n/(600 k_2)\) distinguished marks are available with two positive alternatives, enough for \(4\theta n b_n\).
They share one pool, and each subtraction costs at most \(6n\) including division by the distinguished weight.
Outside relative area \(4\epsilon_2+O(w/g_1)\), at least half the pairs survive.
The first kernel is common to all pairs of its center at the point, while the extra row was used only for the test (9).
For each of the boundedly many rational formulas the leaf entries admit a common denominator of degree \(O(n)\).
C0635 at threshold \(-t-7g_1\) thus gives the error \(e^{t+17g_1}\) and \(O(n^{2/100})\) families, within (12).

The integrated joint error is summable since \(\sum_n (1+k_n)n^{-6}<\infty\).
The simultaneous tests need only hold eventually on the original samples.
For the remaining disks the prescribed fixed relative loss for the initial probes costs a finite union, and discarding levels failing more than half of the difference tests costs at most twice that fixed loss by averaging.
Neither summability nor the area argument needs cross-size independence.

### Recovery, selection and sources

For \(\tau=-1\), put \(u=g^{\mathsf T}Ag\), \(v=g^{\mathsf T}Aq_j\), \(w'=g^{\mathsf T}A^{\mathsf T}q_j\).
The difference column is \(u(x_{q_j}+y_{q_j})-v y_g-w'x_g\).
Its last drive modulo omitted ranges is \((v-w')\mathcal R g\), since the two terms in \(\mathcal R q_j\) cancel.
Thus the omitted Gaussian colors needed for recovery can be formed with only initial probes and projection columns, even though the visibility test used more columns.
All coefficients on the omitted ranges may depend on the later probes.

The individual fixed spaces in C0635 depend on the pool, leaf classes and a bounded number of menu choices per leaf.
Each has polynomially many discrete choices per leaf, giving at most \(\exp(C_1n\log n)\) single pairs with fixed \(C_1\).
C0622 supplies one common space and an additional \(O(n^{1/10+2/100})\) dimensions per pair.
Applying the physical projection, taking channel coordinates and adjoining conjugates cost a fixed dimension factor.
Selecting only the lists needed over the grid costs \(O((1+k_n)n^{0.16})\) extra dimensions.
The first projection uses only the initial lists and the common space.
Each further single-pair exclusion gives a family member with range contained in \(\operatorname{ran}\Pi_{\rm in}\).
The final projection excludes all selected difference spaces, so \(\operatorname{ran}\Pi\subseteq\operatorname{ran}P_j\) for every member used at a retained level.
The height comparison \(e^t\le e^w\max(1,\|A_*\|)\) absorbs the recovery and polynomial losses in \(e^{50g_1}\).

The [real formula test](../literature/Cos00/readme.md#ordered-real-field) used in C0583 applies to the simultaneous rank and norm tests on closed regular disks, treating the numerical thresholds as parameters.
For the recovery choices one can require each additional space orthogonal to the common one by projecting it off the latter.
The projections then add, so for each fixed input the admissible tuples of projections form a compact set under the closed bounds in C0622.
Testing intersections with successive closed boxes and retaining the first feasible subbox gives Borel choices for the finite family.
The area tests integrate Borel indicators and the list choices are finite.
The candidate representation can be coupled to the given array before the probes.
In its mixture \(\mu=(1-p)\mu^0+p\mu^1\), one may sample the mark given the realized entry with probability \(p\,d\mu^1/d\mu\) there and draw the unused candidate independently from its component law.
This preserves the original coupling of sizes.
Any supplementary independent randomization can also be fixed by Fubini after obtaining the almost sure conclusion.

C0507 describes the pathwise exhaustion.
The deterministic choice here follows from the additional tail step in C0641.
For stage \(j\), choose the starting size so the probability of any later violation of its fixed allowances is below \(2^{-j}\).
These choices use the law alone and preserve the order of sampling.
The menu counts precede the shrinking tolerances.

I found the fixed project inputs adequate at the scopes below.
For real quantifier elimination I used the recorded statement of Coste's October 2002 text, Theorem 2.6 on printed page 28, for real polynomial formulas with parameters.
I did not re-audit its proof.
I found no missing substantive source for the new deductions within this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0641 v1, statement](../../claims/Yin_C_F0641_v1.md#statement) | Both estimates under (1), Gaussian order, fixed menus, area and dimension quantifiers. |
| [Finding](#finding) | [C0641 v1, argument](../../claims/Yin_C_F0641_v1.md#argument) | Full argument from ordinary preparation through recovery and exhaustion. |
| [Finding](#finding) | [C0641 v1, projection](../../claims/Yin_C_F0641_v1.md#projection) | Both residuals, support restrictions, crossing terms and oblique projection. |
| [Finding](#finding) | [C0641 v1, visibility](../../claims/Yin_C_F0641_v1.md#visibility) | Common substitution, selector, final quotient and uniform (5). |
| [Finding](#finding) | [C0641 v1, prescription](../../claims/Yin_C_F0641_v1.md#prescription) | Identical paired drives, reachable target and interpolation count. |
| [Finding](#finding) | [C0641 v1, mixed](../../claims/Yin_C_F0641_v1.md#mixed) | First and second equations, ordered cancellation, (6) through (10). |
| [Finding](#finding) | [C0641 v1, observation](../../claims/Yin_C_F0641_v1.md#observation) | The complete row of leaf coefficients and (11). |
| [Finding](#finding) | [C0641 v1, disk](../../claims/Yin_C_F0641_v1.md#disk) | Generic ranks, exterior minors, deficits, incidence, grouping and (14). |
| [Finding](#finding) | [C0641 v1, secondary](../../claims/Yin_C_F0641_v1.md#secondary) | Positive alternatives, (12), measurability and integrated failure bounds. |
| [Finding](#finding) | [C0641 v1, recovery](../../claims/Yin_C_F0641_v1.md#recovery) | Gaussian cancellation, projection order, family size and deterministic stages. |
| [Finding](#finding) | [T0012 v4, axis-b-operators](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Only the singular rational evaluation setting and distinction from convergence. |
| [Finding](#finding) | [C0623 v1, statement](../../claims/Yin_C_F0623_v1.md#statement) | Array normalization, free denominator and generic strict block hypotheses. |
| [Finding](#finding) | [C0638 v1, statement](../../claims/Yin_C_F0638_v1.md#statement) | Scope comparison with the earlier kernel identity. |
| [Finding](#finding) | [C0621 v1, border](../../claims/Yin_C_F0621_v1.md#border) | Middle constraints, transpose residual, completion and border fixed under marked changes. |
| [Finding](#finding) | [C0502 v1, ordinary](../../claims/Yin_C_F0502_v1.md#ordinary) | Admissible initial omissions and both exterior ranges. |
| [Finding](#finding) | [C0623 v1, certificates](../../claims/Yin_C_F0623_v1.md#certificates) | Deterministic source width and initial omitted interval. |
| [Finding](#finding) | [C0624 v1, pencil](../../claims/Yin_C_F0624_v1.md#pencil) | Square Gaussian transversality and polynomial projection norm. |
| [Finding](#finding) | [C0623 v1, active](../../claims/Yin_C_F0623_v1.md#active) | Normalized generators, selector and row spaces through quotient steps. |
| [Finding](#finding) | [C0628 v1, actions](../../claims/Yin_C_F0628_v1.md#actions) | Separation of the nonconstant type from all constant simple types. |
| [Finding](#finding) | [C0622 v1, statement](../../claims/Yin_C_F0622_v1.md#statement) | Minimal row pair, uniform recovery, common and additional dimensions. |
| [Finding](#finding) | [C0622 v1, reconstruct](../../claims/Yin_C_F0622_v1.md#reconstruct) | Common kernel quotients, omitted ranges and level-independent recovery. |
| [Finding](#finding) | [C0637 v1, relative](../../claims/Yin_C_F0637_v1.md#relative) | Extraction of the full marked row list by one normalized generator. |
| [Finding](#finding) | [C0623 v1, spread](../../claims/Yin_C_F0623_v1.md#spread) | Recurrence (15), vector estimate (18) and masked Gaussian extension. |
| [Finding](#finding) | [C0626 v1, statement](../../claims/Yin_C_F0626_v1.md#statement) | Sparse support, scalar least stretch, common conditions and deletion bounds. |
| [Finding](#finding) | [C0626 v1, linear](../../claims/Yin_C_F0626_v1.md#linear) | Trace observation, actual quotient forces and restricted row tests. |
| [Finding](#finding) | [C0626 v1, rectangle](../../claims/Yin_C_F0626_v1.md#rectangle) | Cross span, uniform interpolation argument and its paired substitution. |
| [Finding](#finding) | [C0626 v1, variables](../../claims/Yin_C_F0626_v1.md#variables) | Rank after deleting columns and variable savings at failed sites. |
| [Finding](#finding) | [C0626 v1, precision](../../claims/Yin_C_F0626_v1.md#precision) | Logarithmic precision with fixed axis counts. |
| [Finding](#finding) | [C0638 v1, form](../../claims/Yin_C_F0638_v1.md#form) | Marked channel factorization and sign only. |
| [Finding](#finding) | [C0636 v1, statement](../../claims/Yin_C_F0636_v1.md#statement) | Widths, kernel, common equations and deletions. |
| [Finding](#finding) | [C0636 v1, argument](../../claims/Yin_C_F0636_v1.md#argument) | First derivative on the joint list of cofactor squares. |
| [Finding](#finding) | [C0636 v1, weights](../../claims/Yin_C_F0636_v1.md#weights) | Weighted mixed estimate using the difference polynomial. |
| [Finding](#finding) | [C0636 v1, choices](../../claims/Yin_C_F0636_v1.md#choices) | Finite pivot lists and degree of first conditions. |
| [Finding](#finding) | [C0636 v1, cancellation](../../claims/Yin_C_F0636_v1.md#cancellation) | Both inverse identities and the two terms canceled for each pairing. |
| [Finding](#finding) | [C0638 v1, directions](../../claims/Yin_C_F0638_v1.md#directions) | Matrix relations now imposed by prescription at separate members. |
| [Finding](#finding) | [C0637 v1, heights](../../claims/Yin_C_F0637_v1.md#heights) | Disk grid, deficits and joint pointwise failure strategy. |
| [Finding](#finding) | [C0635 v1, statement](../../claims/Yin_C_F0635_v1.md#statement) | Both pointwise tests, common denominator, pool and error threshold. |
| [Finding](#finding) | [C0635 v1, fixed](../../claims/Yin_C_F0635_v1.md#fixed) | Per-leaf data describing each fixed space. |
| [Finding](#finding) | [C0500 v1, oscillation](../../claims/Yin_C_F0500_v1.md#oscillation) | Integrated deficit for polynomial vectors uniformly in the target dimension. |
| [Finding](#finding) | [C0638 v1, sites](../../claims/Yin_C_F0638_v1.md#sites) | Exterior norm comparison and passage to row bounds. |
| [Finding](#finding) | [C0638 v1, cube](../../claims/Yin_C_F0638_v1.md#cube) | Disjoint stars and common exterior probability. |
| [Finding](#finding) | [C0441 v1, statement](../../claims/Yin_C_F0441_v1.md#statement) | Independent eligible marks, graph bounds and weight separation. |
| [Finding](#finding) | [C0441 v1, sampling](../../claims/Yin_C_F0441_v1.md#sampling) | Coupling the candidate mixture to the original entry. |
| [Finding](#finding) | [C0633 v1, primary](../../claims/Yin_C_F0633_v1.md#primary) | Exposure order and propagation of two upper heights. |
| [Finding](#finding) | [C0442 v1, box](../../claims/Yin_C_F0442_v1.md#box) | Product bound and coincident choices on independent axes. |
| [Finding](#finding) | [C0624 v1, selection](../../claims/Yin_C_F0624_v1.md#selection) | Grouping with bounded Boolean degree for the combined list. |
| [Finding](#finding) | [C0497 v1, statement](../../claims/Yin_C_F0497_v1.md#statement) | One packet, two alternatives preserving the label and a common pool. |
| [Finding](#finding) | [C0637 v1, cube](../../claims/Yin_C_F0637_v1.md#cube) | Secondary event and number of successful marks. |
| [Finding](#finding) | [C0583 v1, convention](../../claims/Yin_C_F0583_v1.md#convention) | Finite-dimensional real parameter tests and Borel selections. |
| [Finding](#finding) | [C0633 v1, sketch](../../claims/Yin_C_F0633_v1.md#sketch) | Realization of initial Gaussian columns as omitted ranges. |
| [Finding](#finding) | [C0507 v1, columns](../../claims/Yin_C_F0507_v1.md#columns) | Compact exhaustion with shrinking losses at the pathwise scope. |
