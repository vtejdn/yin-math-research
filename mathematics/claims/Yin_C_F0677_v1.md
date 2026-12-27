---
author: Yin
---

# Moore–Penrose convergence from the laws of entrywise transpose defects

<a id="statement"></a>
## A test on the nonconstant factors alone

Use [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) under the [joint hypotheses](Yin_C_F0628_v1.md#statement).
Thus we have independent Hermitian arrays under (L-off), (D-trunc) with arbitrary couplings over sizes and the fixed affine realization
\[
             M_z=\begin{pmatrix}D_{\rm out}-z&C\\ B&Q\end{pmatrix},
               \qquad R=D_{\rm out}-C Q^\dagger B
\]
with \(Q(s)\) injective at the free standard semicirculars.
Allow every fixed multiplicity and all triangular extensions in a strict flag over the finite level extension.
For each nonconstant strict type \(T\) use every signing \(\sigma\) making it equivalent after signing to the transpose of a nonconstant type of \(M_z\), including its own transpose if eligible.
Use [the two deterministic gauges](Yin_C_F0674_v1.md#statement) for each signing separately.

For these pairs assume [the criterion on the laws](Yin_C_F0676_v1.md#statement) at almost every regular level on each sheet.
Explicitly, for all \(a>0\) require
\[
               \liminf_n\big(m_n(e^{-an})+J_n(e^{-an},z)\big)>0,       \tag{1}
\]
with \(m_n\) the deletion and difference probability cost and \(J_n\) the normalized minimum singular count of the median matrix with the allowed drift change.
The empty list requires no test.
Positive phase separation suffices, but the phase distances may all tend to zero.
There is no phase or rank condition on the constant layers.

Then in probability
\[
                 \mu_{R(W)}\Longrightarrow
                   \mu^{\rm Br}_{D_{\rm out}(s)-C(s)Q(s)^{-1}B(s)}.    \tag{2}
\]
If also the [one conditional direction assumption](Yin_C_F0673_v1.md#statement) holds with summable \(q_n\), then (2) holds almost surely.
Here choose one mark active on each nonconstant type.
For that mark at all but \(o(n^2)\) strict upper positions the normalized entry law dominates a component of weight \(a_n/n\) with \(a_n\to\infty\), of the form
\[
    c+\omega_{il}T',\qquad |\omega_{il}|=1,\quad T'\in\mathbb R,\qquad
           \sup_t\Pr\{|T'-t|\le e^{-b_n}\mid c\}\le q_n,
            \quad b_n\to\infty,\quad b_n=o(n).
\]
The directions and tested sets are deterministic, with arbitrary directions and possibly random offsets as in that assumption.
These tests can be made in the original coordinates.

In both assertions use weights \(1/(mn)\) with algebraic multiplicity for output order \(m\), normalized free channel trace and the affiliated inverse.
The mean probabilities converge weakly, and the potentials centered by their unit disk means converge locally in every finite power in the indicated mode and in all positive finite moments of the corresponding disk norm errors.
Any deterministic subsequence obeying the hypotheses is allowed.
No lower bound on the probability of exact invertibility is used.
The test (1) is sufficient here.
Its necessity for the quantitative defect lower bound does not imply necessity for (2).

<a id="argument"></a>
<a id="scales"></a>
## A common subexponential cost on most levels

In the [three-group system](Yin_C_F0664_v1.md#initial) with \(H\) of order \(d=m+3q\) and denominator order \(q\), use the ordinary common units on the nonconstant types and
\[
                X=I^*J^*GJI,\qquad \Delta=\det G^{-1}.
\]
Thus \(G\) is the inverse with Gaussian border at width \(k=\dim\ker Q\), \(J\) inserts those types in the middle group in changed coordinates, and \(I\) inserts the ordinary nonreserved sites \(O_1\).
The full unbordered pencil has the same nonconstant types since its other two groups \(Q^*\) are constant in the level.
For its transpose take transposed representatives.
For the sample tests in the proof take the minimum \(D_{n,\alpha}(z)\) over the pairs in (1), with the empty minimum one.
Every basis convention in a test uses a fixed representative of the type.
Use the same gauges on that representative across all the applications.
In the prescriptions the actual site coordinates stay fixed.
The different gauges enter only in bounding their costs.

For each \(a>0\) the [sample criterion and its almost sure form](Yin_C_F0676_v1.md#equivalence) imply on one event for almost every level on the chart that some positive rational \(\alpha\) works eventually in
\[
                          D_{n,\alpha}(z)\ge e^{-an}.
\]
It suffices to intersect over positive rational \(a\).
Fix a compact chart region and a finite list of [joint estimates (3) and (4)](Yin_C_F0675_v1.md#statement) for the actual columns or the identity drives.
In a given estimate we use only a subset of the nonconstant types for the first side.
The potentially matching opposite factors are nonconstant.
Thus \(D_{n,\alpha}\) is a lower bound for each of the minima there.
Let \(L\) dominate their finitely many powers (2), and put \(h=(\log n)^3\).
For a fixed \(a\), take \(\alpha\) small so that the area of levels not having the eventual bound is arbitrarily small with arbitrarily high probability.
This follows by monotonicity and continuity of measure on the event just described.
In fact, for deterministic stages we can bound the area of
\[
                \bigcup_{n\ge n_0}\{z:D_{n,\alpha}(z)<e^{-an}\}
\]
by the same arbitrarily small allowance with arbitrarily high probability, by next increasing \(n_0\).
Use the same argument on finitely many compact sets at a time.
All the quantities integrated over the sheets are measurable on [regular charts](Yin_C_F0583_v1.md#convention).

At each fixed stage use the simultaneous estimates for that fixed \(\alpha\).
For (3) of the joint estimates the lower count fraction may depend on \(\alpha\).
Take the entry sampling estimates for that fraction only after choosing the stage.
For (4) use the averaged assertion with any fixed positive tolerance on the reverse exchange fractions.
The cost at good levels is at most \(\exp(2^{20}h+Lan)\).
The axes and dimensions of a fixed prescription do not grow as \(a\) decreases.
In particular, for any fixed widths, one can achieve arbitrarily small positive logarithmic cost divided by \(n\), on losing an arbitrarily small area with arbitrarily small probability of exceeding that area.
To use the estimates at shrinking tolerances in the almost sure case, take the probabilities of stage failure summable, with failure tested on the entire tail from the stage start for each fixed test.
This is available for all the eventual almost sure tests, including the entry sampling at each fixed fraction.

<a id="one"></a>
## Almost sure convergence with one conditional direction

Use the [single-direction sampling argument](Yin_C_F0673_v1.md#sampling) at the initial \(X\) for the fixed polynomial list of the determinant comparison.
For a monomial coefficient in the shared probes of a derivative and its marked letter with physical coefficient \(A\), write
\[
                   U_{il}=\sum_\nu c_\nu y_\nu(i)^{\mathsf T}A x_\nu(l)
\]
as in that calculation.
Here \(x_\nu=GJIf_\nu,\ y_\nu=G^{\mathsf T}JI g_\nu\) for coordinate probes.
The unbordered equations have only their sparse coordinate sources by the [transversality argument](Yin_C_F0659_v1.md#slots).
The entry sampling and conditional derivative tests precede the use of separation.
At every fixed tolerance they therefore bound
\[
              |U_{il}+p_{il}U_{li}|\le e^{b_n}n^C\|p\|_X
\]
off at most the tolerated fraction of ordered pairs and off vanishing area almost surely.
Here \(p\) is the polynomial being tested, \(p_{il}=\bar\omega_{il}/\omega_{il}\) in upper order, with inverse in lower order.
The \(n\) lists are deterministic, extending them arbitrarily by unit phases at missing positions.

For a fixed \(a,\alpha\) from the preceding discussion take the pair tolerance below one tenth of the lower count fraction in the joint estimate for the actual columns.
The [two-coordinate propagation](Yin_C_F0673_v1.md#transfer) now applies, with (3) of the joint estimates replacing its original joint observation.
Indeed at least \(n/2\) ordinary first sites have fewer than the required number of exceptions among the second sites.
Hence on them the same scale of the actual columns, taken on the selected input ideal, is bounded by
\[
                  e^{b_n+C' h+Lan}\|p\|_X
\]
where the sample bound holds.
Apply the [one-orientation scalar estimate](Yin_C_F0668_v1.md#scalar) in the transposed order on those first sites.
It costs only \(e^{O((\log n)^2)}\).
The common units give the same coefficient argument, without splitting any of the identified probes or sums.
Taking stages gives logarithmic cost \(o(n)\) for the relative bounds, almost surely off vanishing area.
The [unrestricted fixed-rank argument](Yin_C_F0668_v1.md#conclusion) yields (2) almost surely.

<a id="probability"></a>
## Positive probability on the primary product

For the probability assertion use [the two secondary conditions (4) and (5)](Yin_C_F0664_v1.md#axes) on the three-group pencil, without the pairwise separation hypothesis there.
We explain the only replacement in these prescriptions.
Use the identity drives in the joint estimates on the ideals generated by the nonconstant selectors active on the mark, before multiplying the responses by the marked coefficient \(A\).
The [pure common units from output to input](Yin_C_F0647_v1.md#support) include \(C_aD_a\) in the target.
Thus the two site responses there can be taken to be \(AC_aD_a\) and zero, and the extra two leaf responses can both be required to vanish.
This uses neither an action identity on \(A\) nor a test on a constant type.
The [reverse exchange averaging](Yin_C_F0675_v1.md#prescription) applies before selecting the primary cube.

Here is the passage from the pointwise cost to the precise disk test.
Keep fixed the polynomial list, the compact chart region, the chosen lists of axes and all widths in that test.
The axes are fixed in number by the [Boolean calculation](Yin_C_F0664_v1.md#derivative) and the [site and cube selection](Yin_C_F0664_v1.md#selection).
Use \(g_0=n/(\log n)^6\).
For \(a>0\) let \(f_n(z)\) be the worst averaged fraction of failed reverse exchanges at cost \(e^{2Lan}\) in [the exchange test](Yin_C_F0664_v1.md#exchange), using the permitted primary lists, equations and deletions at a level of invertibility.
At the finitely many singular levels for a member one may put \(f_n=1\).
The bound \(0\le f_n\le1\) suffices.
Where \(D_{n,\alpha}(z)\ge e^{-an}\) the cost covers (4) of the joint estimates and the fixed target factors for all large sizes.
Consequently
\[
                        \mathbb E\int f_n(z)\,dA(z)\longrightarrow0
\]
on the chart.
Indeed on these good levels the averaged exceptional fractions tend uniformly to zero almost surely at fixed \(\alpha\), apart from the finite singular sets of zero area.
On the other levels first take the upper limit in \(n\), then decrease \(\alpha\), using (3) of the law criterion and bounded convergence with reverse Fatou for the first upper limit.
This argument uses the original law before imposing any event.
As in [the scale choice for one strict factor](Yin_C_F0671_v1.md#limit), select a deterministic \(g\ge g_0,\ g=o(n)\) so the same convergence holds at cost \(e^{g/100}\).
A diagonal choice can cover all fixed tests and charts in a countable exhaustion.

Use the covering disks of radius \(n^{-1/200}\) and bounded overlap inside the charts.
Omit disks of total area tending to zero so the expectations of the relative integrals tend uniformly to zero on the remaining disks.
This is possible since the sum of the expected integrals is bounded by the overlap times the integral on the chart.
On each remaining disk Markov's inequality first over levels, then over members, gives the original reverse exchange test at each fixed tolerance for the exceptional area per exchange and the fraction of bad exchanges.
Its failure probability goes to zero uniformly on those disks.

Now use [the positive mass proof](Yin_C_F0664_v1.md#positive) on each retained disk.
Before taking a section impose this test at the tolerance calculated from a fixed positive lower bound for disk failure and the fixed widths.
All hypotheses on that section then hold with the same constants.
In particular one fixes the residue of \(k\) ensuring equality under the bounded changes, takes the primary cube with positive common exterior probability and uses [one common member with many observations](Yin_C_F0664_v1.md#leaves).
The alternative member is where the averaged estimate is tested.
No lower bound on its defect is deduced by conditioning on success of a change.
Instead the integrated reverse test has already been imposed on every member of the event before the section.

<a id="loss"></a>
### Allowing any sublinear logarithmic cost

Here and below we keep the fixed singular cutoffs at their original scales.
For clarity we detail the changes in the observation proof at \(g\ge g_0\).

* Keep all the original height, site choice and submean bounds with \(w=n^{1-1/1000}\) and \(g_0\).
  The Boolean derivative estimate costs one factor of the prescription norm by (8) in the Boolean calculation.
  Hence the scalar observations (9) there still have bound \(e^{t+6g}\), with \(t\) the original relative height.
  The two-leaf comparison costs at most \(e^{t+9g}\) after division by the changed entry.
  Apply [the prescribed-coordinate test](Yin_C_F0635_v1.md#statement) with its original \(g_0\) and real parameter \(-t-9g\).
  The kernels are the entire line in this application, so its lower bound (1) is automatic.
  It gives the same menus of subspaces and leaf sets with error \(e^{t+9g+10g_0}\le e^{t+20g}\).
* For [the passage using any successful half of the probe tuples](Yin_C_F0664_v1.md#transfer), the new scalar bound after dividing by the original coefficient norm with its positive floor is \(e^{22g}\).
  Omitted disks add \(o(1)\) to the expected average area loss.
  The number of probe tuples is still \(\lceil(\log n)^{22}\rceil\), and the index \(l_n=\lceil(\log n)^9\rceil\) is unchanged.
  In [the rational filter estimate](Yin_C_F0639_v1.md#transfer) take threshold \(e^{40g}\) and keep the original mesh \(e^{-g_0}\).
  For an observed vector at that bound \(e^{22g}\), its filter image has norm at most \(e^{-18g}/2\).
  Thus the original net and probability estimate at \(g_0\) suffice, including the \(\exp(O(n\log n))\) candidates for an individual pair.
  In [the forcing calculation](Yin_C_F0647_v1.md#forcing) all factors beyond the operator threshold are bounded by \(e^{o(g_0)}\) or are the same fixed powers of the displayed estimates as there.
  In particular the sparse coefficient bound becomes \(e^{42g}\), with the original ranks and spaces.
* The [two coefficient recoveries](Yin_C_F0648_v1.md#interpolation) use the same coefficient ranks, degrees and Gaussian subsets as before.
  The maximum-volume and net estimates for coefficient interpolation there can be kept at \(g_0\).
  They multiply their input bounds by factors at most \(e^{O(g_0)}\), with no division by a quantity involving the changed prescription cost.
  The dimension count and the removal of the scalar floor over the same finite menus are unchanged, using the new upper exponent when choosing the floor.
  Thus the relative estimate (2) of the positive mass proof holds with \(e^{310g}\) and the same endpoint restrictions.

Finally use [the fixed-rank determinant comparison](Yin_C_F0664_v1.md#limit) in the unrestricted case.
The [higher derivative calculation](Yin_C_F0650_v1.md#trace) at fixed rank uses only fixed products of these factors and polynomial losses, so the resulting logarithm is \(O(g)=o(n)\).
All larger-rank cutoffs and level-independent dimension bounds are unchanged.
The further almost sure subsequences and the weak and centered potential conclusions of that comparison therefore apply.
The [centered kernel bound](Yin_C_F0510_v1.md#centering) gives the assertions about all finite moments of the centered disk errors.
This proves (2) and the mean conclusion, including an empty nonconstant list by the original joint comparison.

## Current assessment

[Selected decision](#decision-comparison-reviewed)

## Assessment history

### Decision comparison-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T22:16 |
| status | open |
| reason | The common costs in the positive-mass proof and the one-direction argument require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A test on the nonconstant factors](#statement) | Full sequence in probability under (1), almost sure with the specified extra component, mean and centered conclusions. |
| argument | [Common scales](#argument) | Whole proof for both modes with no phase hypothesis on constants. |
| support | [One direction](#one) | Using the actual-column test on good levels and summable conditional losses. |
| support | [Positive probability](#probability) | Choosing logarithmic costs and applying the averaged reverse exchange argument. |
| support | [Changed losses](#loss) | Fixed-rank determinant bound with an arbitrary sublinear logarithmic cost. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular affine realizations and normalization. |
| dependency | [joint hypotheses](Yin_C_F0628_v1.md#statement) | Array hypotheses, common flag and free target. |
| dependency | [the two deterministic gauges](Yin_C_F0674_v1.md#statement) | Deterministic gauges used only in the defect tests. |
| dependency | [the criterion on the laws](Yin_C_F0676_v1.md#statement) | Condition on median matrices and difference probabilities. |
| dependency | [one conditional direction assumption](Yin_C_F0673_v1.md#statement) | Conditional line laws and their support requirements. |
| dependency | [three-group system](Yin_C_F0664_v1.md#initial) | Original inverse with unprojected probe columns and width fixed by nullity. |
| dependency | [sample criterion and its almost sure form](Yin_C_F0676_v1.md#equivalence) | Almost sure assertions on almost every level on one event. |
| dependency | [joint estimates (3) and (4)](Yin_C_F0675_v1.md#statement) | Two scalar tests, independent prescriptions and the scope of the reverse average. |
| dependency | [regular charts](Yin_C_F0583_v1.md#convention) | Measurable tests on the charts. |
| dependency | [single-direction sampling argument](Yin_C_F0673_v1.md#sampling) | Uniform entry sampling at any fixed pair tolerance. |
| dependency | [transversality argument](Yin_C_F0659_v1.md#slots) | Unbordered equations at all sites. |
| dependency | [two-coordinate propagation](Yin_C_F0673_v1.md#transfer) | Order of the two propagation steps on the actual columns. |
| dependency | [one-orientation scalar estimate](Yin_C_F0668_v1.md#scalar) | Single transposed observation at a positive fraction of sites. |
| dependency | [unrestricted fixed-rank argument](Yin_C_F0668_v1.md#conclusion) | Passage from the relative bounds to the full weak and centered conclusions. |
| dependency | [the two secondary conditions (4) and (5)](Yin_C_F0664_v1.md#axes) | Site target, deletions and the extra leaf equations. |
| dependency | [pure common units from output to input](Yin_C_F0647_v1.md#support) | Common maps on all copies of the selected type. |
| dependency | [reverse exchange averaging](Yin_C_F0675_v1.md#prescription) | Average at the cost of the sample defect before taking any sections. |
| dependency | [Boolean calculation](Yin_C_F0664_v1.md#derivative) | A single factor of the new cost in the derivative inequality. |
| dependency | [site and cube selection](Yin_C_F0664_v1.md#selection) | Bounded widths and initial height and representation tests. |
| dependency | [the exchange test](Yin_C_F0664_v1.md#exchange) | Assignment and support conventions and the reverse fraction. |
| dependency | [the scale choice for one strict factor](Yin_C_F0671_v1.md#limit) | Integrating the fractions on the covering by disks. |
| dependency | [the positive mass proof](Yin_C_F0664_v1.md#positive) | Primary cube, common width and positive probability after the section. |
| dependency | [one common member with many observations](Yin_C_F0664_v1.md#leaves) | Using a positive fraction of returning exchanges on one member. |
| dependency | [the prescribed-coordinate test](Yin_C_F0635_v1.md#statement) | Keeping the original exponent in the one-dimensional kernel test. |
| dependency | [the passage using any successful half of the probe tuples](Yin_C_F0664_v1.md#transfer) | Successful half of the probe tuples, projection loss and removal of the floor. |
| dependency | [the rational filter estimate](Yin_C_F0639_v1.md#transfer) | Rational filter bound with the original mesh. |
| dependency | [the forcing calculation](Yin_C_F0647_v1.md#forcing) | Sparse coefficient and common dimension estimates. |
| dependency | [two coefficient recoveries](Yin_C_F0648_v1.md#interpolation) | Interpolation of tested coefficients and the transfer after projection. |
| dependency | [the fixed-rank determinant comparison](Yin_C_F0664_v1.md#limit) | Assembly with the original cutoffs and convergence on further subsequences. |
| dependency | [higher derivative calculation](Yin_C_F0650_v1.md#trace) | Only fixed products of the changed exponent are needed. |
| dependency | [centered kernel bound](Yin_C_F0510_v1.md#centering) | Mean measures and all finite positive moments for the centered errors. |

### Decision comparison-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T03:48 |
| status | proved |
| reason | The independent review verifies the use of only the nonconstant types in the law test, the integral of the reverse exchange fractions before taking sections and the conditional direction argument. The extra summability assumption is retained for the almost sure conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A test on the nonconstant factors](#statement) | Full sequence in probability under (1), almost sure with the specified extra component, mean and centered conclusions. |
| argument | [Common scales](#argument) | Whole proof for both modes with no phase hypothesis on constants. |
| support | [One direction](#one) | Using the actual-column test on good levels and summable conditional losses. |
| support | [Positive probability](#probability) | Choosing logarithmic costs and applying the averaged reverse exchange argument. |
| support | [Changed losses](#loss) | Fixed-rank determinant bound with an arbitrary sublinear logarithmic cost. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular affine realizations and normalization. |
| dependency | [joint hypotheses](Yin_C_F0628_v1.md#statement) | Array hypotheses, common flag and free target. |
| dependency | [the two deterministic gauges](Yin_C_F0674_v1.md#statement) | Deterministic gauges used only in the defect tests. |
| dependency | [the criterion on the laws](Yin_C_F0676_v1.md#statement) | Condition on median matrices and difference probabilities. |
| dependency | [one conditional direction assumption](Yin_C_F0673_v1.md#statement) | Conditional line laws and their support requirements. |
| dependency | [three-group system](Yin_C_F0664_v1.md#initial) | Original inverse with unprojected probe columns and width fixed by nullity. |
| dependency | [sample criterion and its almost sure form](Yin_C_F0676_v1.md#equivalence) | Almost sure assertions on almost every level on one event. |
| dependency | [joint estimates (3) and (4)](Yin_C_F0675_v1.md#statement) | Two scalar tests, independent prescriptions and the scope of the reverse average. |
| dependency | [regular charts](Yin_C_F0583_v1.md#convention) | Measurable tests on the charts. |
| dependency | [single-direction sampling argument](Yin_C_F0673_v1.md#sampling) | Uniform entry sampling at any fixed pair tolerance. |
| dependency | [transversality argument](Yin_C_F0659_v1.md#slots) | Unbordered equations at all sites. |
| dependency | [two-coordinate propagation](Yin_C_F0673_v1.md#transfer) | Order of the two propagation steps on the actual columns. |
| dependency | [one-orientation scalar estimate](Yin_C_F0668_v1.md#scalar) | Single transposed observation at a positive fraction of sites. |
| dependency | [unrestricted fixed-rank argument](Yin_C_F0668_v1.md#conclusion) | Passage from the relative bounds to the full weak and centered conclusions. |
| dependency | [the two secondary conditions (4) and (5)](Yin_C_F0664_v1.md#axes) | Site target, deletions and the extra leaf equations. |
| dependency | [pure common units from output to input](Yin_C_F0647_v1.md#support) | Common maps on all copies of the selected type. |
| dependency | [reverse exchange averaging](Yin_C_F0675_v1.md#prescription) | Average at the cost of the sample defect before taking any sections. |
| dependency | [Boolean calculation](Yin_C_F0664_v1.md#derivative) | A single factor of the new cost in the derivative inequality. |
| dependency | [site and cube selection](Yin_C_F0664_v1.md#selection) | Bounded widths and initial height and representation tests. |
| dependency | [the exchange test](Yin_C_F0664_v1.md#exchange) | Assignment and support conventions and the reverse fraction. |
| dependency | [the scale choice for one strict factor](Yin_C_F0671_v1.md#limit) | Integrating the fractions on the covering by disks. |
| dependency | [the positive mass proof](Yin_C_F0664_v1.md#positive) | Primary cube, common width and positive probability after the section. |
| dependency | [one common member with many observations](Yin_C_F0664_v1.md#leaves) | Using a positive fraction of returning exchanges on one member. |
| dependency | [the prescribed-coordinate test](Yin_C_F0635_v1.md#statement) | Keeping the original exponent in the one-dimensional kernel test. |
| dependency | [the passage using any successful half of the probe tuples](Yin_C_F0664_v1.md#transfer) | Successful half of the probe tuples, projection loss and removal of the floor. |
| dependency | [the rational filter estimate](Yin_C_F0639_v1.md#transfer) | Rational filter bound with the original mesh. |
| dependency | [the forcing calculation](Yin_C_F0647_v1.md#forcing) | Sparse coefficient and common dimension estimates. |
| dependency | [two coefficient recoveries](Yin_C_F0648_v1.md#interpolation) | Interpolation of tested coefficients and the transfer after projection. |
| dependency | [the fixed-rank determinant comparison](Yin_C_F0664_v1.md#limit) | Assembly with the original cutoffs and convergence on further subsequences. |
| dependency | [higher derivative calculation](Yin_C_F0650_v1.md#trace) | Only fixed products of the changed exponent are needed. |
| dependency | [centered kernel bound](Yin_C_F0510_v1.md#centering) | Mean measures and all finite positive moments for the centered errors. |
| review | [Independent review](../audits/reviews/Yin_R_F0681_v1.md#finding) | Independent review of convergence from the defect laws on nonconstant factors. |
