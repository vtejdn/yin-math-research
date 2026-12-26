---
author: Yin
---

# Independent review of the local kernel criterion for Moore–Penrose evaluations

<a id="finding"></a>
## Finding on the full argument

**Verdict at 2026-12-26T18:10 UTC.**
The [statement](../../claims/Yin_C_F0644_v1.md#statement) and [full argument](../../claims/Yin_C_F0644_v1.md#argument) of the physical version dated 2026-12-26T18:04 are supported, including the example.
I found no mathematical gap requiring repair.
The conclusion applies on the sequence carrying the indicated separation or exact sign hypothesis, with the additional random size indicator for each fixed \(\beta>0\).
In particular there is no conditional probability estimate and no conclusion here about general realizations in Axis B.

I reviewed the proof as a separate agent for Yin, outside its development, in an isolated initial review.
I received the fixed candidate and its input scope and checked the argument against the selected Claims and the directly relevant definitions and source facts.
I used no development discussion, author defense or prior review finding.
I checked the interfaces of the established inputs and the steps of their proofs being modified here.
This review does not repeat the underlying literature audits or the proofs of unchanged input theorems.
I found no additional unresolved source use in the extension.

### What the indices preserve

For a fixed exterior the space \(V\) is the same at every tested configuration with \(H\subseteq G\).
On \(H^c\) each difference in the equation is a sum of scalar multiples of \(Q_*\pi_i x\) for \(i\in H\), hence vanishes on \(V\).
It follows that \(K\) is the kernel on \(V\) of at most \(qh\) remaining scalar equations.
The listed rows vanishing on \(K\) belong to its annihilator in \(V^*\), of dimension at most \(qh\).
Membership in their span tests vanishing exactly, including zero rows.
The adjoint argument uses the selfadjoint letter and \(Q_*^*\).
Thus an upper bound on the number of labels for the two lists and nullity is
\[
               (qn+1)\left(\sum_{a=0}^{qh}\binom{qn}{a}\right)^2 .
\]
One may take the first independent rows in a fixed order on each rank stratum.
The bound is independent of the number of varied leaves.

Equal labels with the same exterior recover \(G\) and \(k\).
To deduce equality of the kernels one also needs the endpoint test on the used marks in **each** configuration.
Every edge of the symmetric difference then lies in the common \(G\) at both ends.
Its matrix increment kills \(K\), and the adjoint increment kills \(L_0\).
The equal dimensions turn both inclusions into equalities.
The exterior for the four primary stars may change when testing a secondary group.
The one-center label compares its base with each alternative afresh, and within each of those configurations the primary label already works throughout the cube.
This gives precisely the simultaneous constancy required by the two inverse difference identities.

### Incidence, orderings and conditioning

For \(0<\beta\le1\) the size condition and the small fractional exclusions leave at least \(\beta n/2\) sites for the initial partition, decreasing the exclusions as needed.
Independent uniform placement gives a linear count in every required part with probability tending to one uniformly for those samples.
The partition can be fixed by averaging the joint failure event.
The initial omissions use diagonals and edges touching the reserved interval, and availability uses the omitted columns and fixed supplementary lists.
After exposing these data and the candidates, the full retained cuts still have product marks.
Membership in \(G\) enters the success indicator only.

As in the cited cut construction, keep centers of linear eligible degree in the full cut for the ordering argument.
Suppose the good leaf set has size at least \(cn\).
If a fixed small fraction of centers each had fewer than \(0.2cn\) eligible neighbors, the eligible cut bound applied to those centers and the good leaves would fail.
The same argument with the marked cut bound excludes that fraction of centers each having fewer than \(c'b_n\) good marked neighbors for \(c'<0.3c\).
The upper degree test costs \(\exp(-c_0nb_n)\) for any fixed positive exceptional fraction, by independent row bounds and a union over sets of rows.
These estimates leave linear choices in each part even after the scalar pivot exclusions or the successive direction tests.
Four such choices give at least \(c_\beta^4 n^4\) ordered quadruples before removing the deficient ones.
The rank tests can depend on the previously selected rows.

The primary index costs at most \(n^{C_h}\) by pigeonholing.
Putting a fixed number of good marks first in each ordering costs a constant since each selected row has at least \(c'b_n\) among at most \(2b_n\).
Before imposing success, degrees and ordered tails leave independent uniform injections with the other marks still independent.
The partition into position groups and the box inequality therefore apply to the indicator including the label and endpoint tests.
For \(B>C_h+10\) the loss \(m'n^{-k'/3}\) from coincident choices is negligible for the stated primary packet length \(k'>4\cdot2^{m'}(B+4)\).
All tested Boolean corners use the same border, so the determinant and each probed cofactor have degree at most \(2hr\) in the axes by the increment rank, also for the difference of two cofactors.
The grouping uses disjoint axes within each row.
It preserves nonempty disjoint changes and the scalar least stretch \(1/(3n)\), leaving polynomial secondary mass by the finite choice of grouping and base.

For a fixed complete secondary group the remaining alphabet has size at least \(c_1n-2b_n\) for a fixed \(c_1>0\).
Take \(B_2>B'+C_1+5\) before choosing the length \(k_2\).
The injection count is at least \(c_2 n^{k_2}\) for this fixed length.
If the fiber probability of failure with membership and request exceeds \(n^{-B_2-3}\), one label retains at least
\[
         c_2 n^{k_2-B_2-3-C_1}\ \ge\ n^{k_2-2B_2-4}
\]
failing words.
The random partition retains a fraction at least \(k_2^{-k_2}\) for some choice, sufficient for exponent \(2B_2+10\).
The word lemma applies to this very family since all omitted positions and the exterior are fixed.
It produces an admissible base among the alleged failures.
The resulting failure bound over all groups is at most \(n^{-B_2-1}\), negligible compared with \(n^{-B'}\).
Restricting to requests preserves the record atom bound and the common leaf pool construction.

The positive centers with the degree tests are determined before ordering.
Each has at least \(c'b_n/(2k_2)\) complete groups eventually, each requested with probability at least \((c'/4)^{k_2}\) by sampling without replacement.
The mean lower bound together with the deterministic upper bound \(2nb_n\) gives positive probability of at least \(4\theta nb_n\) requests for some fixed \(\theta>0\).
No independence between groups is needed.
This count concerns the selected rows, before requiring the **new** symbols to lie in the small common leaf pool.
The simultaneous prescribed-coordinate event on the entire cut costs exponentially small failure, so it can be imposed on the same member.

### The two systems and site tests

For right side \((b,0)\), the complementary square with rows \((Q,U_{L_0})\) and \((U_K^*,0)\) gives the unique denominator input \(Q^\dagger b\in K^\perp\).
Its determinant is nonzero and independent of the level.
Eliminating it gives \(R-z\) and the leading inverse is \(G_z\).
On each comparison the bases may be fixed functions of the two kernels and the oblique maps use the same Gaussian lists.
Only \(M_z\) changes.
The derivatives use the affine extension of those corner matrices, so they require no kernel condition at intermediate parameter values.

In the separated case a pure middle drive in the larger square has zero right side in the initial copied subsystem, forcing the input correction to vanish.
The final copied constraint changes only the auxiliary variables.
Thus both the middle block and its transpose agree with the corresponding blocks of the smaller inverse.
The two drives with middle matrices \(d,e\) have full column rank.
On the common scalar axes their weights are conjugate across the orientations, with the same complex direction coefficients.
The simultaneous prescription therefore supplies both full matrix targets, allowing the common equations and one extra row on the first axes and the permitted deletions on the second.

In the lifted row calculation the first input lies in \(L_0\), so its image under the marked generator vanishes on \(G\).
The last input cannot reach the lifted row by triangularity.
For the transpose the corresponding first input in reversed order belongs to \(\overline K\) and is killed there by \(\bar Q_*\).
The quotient thus controls the two observed lists on \(G\cap O\).
Without that generator the kernel contributions vanish after projection on the full retained space.
The recurrence and upper vector test still use the ordinary equations on their original sets, with a smaller fixed observation fraction allowed.
Consequently the restricted norm ratios control both matching equations at every used secondary center.
The remaining matrix-unit prescription kills the second response at the alternative, leaving the same first scalar coordinate as in the separated proof.

In the signed case diagonal unitary conjugation preserves site vanishing.
For the two upper components the extra generator terms are \(Q_*^*r_{0,i}\) and \(\sigma_*\bar Q_*r_{1,i}\) at site \(i\), zero on \(G\) for every combination in the test.
The sparse drives have zero upper slots and the selector acts on the last block as before.
For the restricted stack the squared norm on an input is exactly the sum of the squared restricted observation norm and the squared **full** projected norm.
Normalize on its kernel complement at rank \(l\le4\).
In a direction annihilating the rows already chosen, some scalar row at each passing site has modulus at least \(e^{-2(\log n)^3}/\sqrt{2r}\).
The product of these distances gives the required minor comparison, including the loss \(e^{-12(\log n)^3}\).
At rank zero both required outputs vanish.
The rank and deficit arguments use rational matrices of degree \(O(n)\) after clearing denominators because the mask is fixed in the level.

The resulting norm comparison gives \(\mathscr D_i\mathscr D_H^\dagger\mathscr D_H=\mathscr D_i\) for every used center, and the retained projected columns give all right sides in (10) of the signed argument.
With \(Sd=eT_1\) and \(T_1^{\mathsf T}=\tau\sigma_*T_1\), the common drive gives \(U_i^{\mathsf T}T_1=T_H V_i\) and \(T_1c=a^{\mathsf T}T_H\).
These yield both matches and the factor \(\tau\) in the recovered scalar, also when the exchanged pairing is subtracted.
The skew height is needed only for the difference of cofactors in that test.

For both regimes the matching cancels the terms involving the two uncontrolled leaf responses in the mixed derivative.
At unused centers the zero row admits \(e_0\), which suffices for every normalized row in the first test.
At used centers the exceptional set may depend on that row.
Subtracting the two alternatives at a distinguished mark leaves only the prescribed pool coefficients after division by its weight.
The two alternatives together cost at most \(2\epsilon_2\) relative area per pair beyond the common exclusions.
Averaging leaves at least half the pairs off additional relative area \(4\epsilon_2\).
The packet counts and \(\theta\) precede the choice of site tolerances and the resulting finite exclusions.

### Recovery, limits and example

The observed leaf set has fixed positive density.
Scalar recovery uses the original ordinary equations on \(O_1\), including sites outside \(G\).
In the signed difference with \(\tau=-1\) the two \(q_j\) forcings cancel and the remaining forcing is \((g^{\mathsf T}Aq_j-g^{\mathsf T}A^{\mathsf T}q_j)\mathcal R g\) modulo the omitted ranges.
The common space and initial projection therefore need only the earlier data.
The full menus suffice, and multiplying the single-pair count by \(20^n\) preserves the allowed \(\exp(Cn\log n)\) bound before the later probes.
The fixed cutoff and Gaussian comparisons apply with the same order of draws.
The positive sign controls the first logarithm directly.
For the negative sign the second singular value and skew determinant bounds leave the first logarithm controlled up to a scalar by the signed minor comparison of degree \(O(k_0+1)=o(n)\), where \(k_0\) is the discarded dimension.

Integration of the joint \(n^{-6}\) bound with the size indicator is summable even over the \(O(1+(\log n)^{22})\) tests.
The almost sure preliminary estimates require no conditioning on that indicator.
On each path the admissible spaces extend to the other sizes, so the middle comparison and centering apply along the selected sizes with the normalization \(1/(mn)\).
The centered disk norms are uniformly bounded by the centered logarithmic kernel estimate.
Bounded convergence thus gives all stated moments and mean test errors for each coupling.
Sublinear site support of both kernels gives \(|G|=n-o(n)\), making the indicator eventually one for any fixed \(0<\beta<1\).

In the example the first two noises span the output on vectors with nonzero second coordinate, and the drift and third noise suffice on the other line for \(z\ne0\).
Normalizing any proposed equivalence to constants at a regular point forces preservation of \(E_{22},E_{12},E_{21}\), hence reciprocal scalar changes and a varying drift.
The first two noises have common kernel dimension one versus zero after transposition.
The scalar free pencil is full.
The exceptional two-point law has mean zero and variance \((\varepsilon+1-\varepsilon)/n\), as does its reflection, and the sparse first law has the same moments.
The exceptional fraction is \(O(n^{-1/2})\) and the diagonal bound gives (D-trunc).
The rare-event probability is \(O(n^{-7/2})\).
Eventually the exceptional contributions to \(Q\) cancel while those to \(B,C\) are nonzero.
The continuous diagonal on \(E^c\) has a joint density and its product has coefficient one in the determinant there, giving \(K=L_0=\mathbb C^E\) and \(G=E^c\) almost surely eventually.
The bulk pseudovariance tends to one, and consistency of the phase ratios on a triangle would require \(e^{-2\mathrm i/n}=\sigma_j\), impossible for large \(n\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0644_v1.md#statement) | Both regimes, sample size event, normalization, centered and mean conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0644_v1.md#argument) | Entire proof including the modified comparison and recovery steps and example. |
| [Finding](#finding) | [Kernel labels](../../claims/Yin_C_F0644_v1.md#labels) | Fixed exterior, row spans, counts and equality at changed edges. |
| [Finding](#finding) | [Border](../../claims/Yin_C_F0644_v1.md#middleonly) | Elimination, drives, transpose and restricted ratios. |
| [Finding](#finding) | [Signed system](../../claims/Yin_C_F0644_v1.md#paired) | Upper components, projected columns and row replacement. |
| [Finding](#finding) | [Initial selection](../../claims/Yin_C_F0644_v1.md#eligible) | Partition, exposure, incidence, primary choices and grouping. |
| [Finding](#finding) | [Secondary groups](../../claims/Yin_C_F0644_v1.md#secondary) | Requests, fiber count, common leaves and two coordinate tests. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0644_v1.md#recovery) | Recovery spaces, choice order, area and indicator limits. |
| [Finding](#finding) | [Example](../../claims/Yin_C_F0644_v1.md#example) | Expansion, signs, distributions, exceptional sites and kernels. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose evaluation and normalization only. |
| [Finding](#finding) | [Strict block](../../claims/Yin_C_F0623_v1.md#statement) | Hypotheses, equations and logarithmic cutoff. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_F0561_v1.md#statement) | Compatible signs for the active numerator and denominator comparison in the example. |
| [Finding](#finding) | [Signed assumptions](../../claims/Yin_C_F0641_v1.md#statement) | Coefficient and array signs and projected test objectives, allowing the new letter. |
| [Finding](#finding) | [Separated predecessor](../../claims/Yin_C_F0637_v1.md#statement) | Earlier scope with absent letter and the conclusions extended here. |
| [Finding](#finding) | [Signed predecessor](../../claims/Yin_C_F0642_v1.md#statement) | Earlier scope without matching kernels. |
| [Finding](#finding) | [Smaller border](../../claims/Yin_C_F0621_v1.md#border) | Constrained inverse and completion. |
| [Finding](#finding) | [Larger square](../../claims/Yin_C_F0624_v1.md#pencil) | Auxiliary systems, projection maps and pure drives. |
| [Finding](#finding) | [Joint response](../../claims/Yin_C_F0631_v1.md#statement) | Both orientations, constraints, support and precision. |
| [Finding](#finding) | [Lifted targets](../../claims/Yin_C_F0626_v1.md#statement) | Full middle response and sparse source conditions. |
| [Finding](#finding) | [Mixed derivatives](../../claims/Yin_C_F0636_v1.md#statement) | Corner bounds, common conditions and both matches. |
| [Finding](#finding) | [Pivot comparison](../../claims/Yin_C_F0637_v1.md#relative) | Last generator and restricted observed lists. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_F0623_v1.md#active) | Quotient, triangular order and projected middle vector. |
| [Finding](#finding) | [Separated test](../../claims/Yin_C_F0637_v1.md#direction) | Matrix units, normalized rows and scalar observation. |
| [Finding](#finding) | [Ordinary equations](../../claims/Yin_C_F0641_v1.md#projection) | Both residuals, diagonal omissions and projection. |
| [Finding](#finding) | [Signed contraction](../../claims/Yin_C_F0641_v1.md#mixed) | Matching, exchanged pairing and sign. |
| [Finding](#finding) | [Common drive](../../claims/Yin_C_F0641_v1.md#prescription) | Identical forces and simultaneous targets. |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0641_v1.md#visibility) | All combinations on the restricted observations. |
| [Finding](#finding) | [Disks](../../claims/Yin_C_F0641_v1.md#disk) | Rank selection, heights and minor comparisons. |
| [Finding](#finding) | [Separated cuts](../../claims/Yin_C_F0637_v1.md#cube) | Exposure and primary event. |
| [Finding](#finding) | [Marks](../../claims/Yin_C_F0441_v1.md#statement) | Single-letter law, weights and simultaneous cut bounds. |
| [Finding](#finding) | [Box inequality](../../claims/Yin_C_F0442_v1.md#proof) | Uniform injections, coincidence loss and common exterior. |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_F0624_v1.md#selection) | Bounded Boolean degrees and both heights. |
| [Finding](#finding) | [Ordered base](../../claims/Yin_C_F0497_v1.md#base) | Fiber mass and label cost. |
| [Finding](#finding) | [Words](../../claims/Yin_C_F0497_v1.md#fiber) | Restricted family and replacement law. |
| [Finding](#finding) | [Common leaves](../../claims/Yin_C_F0497_v1.md#pool) | Atom bound and union over requested groups. |
| [Finding](#finding) | [Coordinate recovery](../../claims/Yin_C_F0635_v1.md#statement) | Full graph, unused centers, predetermined menus and both tests. |
| [Finding](#finding) | [Signed alternatives](../../claims/Yin_C_F0641_v1.md#secondary) | Area losses and probe count. |
| [Finding](#finding) | [Separated transfer](../../claims/Yin_C_F0637_v1.md#assembly) | Scalar reconstruction and fixed probe estimates. |
| [Finding](#finding) | [Signed recovery](../../claims/Yin_C_F0641_v1.md#recovery) | Cancellation of the later forcing, common space and projection family. |
| [Finding](#finding) | [Gaussian transfer](../../claims/Yin_C_F0642_v1.md#argument) | Both signs, remaining logarithm and signed minor degrees. |
| [Finding](#finding) | [Middle comparison](../../claims/Yin_C_F0621_v1.md#statement) | Pathwise scope, admissible projections and potential criterion. |
| [Finding](#finding) | [Centered bounds](../../claims/Yin_C_F0510_v1.md#centering) | Disk norms, weak limits and bounded convergence. |
| [Finding](#finding) | [Free pencil](../../claims/Yin_C_F0385_v15.md#statement) | Only the free injectivity consequence for the scalar denominator. |
