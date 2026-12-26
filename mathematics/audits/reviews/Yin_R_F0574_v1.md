---
author: Yin
---

# All small singular directions in separated and exactly symmetric blocks

## Finding

At 2026-12-26T08:31 UTC I independently reviewed the full statement, proof and realization consequences of [Yin_C_F0571_v1](../../claims/Yin_C_F0571_v1.md#statement) as fixed in the [08:24 candidate](../../claims/Yin_C_F0571_v1.md#decision-planes-candidate).
I worked in an isolated agent context with no role in the development, starting from the candidate and then checking the fixed inputs below and their necessary definitions under the applicable rules.
I received no development discussion, author defense or prior review finding.

**Verdict.** The proof establishes (2) at every indicated index in both orientations and the centered determinant limit (1) under either stated hypothesis.
I found no mathematical gap requiring repair.
The realization conclusions hold on the common qualifying sizes with the event conventions of the cited assembly.
The result leaves the general planar question open, in particular the case of phase distances tending to zero without exact symmetry and without another applicable block result.

### Hypotheses and induction

I used [strict expansion at the regular evaluations](../../claims/Yin_C_F0493_v1.md#statement) on the sheets, with the [complex subspace condition](../../claims/Yin_C_F0424_v1.md#statement).
For channel changes \(A_j'=U A_j V\), the sign witness changes to \(V^{\mathsf T} S U^{-1}\), giving congruence for every coefficient including the drift.
The changes add the same \(\log|\det U\det V|\) to the two sides of the comparison at each regular evaluation.
The exact case uses the stated array coordinates, the reflection sign of the marked letter and symmetry of the corrected ordinary matrix over the field.

The principal correction and its adjoint have the two ordinary range inclusions by the off-diagonal factors and Hermitian inputs.
They are frozen before the remaining ordinary marks.
For the estimates beyond \(r\), the reflected change applied to a maximal-minor direction is zero because \(R_i a_i=0\) in the star calculation.
The other term contains \([W_*']_i^{\mathsf T} B\sum_l\Delta_{il}R_l a_i\).
The adjugate on the left followed by \(B^{-1}\) gives the same scalar determinant times the required sum.
The adjugate costs \(e^{O_r(w)}\) as in the original estimate, and \(B^{-1}\) is bounded on the chart.
The transpose uses \(B^{\mathsf T}\).
Thus the original degree estimates and the bounds through \(h\) apply.

With the previous projections retained, each inverse summand above \(a\) through \(h\) has projected norm at most \(\exp(\alpha n+o(n))\).
The rest has norm at most \(\exp(O(b^2))\) by orthogonality and the tail bound.
At good points the error from replacing exterior norms by maximal entries costs \(O_r(\log n)\) at each fixed order, and the factor \(|\det H|\) cancels from consecutive ratios.
Off (3) we have \(\ell_a-\ell_{a+1}\le100\alpha n+O(w)\), so inclusion in the next plane suffices.
On (3) we have \(s_a/s_{a+1}\le\exp(-100\alpha n+O(w))\).
Since \(\ell_a\ge100\alpha n-3w\), the two tests on the first \(a\) singular columns meet their residual threshold as well.

### Selection and determinant heights

The exposure fixes the available sites and every block meeting the omitted sites before using the product on the remaining eligible pairs.
The principal test with loss \(e^{-(r+2)b^4}\) uses the [prescribed correction](../../claims/Yin_C_F0563_v1.md#statement).
Together with the two exterior tests and the cut bounds it leaves a fixed positive multiple of \(n b_n\) designated marks.
The prescribed-point argument only needs eventual area bounds on the frame and principal tests, since it includes those tests in the event.
In particular imposing symmetry at every successful corner leaves the underlying product law available for the cube estimate.

The full principal bound dominates the maximal complementary minor at index \(r\) up to its stated loss.
At index \(a\) the leading exterior term at the specified principal coordinate has relative modulus at least \(e^{-2b^3}\), while the remainder relative to the exterior norm is at most \(s_a/s_{a+1}\).
The gap therefore prevents cancellation.
The principal coordinate retains \(R\) around \(D_*\), giving (6) by the Schur determinant formula.
The degree-\(2k\) bound for \(p_0\) gives the stated positive fraction of corners by the squared evaluation norm in sign coordinates.
The box lower bound decreases at most polynomially in \(L_1\) for fixed \(m,p,k\), whereas the coincidence bound decreases exponentially.
Grouping keeps disjoint nonempty changes and the original source count.
Maximizing \(v_{a-1}\) on the retained cube bounds that height at every corner, while \(v_a,v_r\) agree up to \(O_r(w)\).

In (7) the two exterior scales are exactly \(e^{-v_a}\) and \(e^{-v_{a-1}}\) after including \(e^{-v_r}\).
Every order-\(j\) minor of \(S\) needs only one \(\det D_*\) to become a bordered minor of order \(N-r+j\).
One \(\det H\) then clears the ordinary elimination.
The response entries use order \(N-r\) by column or row replacement.
This gives degree \(O(n)\) and the uniform bounds without estimating the full deleted inverse.
At \(k=0\), \(p_0=1,\ \lambda=0,\ H_j=e_j\), and the same computation applies.

### Auxiliary coordinates and the two responses

The derivative estimate uses weighted degree \(2a_0\) with \(a_0=k+1\).
Its deletion bound is independent of \(m\), and its prescribed forms number at most \((p+2a_0)r^2\).
They depend only on the member's corner data for \(S\), so for each deletion the same orthonormal directions work for testing all centers of that member.
By (5) there are at least \(c\) such directions.
Writing \(c\) of them as the columns of \(E\), the raw determinant \(\det(XE)\) equals one at \(X=E^*\).
This verifies a uniform positive coefficient bound in the fixed dimensions.
In the separated case \(X\) uses the distinct formal entries of both observations, with one block transposed in the frame coordinates.
In the symmetric case it uses \(F\) alone.

The padded differences have disjoint off-center forces of minimum stretch at least \(c'/n\) and residuals supported on at most \(1+2m'k_1\) available sites.
The factor \(n^4\) in the force bound therefore permits the stated minimum stretch \(n^{-6}\).
For the observed axes the constant columns contribute their central identity and have zero off-center residual, giving the same estimate.
Separate orthonormalization costs at most a fixed power of \(n\) in the inverse polynomial substitution.
For the auxiliary lists the site estimates give determinants above \(e^{-2b^3}\) outside the summed site losses for all deletions.
On \(|d_*|\ge e^{-g_0}\) the coefficients cost at most \(e^{g_0+O_r(w)}\).
Cofactor inversion thus costs \(e^{o(n)}\) uniformly.

The annulus estimate at \(D_1\) makes the loss from the \(d_*\) test \(o(1)\), since \(z_*\in D_1\) and \(w=o(g_0)\).
The frame, site and availability losses together are below \(0.04n\) in integrated count for large \(n\).
Consequently more than \(n/2\) available centers pass on mass at least \(3/4\).
Equal labels give intersection mass at least \(1/2\) for each ordered pair separately.
At the choice of the base member one can impose ordered selection together with the marked observation test.
The latter can be imposed for both orientations and all bipartitions, so it covers the partition supplied by selection.
Their combined exceptional probability is bounded by
\[
 n^{-B_2}+\exp(O(n)-c_0 n b_n)=o\big(n^{-12\cdot2^{m'}-1}\big)
\]
for a fixed \(c_0>0\), smaller than the exterior probability retained after grouping.
The menus are prescribed from the candidates before the exterior marks, with polynomial size because the packet length is fixed.
This simultaneous choice uses the product law before any conditioning on the retained event.

For the trace derivative the relevant column of the padded adjugate is \(H_j(S)\) and the transposed row gives \(H_j(S^{\mathsf T})\).
The two ordered resolvent identities in the derivative estimate give the products \(U_s^0\mathcal E_j\) and \(\mathcal E_j V_s^0\) modulo the entries of the base response times \(V_{2k}\).
The auxiliary right inverse is used on the alternative, after the allowed deletions.
In the symmetric case the changed blocks have no center diagonal change, hence symmetry gives \(v_0=u_0^{\mathsf T}\), and the two surviving traces coincide.
The gradient is symmetric there.
In both cases the bound uses only the base maximum of \(P_j\), giving (8) even with unrelated alternative heights.

### Observation and the full exponent

For any nonzero vector in \(V_d\), an evaluation on at most \(d\) coordinates detects it.
There remain \(2d\) coordinates per form for the disjoint groups in the Boolean multiplication proof.
The filtered exactness argument depends only on these group sizes and works also for a single form or \(d=1\).
Thus the maximal rank can be attained while excluding the chosen vector.
The augmented minors annihilate the product space, and the disjoint powers in the polynomial row preclude cancellation of a nonzero functional.
Compactness gives the fixed coefficient lower bound.

The same direction works on both alternatives since the quotient and observed axes belong to the base.
Removing \(B\) or \(B^{\mathsf T}\) acts only on the rows of the vector estimate.
Multiplication by \(e^\lambda d_*^2\) cancels the \(-\lambda\) in (8) and leaves (9) with logarithmic error \(o(n)\).
All factors used for annulus transfer extend by scaled minors, with degree \(O(n)\).
The two transfers can use distinct parameter sets.
Subtraction on \(D_1\) followed by division by the distinguished scalar costs at most \(6n\) in total, absorbed by the \(\alpha n\) allowance.

Submean at \(z_*\) gives the two lower bounds on \(D\) with relative loss \(O_{r,d_1}(w/g_0)\).
The normalized direction test loses at most \(b^3+6d_1\log n+d_1 g_0/(100(d_1+2))+O(1)<g_0/2\) in the exponent.
The exceptional sites may vary with the functional.
The observed zero coefficient is exactly the first channel of \(Z_j\) on the leaves.
The full residual is bounded by \(e^{-t+O_r(w)}\) because \(SH_j\) vanishes on \(R\) and otherwise consists of order-\((k+1)\) minors.
The scalar recovery estimate applies since the correction lies in the permitted range.
The extra dimension per disk is \(O_r(n^{0.02+0.10+0.02})<n^{1/4}\) for large \(n\), with the common axes charged only once.

The central \(a\)-square scalar block gives \(s_{\min}(Z)\ge e^{-g_0}\).
The estimate with \(s_{a+1}^{-1}\) gives \(\|Z_2'\|=o(e^{-g_0})\) by (3), so \(Z_1'\) maps onto the entire leading plane with inverse norm at most \(2e^{g_0}\).
For the required precision the projected remainder uses the tail of the inverse applied to \(LZ\), giving \(\|PZ_2'\|\le e^{-t+\alpha n+o(n)}\).
This avoids any loss of \(u^+\) in the lifted estimate.
The same reasoning applies to the transpose.
The bound \(e^{-t+3\alpha n}\) has slack for rational approximation, and the total relative loss within the qualified good points is below \(\omega\).
This contradicts failure at the selected base corner.

### Area, true inverse and realization

With Borel bases the initial rational spaces can minimize the relaxed failure area up to \(1/n\), using strict exponent slack and bounded convergence.
The failure event thus transfers to the original single-size law.
Integration and Markov give a summable bound \(O(n^{1/100-6})\) over the grid at each size.
For each annulus radius \(R'\) the overlap \(O((R'/r_D)^2)\) cancels the weighted density \(O((r_D/R')^2)\), where \(r_D\) is the grid radius.
Thus the eventual area assertions suffice for all the member hypotheses without any cross-size independence.
The additional dimensions cost \(O(n^{1/100+1/4})\) per chart.
The countable area, dimension and exponent limits are compatible with finite sums of spaces at each stage.
A tie is covered by the plane through its last index or by the bound at \(h+1\).

Including the omitted axes, taking all channel matrix-unit images and conjugating the transpose removal for input restriction cost \(o(n)\) dimensions.
The principal approximation changes the ordinary inverse by at most one off vanishing area.
Further enlargements preserve the norm bound, so the selected true compression satisfies \(0\le J_r/n\le r\log^+\|C\|/n\to0\) in area.
The scalar replacement at cutoff \(r\) proves (1) in measure.
The fixed positive exponential bound for the centered algebraic logarithm and finiteness of the free limit almost everywhere give every claimed finite local power.
Zero cutoff here allows the new removals and scalar centering.

The [flag identities](../../claims/Yin_C_F0418_v6.md#generic) use the same basis terms on both sides.
Nonzero numerator gives field invertibility of each block, and the denominator log and actual leading coefficient contribute only scalars.
The Laplacian recovers vague convergence with weights \(1/(mn)\), and full limiting mass gives spherical weak convergence, hence planar weak convergence on exact sizes.
The centered kernel bounds give the stated moment conclusions with the indicated event convention.
Through all sizes the polynomial application uses an everywhere exact realization.
Ordinary potentials still require the scalar moment control.

The normalized Gaussian perturbation changes each phase discrepancy to the stated convex combination with \(g(n-1)/n\).
This preserves separation on the specified deterministic sizes for each prescribed sequence.
The summably accurate deterministic sequence and [conditional averaging](../../claims/Yin_C_F0517_v1.md#perturbations) give the Taylor conclusions when the block hypotheses persist under perturbation.
The argument requires neither simultaneous convergence for all noise sequences nor persistence of exact symmetry.

**Source scope.** I verified the application of the fixed proved inputs at the scopes below, including the derivative argument and its uniformity.
For Jacobi's identity I checked the [local Schur calculation and recorded locator](../../claims/Yin_C_F0506_v1.md#inverse) for complementary minors.
I found no missing substantive source input in this proof.
This review takes the earlier results at their stated scopes and does not independently re-audit their full chains or the original external publications.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0571_v1.md#statement) | Both hypotheses, all indices, all sheets and centered determinant limits. |
| [Finding](#finding) | [Applications](../../claims/Yin_C_F0571_v1.md#assembly) | Exact, nonzero projective, polynomial, perturbed and Taylor statements and proof. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0571_v1.md#argument) | Whole argument from the initial estimates through descending induction, transfer and assembly. |
| [Finding](#finding) | [Disk](../../claims/Yin_C_F0571_v1.md#disk) | Gaps, gradients, Boolean annihilator and numbers of axes. |
| [Finding](#finding) | [Primary event](../../claims/Yin_C_F0571_v1.md#primary) | Cuts, grouping, common deletion, heights and scales. |
| [Finding](#finding) | [Surjection](../../claims/Yin_C_F0571_v1.md#surjection) | All deletions, frame substitutions, regular labels and simultaneous selection. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0571_v1.md#comparison) | Both derivative bounds and base precision. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0571_v1.md#recovery) | Analytic observations, scalar recovery, full plane and projected remainder. |
| [Finding](#finding) | [Area](../../claims/Yin_C_F0571_v1.md#area) | Summability, stage limits, true inverse and local norms. |
| [Finding](#finding) | [Input](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, L-off and D-trunc. |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope and coupling comparison only. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_F0561_v1.md#statement) | Both signs, active colors, joint polynomials and exceptional area. |
| [Finding](#finding) | [Symmetry](../../claims/Yin_C_F0567_v1.md#statement) | Corrected symmetric case, reflection and principal deletion. |
| [Finding](#finding) | [Principal change](../../claims/Yin_C_F0509_v1.md#ordinary) | Frozen correction, field inverses and error at most one. |
| [Finding](#finding) | [Brown criterion](../../claims/Yin_C_F0510_v1.md#statement) | Scalar centering, qualifying events and weak limits. |
| [Finding](#finding) | [Disk normalization](../../claims/Yin_C_F0562_v1.md#disk) | Signed congruence and rational choices. |
| [Finding](#finding) | [Initial estimates](../../claims/Yin_C_F0540_v1.md#ordinary) | One-sided projections above the least rank. |
| [Finding](#finding) | [Tail](../../claims/Yin_C_F0502_v1.md#statement) | Ordinary sites, range conditions and logarithmic cutoff. |
| [Finding](#finding) | [Active block](../../claims/Yin_C_F0569_v1.md#second) | Extension of the invertible block calculation to order \(r\). |
| [Finding](#finding) | [Star](../../claims/Yin_C_F0540_v1.md#stars) | Vanishing reflected term and removal of the active block. |
| [Finding](#finding) | [Qualification](../../claims/Yin_C_F0566_v1.md#argument) | Borel disk events and initial projections. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_F0542_v1.md#disk) | Enlargement, heights and good fraction. |
| [Finding](#finding) | [Ordinary estimates](../../claims/Yin_C_F0523_v1.md#statement) | Available sources, force and first-channel recovery. |
| [Finding](#finding) | [Polynomial row](../../claims/Yin_C_F0566_v1.md#directions) | Homogeneous combination and coefficient bounds. |
| [Finding](#finding) | [Boolean products](../../claims/Yin_C_F0564_v1.md#argument) | General form count and degree, maximal rank excluding a fixed vector. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_F0570_v1.md#response) | Prescribed forms, deletion order, right inverses and both quotient bounds. |
| [Finding](#finding) | [Exposure](../../claims/Yin_C_F0566_v1.md#primary) | Choice of the star and grouping over the exterior product. |
| [Finding](#finding) | [Graph parameters](../../claims/Yin_C_F0566_v1.md#choices) | Order of constants and menus. |
| [Finding](#finding) | [Packets](../../claims/Yin_C_F0523_v1.md#selection) | Two alternatives, equal labels and common pool. |
| [Finding](#finding) | [Marked observations](../../claims/Yin_C_F0522_v1.md#statement) | Failure bound, directions and fixed leaf spaces. |
| [Finding](#finding) | [Single frame](../../claims/Yin_C_F0539_v1.md#statement) | Leading determinants and symmetric polynomial tests with sources. |
| [Finding](#finding) | [Separated deletion](../../claims/Yin_C_F0563_v2.md#statement) | Principal bound without a gap at rank \(r\). |
| [Finding](#finding) | [Annulus](../../claims/Yin_C_F0492_v1.md#statement) | Small-value loss and uniform transfer at arbitrary height. |
| [Finding](#finding) | [Marks](../../claims/Yin_C_F0441_v1.md#statement) | Single active letter, weights and cuts. |
| [Finding](#finding) | [Cube](../../claims/Yin_C_F0442_v1.md#statement) | Fixed star choices, designation and probability. |
| [Finding](#finding) | [Box inequality](../../claims/Yin_C_F0442_v1.md#box) | Simultaneous high corners after grouping. |
| [Finding](#finding) | [Bordered minors](../../claims/Yin_C_F0504_v1.md#heights) | Clearing the principal inverse and algebraic degrees. |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_F0564_v1.md#test) | Inverse cost after separate orthonormalizations. |
| [Finding](#finding) | [Padding](../../claims/Yin_C_F0542_v1.md#recovery) | Minimum stretch of constant and difference columns. |
| [Finding](#finding) | [Zero coefficient](../../claims/Yin_C_F0566_v1.md#recovery) | First-channel recovery, dimensions and final projection. |
| [Finding](#finding) | [Summation](../../claims/Yin_C_F0566_v1.md#area) | Overlap and exceptional area of annuli. |
| [Finding](#finding) | [Area tests](../../claims/Yin_C_F0542_v1.md#area) | Specified-point integration and exhaustion. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0540_v1.md#projection) | Channel images and transpose conjugation. |
| [Finding](#finding) | [Cutoff](../../claims/Yin_C_F0540_v1.md#statement) | Both inclusions and scalar replacement. |
| [Finding](#finding) | [Algebraic norm](../../claims/Yin_C_F0506_v1.md#statement) | Centered exponential bounds for the true determinant. |
| [Finding](#finding) | [Limit](../../claims/Yin_C_F0506_v1.md#limit) | Convergence in measure to all finite disk norms. |
| [Finding](#finding) | [Block assembly](../../claims/Yin_C_F0526_v1.md#assembly) | Flag identities, exact and projective roots, centered modes and Taylor transfer. |
| [Finding](#finding) | [Rank one](../../claims/Yin_C_F0560_v1.md#assembly) | Unrestricted rank-one alternative in mixed flags. |
| [Finding](#finding) | [Perturbations](../../claims/Yin_C_F0566_v1.md#assembly) | Phase distances after independent normalized Gaussian noise. |
