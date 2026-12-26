---
author: Yin
---

# Independent review of the last projected logarithm at noise rank two

<a id="finding"></a>
## Finding on the separated block and its affine consequences

On 2026-12-26T07:42 UTC I completed an initial independent mathematical review for Yin of the [candidate dated 2026-12-26T07:36](../../claims/Yin_C_F0566_v1.md#decision-separated-candidate).
I was the isolated reviewing agent and took no part in developing the proof.
I received the fixed candidate, its specified mathematical inputs, the Task and model references and the review instructions.
I read the statement and argument, then checked the invoked results and relevant constructions, without development dialogue, author defenses or other review findings.

**Verdict.** The argument establishes the full stated conclusion under its hypotheses.
I found no gap requiring repair.
This covers the entire candidate proof and the applicability of the inputs below, without a new independent audit of every proof behind those inputs.
It gives no general conclusion when signed alignment is allowed, no extension by this argument to larger least active rank and no completion of the full exploratory Task.

### Normalization and the first cube

I used [strict expansion on the regular sheets](../../claims/Yin_C_F0493_v1.md#statement) outside the fixed exclusions and the [specialization of the signs](../../claims/Yin_C_F0424_v1.md#flag).
Under \(A_j\mapsto U A_j V\) the form \(S\) changes to \(V^{\mathsf T} S U^{-1}\), preserving the same signs including the common \(\tau\).
The normalized finite and free logarithms in (2) acquire the same sum of two channel log determinants.
The auxiliary principal change is deterministic and the correction has both prescribed ranges in the [deletion setting](../../claims/Yin_C_F0563_v1.md#statement).
The first interval, omitted sites and available sites are determined in the stated exposure order, so the remaining marks retain their product law.
The array tests enter as conditions on each realized member.
Only the exponentially unlikely cut failures are removed before choosing an exposure.

At a good point on (3), the first two log losses differ by at least \(100\alpha n-6w\).
The tail in the first central cofactor therefore costs less than half its leading lower bound, even after the factor \(e^{-2b^4}\) from the two entries.
At the same site the deletion bound uses \(|\det L|\max(1,s_1^{-1})\max(1,s_2^{-1})\), dominating the largest absolute minor at either complementary index one or two.
This gives (7) and \(u\ge -O(w)\) even when \(s_2>1\).
The two leading entries and the deletion bound exclude only a small fraction of possible centers, leaving the requisite outgoing marks by the cut estimate.

The entry attaining at least half the largest Schur norm has mean square at least that squared norm divided by \(4d_2\), by the sign basis.
The fraction in the box argument follows by splitting its second moment at the stated threshold.
For fixed \(m\) the lower bound for the box probability decays only polynomially in \(L_1\), whereas the coincidence bound decays exponentially.
Grouping and reversal preserve nonempty disjoint changes.
The deletion is common within each member, the first cofactors are comparable, and maximizing the determinant gives the required upper bound on the other zeroth heights.
The finite choice of a common box and base leaves the claimed polynomial mass on the original exterior product.
The scaled responses in (8) use bordered minors, so all later analytic tests have degree \(O(n)\) independently of inverse heights.

### A common base with separate parameter sets

At a good annulus point, (8) gives \(a\ge e^{-u-g_0-O(w)}\) and \(\|\det S\|_\square\le e^{-t-u+g_0+O(w)}\).
Thus \(\epsilon=e^{-t+5g_0}\) meets even the base determinant bound without a comparison factor, and (3) gives \(\epsilon\le a\).
The explicit two-error construction fixes the first deletion, linear map and scales before comparison.
In its notation \(bc\rho^2\le a\epsilon\) and each unscaled maximum is bounded by a fixed multiple of the corner norm plus \(\epsilon\).
These bounds give (10) with uniform subexponential losses independent of the later mixed determinant cost.

Conditionally on avoiding the first deletion, at least half the restrictions have \(B_R\le M(z)\) and at least half have \(B_R\ge M(z)\).
On the latter set \(B_L\le H_n/M(z)\).
The second median therefore gives two parameter sets of mass at least \(0.49\) for the same member.
Capping the thresholds as in the proof leaves their product at most \(\max(H_n,A_n e^{-t},e^{-2t})\).
This proves (11) even if \(t/n\) is unbounded and the two parameter sets are disjoint.

For the packet extension, among \(J\) ordered draws more than \(\beta J/2\) are available on parameter mass at least \(\beta/2\).
If no forward pair passed there at a given parameter, a submatrix of order \(d+1\) on the available draws would have a nonzero determinant.
The diagonal product has modulus at least \(e^{-o(n)}\), while each other term contains a strictly upper entry and has modulus at most \(e^{-\xi n+o(n)}\).
This argument allows ties and repeated draws.
One forward pair consequently passes on fixed positive mass.
Conditioning independent draws on the points with permitted mass below \(\zeta\) gives the bound \(J(J-1)\zeta\) for their original mass.
It applies to the [cell law and its law given the distinguished symbol](../../claims/Yin_C_F0497_v1.md#cell).
In the single-packet argument these are exactly the two restrictions needed, so the cost of each normalized replacement, the distinctness argument and the common pool estimate remain valid.
The two selections can use the same member since their combined exception is smaller than the retained mass.
The menu is fixed before the marks, and the exponential graph bound absorbs the union over bipartitions.

### Mixed comparisons and the cubic observation

For the augmented minors the entry list requires \(4\cdot2+8\cdot4=40\) axes and the determinant list requires \(4+8\cdot8=68\).
These requirements are met on the respective cubes.
For the padded response lists the central identity controls the coefficients of the unforced columns.
Disjoint leaf forces of minimum stretch at least \(1/(3n)\) and the \(n^4\) force bound control the other coefficients.
The resulting \(n^{-6}\) lower bound suffices for both changes to orthonormal coordinates.
All diagonal tests use one member, with its bases and eight directions chosen independently of the center.
The joint polynomial estimate applies simultaneously to this finite list.
The total diagonal site loss below \(n/100\) leaves available mass at least \(1/4\) at all but fewer than \(n/10\) centers in each selection, since losing that much availability costs at least \(0.49-1/4\) per such center.

At a fixed parameter the finite list of polynomial products on each pair of discrete classes has bounded matrix rank.
The other factors have subexponential upper bounds, so each factor on a passing pair has modulus at least \(e^{-\xi n-o(n)}\).
The augmented minors give injective quotient maps on each actual entry span and determinant span with the asserted inverse costs.
The difference identity places both members' evaluations in the same quotient class for every tested combination.
The eight directions in the kernel of the base map supply the first section, and sixteen coordinates after any single removal supply the two disjoint sections.
Reversing the inverse identity before transposition gives \(v_0^{\mathsf T}g_s^{\mathsf T}\) against \(G_{s,i}^{\mathsf T}\), so both estimates use the same base scales.
All fixed dimensions precede the choice of \(\xi\).

After both deletions the fraction of usable restrictions is at least \(0.4\).
Averaging over the passing set gives a fraction at least \((0.4-0.1)/(1-0.1)=1/3\) with conditional mass at least \(1/10\).
The disjoint sampling bound \(0.9^{l_*}<1/4\) therefore gives a common \(27\)-subset for the two alternatives at each mark.
Restriction maps the product space into the smaller product space and cannot increase the error.
Only a fixed fraction of marks is needed to keep the same subset throughout one orientation.

For four affine forms the Boolean rank argument uses four disjoint groups of six coordinates, leaving three to detect a given nonzero cubic by a corner evaluation.
The appended minors annihilate the product space at every specialization.
The powers of \(f_1\) in the combined row have disjoint ranges, giving a nonzero coefficient polynomial for every nonzero input to that row.
Compactness on the unit sphere gives the uniform lower bound used in the separate site test.
This justifies one direction for all changes at a center.
The factor \(e^u d_*^2\) in the cubic observable follows from linearity of the order-two adjugate.
For each alternative separately the annulus estimate transfers the scalar polynomial bound to \(D_1\) at cost \(e^{o(n)}\).
Subtraction there and division by the distinguished weight leave the prescribed pool combination.
There is no need to intersect the two passing sets or to continue an auxiliary completion analytically.

### Recovery, integration and the affine conclusion

The two submean estimates use holomorphic scaled minors and \(w/g_0\to0\).
The lower bound for \(|d_*|n^{-6}\) raised to the fixed degree \(d_1\), together with \(e^{-b^3}\), exceeds \(e^{-g_0/2}\) on the retained points.
The constant Boolean coefficient observes the actual first channel of (15) at the leaves.
Its full residual is supported at the central coordinates with norm at most \(e^{-t+O(w)}\) by \(S\operatorname{adj}S=(\det S)I_2\).
Thus the ordinary recovery inequality applies with this residual even at the source.
The extra dimension per orientation is \(O(n^{2/100+2/100+1/10})\), below \(n^{3/20}\) eventually.

The unprojected remainder of (15) has norm at most \(e^{-t+u^++O(w)}\), leaving a leading component of norm at least \(e^{-g_0}/2\).
For the projected remainder the bound from index two and the tail from index three give \(e^{-t+\alpha n+o(n)}\).
This preserves the full precision even for a large second loss.
Since \(m_R,m_L\le t\), division by the leading norm gives the two line estimates, with the trivial projection bound sufficient in any orientation whose exponent is at most \(4\alpha n\).
Their product has exponent at most \(-t+10\alpha n+o(n)\), leaving slack for (4) and rational approximation.
Outside (3) the two initial projections already give the exponent \(102\alpha n+O(w)\) for the leading summand.

Integrating the specified-point bound, applying Markov's inequality at relative area \(1/2\) and summing over disks gives failure probability \(O(n^{-6+1/100})\), summable without independence of sizes.
At each annulus radius the overlap factor \(O((R/r_D)^2)\) cancels the weighted density factor \(O((r_D/R)^2)\).
Hence the joint test needs only its stated exceptional-area conclusion.
The extra spaces cost \(O(n^{1/4+1/100})\) per chart and the common axes count once.
The countable exhaustion with shrinking budgets, the ordinary inverse approximation within one and the channel images of the removed spaces preserve a vanishing normalized positive logarithm in area.
Conjugating the transpose space gives the correct input restriction.
The cutoff-one comparison permits both further inclusions and one scalar for all sheets and disks.
The centered exponential estimate applies to \(n^{-1}\log|\det M|-c_n\) and upgrades convergence in area to every asserted local \(L^v\) norm.

On nonzero numerator sizes every diagonal block is field-invertible.
The factor \(q\) in (2) supplies the channel weight in the [affine identity](../../claims/Yin_C_F0418_v6.md#generic), and a degree deficit is counted at infinity.
For each fixed deterministic positive noise sequence the separation expression becomes the stated convex combination, uniformly positive eventually when patterns exist.
An empty pattern set stays empty.
The [first nonzero Taylor form](../../claims/Yin_C_F0418_v5.md#projective) admits the [summable approximation and conditional averaging](../../claims/Yin_C_F0517_v1.md#perturbations) because the noisy assertion holds for each deterministic positive sequence.
The [centered kernel argument](../../claims/Yin_C_F0517_v1.md#modes) gives every finite positive moment of the norm error with the error set to zero off the indicated event.
Adding the scalar positive log moment gives the stated criterion for ordinary potentials in both directions.
The optional pathwise skew alternative applies only to original sizes.
For the real example the two symmetric noise coefficients have no common invariant line and their commutant is scalar.
The skew coefficient then rules out the all-positive pattern.
A negative sign contributes \(1-2/n+|\sum_i\lambda_i|^2/n^2\), giving separation.
Exactness at every size gives the weak limit through all sizes, and bounded convergence gives the mean limit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0566_v1.md#statement) | All hypotheses, deterministic subsequences, coupling, field-invertible sizes, centering, sheet norms, affine conclusions and real example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0566_v1.md#argument) | Whole proof through the affine application, including the initial projections and complementary disks. |
| [Finding](#finding) | [Direction](../../claims/Yin_C_F0566_v1.md#directions) | Homogeneous annihilator and uniform coefficient lower bound. |
| [Finding](#finding) | [Restrictions](../../claims/Yin_C_F0566_v1.md#choices) | Axis counts, covering and order of choices. |
| [Finding](#finding) | [Primary cube](../../claims/Yin_C_F0566_v1.md#primary) | Member event, cofactor comparison, grouping, common base and (8). |
| [Finding](#finding) | [Packets](../../claims/Yin_C_F0566_v1.md#packets) | Extension to positive parameter mass under arbitrary fiber laws. |
| [Finding](#finding) | [Parameters](../../claims/Yin_C_F0566_v1.md#parameters) | Annulus bounds, medians and (11). |
| [Finding](#finding) | [Mixed tests](../../claims/Yin_C_F0566_v1.md#mixed) | Both orders, all restrictions, site fractions and common member. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0566_v1.md#transfer) | Both deletions, actual quotient errors and smaller common lists. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0566_v1.md#recovery) | Both orientations, observable, residual, dimensions and projected product. |
| [Finding](#finding) | [Area](../../claims/Yin_C_F0566_v1.md#area) | Summability, all-sheet exhaustion and logarithmic comparison. |
| [Finding](#finding) | [Application](../../claims/Yin_C_F0566_v1.md#assembly) | Noise stability, inherited consequences and example. |
| [Finding](#finding) | [F0013 model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, Lindeberg and diagonal conditions. |
| [Finding](#finding) | [F0012 scope](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Relation to the planar question and limits of this special case. |
| [Finding](#finding) | [Joint test](../../claims/Yin_C_F0561_v1.md#statement) | Both signs, finite widths, sources, polynomial tests and area. |
| [Finding](#finding) | [Existing alternatives](../../claims/Yin_C_F0560_v1.md#assembly) | Earlier block options and event scope. |
| [Finding](#finding) | [Ordinary comparison](../../claims/Yin_C_F0540_v1.md#ordinary) | Normalization and projections from index three. |
| [Finding](#finding) | [Disk choices](../../claims/Yin_C_F0562_v1.md#disk) | Sign invariance, qualification and Borel approximations. |
| [Finding](#finding) | [Changed inverse](../../claims/Yin_C_F0509_v1.md#ordinary) | Deterministic change and error at most one. |
| [Finding](#finding) | [Index two](../../claims/Yin_C_F0562_v1.md#statement) | Full one-sided exponent and dimension allowance. |
| [Finding](#finding) | [Ordinary tail](../../claims/Yin_C_F0502_v1.md#statement) | Allowed corrections, visibility and cutoff. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_F0542_v1.md#disk) | Heights, good fractions and area budgets. |
| [Finding](#finding) | [Force and recovery](../../claims/Yin_C_F0523_v1.md#statement) | Source bounds, corrections and level-independent recovery. |
| [Finding](#finding) | [Two errors](../../claims/Yin_C_F0565_v1.md#statement) | Conditions (1), (3), (4), sections, deletions and (5). |
| [Finding](#finding) | [Boolean rank](../../claims/Yin_C_F0564_v1.md#argument) | Four forms and one prescribed cubic. |
| [Finding](#finding) | [Separate test](../../claims/Yin_C_F0539_v1.md#statement) | First coordinate and homogeneous observations. |
| [Finding](#finding) | [Exposure](../../claims/Yin_C_F0542_v1.md#central) | Fixed data and response lists. |
| [Finding](#finding) | [Bounded rank](../../claims/Yin_C_F0562_v1.md#argument) | Forward comparison and single-packet proof. |
| [Finding](#finding) | [Ordered changes](../../claims/Yin_C_F0523_v1.md#selection) | Two alternatives, fractions and common pool. |
| [Finding](#finding) | [Marked observations](../../claims/Yin_C_F0522_v1.md#statement) | Fixed menus, direction test and space dimensions. |
| [Finding](#finding) | [Exterior marks](../../claims/Yin_C_F0542_v1.md#labels) | Probability cost and menus before marks. |
| [Finding](#finding) | [Principal deletion](../../claims/Yin_C_F0563_v2.md#statement) | Full exterior bound at invertible evaluations. |
| [Finding](#finding) | [Annulus](../../claims/Yin_C_F0492_v1.md#statement) | Uniform lower bounds and separate transfers. |
| [Finding](#finding) | [Cuts](../../claims/Yin_C_F0441_v1.md#statement) | Single color, weights and probabilities. |
| [Finding](#finding) | [First cube](../../claims/Yin_C_F0442_v1.md#statement) | Disjoint changes and exterior law. |
| [Finding](#finding) | [Box inequality](../../claims/Yin_C_F0442_v1.md#box) | Comparable subcube and coincidence loss. |
| [Finding](#finding) | [Bordered minors](../../claims/Yin_C_F0504_v1.md#heights) | Degree and extension across poles. |
| [Finding](#finding) | [Base scales](../../claims/Yin_C_F0565_v1.md#scales) | Choice (12) and independence of later costs. |
| [Finding](#finding) | [Augmented minors](../../claims/Yin_C_F0564_v1.md#test) | Uniform lower bounds and padded forces. |
| [Finding](#finding) | [Difference identity](../../claims/Yin_C_F0564_v1.md#ordered) | Entry and determinant quotient estimates. |
| [Finding](#finding) | [Mixed pairs](../../claims/Yin_C_F0562_v1.md#mixed) | Determinants of both orders and costs. |
| [Finding](#finding) | [Inverse identity](../../claims/Yin_C_F0542_v1.md#division) | Row and transposed column changes. |
| [Finding](#finding) | [Actual corners](../../claims/Yin_C_F0565_v1.md#quotient) | Adjugate and transposed estimates with common scales. |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_F0541_v2.md#use) | Inverse cost after orthonormalization. |
| [Finding](#finding) | [Unforced column](../../claims/Yin_C_F0542_v1.md#recovery) | Submean and recovery dimensions. |
| [Finding](#finding) | [Projected tail](../../claims/Yin_C_F0562_v1.md#recovery) | Full exponent after projection of the remainder. |
| [Finding](#finding) | [Grid integration](../../claims/Yin_C_F0542_v1.md#area) | Disk aggregation and successive budgets. |
| [Finding](#finding) | [Measurability](../../claims/Yin_C_F0539_v1.md#area) | Rank strata and variable-level tests. |
| [Finding](#finding) | [Channel transfer](../../claims/Yin_C_F0540_v1.md#projection) | Both channel images and conjugated input space. |
| [Finding](#finding) | [Cutoff one](../../claims/Yin_C_F0542_v1.md#statement) | Two inclusions and scalar replacement. |
| [Finding](#finding) | [Centered estimate](../../claims/Yin_C_F0506_v1.md#statement) | Normalized true determinant on all sheets. |
| [Finding](#finding) | [Norm upgrade](../../claims/Yin_C_F0506_v1.md#limit) | Convergence in area to every finite local power. |
| [Finding](#finding) | [Affine assembly](../../claims/Yin_C_F0526_v1.md#assembly) | Exact and projective events, input noises, Taylor and potential consequences. |
