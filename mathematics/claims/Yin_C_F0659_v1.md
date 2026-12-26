---
author: Yin
---

# Almost sure convergence through noiseless triangular factors under a concentration bound

<a id="statement"></a>
## Stable actions on the actual columns for all fixed multiplicities

In [the Moore–Penrose question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider
\[
             M_z=\begin{pmatrix}D_{\rm out}-z&C\\ B&Q\end{pmatrix},
                 \qquad R=D_{\rm out}-C Q^\dagger B .
\]
Use the [array, flag and free hypotheses](Yin_C_F0628_v1.md#statement), in particular (L-off), (D-trunc), arbitrary cross-size coupling and an injective \(Q(s)\).
The output and denominator orders are \(m,q\).
Use the physical pencil \(H\) of order \(d=m+3q\) in [the three upper triangular groups](Yin_C_F0628_v1.md#actions), with diagonal \(Q^*,M_z,Q^*\).
There are no extra projection summands.
Use either of the following options for the orientation or orientations \(N\) to be tested.

* Use \(N=H\) on the original letters, and \(N=H^{\mathsf T}\) on their transposes, with [pairwise separation](Yin_C_F0647_v1.md#statement) for **all noisy strict types** of \(H\), including the noisy constant ones.
* Use the combined tuple \(N_j=\operatorname{diag}(H_j,\sigma_j H_j^{\mathsf T})\) with [the signed conventions](Yin_C_F0655_v1.md#statement) after deterministic simultaneous diagonal unitary conjugation.
  For this option require exact signs on the full letters, subject to the relaxation below, with \(\sigma_0=1\) on the drift.

Deterministic subsequences are permitted.
Choose for each nonconstant strict type a marked letter active on it, using a common choice for the two members of a transpose pair in the signed option.
All letters may occur in \(Q\).
There is no requirement that every strict factor carry noise, no rank equality on the marked coefficients and no identity on the whole channel space required of their products with the stable ideal.

Put \(g_1=n/(\log n)^6\).
Assume for deterministic \(v_n\ge1,\alpha_n>0\) that
\[
   (v_n+\log n)\log n=o(g_1),\qquad \liminf_n n\alpha_n/\log n>2,
\]
and, for all active colors at all sufficiently large sizes,
\[
   \sup_{u\in\mathbb C}\mathbb P\{|(W_j)_{ih}-u|\le e^{-v_n}\}
                  \le1-\alpha_n\quad(i<h),\qquad
   \log(1+\max_{j,i}|(W_j)_{ii}|)=o(g_1)
                            \quad\text{almost surely}.               \tag{1}
\]
The bounds on the probabilities refer to the normalized entries.
One can also use [the relaxed tests (2a)–(2c)](Yin_C_F0657_v1.md#partial) for each chosen mark and each indicated \(N\).
In particular the bound may be aggregated over different colors and entries by (2c).
If (2b) holds throughout, the diagonal bound in (1) is unnecessary.
In that case the signed option permits at most \(o(n)\) exceptional diagonal sites for negative signs almost surely.

Then for arbitrary fixed multiplicities and extensions in the flag, almost surely
\[
       \mu_{R(W)}\Longrightarrow
                   \mu^{\rm Br}_{D_{\rm out}(s)-C(s)Q(s)^{-1}B(s)}.    \tag{2}
\]
The weights are \(1/(mn)\) with algebraic multiplicity, the free channel trace is normalized and the inverse is affiliated.
The means converge weakly.
Logarithmic potentials centered by their unit disk means converge locally in every finite power almost surely and in all positive finite moments of the corresponding disk norm errors.

<a id="argument"></a>
<a id="slots"></a>
## A fixed forcing in the stable output ideal

For each option use its triangular coordinates, the [ordinary common units](Yin_C_F0628_v1.md#units) or [the simultaneous construction for signed transposes](Yin_C_F0653_v1.md#statement).
In each case we use the physical coordinate insertions and extractions in those bases.
Use the Gaussian border of width \(k=\dim\ker Q\) in [the three-block equations](Yin_C_F0621_v1.md#border), transformed in the same coordinates.
Put \(G\) equal to the inverse of that bordered matrix, \(\Delta\) its determinant, \(J\) the real coordinate inclusion of the nonconstant channels into its changed middle block and \(I\) the site inclusion from \(O_1=O\setminus A_{\rm res}\) as in [the initial projections](Yin_C_F0647_v1.md#probes).
Use the initial matrix
\[
                          X=I^* J^* G J I .                          \tag{3}
\]
This choice omits the oblique projection columns.
It is also [the smaller choice of initial matrix](Yin_C_F0655_v1.md#unprojected) for the signed option.
The kernel and cokernel images are removed on the **final** compression.
There both source and output exclusions are as in the original comparison, since the original oblique maps act as identity on the restricted test vectors.
Before the final compression (3) has nullity \(o(n)\) by the initial rank argument, since applying the oblique maps can only lower its rank.
In particular the separate orientation results below on the column norms and derivative tests use the initial matrix (3) throughout.

For a right column \(G J I f\) the unbordered equations hold on all sites.
Indeed on undoing the channel changes the last component of the right side is zero.
Projecting the last equation onto \(\ker Q\) forces the border term to vanish by transversality, without any requirement on the first component of the right side.
On the transpose columns \(G^{\mathsf T}J I g\) the same follows in the reversed group order by the opposite transversality.
Thus in the changed coordinates only the raw sitewise sources on the indicated nonconstant positions are used.
If we represent the transpose equations by the signed coefficients in the presence of the permitted diagonal exceptions, these equations still hold on all other rows including the inputs from the omitted sites.

The sum of the pure output selectors for these positions is an idempotent in the stable power of the noise ideal on the output side.
For a separate transpose use the input selectors transposed.
For the combined tuple take all the combined nonconstant selectors, including any class with one of its two groups missing.
Each fixes the corresponding forcing after summation.
For every chosen mark \(N_*\mathcal V\ne0\) in the notation of [the actual-column test](Yin_C_F0657_v1.md#statement), by the nonzero diagonal coefficient on the marked type applied to the input selector.
Thus the solution equations and the idempotent hypothesis in that test hold in each specified orientation.

<a id="stacks"></a>
## Replacing the first matching on several sites

In the separated case use the [two-list prescription](Yin_C_F0643_v1.md#separation) with identity drives to prescribe the whole stable target in each orientation.
The old nullity is \(o(n)\) by the triangular rank test on the full flag.
Only the two Gaussian border lists need be added to the omitted ranges.
In the proof for [selected noisy types](Yin_C_F0649_v1.md#argument) choose all noisy types.
Indeed the stable ideal is generated by the selectors on those types.
For this verification alone lift the sum of those selectors by simultaneous density in the noise ideal, making the lift idempotent by interpolation at zero and one with sufficiently many derivatives.
It belongs to every noise power.
Modulo the ideal it generates, each normalized noise generator has a representative compressed between the complementary idempotents.
It is strictly upper triangular since all unselected diagonal factors are noiseless.
Every product in the ideal generated by the noises therefore has zero image at a fixed sufficiently high power by triangularity.
This proves the assertion and requires no further changes to the chosen coordinates.
Consequently any noisy simple quotient in the two-list argument is one of the tested types.
The field extension and all the required word bases are handled on regular sheets by removing their finite rank losses as in that proof.

For the signed version use [the joint prescription on the combined tuple](Yin_C_F0655_v1.md#actions) for the corresponding whole stable target on the two orientations.
That prescription uses the single-list argument with the same scalar drives on both parts, and is available independently of the identity on the marked coefficient needed there for first matching.
The given signs supply the necessary equality on the ordinary and crossing rectangles.
Both arguments use fixed widths with the common conditions and coordinate deletions specified at the relevant member.

Use the [mixed estimate](Yin_C_F0636_v1.md#statement) with the full physical width at the following fixed groups of sites.
For a separated polynomial test take the [lists in the determinant and polynomial argument](Yin_C_F0648_v1.md#polynomials), with all placements of the right sources in their copies, and separately all placements of the left tests.
Also allow the [single prescribed column and the left tests](Yin_C_F0647_v1.md#pivots) of the column estimate.
For the signed polynomial take the [paired lists with repeated variables](Yin_C_F0655_v1.md#polynomials), stacking the two solution lists in their respective summands with zeros in the other one.
Each stack has fixed length.
Its distinct Gaussian columns are independent and have the same site mask, even when the roles change between terms of a polarized polynomial.
All forcing coefficients are independent of the site.
The entries of each solution times \(\Delta\) have level expression degree \(O(n)\) by column expansion.
Use fixed complex coefficients for the polynomials, or the prescribed bounded-degree field expressions with the same independence of off-diagonal entries in all colors used below as in the separated estimate.
For the prescribed columns keep their input lists independent of all those strict uppers and of the fresh probes.

Take the marked color \(*\) for the given secondary test.
For the first directions use a separate set of axes of every active color \(j\) at each of the selected first sites.
By [the reproduction formula (T)](Yin_C_F0657_v1.md#representation), there is a choice of those sites \(h_\nu\) from a pool missing at most a sufficiently small fixed fraction on which
\[
           N_* S_i=\sum_{\nu,j>0}N_* K_{i\nu j} N_j S_{h_\nu},\qquad
                  K_{i\nu j}\in\mathcal T(N),\quad
                   \|K_{i\nu j}\|\le e^{g_1/60} .                     \tag{4}
\]
Use that test with (3) on the relevant stacks \(S_i\), taking disjoint sites in the two separate applications.
The assertion holds on the retained levels of the disk for all ordinary target sites.
The choice of matrices can vary with the site and level and is common to the stack at that point.
The logarithmic losses \(g_1/60\) in (4) can be replaced by \(g_1/1000\) by using \(g_1/10^5\) for the submean loss in [the site selection](Yin_C_F0657_v1.md#visibility).
Indeed the other losses in the comparison are \(o(g_1)\) and this changes the constant in its area error only.

At each list \((\nu,j)\) prescribe \(K_{i\nu j}\) with the common first equations restricted to that list and one additional arbitrary common row, setting the other groups to zero.
For separate orientations prescribe zero on the opposite side.
Under the signed convention the transpose input uses the same scalar weight with sign already in the second block of \(N_j\).
The right source on the list from an axis is the column of conjugated edge differences times \(H_j\) on the actual right solution at \(h_\nu\), and the transpose uses the forward differences times \(H_j^{\mathsf T}\).
The [full matching calculation](Yin_C_F0643_v1.md#matching) therefore gives both first matching equations on every column of the two stacks by (4).
In particular the distinguished coordinate can be one at cost at most \(e^{g_1/100}\) off the tolerated fraction for the given extra row, since the prescription losses are \(e^{O((\log n)^3)}\).
The first kernel includes just the original homogenized equations and common conditions.
The matrices in (4) and the extra row are absent from its definition.
This gives the required lower bound \(e^{-g_1/20}\) for the restriction of each row with first component one.

<a id="second"></a>
## Second directions and the probability comparison

Take disjoint additional primary sites for the second directions in the chosen letter.
In the separated case use [the simultaneous left rows (10)–(12)](Yin_C_F0647_v1.md#sampling) at those sites and the concatenation for [the determinant variation (28)](Yin_C_F0648_v1.md#volume) or the corresponding polynomial.
Their estimates use only the pure common units, the invertible diagonal multiplicity matrix \(D_a H_* C_a\) at the indicated nonzero entry and the ordinary equations with the masked Gaussian inputs.
The multiplier \(P_Y\) on their recovered expressions is now identity.
For the column test the Gaussian lower bound on the rows of the metric uses (3) directly.
Use the original prescriptions at the alternative, with pure common unit \(C_aD_a\) in the target.
For [insertions between types](Yin_C_F0648_v1.md#offdiagonal) use [the indicated two colors](Yin_C_F0649_v1.md#colors) for the second primary and secondary sites respectively, with (4) above on the secondary coefficient.
The prescribed lists and finite changes of bases are held fixed over the varying marks.

In the signed case use [the linked second directions](Yin_C_F0655_v1.md#second), keeping the two orientations in one stack.
Use the same upper triangular changes of the combined tuple for the forcing and for the secondary contraction.
At the second sites the relative visibility of those rows and their projected versions needs no action hypothesis on the full marked coefficient.
The stable input and output multipliers of [the combined observation](Yin_C_F0653_v1.md#recovery) give the needed sitewise estimates, with the oblique maps equal to identity here.
This also respects the same physical variable in several positions of the polynomial test.
Thus one can select the second sites and realize the tested directions on their axes in either case.

Choose the total channel width using all these sites, then choose the first list sizes followed by the second sizes, each sufficient after restricting the corresponding equations to any one list.
The [mixed computation on the selected sites](Yin_C_F0647_v1.md#mixed) uses just the prescribed identities, bounded costs and the homogeneous first matching equations.
Hence it still gives the same scalar expressions and fixed kernels for (3), including [the polynomial cancellation](Yin_C_F0648_v1.md#determinant) and the signed combination in the other option.
Only the choices of the **solutions** of the matching equations depended on the sparse estimate.
Their coefficients do not enter the polynomial comparisons.

For the site and probability counts take the constant \(\xi\) in the actual-column test small enough for all the finitely many stacks.
In [the four parts of the primary selection](Yin_C_F0643_v1.md#selection) use \(\lfloor\xi n/32\rfloor\) sites for each of the three leaf parts and all remaining sites as centers.
Use a common mark intensity \(b_n/n\) with \(b_n\to\infty\) sufficiently slowly on these colors.
In every required cut and color we can take all but at most \(\xi n/16\) of the centers to be available with at least \(\xi n/200\) eligible edges and degree in \([\xi b_n/1000,2b_n]\), except at cost \(o(n^{-6})\) under the size tests.
Indeed the unavailable sites cost \(o(n)\), and a fixed positive fraction of centers failing eligibility would violate [the simultaneous cut bounds](Yin_C_F0441_v1.md#statement).
On the retained rows the failure probability tends to zero individually and independence within each cut gives the exponential bound on any fixed positive fraction.
The missing fraction in the center part may be further decreased.
The pool then misses fewer than \(\xi n/4\) sites in the whole set, as required for the first lists.

At the test point \(z_*\) on each good member select all lists as above, including the full- and restricted-minor deficits in the actual-column test.
For the integrated deficit estimates all fixed orders of minors of the stacks still have degree \(O(n)\) in the charts, so the same saving survives the polylogarithmic union over probe tuples.
First and second sites can all be chosen on that same member.
Pigeonhole their indices, the finitely many basis choices and the sole dimension label \(k\) at cost at most \(C n^{h'+1}\) for \(h'\) primary sites.
The single product of primary cubes in the cited four-part proof therefore applies with initial exponent greater than \(h'+12\).
The full slots \(J I,I^* J^*\) are fixed at common \(k\), and every simultaneous primary change has rank at most \(2d h'\).
The primary degrees are bounded by \(2d h'\) times the fixed cofactor count even after extracting coefficients in the probe variables.

Use the same two lists of heights as for [the column estimate (17)](Yin_C_F0647_v1.md#cubes), the determinant variation or polynomial derivative in the separated version, or [the signed selection](Yin_C_F0655_v1.md#selection) with repeated variables.
The common kernel formulas have the same polynomial expression degree \(O(n)\) after clearing denominators.
In [the secondary argument](Yin_C_F0647_v1.md#secondary) use dimension one plus the total number of first axes and mark fraction \(\theta=\xi/(10^7 k')\) for the packet length \(k'\).
Indeed even \(n/6\) positive centers give at least \(n\xi b_n/(12000 k')\) complete packets eventually.
The tolerance on first prescription failures, the additional losses within the center part and the second label losses can be fixed after the packet count.
All centers in the center part have the representation (4) at the retained levels whenever ordinary, whether used in the pool or not.
Thus only the unavailable centers and prescription exceptions need to be counted within that part for the first test.
For clarity one can use the whole center part as the center set, giving any unused centers the entire vector space as kernel in [the prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement).
This supplies the same probability and area estimates for the selected scalar observations.

<a id="conclusion"></a>
## Passing to all multiplicities

For [the recovery of the original observation](Yin_C_F0647_v1.md#forcing) use \(P_Y=P_X=I\) and omit the Gaussian correction columns for those maps.
The ordinary forces have just the sitewise inputs modulo the original omitted columns and border terms, and the same stable multipliers recover the output in (3).
Every fixed observation pair still gives spaces for recovery independent of the tested probes.
Thus [the many-probe transfer](Yin_C_F0647_v1.md#assembly) and [the two coefficient recoveries](Yin_C_F0648_v1.md#interpolation) use their original counts and dimension bounds.
In the separated option this proves the prescribed column, exterior and polynomial estimates for the initial matrix (3), with the original prescribed lists taken independently of every varying color.
Transposition exchanges the two stacks and the two slots, so the [endpoint reversal](Yin_C_F0648_v1.md#dual) applies as well.
Hence the [higher common derivative result](Yin_C_F0650_v1.md#trace) gives the fixed-rank determinant bound.
The [passage to the array](Yin_C_F0650_v1.md#arrays) uses exactly the rank and final compression checked above.

For the signed version, [the weighted operators](Yin_C_F0655_v1.md#transfer) and [the two-role interpolation](Yin_C_F0655_v1.md#interpolation) use (3) as in the smaller system.
They give the same estimate (6) there with one endpoint restricted, including the zero-norm cases.
The signed cutoff and paired determinant criterion now apply by [the same compression](Yin_C_F0655_v1.md#conclusion).
Thus we obtain (2) in either option, including arbitrary repetitions.
An empty nonconstant list requires none of the derivative tests by the common comparison.
Finally [the centered kernel estimate](Yin_C_F0510_v1.md#centering) and bounded convergence give the mean and moment assertions.

## Current assessment

[Selected decision](#decision-noiseless-reviewed)

## Assessment history

### Decision noiseless-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:59 |
| status | open |
| reason | The stable output forcing and a single stack of actual columns on the whole sample propose convergence for the two phase regimes with no action condition, under the stated concentration hypotheses. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Convergence through noiseless layers](#statement) | Both phase hypotheses, all fixed multiplicities, concentration options, means and centered potentials. |
| argument | [Stable forcing](#argument) | Whole proof using the initial matrix (3) and matching by the solutions at the selected sites. |
| support | [First directions](#stacks) | Using (T) on the two stacks or a single combined stack and verifying the prescriptions. |
| support | [Second directions and selection](#second) | Mixed cancellation, common member and probabilities at the modified pool sizes. |
| support | [Compression](#conclusion) | Transfer to the polynomial estimators and common determinant for both orientation regimes. |
| support | [the Moore–Penrose question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-sequence weak convergence on actual Moore–Penrose samples. |
| dependency | [array, flag and free hypotheses](Yin_C_F0628_v1.md#statement) | Input laws, flag, normalized channel trace and unbounded free inverse. |
| dependency | [the three upper triangular groups](Yin_C_F0628_v1.md#actions) | The coefficient groups of the physical pencil and the channel algebras. |
| dependency | [pairwise separation](Yin_C_F0647_v1.md#statement) | Phase tests with all noisy strict types included. |
| dependency | [the signed conventions](Yin_C_F0655_v1.md#statement) | Signed arrays and permitted exceptional sites. |
| dependency | [the relaxed tests (2a)–(2c)](Yin_C_F0657_v1.md#partial) | Concentration aggregated over colors and edges, or omitting the diagonal condition. |
| dependency | [ordinary common units](Yin_C_F0628_v1.md#units) | Pure selectors and normalized changes in the separated version. |
| dependency | [the simultaneous construction for signed transposes](Yin_C_F0653_v1.md#statement) | Paired triangular changes preserving both orientations. |
| dependency | [the three-block equations](Yin_C_F0621_v1.md#border) | Bordered equations on the original samples. |
| dependency | [the initial projections](Yin_C_F0647_v1.md#probes) | Channel positions, rank argument and final compression. |
| dependency | [the smaller choice of initial matrix](Yin_C_F0655_v1.md#unprojected) | Initial inverse without oblique restrictions in the signed proof. |
| dependency | [the actual-column test](Yin_C_F0657_v1.md#statement) | Stable forcing and prescribed numbers of solution columns. |
| dependency | [two-list prescription](Yin_C_F0643_v1.md#separation) | Independent targets under separation on the simple quotients. |
| dependency | [selected noisy types](Yin_C_F0649_v1.md#argument) | Extending to the noisy constant classes of the flag. |
| dependency | [the joint prescription on the combined tuple](Yin_C_F0655_v1.md#actions) | A single list of identity drives on the combined orientation. |
| dependency | [mixed estimate](Yin_C_F0636_v1.md#statement) | Common equations, deletions and ordered cancellation. |
| dependency | [lists in the determinant and polynomial argument](Yin_C_F0648_v1.md#polynomials) | Lists of polynomial probes and their coefficient norms. |
| dependency | [single prescribed column and the left tests](Yin_C_F0647_v1.md#pivots) | Prescribed multiplicity vector and left probes. |
| dependency | [paired lists with repeated variables](Yin_C_F0655_v1.md#polynomials) | Both roles of a probe in the signed derivatives. |
| dependency | [the reproduction formula (T)](Yin_C_F0657_v1.md#representation) | Representation by boundedly many sites with the same actions for the entire stack. |
| dependency | [the site selection](Yin_C_F0657_v1.md#visibility) | Volume and disk estimates with adjustable fixed exponents. |
| dependency | [full matching calculation](Yin_C_F0643_v1.md#matching) | Both first equations after multiplication by the marked coefficient. |
| dependency | [the simultaneous left rows (10)–(12)](Yin_C_F0647_v1.md#sampling) | Primary left row selection and comparison of augmented minors. |
| dependency | [the determinant variation (28)](Yin_C_F0648_v1.md#volume) | The concatenated rows of the derivative. |
| dependency | [insertions between types](Yin_C_F0648_v1.md#offdiagonal) | Other insertions with the indicated channel maps. |
| dependency | [the indicated two colors](Yin_C_F0649_v1.md#colors) | Distinct colors at the two tests and corresponding direction costs. |
| dependency | [the linked second directions](Yin_C_F0655_v1.md#second) | Second directions on all signed types. |
| dependency | [the combined observation](Yin_C_F0653_v1.md#recovery) | Recovery multiplier in the minimal quotient for each signed row. |
| dependency | [mixed computation on the selected sites](Yin_C_F0647_v1.md#mixed) | Ordering the first and second axis counts and testing the leading term. |
| dependency | [the polynomial cancellation](Yin_C_F0648_v1.md#determinant) | Retaining the signed sum before bounding the derivative. |
| dependency | [the four parts of the primary selection](Yin_C_F0643_v1.md#selection) | Initial packet lengths and positive cubes in the common pool. |
| dependency | [the simultaneous cut bounds](Yin_C_F0441_v1.md#statement) | Cut eligibility and mark intensities. |
| dependency | [the column estimate (17)](Yin_C_F0647_v1.md#cubes) | Height comparison over all retained corners. |
| dependency | [the signed selection](Yin_C_F0655_v1.md#selection) | Signed tests with a shared probe argument. |
| dependency | [the secondary argument](Yin_C_F0647_v1.md#secondary) | Candidates after subtracting the two alternatives. |
| dependency | [the prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) | Test on the coefficient of the distinguished direction only. |
| dependency | [the recovery of the original observation](Yin_C_F0647_v1.md#forcing) | Sitewise forcing bound on the ordinary quotient. |
| dependency | [the many-probe transfer](Yin_C_F0647_v1.md#assembly) | The final Gaussian transfer and level-independent projection. |
| dependency | [the two coefficient recoveries](Yin_C_F0648_v1.md#interpolation) | Coefficient bounds for the projected polynomial derivatives. |
| dependency | [endpoint reversal](Yin_C_F0648_v1.md#dual) | Testing the transposed derivative with the same choices on the two sides. |
| dependency | [higher common derivative result](Yin_C_F0650_v1.md#trace) | Higher derivatives and trace powers at fixed rank. |
| dependency | [passage to the array](Yin_C_F0650_v1.md#arrays) | Compression argument in the separated setting. |
| dependency | [the weighted operators](Yin_C_F0655_v1.md#transfer) | The simultaneous scalar observation estimates on the combined tuple. |
| dependency | [the two-role interpolation](Yin_C_F0655_v1.md#interpolation) | Recovering all probe groups while keeping the two roles together. |
| dependency | [the same compression](Yin_C_F0655_v1.md#conclusion) | Common transposed determinant and cutoff for the signed conclusion. |
| dependency | [the centered kernel estimate](Yin_C_F0510_v1.md#centering) | Uniform local bounds for the centered kernel and convergence of its disk errors. |

### Decision noiseless-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:07 |
| status | proved |
| reason | The independent review verifies the initial forcing and joint reproduction, the probability estimates for the enlarged pool, and both endpoint and determinant transfers at all fixed multiplicities. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Convergence through noiseless layers](#statement) | Both phase hypotheses, all fixed multiplicities, concentration options, means and centered potentials. |
| argument | [Stable forcing](#argument) | Whole proof using the initial matrix (3) and matching by the solutions at the selected sites. |
| support | [First directions](#stacks) | Using (T) on the two stacks or a single combined stack and verifying the prescriptions. |
| support | [Second directions and selection](#second) | Mixed cancellation, common member and probabilities at the modified pool sizes. |
| support | [Compression](#conclusion) | Transfer to the polynomial estimators and common determinant for both orientation regimes. |
| support | [the Moore–Penrose question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-sequence weak convergence on actual Moore–Penrose samples. |
| dependency | [array, flag and free hypotheses](Yin_C_F0628_v1.md#statement) | Input laws, flag, normalized channel trace and unbounded free inverse. |
| dependency | [the three upper triangular groups](Yin_C_F0628_v1.md#actions) | The coefficient groups of the physical pencil and the channel algebras. |
| dependency | [pairwise separation](Yin_C_F0647_v1.md#statement) | Phase tests with all noisy strict types included. |
| dependency | [the signed conventions](Yin_C_F0655_v1.md#statement) | Signed arrays and permitted exceptional sites. |
| dependency | [the relaxed tests (2a)–(2c)](Yin_C_F0657_v1.md#partial) | Concentration aggregated over colors and edges, or omitting the diagonal condition. |
| dependency | [ordinary common units](Yin_C_F0628_v1.md#units) | Pure selectors and normalized changes in the separated version. |
| dependency | [the simultaneous construction for signed transposes](Yin_C_F0653_v1.md#statement) | Paired triangular changes preserving both orientations. |
| dependency | [the three-block equations](Yin_C_F0621_v1.md#border) | Bordered equations on the original samples. |
| dependency | [the initial projections](Yin_C_F0647_v1.md#probes) | Channel positions, rank argument and final compression. |
| dependency | [the smaller choice of initial matrix](Yin_C_F0655_v1.md#unprojected) | Initial inverse without oblique restrictions in the signed proof. |
| dependency | [the actual-column test](Yin_C_F0657_v1.md#statement) | Stable forcing and prescribed numbers of solution columns. |
| dependency | [two-list prescription](Yin_C_F0643_v1.md#separation) | Independent targets under separation on the simple quotients. |
| dependency | [selected noisy types](Yin_C_F0649_v1.md#argument) | Extending to the noisy constant classes of the flag. |
| dependency | [the joint prescription on the combined tuple](Yin_C_F0655_v1.md#actions) | A single list of identity drives on the combined orientation. |
| dependency | [mixed estimate](Yin_C_F0636_v1.md#statement) | Common equations, deletions and ordered cancellation. |
| dependency | [lists in the determinant and polynomial argument](Yin_C_F0648_v1.md#polynomials) | Lists of polynomial probes and their coefficient norms. |
| dependency | [single prescribed column and the left tests](Yin_C_F0647_v1.md#pivots) | Prescribed multiplicity vector and left probes. |
| dependency | [paired lists with repeated variables](Yin_C_F0655_v1.md#polynomials) | Both roles of a probe in the signed derivatives. |
| dependency | [the reproduction formula (T)](Yin_C_F0657_v1.md#representation) | Representation by boundedly many sites with the same actions for the entire stack. |
| dependency | [the site selection](Yin_C_F0657_v1.md#visibility) | Volume and disk estimates with adjustable fixed exponents. |
| dependency | [full matching calculation](Yin_C_F0643_v1.md#matching) | Both first equations after multiplication by the marked coefficient. |
| dependency | [the simultaneous left rows (10)–(12)](Yin_C_F0647_v1.md#sampling) | Primary left row selection and comparison of augmented minors. |
| dependency | [the determinant variation (28)](Yin_C_F0648_v1.md#volume) | The concatenated rows of the derivative. |
| dependency | [insertions between types](Yin_C_F0648_v1.md#offdiagonal) | Other insertions with the indicated channel maps. |
| dependency | [the indicated two colors](Yin_C_F0649_v1.md#colors) | Distinct colors at the two tests and corresponding direction costs. |
| dependency | [the linked second directions](Yin_C_F0655_v1.md#second) | Second directions on all signed types. |
| dependency | [the combined observation](Yin_C_F0653_v1.md#recovery) | Recovery multiplier in the minimal quotient for each signed row. |
| dependency | [mixed computation on the selected sites](Yin_C_F0647_v1.md#mixed) | Ordering the first and second axis counts and testing the leading term. |
| dependency | [the polynomial cancellation](Yin_C_F0648_v1.md#determinant) | Retaining the signed sum before bounding the derivative. |
| dependency | [the four parts of the primary selection](Yin_C_F0643_v1.md#selection) | Initial packet lengths and positive cubes in the common pool. |
| dependency | [the simultaneous cut bounds](Yin_C_F0441_v1.md#statement) | Cut eligibility and mark intensities. |
| dependency | [the column estimate (17)](Yin_C_F0647_v1.md#cubes) | Height comparison over all retained corners. |
| dependency | [the signed selection](Yin_C_F0655_v1.md#selection) | Signed tests with a shared probe argument. |
| dependency | [the secondary argument](Yin_C_F0647_v1.md#secondary) | Candidates after subtracting the two alternatives. |
| dependency | [the prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) | Test on the coefficient of the distinguished direction only. |
| dependency | [the recovery of the original observation](Yin_C_F0647_v1.md#forcing) | Sitewise forcing bound on the ordinary quotient. |
| dependency | [the many-probe transfer](Yin_C_F0647_v1.md#assembly) | The final Gaussian transfer and level-independent projection. |
| dependency | [the two coefficient recoveries](Yin_C_F0648_v1.md#interpolation) | Coefficient bounds for the projected polynomial derivatives. |
| dependency | [endpoint reversal](Yin_C_F0648_v1.md#dual) | Testing the transposed derivative with the same choices on the two sides. |
| dependency | [higher common derivative result](Yin_C_F0650_v1.md#trace) | Higher derivatives and trace powers at fixed rank. |
| dependency | [passage to the array](Yin_C_F0650_v1.md#arrays) | Compression argument in the separated setting. |
| dependency | [the weighted operators](Yin_C_F0655_v1.md#transfer) | The simultaneous scalar observation estimates on the combined tuple. |
| dependency | [the two-role interpolation](Yin_C_F0655_v1.md#interpolation) | Recovering all probe groups while keeping the two roles together. |
| dependency | [the same compression](Yin_C_F0655_v1.md#conclusion) | Common transposed determinant and cutoff for the signed conclusion. |
| dependency | [the centered kernel estimate](Yin_C_F0510_v1.md#centering) | Uniform local bounds for the centered kernel and convergence of its disk errors. |
| review | [Independent review](../audits/reviews/Yin_R_F0663_v1.md#finding) | Independent review of convergence through noiseless triangular factors under the concentration tests. |
