---
author: Yin
---

# Independent review of the rank-one planar comparison and its realization criteria

<a id="finding"></a>
## Independent finding

At 2026-12-26T06:02 UTC an isolated agent working for Yin reviewed the complete argument of [the fixed candidate](../../claims/Yin_C_F0560_v1.md#decision-rank-candidate) dated 2026-12-26T05:57.
The reviewer had no part in developing the proof and received the candidate, its specified mathematical inputs, the applicable rules and the review assignment without development discussion, author defenses or prior findings.
I checked the statements and uses of the listed dependencies at the scopes in that decision, including the linked conventions for the graph, visibility and realizations.
I take the fixed input theorems at those scopes without claiming a fresh audit of their entire proofs.

**The argument establishes all three statements, including the common divisor test.**
I found no remaining proof gap requiring repair for this version.
The [array assumptions](../../tasks/Yin_T_F0013_v2.md#input-model) allow arbitrary coupling across sizes.
The strict conclusion is centered, in planar norms, along field-invertible sizes only.
This leaves open the unrestricted higher-rank cases of the [planar and operator questions](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), among other parts of that contract.

### Coordinates and scalar comparison

The [compatible signs](../../claims/Yin_C_F0536_v1.md#statement) give a deterministic minimum with only finitely many candidate patterns.
After centering by a unit disk mean, failures can be tested at countably many disk radii, integer norm orders and tolerances.
On a positive-probability event of infinitely many failures, the positive lower bound result removes the sizes above each fixed positive minimum threshold up to finitely many exceptions.
The [deterministic intervals](../../claims/Yin_C_F0557_v1.md#argument) then extract a subsequence tending to zero with summable probabilities of missing the failures on that event.
Splitting by a minimizing sign is legitimate even for dependent sizes.
An empty pattern set already gives the positive lower bound.

Skew symmetry of a nonzero rank-one coefficient is impossible.
A symmetric rank-one matrix over the field is a field scalar times a vector times its transpose, so no square root in the field is needed.
After the fixed channel changes the finite log per site and the free log multiplied by \(q\) acquire equal shifts.
The first site conjugation gives (3) by Cauchy–Schwarz on the squared phase errors.
For the [second conjugation](../../claims/Yin_C_F0554_v1.md#argument), a row with at least \(0.97n\) good pairs exists by the quantile bound and the negligible exceptional pairs in the direction medians.
On all but \(o(n)\) rows a strict majority of the median inputs are then close to that same phase.
The remaining bad pairs cost \(o(n)\) in (3) by the entry second moments.
This verifies the sign hypothesis simultaneously for all active colors while keeping the gauge of the original marked law in the [conjugated implication](../../claims/Yin_C_F0556_v2.md#statement).

Deleting one channel loses at most one dimension of the image of any nonzero auxiliary subspace, which had gained at least one by strict expansion.
Thus [free finiteness](../../claims/Yin_C_F0385_v17.md#statement) excludes a zero atom for the auxiliary law, and the [weak singular limit](../../claims/Yin_C_F0397_v1.md#weak) bounds both the nullity fraction and the large singular tails of \(J\).
The empty auxiliary case needs neither estimate.
In the [two substitutions](../../claims/Yin_C_F0550_v1.md#argument) the exact remaining error from the auxiliary variable \(h\) is \(-b_1(I-JH)h\), in the image of the kernel.
The principal change contributes only omitted axes and columns from those axes on zero extension.
Transposition gives the other kernel image and replaces \(X\) by \(\bar X\).
For prescribed \(T_0\) the resulting output uses only independent data and entries meeting \(T_0\).
Listing all \(T_0\) and source sets costs at most \(4^n\) choices, and halving the allowance before undoing the gauge leaves room for both unitary images of the output.
This handles the actual random choice without conditioning on it.

### Order of the choices

At each fixed output tolerance, infinitely many failures at input rank fractions tending to zero would contradict the [pointwise assertion](../../claims/Yin_C_F0558_v1.md#statement) along that subsequence.
The [Coste passage](../literature/Cos00/readme.md#ordered-real-field), Theorem 2.6 on printed page 28 of the October 2002 text, permits quantifiers over real variables with real parameters.
I checked the statement and its projection and complement argument on that page.
I accept it for the finite tests after splitting complex coordinates, treating the numerical cutoffs as parameters and using rank strata for inverses.
Composition with measurable sheet evaluations gives joint Borel sets.
Area integrals then use Fubini, and a limsup of sets of uniformly positive area on a bounded patch has positive area.
For the many-column test a countable union of integer cutoffs suffices by tightness at each point, with the widths and exception fractions independent of the cutoff.

The first stages can therefore be fixed by summable tail probabilities for each finite list of tests.
With \(\tau\le e^{-3\alpha n}\) and \(\eta_j<\alpha/10\), the choice \(\theta=e^{\eta_j n}\tau\) is admissible for the pointwise theorem and the [field comparison](../../claims/Yin_C_F0559_v1.md#comparison).
The corrected drift there is exactly \(G_1^{-1}K_0R-K_0\).
The output rank bound \(s_n=\lfloor\eta_j n\rfloor\) allows the deterministic choice \(r_n=p s_n=o(n)\) before the second preparation.
The final loss in the field estimate may decrease on a separate schedule with these same inputs.
No regularity of \(J\) in the spectral variable, uniform bound on its norm or lower cutoff on \(\theta\) has entered.

### Pivots and the first experiment

Since \(G e_1=e_1\), the restricted product has the original pivot and its normalized pivot column is the restriction of the original one.
The transposed pivot column acquires \(G^{\mathsf T}\) after restriction, preserving all its first-channel coordinates.
Taking all channel matrix-unit images of the removed spaces makes the new projection commute with repeated channel matrices and kills the restricted initial spaces.
This transfers both one-sided remainder bounds and the non-gap bound.
The [oscillation](../../claims/Yin_C_F0500_v1.md#oscillation) and [annulus](../../claims/Yin_C_F0492_v1.md#statement) estimates apply after clearing the bounded-degree denominator on the larger regular chart, at bounded extra logarithmic cost.
In (8) the mixed determinant term costs \(e^{d_*-m+o(n)}\) on replacing \(y'\) by \(x\).
The remaining quadratic form sees only the symmetric part of the two-dimensional adjugate, giving \(e^{s_*-2m+o(n)}\).
If \(\Gamma_j=0\) this last term vanishes and the second improvement is unnecessary.

In the [central experiment](../../claims/Yin_C_F0557_v1.md#first) the product retains the original marks throughout \(V_0\).
Designating ordered marks requires only their centers to survive the later erasure on the given member.
The cut bound provides a fixed positive fraction of marks for the cube, and the common minimizing corner costs only a fixed factor.
The full cofactor matching compares scores \(t\), using the wedge threshold and \(m_1\le t/2\) at the base.
Neither the later restriction nor its scale needs to agree across those members.
Two alternatives lose at most 24 axes per mark, so the stipulated number of axes leaves enough comparisons on one axis for full recovery if there are enough usable centers.
Otherwise the averaging loss \(12hn/m\) and the original exceptions fit within \(\rho n\).
The disjoint forces, [force estimate](../../claims/Yin_C_F0523_v1.md#statement) and ordinary visibility give the required lower stretch even after deleting \(n/4\) sites.
Here \(T\setminus T_0\) consumes none of the allowance.

On this latter alternative (5) forces \(a_*\le m_1+o(n)\), hence \(d_*=h_*\ge m_1+10\alpha n\).
The skew cofactor lower bound dominates the remainder at scale \(e^{u+o(n)}\).
The common pivot value one bounds \(|1-c|\) by \(\|y'-cx\|\), yielding (10) even if the pivot is exceptional in the ratio test.
Write \(\pi\) for the quotient map from \((\mathbb C^q)^I\) by \(\mathcal E+(\mathbb C^q)^{\{j\}}\).
It kills the source and the omitted columns in both orientations because \(\mathcal D\) contains the original and conjugate ranges from \(T\).
In (11) this gives \(\pi Nx=\pi N^{\mathsf T}y'=0\), hence \(\pi N(y'-cx)=\pi(N+N^{\mathsf T})y'\).
After normalization and multiplication by \(G\), the residual is at most \(e^{-10\alpha n+o(n)}\).
The enlarged linear visibility contradicts the small first coordinates on the overlapping good sites.

### Second experiment and recovery

Here the exposure fixes \(I,G\) and the ordinary correction before the retained marks.
The [packet proof](../../claims/Yin_C_F0523_v1.md#packets) uses the size and cut bounds on this fixed subset of \(V_0\), which still has at least \(0.9n\) sites.
The two halves, eligible cross edges and independent marks therefore give the same selection, with all compared leaves in \(I\).
The scale and visibility conditions remain tests on members.
Both failure estimates concern intersections with their hypotheses, so the summable \(n^{-4}\) threshold exception need never be subtracted from an \(n^{-6}\) event.

Deleting coordinate \(i\) removes all changed entries before restriction.
Since the force \(v_i\) is in first channels, \(Gv_i=v_i\), and transposing the restricted product puts \(G^{\mathsf T}\) on the response to \(w_i\).
This gives precisely \(-R_i v_i,-R_i^{\mathsf T}w_i\) even if the retained inverse corner is singular.
The order \(t-d_*\) controls their difference at the sampled points.
By (12), \(e^{u+o(n)}\epsilon\le e^{u-t+a_*+o(n)}\) is negligible.
In the [transport identities](../../claims/Yin_C_F0546_v1.md#second), the vector \(a-e_jx^{\mathsf T}a\) annihilates the leading \(x\) under transpose pairing.
Replacing \(x\) by \(y'\) in that pairing costs \(e^{-t+d_*+o(n)}\), still negligible after the factor \(e^u\).
The projected remainder bounds control both deleted images of this vector.
The scalar pairings with the pivot axis bound the two product corrections after division by \((B_s)_{ii}\) by \(e^{-t+o(n)}\).
Thus the error from \(w_i+v_i\) in the final contraction costs only \(e^{-t+a_*+o(n)}\).
The wedge transfer follows since \(\Gamma_j\ge e^{s_*-t}>0\) whenever this test is required.

In the deleted systems \(G^{-1}\) takes the restricted right side \(Ga\) to \(a\), and \(G^{-\mathsf T}\) cancels \(G^{\mathsf T}\) on the transposed solution with right side \(a\).
Thus \(\pi NRa=\pi a=\pi N^{\mathsf T}R^{\mathsf T}a\), so \(\pi N(R+R^{\mathsf T})a=\pi(N+N^{\mathsf T})R^{\mathsf T}a\).
The scaled residual is bounded by \(e^{-s_*+a_*+o(n)}\), which absorbs orthonormalization by (12) and the submean lower stretch.
The [wedge observation](../../claims/Yin_C_F0523_v1.md#wedge) uses enlarged visibility only for linear combinations.
The [last recovery](../../claims/Yin_C_F0550_v1.md#second) uses the original full first column with residual at most \(e^{-t}\).
Both active thresholds \(m_i-\alpha n\) exceed \(n/(4b^3)\) eventually, and the dimension \(n^{3/20}\) and relative area error beyond the fixed allowance fit the disk tests.

### Area, normalization and realizations

Integration and Markov's inequality at a fixed relative area give a total failure probability \(O(n^{-6+1/100})\) over the disks on a fixed chart, summable in \(n\).
The extra dimension cost \(O(n^{1/100+1/5})\) per fixed chart is sublinear, with the common axes paid once.
The cases \(m_1=t/2\), \(s_*\le2m_1+80\alpha n\) and \(2m_2=s_*\) yield the stated vanishing normalized logarithm after the tolerances decrease.
The [principal approximation](../../claims/Yin_C_F0546_v1.md#finish) controls the inverse and its exterior square separately, as required for the skew norm and the directional determinants.

For ordinary columns \(U_\perp\) of \(U_0\), the inverse corner is \(U_\perp^*P^{-1}G\bar U_\perp\).
Repeated channel matrices preserve \(\bar E^\perp\), so comparison to \(C_0\) costs bounded factors on compact patches.
Subtracting the two [cutoff comparisons](../../claims/Yin_C_F0540_v1.md#statement) cancels the common prescribed minor term and gives \(\log^+s_2^\downarrow(C_0)=o(n)\) in area.
The omitted axes remove all large diagonal sites from the ordinary corner, whose norm is polynomially bounded by the second moment bound on strict upper entries and summation.
The [numerical ratio](../../claims/Yin_C_F0544_v1.md#statement) at \(p=1\) thus gives \(\log^+s_1^\downarrow(C_0)=-\log\rho'+o(n)\) in area.
Clearing the denominator to power \(2k+1\) multiplies both terms in every signed sum and every unsigned minor by the same scalar, preserving the ratio with degree \(O(k+1)=o(n)\).
The [algebraic bound](../../claims/Yin_C_F0506_v1.md#statement) gives one \(a_n\) across sheets and disks, hence the sign \(c_n=b_n'+a_n/n\).
Applied to the full determinant of degree \(O(n)\), its [fixed exponent criterion](../../claims/Yin_C_F0506_v1.md#limit) gives all the asserted local norms.

The [realization argument](../../claims/Yin_C_F0526_v1.md#assembly) uses the comparison on the nonzero numerator event, with exact evaluations a special case.
Normalized GUE perturbations preserve the input hypotheses and the algebraic ranks for each deterministic positive sequence separately.
One summably accurate sequence suffices for the Taylor prescription, and integrating on an independent Gaussian extension gives the conditional mean limit.
The centered kernel bounds justify every finite positive moment with the original event convention.
Ordinary potentials retain the scalar logarithmic moment criterion.

Finally a diagonal block meeting a marked coefficient has rank one in that letter.
Each other diagonal determinant lies in the unmarked polynomial ring and divides every marked monomial coefficient, hence their greatest common divisor.
The [factor and constant tuple argument](../../claims/Yin_C_F0551_v1.md#argument) applies over the flag field at all sufficiently large sizes.
The divisor also divides every coefficient after common scalar scaling in the full polynomial ring, so one nonzero coefficient proportional to a complex polynomial suffices.
For the [specified square realization](../../claims/Yin_C_F0527_v1.md#realization), the coefficient at degree \(mn\) is the product of the three denominator determinants and \(\det(B\operatorname{diag}(X_i)C)\).
The common substitution and identity marked matrices witness nonvanishing, with no restriction on the directions of the marked entry laws.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Strict comparison](../../claims/Yin_C_F0560_v1.md#statement) | All hypotheses, invertible sizes, common scalar, coupling and norms. |
| [Finding](#finding) | [Realizations](../../claims/Yin_C_F0560_v1.md#assembly) | Affine alternatives, events, noise, Taylor, potentials and marked expressions. |
| [Finding](#finding) | [Common divisors](../../claims/Yin_C_F0560_v1.md#generic) | Full criterion, common scaling, top coefficient and square realization. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0560_v1.md#argument) | Whole argument from compatible signs through the final divisibility proof and the uses of the fixed inputs in the candidate decision. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0560_v1.md#scalar) | Singular auxiliary matrix and both prescribed output spaces. |
| [Finding](#finding) | [Schedules](../../claims/Yin_C_F0560_v1.md#schedule) | Joint tests, deterministic stages and pointwise to field comparison. |
| [Finding](#finding) | [Pivots](../../claims/Yin_C_F0560_v1.md#pivots) | Full restricted channel decomposition, height and determinant bounds. |
| [Finding](#finding) | [First experiment](../../claims/Yin_C_F0560_v1.md#first) | Original product, matching, simultaneous columns and fitted residual. |
| [Finding](#finding) | [Second experiment](../../claims/Yin_C_F0560_v1.md#second) | Retained product, transported wedge, quotient identities and recovery. |
| [Finding](#finding) | [Area](../../claims/Yin_C_F0560_v1.md#area) | Summation, dimensions and simultaneous exterior-square approximation. |
| [Finding](#finding) | [Minor ratio](../../claims/Yin_C_F0560_v1.md#minors) | Congruence, cutoffs, moving denominator, sign and local norms. |
