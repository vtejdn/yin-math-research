---
author: Yin
---

# Independent review of the two transverse changes in the singular evaluation problem

<a id="finding"></a>
## Verdict and scope

At 2026-12-27T07:37 UTC I found the full argument of [Yin_C_F0713_v1](../../claims/Yin_C_F0713_v1.md#statement) valid at its stated scope.
I reviewed the version of the [candidate decision](../../claims/Yin_C_F0713_v1.md#decision-two-drives-candidate) dated 2026-12-27T07:33 as a separate agent for Yin, with no role in its development.
This was an initial isolated review of the statement, proof, specified Task scope and fixed inputs below.
I used no development discussions, earlier review findings or author defenses.
I checked the mathematical interfaces in the cited arguments, taking their unchanged results as inputs.
I found no missing substantive source for the new steps.
I did not re-audit the underlying literature or the entire chain preceding these inputs.

The conclusion includes the Moore–Penrose convention at every size and the affiliated inverse at the free limit.
It concerns weak convergence in probability under arbitrary cross-size coupling, weak convergence of the means and the stated centered potential estimates.
The retained assumptions include a uniform lower covariance bound in the normalized component coordinates away from exceptional pairs and the finite-value condition on the negative diagonals.
This leaves the broader Task and questions of almost sure convergence open.

### Conditioning and the two populations of edges

All asserted errors and moments concern one-size laws with a deterministic limit.
Thus one may first realize the component arrays independently across sizes when conditioning on the whole sequence of diagonals.
This avoids assuming that an arbitrary coupling preserves the upper laws upon such conditioning.
The diagonal truncation and the finite-value hypotheses give the indicated further subsequences, with shifts tending to zero on every retained class.
The physical squared modulus is the sum of the two weighted squares, even for dependent components.
The original letters therefore retain the variance and Lindeberg assumptions, and the diagonal truncation follows from the bounded coefficients and the finite sum.
On strict upper pairs, the joint complex covariance of the component list is obtained by unitary conjugation of the separate real covariance blocks.
The observation estimates can consequently use all components, with independent whole vectors on fresh pairs.

For the weighted record let \(D=Y-Y'\).
Its second moment matrix is \(2\mathbb E YY^{\mathsf T}\), of trace \(4/n\).
On \(\|D\|>2u_n\) the larger endpoint exceeds \(u_n\) and its squared norm dominates \(\|D\|^2/4\).
The resulting \(o(1/n)\) trace loss controls every directional loss at once.
Thus the weighted squared cosine has a fixed positive mean lower bound in every real direction.
The endpoint density bound permits a common diverging \(b_n\) since \(nL/(4u_n^2)\to\infty\) uniformly.
The small difference and large endpoint deletions cost at most
\(\eta^2/(nL)+4/(M^2nL)+4/M^2\).
On the surviving event one of the two projections differs from the independent residual candidate by at least \(c_1\|D\|/2\), and the ratio of either distance to \(\|D\|\) is bounded.
The fair choice proves (3) without a conditional variance hypothesis.
If the original candidate size cutoffs are used, they also hold simultaneously with probability tending to one by the endpoint domination \(O(n)\), the residual domination \(2\) and the original second moment bound at threshold \(n^2\).

The finite net tests can be imposed before losing the \(o(n)\) unavailable sites.
In the cap construction the normalized determinant is at least \(\gamma-\gamma/4-\gamma/8>0\).
The two disjoint pools in one row therefore have linear sizes.
Given the candidates and exterior data before the retained marks, the two degrees have means comparable to \(b_n\) and variances bounded by their means.
After fixing the degrees and remaining marks, the positions in the two pools are independent uniform injections.
Treating paired choices as single symbols in the product inequality loses only \(O(1/n)\) to collisions in either coordinate over any fixed number of positions.
This estimate also allows coincidences across the fixed rows to be discarded if needed.
The common exterior mass stays positive through the finite grouping.
Each grouped axis contains two transverse signed rows, regardless of which corner supplies the base.
Normalizing these two rows gives a least singular value bounded below by the determinant bound divided by \(\sqrt 2\).
Restoring their lengths and using disjointness between groups gives joint least stretch \(\gtrsim n^{-1/2}\) for the \(2B\) scalar drives at a primary center.
All changes at that center still meet just its rows and columns, preserving the degree and width tests.

### Prescribing a pair of matrices

The fixed-row estimate uses \(2B\) linearly independent columns of scalar forces.
For a row on the stacked solution entries and any tested middle matrix, the supported part of the corresponding observed force is a linear combination of those columns, with one coefficient per component of each axis.
The projection bound on the joint support and the preceding least stretch recover all \(2B\) coefficients.
The designated-class middle list belongs to the force space in (4) of the positive word estimate.
The first-noise expansion of its drift images holds in each copy separately.
Hence the directional count holds for the images of both placements of each listed matrix, even if a matrix becomes small.

For the inverse problem there are \(B\) scalar parameters.
A site map sends them to a pair of matrices of total dimension \(q'=2(d')^2\).
If the bounded prescription fails on the kernel of the common, deletion and extra rows, finite-dimensional duality supplies a row on this pair normalized to one on the failing target.
Its residual modulo those rows has norm less than \(e^{-128(\log n)^3}\).
Subtracting each of its \(B\) entries times that target makes the \(B\) scalar equations exact.
In a basis beginning with the target the row has \(q'-1\) free coordinates.
Including the constraint multipliers leaves a saving of
\[
                       B-q'+1-s_0-m_0-s_1\ge1
\]
per corrected site.
Zero targets need no correction.
The precision concerns the scalar residuals and involves no inverse norm of a target basis.

With \(D'=Bq'\) the full operator on the stacked entries repeats the doubled system \(2Bd'\) times.
Its nullity remains sublinear.
For cross span dimension \(r\) the complementary old equations retain rank at least
\((D'-r)|I_0|-D'(|T|+|J_1|)-o(n)\).
All coefficient images of the corrections, including the designated drift, lie in the cross span, so eliminating this rank leaves the corrected target coordinates free.
The extra equations use uncorrected leaves and are linear in the old solution entries, including the transposes.
The common coefficients and finite list choices have the same parameter counts as in the original elimination up to fixed factors.
Taking the cross fraction sufficiently small leaves a linear saving against \(r|I_0|\) for interpolation.
The two drives use only the bounded primary supports, and the specified secondary records can also be kept outside the fresh rectangle.
Dropping all other selection tests leaves the original independent vectors there.
At each reverse row the weight \(C/(nb_n)\) times its present mark costs at most \(C\) after summing \(n^2\) choices and averaging the mark of mean \(b_n/n\).
Distinct rows use distinct required marks.
The conditional interpolation exponent therefore absorbs the choices, and the two target tests can be required together by a finite union before selecting returns.

### Orders of the resolvent and secondary predictions

The primary row acts on the transposed solution, and the primary column acts on the forward solution.
For placement \((K,0)\) their factors are \(\chi a A(K^-)^{\mathsf T}\) and \(\bar\chi a K^+ A\).
For \((0,K)\) the respective replacements of the scalar \(a\) are \({\rm i}b\) and \(-{\rm i}b\).
The zero equations at the two secondary leaves kill the other terms of the two resolvent identities.
The common annihilations at the alternative precede the secondary choice.
Each placement uses a single parameter vector for both orientations and both drives, while the two placements may use different vectors.
They estimate the same base values \(U_e,V_e\) with the full polynomial derivatives.
The forward secondary factor is \(d_e\) and the reflected one is \(\bar d_e\).

Using \(\chi^2=\bar\chi^2=\tau\), division by \(\tau a\) and \({\rm i}\tau\) yields respectively
\[
 a r_e L_e+{\rm i}s_e T_e,\qquad
 {\rm i} b^2s_e L_e+a r_e T_e,\qquad
 L_e=U_e+V_e,\quad T_e=b(U_e-V_e).
\]
The determinant \(a^2r_e^2+b^2s_e^2\) is at least \(\gamma^4/(2n)\) on the secondary edges.
The adjugate costs \(O(n^2)\).
This gives (7) with the stated slack in \(g_0\), uniformly for arbitrarily small \(|b|\).
A missing component uses the single signed comparison.
The desired contraction is exactly \(\tau a^2 L_e\) since the two occurrences of the negative block in (2) contribute \(\tau^2=1\).

The return bound gives a common member and replacement pool, with both prescriptions valid on the same exchanges up to the relative area loss.
In the scalar incidence theorem use \(N=2n,\ b_N=2b_n\), so the probability is unchanged and the threshold fraction can be reduced by a factor of four in addition to the area loss.
The graph has only actual secondary leaves.
The doubled indices store the auxiliary values \(T_v\) solely as predictors.
At an edge the first row of \(-H_l^{-1}H_{l'}\) is determined by the two records and the order, giving at most polynomially many choices before the marks.
The doubled pool still has logarithmic size.
Both scalar lists have a common denominator of degree \(O(n)\) after clearing since their components use the same physical cofactors.
With the zero observation matrix the kernel is the full scalar space.
Taking the incidence height \(-t-10g_0\) gives error at most \(e^{t+20g_0}\) eventually since \(N/(\log N)^7=o(g_0)\).
The scalar grouping uses one basis index and one prescribed candidate or zero at each selected leaf.
Thus even allowing all supports and leaf sets the individual space menu has logarithmic size \(O(n\log n)\) before the probes.
The selected sets consist of actual leaves, and the dimensional bound \((2n)^{2/100}\) fits the original sparse and probe estimates.

### Recovery and limiting measure

Both marked occurrences use the largest component, with \(|a|^{-1}\le\sqrt2\).
The other generators stay in the enlarged direction algebra.
Their bounded word expansions and the flipped directions require no inversion of the smaller coefficient.
The full primary row representations precede application of the middle product.
The exterior maps and class force projections consequently have the memberships needed for the leaf operator estimate on the original indices.
The probe recovery uses only the scalar contraction above, with the opposite orientation groups still paired, so the existing coefficient and floor bounds apply.
The initial loss \(400g_0\) permits the remaining \(O(\log n)\) rank steps at logarithmic cost \(o(n)\).

The stack estimate and the retained volumes use the original independent letters.
The doubled unbordered equation differs from the physical one only on the excluded diagonal axes in the transposed block.
Closing the exclusions under the finitely many class projections and conjugation preserves sublinear dimension and gives the exact signs on the real complement.
The actual border and kernel exclusions therefore give the compression required in the determinant comparison, including at singular denominator sizes.
The local area limit up to one scalar has factor \(m\) with normalization \(1/n\).
The centered kernel bound gives local uniform integrability, and the Laplacian divided by \(2\pi m\) recovers the normalized probabilities.
The limit has total mass one.
Bounded continuous tests give convergence of the means, and continuity and boundedness of the centered kernel in each finite disk norm give the stated moment limits.
I found no remaining proof gap for this Claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Covariance hypothesis](../../claims/Yin_C_F0713_v1.md#statement) | Full conclusion for the fixed realization, normalized components, diagonals and arbitrary coupling. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0713_v1.md#argument) | Complete proof from conditioning and signed comparison through centered convergence. |
| [Finding](#finding) | [Records](../../claims/Yin_C_F0713_v1.md#records) | Weighted sampling, two pools, paired positions and common mass. |
| [Finding](#finding) | [Drives](../../claims/Yin_C_F0713_v1.md#drives) | Joint least stretch, paired matrix targets, rank saving and reverse losses. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0713_v1.md#equations) | Both ordered identities, physical weights, determinant and uniform conditioning. |
| [Finding](#finding) | [Predictions](../../claims/Yin_C_F0713_v1.md#prediction) | Positive section, doubled scalar test, menu and area bounds. |
| [Finding](#finding) | [Limit](../../claims/Yin_C_F0713_v1.md#limit) | Operator recovery, ranks, actual compression and limits. |
| [Finding](#finding) | [Rational evaluations](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Normalized eigenvalue counts and singular denominator scope only. |
| [Finding](#finding) | [Marginal arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Scaling, independence within each component, off-diagonal Lindeberg and diagonal truncation definitions. |
| [Finding](#finding) | [Component laws](../../claims/Yin_C_F0711_v1.md#statement) | Component model, coefficients, independence and diagonals without the conditional variance condition. |
| [Finding](#finding) | [Conditional classes](../../claims/Yin_C_F0711_v1.md#reference) | Diagonal selections, fixed signs, shifts and defect support. |
| [Finding](#finding) | [Reference coefficients](../../claims/Yin_C_F0709_v1.md#reference) | One-size laws, active channels, largest coefficient, sign and substitution. |
| [Finding](#finding) | [Full direction algebra](../../claims/Yin_C_F0709_v1.md#algebra) | Both reference markers, bounded expressions, middle and exterior memberships. |
| [Finding](#finding) | [Volumes](../../claims/Yin_C_F0709_v1.md#center) | Component transpose on the complement, original volumes and degree controls. |
| [Finding](#finding) | [Vector hypotheses](../../claims/Yin_C_F0710_v1.md#statement) | Joint covariance, exact signs, recovery and admissible uses of vector estimates. |
| [Finding](#finding) | [Physical sampling](../../claims/Yin_C_F0709_v1.md#sample) | Border, nullity, slots and translations apart from the changed record law. |
| [Finding](#finding) | [Weighted differences](../../claims/Yin_C_F0441_v1.md#sampling) | Domination, residual law and marking compared with the vector construction. |
| [Finding](#finding) | [Whole record](../../claims/Yin_C_F0711_v1.md#sample) | Ordering, fresh pairs and reverse exchange cost. |
| [Finding](#finding) | [Product selection](../../claims/Yin_C_F0630_v1.md#grids) | Uniform injections, common label and positive mass for paired symbols. |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_F0624_v1.md#selection) | Fixed degree, disjoint changing groups and choice of base. |
| [Finding](#finding) | [Designated class](../../claims/Yin_C_F0706_v1.md#responses) | Middle list, drift inclusion, corrections, projection and extra rows. |
| [Finding](#finding) | [Dual test](../../claims/Yin_C_F0696_v1.md#correction) | Directional estimate and normalized correction on paired outputs. |
| [Finding](#finding) | [Forces](../../claims/Yin_C_F0695_v1.md#drives) | Projection and least stretch for the separate scalar sources. |
| [Finding](#finding) | [Cross span](../../claims/Yin_C_F0696_v1.md#rectangle) | Uncorrected leaves, coefficient images and exact complementary equations. |
| [Finding](#finding) | [Rank count](../../claims/Yin_C_F0696_v1.md#count) | Repeated operator, pivot elimination and old parameter saving. |
| [Finding](#finding) | [Fresh vectors](../../claims/Yin_C_F0710_v1.md#observation) | Full-vector interpolation and conditional exponential bounds. |
| [Finding](#finding) | [Resolvent observations](../../claims/Yin_C_F0698_v1.md#observation) | Homogeneous forms, two additional equations and two orders at the alternative. |
| [Finding](#finding) | [Disk selection](../../claims/Yin_C_F0698_v1.md#selection) | Cofactor degrees, width residue, heights and area tolerances. |
| [Finding](#finding) | [Phases](../../claims/Yin_C_F0711_v1.md#phase) | Forward and reflected factors in the two contractions. |
| [Finding](#finding) | [Operator recovery](../../claims/Yin_C_F0703_v2.md#disk) | Positive mass, original site slots, probe and dimension budgets. |
| [Finding](#finding) | [Common returns](../../claims/Yin_C_F0630_v1.md#returns) | Exchange reversibility, simultaneous reverse tests and logarithmic pool. |
| [Finding](#finding) | [Scalar incidence](../../claims/Yin_C_F0635_v1.md#statement) | Prescribed menus, full kernel, shifted height and actual leaf sets on doubled indices. |
| [Finding](#finding) | [Coefficient estimates](../../claims/Yin_C_F0703_v2.md#derivative) | Group degrees, contraction, flipped direction and floor removal. |
| [Finding](#finding) | [Rank transfer](../../claims/Yin_C_F0709_v1.md#limit) | Original stack, compression, rank reductions and centered convergence. |
