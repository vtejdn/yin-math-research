---
author: Yin
---

# Independent review of the comparison for one skew noise and a constant auxiliary block

<a id="finding"></a>
## Finding on the full argument

**Verdict.** The argument proves the [stated comparison](../../claims/Yin_C_F0550_v1.md#statement) for every fixed coupling, almost surely along the field-invertible sizes.
I found no remaining mathematical gap in this version.
The conclusion allows a separate real constant at each size, common to all disks and sheets.
It asserts neither eventual invertibility nor convergence of those constants.
This finding does not assess completion of either Task.

I performed this initial independent review for Yin at 2026-12-26T04:59 UTC as an isolated Codex reviewer with no role in proof development.
I received the [fixed candidate of 2026-12-26T04:53](../../claims/Yin_C_F0550_v1.md#decision-scalar-candidate), its specified mathematical inputs and the review scope.
I checked the statement and entire argument against those inputs without development discussions, author defenses or prior review findings.
I used the proved project inputs at their indicated scopes and checked the adaptations of their arguments here.

### Scalar equations and the two erasures

The unitary site gauge preserves independence, centering, absolute second moments and both truncation conditions.
The marked coefficient vanishes on the auxiliary input space.
Every nonzero subspace there gains at least one dimension before deletion of the first output, so the constant auxiliary tuple has no shrunk subspace.
Free finiteness excludes a zero atom, and weak singular convergence bounds both the proportion of zeros and the proportion of small positive values of \(H\).
This gives nullity \(o(n)\) and tightness of \(J=H^\dagger\).
Truncating each factor and telescoping gives the required tightness for the finitely many coefficient matrices, even if \(\|J\|\) is arbitrarily large.
The empty auxiliary space gives the same equations directly.

In (4) the ordinary correction is the ordinary part of \(M\) applied to a vector supported on \(T_0\), including after the principal change.
Applying \((I,-BJ)\) to columns of \(M\) gives \((X+D,B(I-JH))\).
The second range lies in \(B\ker H\), while omitted auxiliary output axes contribute \(BJ\) applied to those axes.
The transpose uses \(C^{\mathsf T}J^{\mathsf T}\) and \(C^{\mathsf T}\ker H^{\mathsf T}\).
Thus (6) accounts for both the omitted inputs and outputs, and restriction to \(T^c\) adds only columns already in \(\mathcal S_T\).
All coefficient data and the extra space \(\mathcal E\) are independent of \(X\) within each size.

For (10) the basis stays linearly independent as germs on each sheet.
A set of evaluations of area bounded below therefore supplies \(a\) evaluation rows with uniformly bounded inverse by successive tests against unit vectors in the remaining kernel.
Combining the low-rank approximations there would cost at most \(a(3(l_n+1)-1)<k_n\) in rank and \(O(e^{-b^2}\epsilon)\) in norm, contradicting (8) for positive \(\epsilon\).
Removing the two discarded ranges costs less than \(2(l_n+1)\) in rank, leaving the required singular bound at \(l_n+1\) for the bounded difference.

The joint observation uses \(X+D\) and \(X-D^{\mathsf T}\), enumerating the original \(T_0\) and the bounded source sets.
The rank allowance precedes the norm bound.
After erasing at most \(\eta_n n\) rows, the force and visibility bounds give stretch at least \(e^{-b^3}/(3\sqrt2 n^5)\) for each pair.
In (12) the loss is at most a fixed multiple of \(n^6e^{b^3}\) at each fixed stage.
For (11), two inverse stretches and (10) cost at most a fixed multiple of \(n^{11}e^{2b^3+b^2}\), absorbed by \(e^{4b^3}\).
The proportionality bound still applies for zero \(\epsilon\).
At fixed stages the countable norm cutoffs, Fubini and summable tail choices give the stated almost-sure area conclusion without independence across sizes.

Only the subsequent linear test enlarges \(T_0\) to \(T\).
The [original site rule](../../claims/Yin_C_F0502_v1.md#statement) exposes \(X\) only at the initial interval for the choice of \(T_0\).
The translations and \(\mathcal E\) fit the scalar theorem, with the extra translation matrices taken at coefficient zero.
No comparison of \(|T|\) with \(\eta_n n\) is needed.

### Selection and the two improvements

After exposing edges at the enlarged interval and \(T\), candidate data and the outside marks, the retained graph on \(V_0\cap I\setminus A\) has independent interior marks with the prescribed weights.
Both candidates on eligible edges are skew in the two orientations since each has positive conditional probability.
The [packet argument](../../claims/Yin_C_F0523_v1.md#packets) needs only the exposed graph, its cut counts and the size bound on the retained vertex set, also after removal of the central vertex.
The other tests, including any sample-dependent choices of initial projections, restrict the failure event.
They are never used to reweight this product law.

The gap and pivot regularity are always tested on the full ordinary operator.
Its one-sided estimates pass to the restriction since \(P_0E^{\mathsf T}\) kills both original removed spaces.
The extra norms are norms of fixed linear images of polynomial expressions of degree \(O(n)\), up to a common disk scalar.
Averaging the oscillation loss over pivots suffices.
In the directional determinant the rank-one term alone contributes zero.
Replacing \(y'\) by \(x\) in the mixed term costs \(e^{d_*-m+o(n)}\), and the remaining symmetric contribution costs \(e^{s_*-2m+o(n)}\).
This proves (16), including the zero symmetric term when \(\Gamma_j=0\).

For the first improvement the corner of minimum \(t\) keeps the common [deleted coordinate and cofactor scales](../../claims/Yin_C_F0525_v1.md#scale).
When \(a_*\) determines the improvement, (11) gives (18) immediately.
When \(d_*\) dominates, the skew norm exceeds the skew remainder exponentially.
The leading rank-one difference and the two pivot coordinates equal to one give
\[
  \|(y')^0-cx^0\|\ge
  \frac{\|(y')^0-x^0\|}{1+\|x^0\|}
  \ge e^{-t+d_*-O(w+b^4)}
\]
on \(I\) for every \(c\).
The residual after normalization modulo \(\mathcal S_T+\mathcal E+\mathbb C^{\{j\}}\) is at most \(e^{a_*-d_*+O(w+b^4)}\), below \(e^{-b^4}\).
The resulting visibility contradicts (12) at the proposed scale since \(g_0\) dominates \(w+b^4\).
The proportionality estimate is obtained before restricting to \(I\), and its upper bound survives restriction.

For the [ordered responses](../../claims/Yin_C_F0473_v1.md#responses), the changed forces are entirely in the retained coordinates.
When the common scaled cofactor modulus \(D_*\) is at least \(e^{-t+2m_1-\alpha n/2}\), the matching error divided by \(D_*\) is at most \(e^{-m_1+\alpha n/4+o(n)}\).
Below that threshold, including \(D_*=0\), the error is exponentially smaller than (18), so the two kernel restrictions give the bounds without division by \(D_*\).
The sampled lower bound uses the wedge times the squared pivot cofactor.
At most 24 axes are lost per pair of alternatives, leaving a common axis for at least half the marks by averaging over 100 axes.
Recovery in the original coordinates applies in both orientations since the observed rows are unchanged and the first columns of both pairs have full residual at most \(e^{-t}\).

For the second improvement, deletion takes place in \(L\) before restriction.
The common deleted inverse therefore gives the stated \(R_i\) even if \(B_s\) is singular.
The score \(t-d_*\) and \(v_i=-w_i\) bound \((R_i+R_i^{\mathsf T})w_i\) by \(e^{-t+d_*+o(n)}\).
In the transport identity the \(j\)-column and row give bounds \(e^{o(n)}\) on both \(w_i^{\mathsf T}U_i R e_i\) and \(w_i^{\mathsf T}V_i R^{\mathsf T}e_i\) using only cofactor ratios.
With \(a'=a_0-e_j x^{\mathsf T}a_0\), one has \(U_i^{\mathsf T}a'=a'\), and \(V_i^{\mathsf T}a'-a'\) is a multiple of \(e_i\) of size at most \(e^{-t+d_*+o(n)}\).
Since \(u+d_*<t\), the correction products after division by \((B_s)_{ii}\) cost \(e^{-t+o(n)}\).
This verifies (19a) without an upper bound on the leading inverse at the sampled points.

The two deleted equations have the same force off the pivot.
Subtracting cancels that force and leaves precisely \((D+D^{\mathsf T})R^{\mathsf T}a_0\) modulo the indicated spaces.
Scaling and (9) give residual at most \(e^{-s_*+a_*+o(n)}\), while (19a) gives wedge at most \(e^{-s_*+h_*+o(n)}\) after transfer.
Both estimates have the slack in (17), even after the \(e^{g_0/4}\) normalization loss for visibility.
The first column alone then needs full recovery.
The second column vanishes at the pivot, so its submean norm bound and the first pivot entry give a lower bound on the exterior product.
Dividing by the upper bound \(e^{O(w)}\) on the largest singular value gives the required minimum stretch.
The marked leaves lie in \(I\), and summing the recovered spaces costs \(O(n^{14/100})\) dimensions.
Division by the pivot and the difference estimate in (15) give the transposed restricted line as well.

The required recovery thresholds exceed \(n/(4b^3)\) eventually for fixed \(\alpha>0\).
The relative area loss \(O(n^{-\rho}+(w+\log n)/g_0)\) is \(o(1/b)\).
The polynomial probability bounds are summable over the grid, with the two first cases tested separately.
The disk spaces together cost \(O(n^{1/100+1/5})\) dimensions in addition to the common spaces.
The logarithmic losses are at most \(84\alpha n+o(n)\) in the determinant estimate and \(200\alpha n+o(n)\) off the gap.
For \(m_1=t/2\) the two projected leading factors already cancel the leading height.
Taking the countable stages and approximating both inverse and exterior square gives (20), preserved under enlargement by contraction.

### Lifting and the common constant

The auxiliary projection kills the two kernels and the coefficient images of \(V_s\) in both orientations.
Truncation above \(n\) costs \(o(n)\) dimensions and gives (21) on each fixed regular patch.
In the transpose equation with force \(E_1P_s^{\mathsf T}u\) the projected scalar part is \(N_s^{\mathsf T}u\).
Transposing the resulting bound and using (21) in the original equation gives (22).
The second full removed space is \(\overline{V_f}\), so the right projection really is \(P_f^{\mathsf T}\).
The strict comparison uses the identical prescribed minor at cutoffs one and two since the least active rank is one.
Subtracting gives \(n^{-1}\log^+s_2^\downarrow(N_f)\to0\), which passes to its scalar restriction.

At each invertible size both regularizations preserve field invertibility for sufficiently small allowable parameters.
Pointwise continuity off null sets controls the inverse and its exterior square simultaneously outside the stated small area.
The complementary inverse block of \(U^{\mathsf T}A_n U\) is \(U_2^* A_n^{-1}\bar U_2\) before the second change.
Its isometric extension preserves the directional tests.
The constant auxiliary block keeps the expression degrees bounded before elimination, and the singular value perturbation bound preserves tightness of the regularized auxiliary inverse.
After truncation the Schur correction adds rank at most \(k\) to \(r_n\).
Only the two graph estimates in the numerical comparison need that larger allowance.
The remaining comparison for \(p=1\) incurs logarithmic cost \(o(n)\) in area by the second singular value bound.
Clearing both orders with the same principal determinant gives nonzero families of degree \(O(1+2k+r_n)=o(n)\) in either parity, also for \(k=0\).
Thus the logarithm of the signed ratio contributes one scalar up to \(o(n)\) in local norms.
Equations (23), (20) and (22) then remove the variation of the first positive singular logarithm in area.
The strict comparison and centered exponential bound on the original determinant yield (2) in every stated local norm.
Multiplicativity cancels the channel changes with factor \(q\) for the normalized free logarithm.

**Source scope.** I found no missing substantive source input for these deductions.
I checked the cited project results and their uses, including the [regular sheet convention](../../claims/Yin_C_F0493_v1.md#statement), without re-auditing their full antecedent proofs or the original literature.
The finding covers the comparison modulo constants for this block class.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0550_v1.md#statement) | Full hypotheses, coupling, field-invertible sizes, common scalar and all finite local norms. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0550_v1.md#argument) | Complete proof through (23), including both equations with a singular auxiliary block. |
| [Finding](#finding) | [Coefficient bounds](../../claims/Yin_C_F0550_v1.md#threshold) | Singular thresholds, separate erasures and deterministic stages. |
| [Finding](#finding) | [Restricted pivots](../../claims/Yin_C_F0550_v1.md#pivots) | Compression, regularity, determinant test and both thresholds. |
| [Finding](#finding) | [First improvement](../../claims/Yin_C_F0550_v1.md#first) | Conditional product, relative wedge, matching and both original recoveries. |
| [Finding](#finding) | [Second improvement](../../claims/Yin_C_F0550_v1.md#second) | Restricted transport, force cancellation, scalar visibility, disk summation and return to the original inverse. |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_F0550_v1.md#lifting) | Full projections and comparison of the two norms. |
| [Finding](#finding) | [Minor bounds](../../claims/Yin_C_F0550_v1.md#minors) | Two perturbations, signed ratio, degree and passage to the all-sheet limit. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, off-diagonal second moments and Lindeberg condition, and diagonal truncation. |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Comparison with the unrestricted question and the limits of this special case. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Full tuple and loss of one output dimension on deletion. |
| [Finding](#finding) | [Multiplicativity](../../claims/Yin_C_F0394_v1.md#proof) | Matching the finite and free channel factors. |
| [Finding](#finding) | [Affine criterion](../../claims/Yin_C_F0510_v1.md#statement) | Effect of a constant on the projected logarithm criterion. |
| [Finding](#finding) | [Auxiliary tuple](../../claims/Yin_C_F0548_v1.md#argument) | Only the argument excluding a shrunk subspace. |
| [Finding](#finding) | [Free finiteness](../../claims/Yin_C_F0385_v17.md#statement) | Exclusion of a free kernel for the constant pencil. |
| [Finding](#finding) | [Weak singular laws](../../claims/Yin_C_F0397_v1.md#weak) | Individual inputs and constant auxiliary pencil under arbitrary coupling. |
| [Finding](#finding) | [Initial projections](../../claims/Yin_C_F0524_v1.md#statement) | Both orientations of the changed ordinary inverse through the second index. |
| [Finding](#finding) | [Field evaluations](../../claims/Yin_C_F0423_v1.md#curve) | Germ independence and exceptional levels. |
| [Finding](#finding) | [Joint test](../../claims/Yin_C_F0547_v1.md#wedge) | Proportionality and singular separation for the two bounded equations. |
| [Finding](#finding) | [Force bound](../../claims/Yin_C_F0548_v1.md#relative) | Central coordinate and changed leaves give the required pair stretch. |
| [Finding](#finding) | [Stage selection](../../claims/Yin_C_F0548_v1.md#sites) | Tail choices for joint observations in area. |
| [Finding](#finding) | [Scalar visibility](../../claims/Yin_C_F0549_v1.md#statement) | Translated residuals, support restrictions, enlarged erasure and exposure. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_F0546_v1.md#argument) | Ordinary operator, tail, heights and measurable initial projections. |
| [Finding](#finding) | [Pivot decomposition](../../claims/Yin_C_F0546_v1.md#pivots) | Scaled cofactors, one-sided bounds and the numerical expansion. |
| [Finding](#finding) | [Disk requirements](../../claims/Yin_C_F0546_v1.md#plan) | Distance tests and choice of a passing pivot. |
| [Finding](#finding) | [Thresholds](../../claims/Yin_C_F0548_v1.md#thresholds) | First cases and second condition with margin. |
| [Finding](#finding) | [Area loss](../../claims/Yin_C_F0500_v1.md#oscillation) | Normed polynomial targets averaged over pivots. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0546_v1.md#selection) | Exponents, conditional product event and fixed recovery parameters. |
| [Finding](#finding) | [Candidate marks](../../claims/Yin_C_F0441_v1.md#statement) | One color, opposite increments, weights and cuts. |
| [Finding](#finding) | [Cube](../../claims/Yin_C_F0442_v1.md#statement) | All corners and the exterior event after fixing the center. |
| [Finding](#finding) | [Original columns](../../claims/Yin_C_F0546_v1.md#first) | Pivot regularity and force increments at the base. |
| [Finding](#finding) | [Ordered matching](../../claims/Yin_C_F0546_v1.md#matching) | Common scale, two error regimes and axis deletions. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0523_v1.md#recovery) | Both full pairs in the first test. |
| [Finding](#finding) | [Array tests](../../claims/Yin_C_F0523_v1.md#statement) | Allowed sources, full residuals and first-coordinate observations. |
| [Finding](#finding) | [Transport](../../claims/Yin_C_F0546_v1.md#second) | Contractions of the deleted inverse identities with retained vectors. |
| [Finding](#finding) | [Annuli](../../claims/Yin_C_F0492_v1.md#statement) | Lower tests and transfer of polynomial expressions. |
| [Finding](#finding) | [Scaled pair](../../claims/Yin_C_F0546_v1.md#second-recovery) | Second column scaling, submean bounds and stretch. |
| [Finding](#finding) | [Wedge recovery](../../claims/Yin_C_F0523_v1.md#wedge) | Linear visibility on the pair followed by full recovery of the first column. |
| [Finding](#finding) | [Coordinate test](../../claims/Yin_C_F0522_v1.md#statement) | Prescribed menus and simultaneous recovery of the observed entries. |
| [Finding](#finding) | [Area and perturbation](../../claims/Yin_C_F0546_v1.md#finish) | Summation, common projections and the exterior square bound. |
| [Finding](#finding) | [Strict comparison](../../claims/Yin_C_F0509_v1.md#statement) | Same spaces and same minor for indices one and two. |
| [Finding](#finding) | [Rank-two test](../../claims/Yin_C_F0544_v1.md#statement) | Directional test and the positive leading logarithm. |
| [Finding](#finding) | [Graph estimates](../../claims/Yin_C_F0544_v1.md#argument) | Applicability with the enlarged rank bound. |
| [Finding](#finding) | [Numerical comparison](../../claims/Yin_C_F0544_v1.md#compression) | Dependence on the second singular value for the rank-two test. |
| [Finding](#finding) | [Signed minors](../../claims/Yin_C_F0422_v2.md#statement) | Nonvanishing and both parity signs. |
| [Finding](#finding) | [Algebraic norms](../../claims/Yin_C_F0506_v1.md#statement) | Sublinear degrees and centering across all sheets. |
| [Finding](#finding) | [Limit](../../claims/Yin_C_F0506_v1.md#limit) | From convergence in area to every finite local power. |
