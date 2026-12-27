---
author: Yin
---

# Restoring the physical column costs for unrestricted entry directions

<a id="statement"></a>
## Two uses of the same physical equations

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take the hypotheses and notation of [the preliminary column estimates](Yin_C_F0791_v1.md#statement), including the observation, permitted forces, root multipliers, numerical parameters and the prescribed or exceptional root conventions.
All strict flags, arbitrary upper laws under (L-off), and (D-trunc) are allowed.
Write \(h=(\log n)^3\).
A bound called small below has the form \(\theta e^{C h}\) with a fixed constant for the chosen tolerances.
We give ordinary sets on which all the indicated preliminary estimates are restored.
The construction was developed for Yin on 2026-12-27.

Use the [joint draw of the endpoints](Yin_C_F0783_v2.md#sampling) with slowly divergent degree \(b_n\), preliminary selection before the omissions and fair bits at the movable positions.
Use the [original fit with prescribed small allowances](Yin_C_F0772_v1.md#allowance), \(\omega_j=\min(t_j^{\rm fit},1)\), and a deterministic regular set \(D_0\) missing a sufficiently small fixed fraction, off the fitting erasures.
Use [the comparison with the fitted phases](Yin_C_F0780_v1.md#fit) in both orders at sites in \(D_0\) with the fixed small comparison losses specified below.
A change between two sites in \(D_0\) must have both candidate values passing the corresponding fit test.
In particular for the increment \(d\) at \(i,p\) in the indicated letter,
\[
                 |\sigma_j\bar d-h_j(i)\bar h_j(p)d|
                                  \le C\omega_j .                    \tag{1}
\]
Indeed use the fit subtraction at \(t_j^{\rm fit}\le1\) and the upper magnitude bound otherwise.
This restriction costs \(o(nb_n)\) incidences in probability.
Off the erasure the total failure probability at original values is \(O(n)\).
At selection the two endpoint densities are at most \(C n\gamma_n^2\) relative to the original law, so after multiplying by \(b_n/n\) the expected loss is \(O(nb_n\gamma_n^2)\).
Use actual physical values everywhere including at the frozen pairs.

Use [the finite silent correction](Yin_C_F0788_v1.md#statement) on the following domains.
For a given marked letter \(j_*\) suppose the measuring prefix \(P_{ro}\) has the pure companion specified in the preliminary estimates at weight \(\omega_{j_*}\).
We call the letters whose bits are still allowed to vary the unresolved letters.
In each construction we obtain a common omission \(T\) of size \(o(n)\) chosen without those remaining bits, with the following conclusions on the **sampled member** at a prescribed regular level with probability tending to one.
They hold simultaneously on the admitted physical solutions and observations with the stated root and fixed list qualifications.
The array itself is never restricted to a principal submatrix in the definition of its solutions.

* In the **ordinary construction** prescribe a small set \(B\subset D_0\), independently of the upper entries and level, and put \(D=D_0\setminus B\).
  Use the projection centers on every letter in that recurrence.
  Unresolved letters have \(\omega_j\le\omega_{j_*}\), and all their unresolved changes meet \(B\) at exactly one endpoint.
  On \(D\setminus T\) the direct projection costs and all the child costs [defined below](#costs) are small.
  On \(B\setminus T\) the direct site-ratio costs and the child costs for the unresolved letters are small.
  Use no sparse force and permit the [indexed probe tuple](Yin_C_F0784_v1.md#statement) with a fixed finite number of earlier coordinate masks and the current mask on \(D\setminus T\).
  The choice of \(T\) can use the bank of probes and the earlier masks but uses no spectral level.
* In the **sparse construction** put \(D=D_0\), use the site-ratio center for \(j_*\) and projection centers for the other letters.
  Only \(j_*\) is unresolved, on the full preliminary graph, with [the additional eligibility tests](#outside) at inputs outside \(D_0\).
  Allow arbitrary forces on a bounded number of sites, no additional probes and zero prediction.
  On \(D\setminus T\) all the direct and child costs of this construction are small.
  On \(D_0^c\setminus T\) the integrated direct and child costs of \(j_*\) are small.
  The numerical lists and the auxiliary array used in these costs can precede the choice of a smaller pool from \(D_0\).
  This construction may be made separately for each \(j_*\) with the other physical letters fixed for its surviving product.

In either case the stable individual bounds used in the preliminary estimates hold at every site outside \(T\).
The assertions allow the independent unmasked border lists and the actual exceptional diagonal terms as described there.
The [order of the parameters](#order) allows the missed observation fraction for the ordinary construction to precede the fraction used for \(B\).
The sparse construction need not know \(B\).
Neither construction conditions the original scalar comparisons on its own success.
This claim gives column costs, leaving the reading of a prescribed sparse force and the response at an alternative member for separate arguments.

<a id="argument"></a>
<a id="costs"></a>
## The norms on the input lists

Use the prefix on all measurements as in the preliminary estimates, with root unit \(\xi_0=p_r\).
At input \(p\), terminal label \(\beta\), and letter \(j>0\), write the two direct profiles on the receiving sites as
\[
  f^+_{pj}(i)=s_p(P^+_{ro}(\widehat T^0_{\beta,i})^+ A_j),\qquad
  f^-_{pj}(i)=\xi_0 y'_p(P^-_{ro}\widehat T^-_{\beta,i} B_j).
\]
Here and below evaluate the **formal** coefficients at the witness, without first identifying different combinations that give the same uncontracted column at a sample.
The following input sizes are used for each label and letter.

* For a projection center on an interior column \(p\in D\), use the norm of the coordinates of the unweighted list \(z_{\beta,p,j}\) on the interpolation rows of [the profile projection](Yin_C_F0780_v1.md#projection).
  This is equivalent to its sup norm up to a dimension constant.
  Its weighted entries are \(a_i z_{\beta,p,j}(i)\).
* For a site-ratio test on \(D_0\) use the diagonal norm \(v_{\rm d}\) of
  \[
               d_{pj}(i)=f^+_{pj}(i)+h_j(i)\bar h_j(p) f^-_{pj}(i).
  \]
  The entries at zero row weights use the limiting weighted values.
  By [the last diagonal step](Yin_C_F0782_v1.md#statement) these profiles have sup norms bounded by a fixed multiple of \(v_{\rm d}\).
* For an integrated test use the [direction seminorm (1)](Yin_C_F0786_v1.md#statement) on the numerical profiles of
  \(f^+_{pj}(i)+q f^-_{pj}(i)\) on \(D\), extended by zero off \(D\).
  The full scalar lists in these expressions have bounded dimension, including all the separated terms before the level-dependent channel factors.
* In each case use in addition the child cost \(v(c_{pj})\) in
  \[
         \widetilde A(c_{pj})=
             \big(-\xi_0 y'_p(P^-_{ro}\widehat G'_{\beta,il}
                                                   F_s B_j)\big)_{i,l},
       \quad
         \widehat G'_{\beta,il}
                =\widehat G_{\beta,il}-\delta_{il}\widehat\Theta_{\beta,i}.
                                                                    \tag{2}
  \]
  This uses the preceding matrix form of [the final contraction estimate](Yin_C_F0782_v1.md#limit) and the sign in (12) of the physical equation.
  Use the auxiliary values of \(\widehat G'\) specified below throughout this definition.

Use the square root of the sum of the squares over all these costs at \(p\) for \(v_p\), including all the boundedly many labels.
The active input domain \(I\) for this calculation is \(D_0\) in the ordinary construction and all sites in the sparse one.
On \(D\) test all letters with their chosen centers.
On \(I\setminus D\) use just the unresolved letters with site-ratio tests for ordinary, integrated tests for sparse.
No signal will be required for untested letters at those positions.
A unit lower bound on \(v_p\) gives a fixed positive lower bound on at least one of the indicated direct or child sizes, for one particular label and letter.

<a id="outside"></a>
### Exceptional pairs and the auxiliary member

In the sparse construction at \(p\notin D_0,\ i\in D_0\), require for an eligible change of \(j_*\) the inequality (5) in [the integrated change bound](Yin_C_F0786_v1.md#changes) for the direct formal list.
One can also include a bounded number of further such tests on prescribed numerical profiles, including in the reversed order.
Use small fixed clipping parameters in terms of any prescribed small fractional loss per exceptional input.
By summing the rejection probabilities **before** bounding the number of positions with too little eligibility, these choices leave a conditional probability at least \(1/2\) of passing these tests at good selected pairs, apart from the stated fixed fraction per input.
The other initial bad positions are subquadratic.
In this argument use the law of the candidate direction before these tests.
Freeze the ineligible bits at their actual values.

For every movable position use a separate independent fair bit for an auxiliary array, agreeing with the sampled member at all other positions.
The decisions which positions can move use the candidate records and the fixed numerical criteria, without the surviving bits.
At positions frozen for degree or other preliminary requirements take the sampled value.
The auxiliary array has the original marginal law by the fair product convention, including if the movable set is restricted in advance to a deterministic cut.
One can likewise generate a full auxiliary product and keep independently specified auxiliary bits even where a later test freezes the actual bits, provided all resulting differences have the stated eligibility bounds.
Subsequent restrictions after the choice of \(T\) keep the same auxiliary values.
For the sparse construction use the actual unmarked letters and such an auxiliary \(j_*\).
For the ordinary calculation only the unresolved letters on the cut can differ, so on \(D\times D\) the numerical matrices already use the actual letters.
For those changes on the cut use the corresponding auxiliary entries when specified below.

On the auxiliary array impose the common singular counts and witness bounds of [the integrated matrix calculation](Yin_C_F0786_v1.md#signal), including the other specified diagonal spaces.
Use the probability statement on the actual joint experiment before any sections.
The choice of the witness \(J\) and its numerical forms is common to the full group of tested solutions.
The actual \(J\) is not conditioned upon in the fresh test.
With probability tending to one the normalized squared Hilbert–Schmidt norms of all the physical letters after reassignment are bounded by a large fixed constant, as in [the sparse sampling estimates](Yin_C_F0773_v2.md#sampling).
The bounded row and column sums of all possible changes imply the same bound for every allowed member.
Every required entry has polynomial magnitude there.

<a id="stable"></a>
## Selecting the stable and matrix tests together

Apply [the common omission criterion](Yin_C_F0790_v1.md#statement) with initial sublinear supports, using the same two ranges there.
Choose \(m=o(n)\) large enough for \(n\gamma_n^2=o(m)\), the initial omissions of size at most \(m\), and \(o(mn)\) bad triples, including the selected candidates.
Choose \(b_n\to\infty\) sufficiently slowly so \(b_n m=o(n)\), \(b_n\gamma_n\to0\) and \(nb_n=o(mn)\).
Only the initial good-pair exceptions and selected positions are unavailable for fresh randomness, besides the original data permitted in the test.
In particular one must **not** count every position failing a supplementary eligibility rule as a bad triple for the conditional experiment.
Only selected records are exposed because of that rule.
The unselected laws still have their stated lower densities.

One system is [the stable individual comparison](Yin_C_F0775_v1.md#stable) for the pure readings of the [initial estimate (3)](Yin_C_F0791_v1.md#pure).
Use the original minus physical equations and the finite basis of the stable ideal there.
For each fixed pure prefix take as costs at a site the Euclidean list of the corresponding basis readings, over that fixed basis only.
Arbitrary measuring rows and solutions enter the scalar coefficients.
Use the equations with each basis element followed by each unshifted inverse block.
The scalar noise coefficients so obtained span the basis readings with bounded conversions by the stabilization identity, and have norms bounded by those costs.
The local drift is bounded by the same costs.
These are exactly the individual identities in the stable comparison.
The estimates apply in particular to the companion used in (1) of the preliminary estimates.
This system uses **all** sites as input domain.

For this scalar system the representation (2) of the common omission criterion follows directly.
At its final support each physical column on the support has its scalar coefficients times the identity as maps.
If a cost is at least one, in one of the finite equations some scalar coefficient is bounded below.
The right-hand sides use only sparse axes, independent border columns and the probe lists with deterministic multipliers.
All terms on the withheld rows can be put on their axes, and exceptional original diagonal entries on reassigned axes.
Use the candidate neighbor axes or sampled offsets on the support as required in the two ranges.
On the exterior, the physical columns use the restoration (5) there with the identity as common coefficient matrix, the complementary letters and the bounded changes.
The drift on the remaining rows has squared cost bounded by the sum of the squared exterior costs.
With the identity as the preliminary left operator the complementary restrictions and removed axes cost only their dimensions in the count.
This proves the representation including the required singular signal.
The scalar hypotheses do not require a separate system for every numerical prefix, since those affect only the free scalar coefficients.
Use the [probe bank translation](Yin_C_F0784_v1.md#support) as detailed below.

At any temporary omission \(T\), use the matrix system with original physical solution witnesses and the additional requirement that the selected stable readings are small off \(T\).
In the ordinary construction take the mask on \(D\setminus T\) and the already fixed earlier masks.
For every violation use the original equations, **not** equations already restricted to that temporary complementary square.
Take the error term \(e\) in (1) of the common omission criterion equal to \(\theta e^{C h}\), first with a fixed sufficiently large constant in the stable test.
Use the resulting all-site bound as the stable hypothesis of the matrix system, increasing its exponent constant to absorb all fixed polynomial factors below.
For a violation of the matrix test with \(k\) sites, normalize by its \(k\)-th cost.
In this normalization its error satisfies
\[
                                e\le\sqrt{c k/n},                     \tag{3}
\]
where \(c\) is the small constant of the tail inequality, and the sum of squared exterior costs is below \(c k\).
The stable terms required of that witness on every remaining input, including its own designated sites, cost at most this \(e\) even after the indicated polynomial losses.
For a later violation the stable hypotheses need not apply to a site that has already been omitted.

<a id="fresh"></a>
## Reapplying the original equations at the final support

Use \(F\) from the common omission criterion, contained in the system domain \(I\) and containing the designated sites and previous omissions within that domain.
In the following computation the scale \(h_0\) is \(m\) at a short crossing and \(k\) for the single long violation.
Keep receiving rows in \(D\setminus F\).
Write \(\pi=\pi_{D\setminus F}\).
Use [the weighted physical equations (10)–(12)](Yin_C_F0788_v1.md#equation).
For every input \(p\in F\) keep the full direct terms with the actual coefficients \(f^+_{pj}, f^-_{pj}\) on \(W_j^\circ e_p,\sigma_j (W_j^\circ)^{\mathsf T}e_p\).
For \(p\in D\cap F\) this just undoes the split into \(V_j z\), \(G\) and the fitted error on those columns.
The row and column indices there are distinct.
For \(p\notin D\) those terms were already explicit in (10).

For interior inputs \(p\in D\setminus F\) keep \(V_j z\) with the actual \(V_j\).
Use the **auxiliary** \(G,\mathcal R\) for the remaining part, with the original numerical \(\Theta\).
In the ordinary construction the square is fixed.
In the sparse construction only the specified letter can change there and its center is exactly the site ratio.
On a changed entry the difference of the unsplit residual is
\[
           \xi_0 y'_p(P^-_{ro}\widehat T^-_{\beta,i} B_{j_*})
                      \left(\sigma_{j_*}\bar d-
                        h_{j_*}(i)\bar h_{j_*}(p)d\right).            \tag{4}
\]
This follows by subtraction before applying the rank fit, so possible common failed-edge indicators inside \(Y_\nu\) need no continuity.
Use the minus-channel estimate (1) of the preliminary bounds, which is an absolute estimate after multiplication by \(\omega_{j_*}\).
It applies since every term of \(\widehat T^-_{\beta,i}\) is left supported by \(E\) and belongs to the individual terminal space with bounded or polynomial coefficients by [the pure expansions](Yin_C_F0791_v1.md#later).
Thus (1) above bounds the change after all row summations by the permitted error, including when \(\omega_{j_*}=0\).
Use the auxiliary range errors once in (11).
They cost fixed profile copies of the deterministic ranges and the failed endpoint axes on the auxiliary square.

Now apply (12) of the physical equations to the \(C\) term only at intermediate positions \(l\in D\setminus F\).
The input multiplier there is \(P^-_{ro}\widehat G'_{\beta,il}\).
This substitution gives the force, the term with \(F_s B_0 E\) and the child coefficients (2) against signed transpose columns with the reassigned diagonal.
Use the **whole** \(B_j\) on the right in (2), keeping both projections.
In particular the inputs \(p\in F\) are free in these child terms as well as in their direct terms.
There is no use of a stable bound on an already omitted site.
All contributions ending in \(E\) that have not been combined into the child columns are small by the stipulated stable comparisons at the remaining sites.
At \(i\in D\setminus F\) the first two terms of (11) are bounded by a fixed multiple of \(v_i\).
Indeed the projection list is measured on its interpolation rows, and the site-ratio list at \(o\) is controlled by its weighted norm since the sparse anchor has \(a_o\ge1/2\).
At its own row the weighted list is used directly.
All diagonal terms on the retained rows are bounded terms in the same exterior costs or are already in the physical columns of (2).
This gives the required raw error and bounded local terms before any final left contraction.

<a id="signals"></a>
## Singular counts at designated inputs

At the withheld inputs \(p\in F\) the two maps from the preceding computation are the complementary restrictions of
\[
           \operatorname{diag} f^+_{pj},\qquad
                   \operatorname{diag} f^-_{pj}+\widetilde A(c_{pj}).
                                                                     \tag{5}
\]
The two restrictions use \(\pi\) on both sides.
They act on the two physical orientations on the columns \(p\).
Here the right \(\pi\) selects the receiving or intermediate variable of those columns, leaving their **column labels** \(p\) unrestricted in \(F\).
No entries at a fresh position are used in specifying the linear spaces of these maps.
Indeed on \(D\setminus F\) the scalar matrix list in (2) uses only numerical diagonals, profiles and functions of individual pairs inside that complementary square.
The physical channel entries and the values of the solution columns, including unobserved scalar coefficients, enter as free common coefficients in each map.
The combined spaces applied to the coordinate vector at a receiving site \(i\) lie in the span of \(e_i\) and the images of that vector under the fixed finite complementary matrix list.
This gives a fixed dimension bound across all input labels \(p\), even for the integrated test.
Use the union of formal profiles independently of the level.
Arbitrary values of the variable coefficients need not be specified at the prior exposure.

First check the singular premise with the full maps before the restrictions.

1. For a projection center the virtual combination of (5) with \(\operatorname{diag}_i q^0_{ip,j}\) on the right of its second term has diagonal part
   \[
        f^+_{pj}(i)+q^0_{ip,j}f^-_{pj}(i)
          =a_i z_{\beta,p,j}(i)
            +\xi_0 y'_p\!\left(P^-_{ro}
              [q^0_{ip,j}\widehat T^-_{\beta,i}
                      -a_i m_{p,j}(T^-_{\beta,\cdot})(i)]B_j\right).
   \]
   The last difference is a centered profile in the sense of [the spread assertion (2)](Yin_C_F0780_v1.md#statement), with its row-weighted limits.
   Thus a fixed positive fraction of the entries have modulus at least a fixed multiple of the direct cost whenever it is positive.
   Apply the last matrix estimate with the corresponding deterministic diagonal space, the right unitary from \(q^0\) and the cost of the child in (2).
   This gives a fixed singular count at the maximum of the two costs.
2. At a site-ratio test use the corresponding direct list \(d_{pj}\) in that estimate, retaining the right \(q^0\) on the child part.
   The change in the diagonal from \(q^0\) to \(h_j(i)\bar h_j(p)\) costs an arbitrarily small prescribed rank fraction and a small operator error.
   Indeed outside the exceptional receiving sites in the fitted comparison, this difference of units is at most \(C n\omega_j\).
   The stable hypothesis of the violation gives (1) of the preliminary estimates at its own designated input \(p\) with weight \(\omega_{j_*}\), hence also with \(\omega_j\).
   The full minus terminal again has the left factor \(E\).
   This proves the claimed error off that rank fraction, by (3) and enlargement of the error exponent to absorb polynomial costs.
   In particular the normalized error can be taken below the fixed signal threshold after multiplying by the bounded \(J\).
   This is an argument about the singular count at a **designated** site of its own violation.
   Both actual orientations in (5) are retained on the fresh entries.
3. At an exceptional sparse input use [the integrated singular count (2)](Yin_C_F0786_v1.md#signal) for (5).
   This is why the integrated direct size can be used without approximating its phase by a site ratio.

Use \(K_0=\pi_{(J\ker\pi)^\perp}J\).
Passage from \(J\) times each full virtual map to \(K_0\) times its restriction costs rank at most \(2\dim\ker\pi\).
Indeed the extra left projection kills \(J(I-\pi)\), and a right restriction costs at most the missing input dimension.
The same applies separately at each virtual direction.
Take the fixed fractions lost to \(D^c,F\) sufficiently small.
Every designated site therefore has a signal at a fixed positive scale on one equation and letter.
Other violations involving this site may contribute arbitrary coefficients to (5).
The [Gaussian summation in the criterion](Yin_C_F0790_v1.md#selection) only needs the indicated signal from its own equation.

<a id="exterior"></a>
## The other columns and the common restoration

For \(p\notin F\) with a measured child coefficient use (2), restricted on both sides by \(\pi\), against the actual signed transpose letter at the intermediate positions in \(D\setminus F\).
This is a term of [the common restoration (5)](Yin_C_F0790_v1.md#restoration).
Take the full family \(\widetilde A\) from the auxiliary values, the complementary letter on the same auxiliary choice and the difference to the tested member.
The latter has bounded norm by the sparse sampling.
Use the full matrix upper bound
\(\|J\widetilde A(c)\|\le C v(c)\).
The off-square inputs of a measured child column also have this representation.
Indeed for such an exterior input \(p\) the corresponding right letter has rows selected by \(\pi\) and its input column \(p\in F^c\).
Only the **intermediate** variable of the right letter has been restricted to \(D\setminus F\).

Likewise for \(p\in D\setminus F\) restore the direct terms
\(a_i z_{\beta,p,j}(i)V_j(i,p)\) on the receiving rows.
For a projected list use the bounded interpolation functions with the row weights.
For a site-ratio list use the direct diagonal size bound.
These are again finite common families acting on the right letters with the stated costs.
In the site-ratio case this statement concerns the weighted list at the limit.
The bounded interpolation columns or the deterministic diagonal profiles are unrestricted by differences of the member choices.
The weighted identity already accounted for those differences in (4).

It remains to give the direct and unmeasured child contributions at exterior inputs outside \(D\).
These require separate treatments.

* In the ordinary test, for \(p\notin D_0\) the physical entries joining \(p\) to \(D\setminus F\) are fixed since the changing pairs meet \(B\).
  Their direct images under all the formal diagonal profiles, and their child images by the complementary matrices, are a prescribed translation of dimension \(O(|D_0^c|)\).
  Indeed here \(F\subset D_0\), so no fresh column is used.
  For \(p\in B\setminus F\) the same argument applies to the already fixed letters with dimension \(O(|B|)\).
  On the unresolved letters at these inputs use the measured children already treated, and replace the direct term by the site-ratio direct profile against \(V_j\) plus the physical discrepancy \(f^-_{pj}(i)\Delta_j(i,p)\).
  Use the auxiliary discrepancy columns as prescribed translations of dimension \(O(|B|)\).
  The remaining changes obey (4) and are absorbed by the stable estimate, since these exterior sites are outside the temporary omission and all unresolved letters have \(\omega_j\le\omega_{j_*}\).
  The site-ratio direct profiles are measured there and restored just as for interior columns.
* In the sparse test \(D=D_0\).
  For \(p\in D_0^c\setminus F\) the unmarked direct and child columns are prescribed translations as above.
  The marked children are measured and restored.
  Include in the prescribed translation also the **full auxiliary direct** images of those inputs, in both orientations, with every formal diagonal profile.
  The dimension is \(O(|D_0^c|)\).
  The change of these direct terms is bounded on the raw receiving square by the integrated change bound with the exterior \(w_p\)'s.
  More explicitly the norm is at most \(16 b_n\gamma_n\) times the square root of the sum of squared exterior integrated costs.
  This cost is paid separately for each violation before summing the equations.
  In particular there is no division by a possibly zero seminorm or fitted scale.

All the stated translations use the indicated complementary square, with zero extension if necessary.
For each fixed \(F\) they are prescribed in the conditional experiment.
Masks or supports that depend on the entries are treated by unions on the original experiment.

<a id="translations"></a>
### Counting the remaining terms

We verify the other translation and parameter costs of [the criterion](Yin_C_F0790_v1.md#translations).

* The original large diagonals retained in the physical solutions and the reassignment forces cost coordinate axes and their prescribed complementary images after (12).
  The auxiliary rank errors in (11) use profile multiples of the deterministic spaces in the fit and the coordinate sets of failed endpoints.
  Include the union over possible sets of the prescribed dimension without conditioning the fresh entries on their failures.
  The dimension is an arbitrarily small fixed fraction at the prescribed fit allowance.
* In the short test at \(p\in F\) use the candidate neighbor axes and their images by the complementary raw matrices.
  They cost \(O(b_n m)=o(n)\) dimensions.
  This removes all changes on the tested columns without a common choice across violations.
  In the long test both candidate values and sampled choices at the prescribed positions can be exposed as offsets.
  The good unselected positions are still independent at the fixed choices before conditioning on any witness or on any selection based on the entries.
* The direct forces use the row weights times terminal profiles applied to the unmasked border and other columns.
  In the force term from (12) one has the complementary products
  \[
                          \pi\widehat G'_\beta\pi\, Z D_t g,
  \]
  with the finitely many channel components separated, a scalar profile \(D_t\), mask \(Z\) and probe column \(g\).
  The same form includes the unmasked border columns.
  The current temporary omission is contained in the final support inside \(D\).
  Thus the whole bank of probes, with the fixed earlier masks, fits the [complementary support calculation](Yin_C_F0784_v1.md#support).
  A finite union of the formal coefficient lists covers each product, and \(O((\log n)^7)\) columns cost \(o(n)\) dimensions.
  The number of border columns has a deterministic sublinear upper schedule.
  In the sparse case the union of the sparse sites and their complementary images across violations costs \(O(m)\) dimensions for any fixed bound on the number of sites per violation.
  Only sites in \(D\setminus F\) occur as intermediate positions in these products.
* The columns used to restore all remaining exterior terms have the common form specified in the restoration argument.
  In particular include the complementary matrix blocks **without** the right letter as well as with its norm truncation.
  The normalized coefficients for the former have the indicated squared bound since the difference between any member and the auxiliary array has bounded norm.
  Use the same regularized inverse on each finite family for all violations in that calculation and allow a vanishingly small additional cost at the finite witnesses.
  The only continuous parameters of the restoring matrix are those of these boundedly many blocks.
  The bank and the number of violations do not add any parameters to this representation.

Thus, up to the prescribed translations, (5) on \(F\) gives the left side in the criterion.
The sum of squared costs of the raw errors and exterior inputs of each normalized witness is bounded by \(C c k\) using (3) and its exterior tail.
At a short crossing the sum of its \(k\)'s is at most \(2m\).
The specified subspaces and matrix lists are common across that group.
The discrete costs require only the finite system indices and a bounded number of subsets, including earlier masks, rank-error axes and the full supports.
The criterion therefore applies.

<a id="order"></a>
## Finishing the choice and the ordering

Use the short selection on the stable and matrix tests jointly.
When the final crossing is attributed to the stable test use all sites in the support accumulated by both tests.
When it is attributed to the ordinary matrix test intersect that union with \(D_0\).
The full complement outside \(D_0\) used as old columns is then disjoint from the tested columns.
All designated sites of this matrix system remain in the intersection.
In the sparse matrix test the input domain is already all sites.
This explains why the rank loss outside \(D\) is charged as a small **fixed** fraction in the conditional experiment and need not fit the sublinear budget \(m\).

For measurability and independence of level one can use the following tests in the selection.
Allow all physical solutions, rows and forces of the specified form on the original members.
Use scalar positive thresholds, requiring the stable inequalities on the relevant fixed bases at the matrix witnesses.
It suffices to admit only stable and matrix witnesses obeying the indicated bounds on the formal coefficients in the expansions, including (4) and the site-ratio error on the stated good rows at the witness.
In detail these latter errors are inequalities on the actual scalar readings multiplied by prescribed coefficients.
Use the bounds obtained from (1) of the preliminary estimates with the additional polynomial factors.
They need be imposed on inputs outside the temporary omission only.
No hypothesis about the initial fraction of small costs is necessary in the short test.
These are finite linear and polynomial conditions in the entries after clearing fixed denominators, with real coordinates for the complex variables, finite site subsets and the fixed numerical quadratic forms for the costs.
Use real quantifiers as in the criterion, taking all the indicated parameter regions in the test at once.
One may enlarge a regular compact region inside finitely many regular semialgebraic patches.
Alternatively allow the common channel entries in the fixed formal lists as free bounded coefficients with the indicated identities, membership and inequalities imposed at the witness.
The signal from a centered projected profile in (5) uses the linear projection identity with its fixed numerical scalar data, or one may impose the resulting diagonal spread inequality on the designated sites.
That latter inequality is guaranteed for every true projected list by [the weighted limits](Yin_C_F0788_v1.md#weights).
For this convention keep the singular count on the full numerical list in the preliminary event, rather than specifying any witness \(J\) in the conditional data.
The selection therefore needs no evaluation at a particular level, no varying word basis on a fresh rectangle and no knowledge of the remaining bits.
Once chosen, it can be kept when those bits incident to \(T\) are resolved.

On the sampled member use the two ranges of the criterion.
For each fixed regular level, [the initial estimates](Yin_C_F0791_v1.md#roots) first give the small stable costs off a fraction below the long endpoint.
The [tail implication](Yin_C_F0790_v1.md#tail) then gives the stable estimates at every site outside \(T\).
The physical solution now qualifies for the matrix test with its stable hypotheses.
The initial direct and [full auxiliary child estimates](Yin_C_F0791_v1.md#children) give its preliminary costs off the required fraction, including the indicated integrated tests and site-ratio tests.
Apply the tail implication again.
This proves the assertions on every remaining input, with fixed polynomial costs absorbed in the stipulated exponent constant.
At incident phase lists keep the root losses of the initial estimate, using the common good roots for any indicated fixed number of observations.
The selection used no assertion of the initial scalar observations simultaneously over all possible changed members.

Here is the order of the fixed parameters.

1. Bound the number of scalar matrix lists, flags, formal terms, probe groups and site profiles before choosing losses.
   Fix the desired per-input angular eligibility loss, then the clipping parameter for the integrated sizes.
   Choose the initial profile weighting and extension tolerances and then the trace allowances of the matrix contractions, sufficiently small for the spread of projected coefficients and any prescribed additional availability losses.
   The final diagonal step can use a further small trace cost.
   These estimates depend on fixed dimensions and column bounds, without any needed lower bound for nonzero unnormalized coefficient sizes.
2. Now take the exterior rank and dimension tolerances for the singular counts, and the sufficiently large fixed norm cutoff on the right letters in the restoration.
   The [fixed-rank choice of that cutoff](Yin_C_F0790_v1.md#restoration) allows the small disk tolerance to be chosen afterwards.
   Choose the site losses outside \(D_0\), the rank error in the fit and the fitted comparison errors small enough for these bounds.
   This also fixes a positive long endpoint in both systems.
   Only upper bounds on these losses are used.
   Reserve room in these estimates for a sufficiently small upper bound on the prospective fraction of \(B\).
3. Choose the initial missed-column and root tolerances in the physical comparisons for the required exterior endpoints, projection tolerances and prescribed root losses.
   The weighted first-power test admits sufficiently small input rank losses for the **same** fit and can accommodate later enlargement of the fixed width for a sparse test.
   Its ordinary missed observation fraction uses just the fixed ordinary widths.
   Choose the actual fraction for \(B\) afterwards within the reserved bounds.
   The ordinary calculation on \(D_0\setminus B\) uses the same fixed bounds regardless of the precise subset chosen independently of the arrays.
   The sparse calculation on \(D_0\) has no such deletion.
   The bound on a sparse support and any fixed increase of the sparse stack width enter the preliminary estimates and the dimension \(O(m)\) for sparse sites.
   They do not increase the number of scalar cost coordinates or the number of matrices in (5), which use the measured rows after summing the stack entries.
4. Choose the sublinear schedules and \(b_n\) as above, and impose the estimates at the original marginal laws.
   In sequential ordinary tests order the letters by decreasing \(\omega_j\), breaking ties deterministically.
   At a given step keep the actual resolved choices of preceding letters and their earlier masks, and allow changes of the current and remaining letters on the specified cut.
   The earlier masks were chosen without those surviving bits.
   This gives the stated timing by induction.
   In a separate sparse test keep the actual other letters and use the full corresponding graph before restricting to any smaller cuts.
   These choices for the other sparse tests need not be held fixed in this product.

This proves the two constructions, with the specified observations, mask conventions and physical force bounds.

## Current assessment

[Selected decision](#decision-physical-restoration-reviewed)

## Assessment history

### Decision physical-restoration-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T17:46 |
| status | open |
| reason | The proposed simultaneous omission restores the measured costs on the sampled solution with the stated level and product conventions. Independent verification is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Restored physical costs](#statement) | Ordinary cut in decreasing order of the fitted weights and a separate one-letter sparse construction, both with common omissions before the surviving bits. |
| argument | [Measures of size](#costs) | Direct and child lists in each input domain. |
| argument | [Eligibility](#outside) | Fixed tests and auxiliary values with unchanged marginal law. |
| argument | [Stable readings](#stable) | Simultaneous selection and the stable requirements in a normalized witness. |
| argument | [Restoration](#fresh) | Original terms recovered on the entire final support and the silent equation used only at retained intermediate sites. |
| argument | [Interior signals](#signals) | Matrix and direct terms on actual fresh columns in both orders. |
| argument | [Exterior terms](#exterior) | Norm bounds, auxiliary images and prescribed subspaces outside the interior square. |
| argument | [Subspace costs](#translations) | Dimension, degree and common parameter bounds before summing witnesses. |
| argument | [Order](#order) | Measurability, tolerances, preliminary estimates and both omission ranges. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations of rational expressions and their Brown measures. |
| dependency | [the preliminary column estimates](Yin_C_F0791_v1.md#statement) | Physical solutions, prefixes, root losses, stable hypotheses and initial numerical costs. |
| dependency | [joint draw of the endpoints](Yin_C_F0783_v2.md#sampling) | Candidates at movable positions and the two marginal bounds. |
| dependency | [original fit with prescribed small allowances](Yin_C_F0772_v1.md#allowance) | Joint original fit and order of output and input allowances. |
| dependency | [the comparison with the fitted phases](Yin_C_F0780_v1.md#fit) | Two orders of the angle comparison and the fixed losses at regular sites. |
| dependency | [the finite silent correction](Yin_C_F0788_v1.md#statement) | Physical letters, reassigned values, projections and terminal lists on the retained square. |
| dependency | [indexed probe tuple](Yin_C_F0784_v1.md#statement) | Unmasked bank with a sampled index and prescribed earlier masks. |
| dependency | [the profile projection](Yin_C_F0780_v1.md#projection) | Row interpolation and the centered remainder. |
| dependency | [the last diagonal step](Yin_C_F0782_v1.md#statement) | Weighted diagonal norm and uniform singular counts at the maximum with the matrix norm. |
| dependency | [direction seminorm (1)](Yin_C_F0786_v1.md#statement) | Clipped integral and numerical list at an exceptional input. |
| dependency | [the final contraction estimate](Yin_C_F0782_v1.md#limit) | Simultaneous bounds on the full auxiliary matrix spaces before restriction. |
| dependency | [the integrated change bound](Yin_C_F0786_v1.md#changes) | Uniform bounds on the changes at exterior exceptional inputs. |
| dependency | [the integrated singular count (2)](Yin_C_F0786_v1.md#signal) | Singular counts with the exceptional direction laws and the child coefficient. |
| dependency | [the sparse sampling estimates](Yin_C_F0773_v2.md#sampling) | Degree, size and norm bounds for the movable product. |
| dependency | [the common omission criterion](Yin_C_F0790_v1.md#statement) | Simultaneous short and long tests and their hypotheses on each final support. |
| dependency | [the stable individual comparison](Yin_C_F0775_v1.md#stable) | Individual identities and measured stable basis in the first system. |
| dependency | [initial estimate (3)](Yin_C_F0791_v1.md#pure) | Stable span and estimate on the pure terms including weighted companions. |
| dependency | [complementary support calculation](Yin_C_F0784_v1.md#support) | Complementary restrictions of all the selected and unselected probe columns. |
| dependency | [the weighted physical equations (10)–(12)](Yin_C_F0788_v1.md#equation) | Reapplication to the original array and the force and child decomposition. |
| dependency | [the pure expansions](Yin_C_F0791_v1.md#later) | Left support and polynomially bounded coefficients in the individual algebra. |
| dependency | [the spread assertion (2)](Yin_C_F0780_v1.md#statement) | Lower count for a projected direct coefficient despite its centered remainder. |
| dependency | [Gaussian summation in the criterion](Yin_C_F0790_v1.md#selection) | Designated sites used from their own violations in the joint calculation. |
| dependency | [fixed-rank choice of that cutoff](Yin_C_F0790_v1.md#restoration) | Norm cutoff and restoration with the same finite blocks for every violation. |
| dependency | [the criterion](Yin_C_F0790_v1.md#translations) | Conditional translation and parameter costs for the two ranges. |
| dependency | [the weighted limits](Yin_C_F0788_v1.md#weights) | Identities at the limiting weights, including zero weights. |
| dependency | [the initial estimates](Yin_C_F0791_v1.md#roots) | Initial exceptional sets of inputs with the stipulated root and observation convention. |
| dependency | [tail implication](Yin_C_F0790_v1.md#tail) | Transfer from the typical columns to all sites outside the chosen omission. |
| dependency | [full auxiliary child estimates](Yin_C_F0791_v1.md#children) | Initial cost estimates for the full, unrestricted numerical matrix coefficients. |

### Decision physical-restoration-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T17:54 |
| status | proved |
| reason | The independent review verifies the physical equations on the full final support, the two-orientation signals and the restoration and ordering costs for both systems. The stable individual basis and the specified direct and child costs extend to all retained inputs with the original root qualifications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Restored physical costs](#statement) | Ordinary cut in decreasing order of the fitted weights and a separate one-letter sparse construction, both with common omissions before the surviving bits. |
| argument | [Measures of size](#costs) | Direct and child lists in each input domain. |
| argument | [Eligibility](#outside) | Fixed tests and auxiliary values with unchanged marginal law. |
| argument | [Stable readings](#stable) | Simultaneous selection and the stable requirements in a normalized witness. |
| argument | [Restoration](#fresh) | Original terms recovered on the entire final support and the silent equation used only at retained intermediate sites. |
| argument | [Interior signals](#signals) | Matrix and direct terms on actual fresh columns in both orders. |
| argument | [Exterior terms](#exterior) | Norm bounds, auxiliary images and prescribed subspaces outside the interior square. |
| argument | [Subspace costs](#translations) | Dimension, degree and common parameter bounds before summing witnesses. |
| argument | [Order](#order) | Measurability, tolerances, preliminary estimates and both omission ranges. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations of rational expressions and their Brown measures. |
| dependency | [the preliminary column estimates](Yin_C_F0791_v1.md#statement) | Physical solutions, prefixes, root losses, stable hypotheses and initial numerical costs. |
| dependency | [joint draw of the endpoints](Yin_C_F0783_v2.md#sampling) | Candidates at movable positions and the two marginal bounds. |
| dependency | [original fit with prescribed small allowances](Yin_C_F0772_v1.md#allowance) | Joint original fit and order of output and input allowances. |
| dependency | [the comparison with the fitted phases](Yin_C_F0780_v1.md#fit) | Two orders of the angle comparison and the fixed losses at regular sites. |
| dependency | [the finite silent correction](Yin_C_F0788_v1.md#statement) | Physical letters, reassigned values, projections and terminal lists on the retained square. |
| dependency | [indexed probe tuple](Yin_C_F0784_v1.md#statement) | Unmasked bank with a sampled index and prescribed earlier masks. |
| dependency | [the profile projection](Yin_C_F0780_v1.md#projection) | Row interpolation and the centered remainder. |
| dependency | [the last diagonal step](Yin_C_F0782_v1.md#statement) | Weighted diagonal norm and uniform singular counts at the maximum with the matrix norm. |
| dependency | [direction seminorm (1)](Yin_C_F0786_v1.md#statement) | Clipped integral and numerical list at an exceptional input. |
| dependency | [the final contraction estimate](Yin_C_F0782_v1.md#limit) | Simultaneous bounds on the full auxiliary matrix spaces before restriction. |
| dependency | [the integrated change bound](Yin_C_F0786_v1.md#changes) | Uniform bounds on the changes at exterior exceptional inputs. |
| dependency | [the integrated singular count (2)](Yin_C_F0786_v1.md#signal) | Singular counts with the exceptional direction laws and the child coefficient. |
| dependency | [the sparse sampling estimates](Yin_C_F0773_v2.md#sampling) | Degree, size and norm bounds for the movable product. |
| dependency | [the common omission criterion](Yin_C_F0790_v1.md#statement) | Simultaneous short and long tests and their hypotheses on each final support. |
| dependency | [the stable individual comparison](Yin_C_F0775_v1.md#stable) | Individual identities and measured stable basis in the first system. |
| dependency | [initial estimate (3)](Yin_C_F0791_v1.md#pure) | Stable span and estimate on the pure terms including weighted companions. |
| dependency | [complementary support calculation](Yin_C_F0784_v1.md#support) | Complementary restrictions of all the selected and unselected probe columns. |
| dependency | [the weighted physical equations (10)–(12)](Yin_C_F0788_v1.md#equation) | Reapplication to the original array and the force and child decomposition. |
| dependency | [the pure expansions](Yin_C_F0791_v1.md#later) | Left support and polynomially bounded coefficients in the individual algebra. |
| dependency | [the spread assertion (2)](Yin_C_F0780_v1.md#statement) | Lower count for a projected direct coefficient despite its centered remainder. |
| dependency | [Gaussian summation in the criterion](Yin_C_F0790_v1.md#selection) | Designated sites used from their own violations in the joint calculation. |
| dependency | [fixed-rank choice of that cutoff](Yin_C_F0790_v1.md#restoration) | Norm cutoff and restoration with the same finite blocks for every violation. |
| dependency | [the criterion](Yin_C_F0790_v1.md#translations) | Conditional translation and parameter costs for the two ranges. |
| dependency | [the weighted limits](Yin_C_F0788_v1.md#weights) | Identities at the limiting weights, including zero weights. |
| dependency | [the initial estimates](Yin_C_F0791_v1.md#roots) | Initial exceptional sets of inputs with the stipulated root and observation convention. |
| dependency | [tail implication](Yin_C_F0790_v1.md#tail) | Transfer from the typical columns to all sites outside the chosen omission. |
| dependency | [full auxiliary child estimates](Yin_C_F0791_v1.md#children) | Initial cost estimates for the full, unrestricted numerical matrix coefficients. |
| review | [Independent review](../audits/reviews/Yin_R_F0796_v1.md#finding) | Independent review of the two common omissions and restored costs for arbitrary entry directions. |
