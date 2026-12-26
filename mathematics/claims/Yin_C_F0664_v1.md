---
author: Yin
---

# Convergence in probability on singular samples with arbitrary triangular extensions

<a id="statement"></a>
## Two phase regimes without a matching assumption

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider
\[
        M_z=\begin{pmatrix}D_{\rm out}-z&C\\ B&Q\end{pmatrix},
               \qquad R=D_{\rm out}-C Q^\dagger B .
\]
Use [the joint flag, free and array hypotheses](Yin_C_F0628_v1.md#statement), including injectivity of \(Q(s)\), (L-off), (D-trunc) and arbitrary coupling over sizes.
The output order is \(m\), and the free tuple is standard semicircular.
Allow arbitrary fixed multiplicities and extensions.
Assume either of the following, also allowing a deterministic subsequence.

1. Use [pairwise separation](Yin_C_F0647_v1.md#statement) for the nonconstant strict types of the numerator, including equal pairs.
   No separation is required on constant types.
2. Use [the exact off-diagonal signs](Yin_C_F0655_v1.md#statement) after deterministic simultaneous diagonal unitary conjugation on the sites for all active letters.
   As there, a negative sign permits nonzero diagonal entries at \(o(n)\) sites almost surely.

There is no further assumption on the phase of a constant type in the first option, on noise in the diagonal factors, on ranks of the noise coefficients, on the action of the stable ideal on the full tuple or on entry concentration.
In particular all letters can enter the denominator, even when both kernel spaces move at every site.

Then
\[
          \mu_{R(W)}\Longrightarrow
                   \mu^{\rm Br}_{D_{\rm out}(s)-C(s)Q(s)^{-1}B(s)}
                              \quad\text{in probability}.             \tag{1}
\]
Use algebraic multiplicity, weights \(1/(mn)\), normalized free channel trace and affiliated inverse.
The mean probabilities converge weakly.
Logarithmic potentials centered by their unit disk means converge locally in every finite power in probability and in all positive finite moments of each disk norm error.
In the second option the hypothesis on the number of exceptional sites may itself hold just in probability.
Indeed from any subsequence take a further deterministic one with almost sure sublinear count, by selecting summable upper bounds for the probabilities of exceeding a decreasing sequence of fractional tolerances.
Pass also to constant signs among the finitely many choices if needed.
The subsequence criterion gives the assertion.

The proof combines the [positive probability comparison for a strict numerator](Yin_C_F0633_v1.md#statement) with the polynomial tests on an entire flag.
An event of fixed positive probability permits testing extra leaf rows at the alternative.
This avoids any first directions on the original solution columns.
The proof gives no almost sure assertion from the two phase hypotheses alone.

<a id="argument"></a>
<a id="initial"></a>
## The initial inverse and the test to be proved

Let \(H\) be the pencil in three groups, of order \(d=m+3q\) for denominator order \(q\), with diagonal \(Q^*,M_z,Q^*\).
Use [the smaller initial choice](Yin_C_F0659_v1.md#slots)
\[
                     X=I^*J^*G J I,\qquad \Delta=\det G^{-1}.
\]
Thus \(G\) is the inverse with the rank-\(k\) independent Gaussian border, \(k=\dim\ker Q\), in the indicated triangular channel coordinates.
Use [the ordinary common units](Yin_C_F0628_v1.md#units) or [the simultaneous signed changes](Yin_C_F0653_v1.md#signed), respectively.
The map \(J\) inserts the nonconstant positions in the changed middle group and \(I\) inserts the sites in \(O_1=O\setminus A_{\rm res}\) in every such channel.
Use common Gaussian prefixes when the width \(k\) varies.
The initial rank and eventual transversality, the equations with raw sitewise sources, and the final compression in [the three-group calculation](Yin_C_F0655_v1.md#unprojected) and [the complementary rank argument](Yin_C_F0647_v1.md#probes) require no matching assumption.
In particular \(\dim\ker X=o(n)\) at regular nonsingular levels almost surely.
At the final common compression omit the original exceptional spaces, including the individual site images of both kernel spaces and their conjugates.
There the initial inverse has the required pairing with the original completed inverse.
Use all the original regular sheets, removing the fixed level exclusions.
A list with no nonconstant type needs no insertions by the common comparison.

Put \(g=n/(\log n)^6\).
In the first option use [the polynomial tests (35)](Yin_C_F0648_v1.md#polynomials), with \(X\) in place of the oblique inverse.
In the second use [the tests with shared probe variables](Yin_C_F0655_v1.md#polynomials) at this same initial choice.
We prove the following implication for each fixed finite list of the relevant polynomials, with the coefficient conventions there.
Use the unit probe balls for the norm \(\|p\|_X\).
Let \(V\) act by one common rank-one insertion on a nonconstant type in the first option, with the same map on each copy.
Use the [paired insertions](Yin_C_F0654_v1.md#statement) in the second.
Use norm at most one for each of the two vector arguments and require one specified argument in the final physical complement, in the order of the respective tests.
On every bounded disk there are level-independent further exclusions of dimension \(o(n)\) in probability for which, off area tending to zero in probability,
\[
   \sup_{\text{probes},\,V}
       \left|\left.\frac{d}{d\lambda}
                  p(X+\lambda X V X)\right|_{\lambda=0}\right|
                         \le e^{310g}\|p\|_X .                        \tag{2}
\]
Here \(p\) denotes the evaluation on its prescribed list of physical pairings.
We take the final common intersection over the required orientations and types, using real site projections for the signed option.
All estimates with probability refer to the product with the auxiliary probes, leaving the coupling across sizes arbitrary.

<a id="axes"></a>
## Prescribing just the second directions

Fix a nonconstant type \(a\), or a signed orbit with \(c=\bar a\), and one marked letter active on it.
Write \(A\) for its full coefficient in \(H\).
Fix a nonzero entry on the indicated diagonal type.
In the separated case use the corresponding input inclusion \(C_a\) and output extraction \(D_a\) repeated on its copies.
Use the exact maps in [the site observations (9)](Yin_C_F0647_v1.md#pivots).
In the signed case use the maps in [the two linked observations (8)](Yin_C_F0655_v1.md#second), writing \(\sigma\) for the sign of the marked letter and \(\tau\) for the type sign there.

Take \(h_2\) distinct primary sites, with \(h_2\) a fixed sufficiently large count specified below.
Use a disjoint list of axes of the chosen color at each site.
On that list at \(h\) write the increment as \(I_h\alpha(y)+\beta(y)\pi_h\), with the full physical inclusion and extraction.
Each axis uses a signed sum of changes on a bounded number of distinct available leaves with nonempty, disjoint supports within its list.
The two matrices have blocks \(d_l A,\bar d_l A\) from a change of weight \(d_l\) from \(h\) to \(l\).
Extend complex linearly without conjugating the axis parameters.
Write \(s\) for a base member and \(t'\) for the alternative obtained by an exchange at secondary center \(i\), with equal border width.
Use disjoint primary and secondary cuts.
Write
\[
   G_{t'}^{-1}-G_s^{-1}=I_i u+v_0\pi_i,\qquad
          u=\sum_l d_{il} A\pi_l,\qquad
          v_0=\sum_l\bar d_{il} I_l A                               \tag{3}
\]
using the two actual edge increments from \(s\) to \(t'\).
For the direction at \(h\), in both cases require
\[
                  \alpha(y)G_{t'} v_0=0,\qquad
                         u G_{t'}\beta(y)=0 .                         \tag{4}
\]
Use the following two site prescriptions at \(t'\).

* In the separated case require
\[
             \alpha(y)G_{t'} I_i=A C_a D_a,\qquad
                        \pi_i G_{t'}\beta(y)=0 .                       \tag{5}
\]
* In the signed case prescribe the pair \(K_+=C_{c,j}D_{c,i_0},\ K_-=\tau C_{a,j}D_{a,i_0}\) on the identity drives in [the combined construction (S4)](Yin_C_F0653_v1.md#signed).
  Here the chosen entry is \((j,i_0)\) of the marked coefficient of \(a\), and the coordinate maps use the corresponding partner indices as in the linked observations (8).
  Thus require
\[
             \alpha(y)G_{t'} I_i=\sigma A K_-^{\mathsf T},\qquad
                        \pi_i G_{t'}\beta(y)=K_+ A .                  \tag{6}
\]
  Indeed the two identity drives use the same scalar weights \(\bar d_l\), and \(d_l=\sigma\bar d_l\).
  The pure paired maps apply also for a fixed point and for a missing group.

Allow any bounded number of common homogeneous scalar linear equations per list, the same at all secondary centers for that member and level, and boundedly many deletions of axes even depending on the exchange.
Take enough axes per list after prescribing these two bounds.
For the estimates below these counts are fixed before the choice of probability tolerances.

<a id="exchange"></a>
### The estimate on reverse exchanges

In this paragraph use the actual member \(t'\), before imposing any exterior event.
In the secondary cut take the [reverse exchange distribution](Yin_C_F0630_v1.md#exchange) removing one uniform present mark and inserting one uniform neighbor among the positions free after removal.
Use rows with at least \(n/20\) eligible neighbors and degree between \(b_n/50\) and \(2b_n\), where \(b_n/n\) is the mark probability with \(b_n\to\infty\) sufficiently slowly and \(b_n\le\log n\).
At a fixed level the average, with weight \(1/n\) on each such center, of the fraction of these exchanges failing (4) and (5) or (4) and (6) at cost \(e^{g/100}\) goes to zero on the simultaneous tests.
This assertion is uniform on the regular compact set at levels of invertibility, in the primary lists and common equations, with failures allowed to vary with them.
One may take the union of the failures for all \(h_2\) lists.
A deletion can be chosen separately for each proposed exchange when determining failure.
We justify the assertion with the available power of the estimates.

For (5), use [the two-orientation prescription (8)](Yin_C_F0647_v1.md#prescription) on just the ideals generated by nonconstant selectors active on the mark.
It uses the coefficient \(A\) in the drive.
One can also take identity drives and impose the maps before multiplying by \(A\), as in [the restricted-ideal calculation](Yin_C_F0643_v1.md#fewer).
In particular \(C_aD_a\) is an available output-to-input map by [the pure common units](Yin_C_F0647_v1.md#support).
This use of the units and the prescription precedes the full matching identity there.
For the identity drives the physical system is \(H\) even if the mark occurs in \(Q\).
In the two-list proof the only tested simple quotients on the restricted side are among the designated nonconstant ones, so an opposite simple with a signed equivalence is nonconstant as well.
This is also [the second prescription under the diagonal rank test](Yin_C_F0660_v1.md#directions), where only the first matching uses that rank test.
For (6) use [the single-list prescription on the combined signed tuple](Yin_C_F0655_v1.md#actions), again just its identity drives.
All these uses require only the two transverse border lists in [the supplementary Gaussian ranges](Yin_C_F0631_v1.md#gaussian).
They use \(o(n)\) nullity of the unbordered systems by triangularity, including the cost of the signed diagonal exceptions.
There is no conditioning of the ordinary equations on singularity of \(Q\).

Add (4) by [the additional rows (20)](Yin_C_F0631_v1.md#changes) in the first case and [the one-list additional rows](Yin_C_F0626_v1.md#changes) on the combined tuple in the second.
Indeed (4) consists of fixed channel multiples of the responses at just the two changed leaves, with the two exposed weights.
There are at most \(2d^2\) additional scalar rows, and they are unchanged by varying only the target coordinates at the centers, in the respective complementary equations.
In both proofs the extra variables for their coefficients enter just once per center.
Use at least \(4d^2+2d^2\) axes beyond the common equations and deletions at a single site.
The same proofs give cost \(\exp(C(\log n)^3)\), including on the charts of the finite extension, and the same exponential probability estimates for each assignment fixed before the fresh rectangle.

For precision about data dependence, use [the averaged comparison for the joint test](Yin_C_F0633_v1.md#exchange).
If the average failure exceeds a fixed tolerance for a witness, sampling one exchange at each row independently given the data produces a fixed positive fraction of failing rows with probability bounded below.
The witness includes the common level and the simultaneous data and linear conditions.
Choose a sufficiently small fixed fraction \(\theta_0\) of these rows, and in the two-row addition avoid all their selected leaves in the fresh column set.
This is possible since the cuts are disjoint and there are at most \(2\theta_0 n\) such leaves.
The full records of the two edges per row can be exposed with the old data for this calculation.
Each nontrivial exchange has sampling weight at most \(C/(n b_n)\) times the indicator of its required present mark.
Equal-member exchanges have total row weight \(O(1/n)\).
The site assignments and the required mark probabilities thus multiply the per-assignment bound by at most
\[
           \left(n^2\,\frac{C}{n b_n}\,\frac{b_n}{n}\right)^{\lfloor\theta_0 n\rfloor}
\]
besides the exponential count for subsets.
This cost is absorbed by the [arbitrarily large fixed exponent in the interpolation argument](Yin_C_F0626_v1.md#rank) and [its two-list version](Yin_C_F0631_v1.md#rank).
Drop any conditions on the fresh marks when applying the conditional estimate.
The common input tests for those estimates hold eventually almost surely, and the whole remaining probability bound is summable.
Only the prescribed reverse distribution has been averaged.
In particular no union over all possible assignments based on the responses is used.

For each disk use its normalized area as parameter law.
Count an exchange as failed if the union of the failures over the \(h_2\) lists exceeds relative area \(\lambda_0\), for any fixed \(\lambda_0>0\).
The average tends to zero by the preceding bound and Markov's inequality, uniformly over disks.
The common equations may vary with the level but are chosen on that member before the secondary center.
Finitely many singular levels have zero area.
For the simultaneous tests and the integrations one may use the finite rank strata, the measurable choices in the Boolean estimate and the same ordinary Borel tests as in the averaged comparison.
The estimates apply in particular to primary lists obtained by selecting a fixed finite cube and then grouping its axes.
The number of possible lists of bounded support needed in the counting argument costs just \(n^{O(1)}\) for supports, with weights exposed on the selected edges or allowed as parameters there.

<a id="derivative"></a>
## Differentiating a polynomial of the whole list

Polarize the test as in [the polynomial transfer](Yin_C_F0648_v1.md#polarization) and [the paired polarization](Yin_C_F0655_v1.md#polynomials).
In either case take one multilinear part of degree \(s_0\ge1\) in the pairings, of degree one in each of \(2s_0\) independent probe groups.
A probe in the signed case may appear in either role across different monomials.
Keep all identifications in evaluating the polynomial.
Use independent Gaussian entries of variance \(1/n\) on the full sites before restricting.
Let \(\omega\) denote one tuple of these probes.
Write \(N_\nu=b_\nu G f_\nu\) for the full list of pairings used, with each \(b_\nu\) a row and \(f_\nu\) a column, including their copy placements and the stated site and channel maps.
Write \(p_\nu\) for the partial derivative of the polynomial in these entries, evaluated on the base.
For the two site values use
\[
           x_{\nu,l}=\pi_l G_s f_\nu,\qquad
                   y_{\nu,l}=b_\nu G_s I_l .
\]
All level expressions in the proof use the field on the regular chart, without conjugating the level.

On the simultaneous primary cube let \(F\) be the ratio of the varying determinant to the base determinant and \(N'\) the list with the varying inverse.
Use bounds \(M_0,M_1\) on its Boolean corners for
\[
                      F^{s_0},\qquad F^{s_0}p(N') .                  \tag{7}
\]
These are polynomials by the adjugate formula.
Use just the [first derivative comparison](Yin_C_F0624_v1.md#derivative) on the axes at \(h\) with all other sites kept fixed.
Here are the changes for (7).
Use the small matrices in that calculation for all the \(b_\nu,f_\nu\).
Each determinant ratio and normalized cofactor in (7) is a polynomial in these matrices of degree at most \(2d+1\).
Thus the two polynomial degrees are bounded by \(s_0(2d+1)\), independent of the number of axes.
Write each matrix at \(s\) as its value for \(t'\) plus the factored difference from (3).
Take the square-free quadratic and linear parts for \(t'\).
Kill its linear coefficients and the diagonal reduction terms by separate homogeneous equations, including
\[
                  \alpha(y)G_{t'} f_\nu=b_\nu G_{t'}\beta(y)=0
                                      \quad\text{for all }\nu .
\]
The remaining difference is an ordinary polynomial in boundedly many linear forms by its rank-\(2d\) factorization.
Use [the Boolean derivative estimate](Yin_C_F0570_v1.md#statement) for the whole list, with weighted degree bound \(2s_0(2d+1)\).
Its excluded linear forms depend only on the square-free quadratics for \(t'\).
Thus all common equations have been chosen independently of the secondary center and weights, and the number of additional axis deletions is bounded independently of the list width.
The differentiated entries on the retained directions agree with the true derivatives.
This fixes the counts needed before choosing the primary width.
With \(F(0)=1\) the product rule now gives
\[
        \left|\sum_\nu p_\nu b_\nu G_s
                   (I_h\alpha(y)+\beta(y)\pi_h) G_s f_\nu\right|
             \le C\|y\|\big(M_1+|p(N)|M_0\big).                       \tag{8}
\]
There are no other primary directions in this calculation.

Use both orders of the resolvent identity on the same pair.
Since (4) holds, for every \(\nu\),
\[
 \alpha(y)G_s f_\nu=\alpha(y)G_{t'} I_i u G_s f_\nu,\qquad
 b_\nu G_s\beta(y)=b_\nu G_s v_0\pi_i G_{t'}\beta(y).
\]
In the first option (5) shows that the left side in (8) equals
\[
                 \left|\sum_l d_{il}Y_{h,l}\right|,\qquad
          Y_{h,l}=\sum_\nu p_\nu(y_{\nu,h} A C_a)\,D_a A x_{\nu,l}.    \tag{9}
\]
In the second, the same expression holds with
\[
   Y_{h,l}=\sum_\nu p_\nu
       \big(\sigma y_{\nu,h} A K_-^{\mathsf T} A x_{\nu,l}
                    +\sigma y_{\nu,l} A K_+ A x_{\nu,h}\big).          \tag{10}
\]
Indeed \(\bar d_{il}=\sigma d_{il}\) in the second term.
Equation (10) is exactly [the paired scalar observation (9)](Yin_C_F0655_v1.md#second), including the multiplier \(\tau\) on the contribution from \(K_-\).
All the summands in each observation use the same direction.
We have obtained [the observation from the determinant variation](Yin_C_F0648_v1.md#volume) and its polynomial version, or their paired counterpart, with no error term depending on a primary matching kernel.
The observations are functions of the base alone.
Their common denominator can be taken to be \(\Delta^{s_0+1}\) and their numerators have polynomial expression degree \(O(n)\).

<a id="selection"></a>
## A fixed list of primary sites and one exterior event

Use disks \(D\) of radius \(n^{-1/200}\) and bounded overlap on each compact chart region, with the larger disks \(8D\) inside the chart.
Take \(w=n^{1-1/1000}\).
Let \(\sigma_p\) be the maximum of a positive deterministic \(\tau_n\) and the moduli of all coefficients in the probe variables of the multilinear part.
Equivalently take its evaluations on coordinate vectors of the \(2s_0\) groups, and include \(\tau_n\).
Put
\[
       H_0=\log\sup_{8D}|\Delta|^{s_0},\qquad
       H_1=\log\sup_{8D}|\Delta|^{s_0}\sigma_p,\qquad t=H_1-H_0 .
\]
These are the two polynomial list heights of [the relative normalization](Yin_C_F0655_v1.md#selection).
The coefficient list and slots are fixed for the primary and secondary comparisons whenever \(k\) is the same.
For this purpose the site mask and available set are fixed by the exterior data in the cuts below.

At any specified \(z_*\in D\) use the following tests.
Allow height deficits at most \(w\).
In the first option use the concatenated left rows \((y_{\nu,h} A C_a)_\nu\), with augmented coordinate rows (28) of the determinant variation for each left probe on its own copy.
In the second option take the row \(P_h\) in the paired observation with the projected coordinate rows (10) there.
Use \(h_2\) equal to the full width of this row, padded to at least one.
Only these rows at the second sites are needed, without the first stacks used for matching.
Require the relative visibility estimates [(10) for the concatenated rows](Yin_C_F0647_v1.md#pivots) or (11) in the paired observation, as appropriate.
Use the [minor deficit tests](Yin_C_F0647_v1.md#sampling) at \(z_*\), including generic ranks, on those augmented rows for the separated option.
For the signed option allow only a sufficiently small fixed fraction of deficient nonzero minors at each order on the site rows, as in the paired selection.
Use the full simultaneous tests for ordinary equations and Gaussian spans, dimensions, transversality, availability and polynomial probe norms in these proofs.
All are applied on the actual array before conditioning.
The integrated area of failed tests, summed on these disks, tends to zero in probability by [the local oscillation estimate](Yin_C_F0500_v1.md#oscillation), the integrated rate \(O(n^{1-1/400}/w)\) of the two deficit arguments and the simultaneous ordinary estimates.
This statement suffices for one probe tuple at a time with the same estimates for every tuple.

At each passing member, a fixed positive fraction of the ordered distinct \(h_2\)-tuples from a pool of at least \(n/5\) available primary centers give the required projected row representations off relative area \(O(w/g)\).
The sum of absolute coefficients can be bounded by \(e^{g/40}\).
For the separated case this follows directly by [the successive choices](Yin_C_F0647_v1.md#sampling) with the concatenation of the left rows alone.
At each step the visibility bound leaves a positive fraction of the whole pool at distance at least \(e^{-C(\log n)^3}\) in the isometry normalization.
Pad any shorter lists with distinct unused sites from the pool.
Use the maximal minor deficit of the augmented matrix at the full rank, since each such selected list spans its rows at the stated cost at the test point.
The nonzero minor estimates and submean argument give the representations for the augmented rows.
For the signed case apply the [primary selection by ordinary rows](Yin_C_F0643_v1.md#sites) to \(P_h^{\mathsf T}\), as in the paired observation.
Its volume selection also gives a fixed positive fraction of tuples except for the allowed deficient minors.
The representation on the passing fraction of sites followed by (11) gives the desired bound for the projected rows on every coordinate.
All these statements use the same choices of sites over the disk.

<a id="positive"></a>
### Positive mass for all the corners

Fix positive tolerances \(\epsilon,\delta<1/10\).
The disk goal is that the selected site representations above hold, with a choice of \(h_2\) sites fixed on \(D\), and that for each selected \(h\) one has
\[
           \operatorname{dist}\big((Y_{h,l})_{l\in J'},V'\big)
                                    \le e^{t+20g},
                 \qquad e^t\le e^{2g}\sigma_p .                       \tag{11}
\]
Use either (9) or (10).
Allow relative exceptional area \(\epsilon\).
Use the same [discrete menus of leaf sets and spaces](Yin_C_F0647_v1.md#secondary) as for the fixed observation.
Each \(J'\) has at least \(\eta n\) leaves in \(O_1\) and \(\dim V'\le n^{2/100}\).
Allow at most \(n^{3/100}\) pairs per test and disk, chosen for the whole disk, with one pair per site at each retained point.
These menus will only need one insertion leaf per exchange.
We show that for suitable fixed \(\eta>0\) the probability of disk failure with goodness at \(z_*\) is below \(\delta\) for large \(n\), uniformly in the disk and point.
Only \(\epsilon,\delta\) and the fixed data enter the choices.
We use the level exclusion conventions for (11) and throughout the comparison.
The goal with the finite menus, including the existence of the representations with the prescribed bounds, is measurable by rank strata and integration.

Suppose this probability is at least \(\delta\) on a sequence.
Use [the two cuts and exposure](Yin_C_F0633_v1.md#primary) for this marked color on available sites.
In particular the two cuts use disjoint pairs of nearly equal quarter intervals for centers and leaves.
After the prescribed exposure both products are independent and the available vertices and eligible pairs are fixed.
Use the [cut and degree estimates](Yin_C_F0441_v1.md#statement) so that both cuts have at least \(n/5\) centers of the required degrees and eligibility.
Before taking a section impose also the simultaneous reverse bounds above at the chosen area tolerance and the simultaneous marked test used below.
They cost \(o(1)\) in probability for every fixed choice of their parameters.
Those parameters can be chosen from the lower bounds computed with initial probability \(\delta/2\), independently of the size.
In particular the ordinary site tolerances for the primary selection are fixed before taking the reverse tolerances.
None of these requirements is a conditional estimate on the section.

Choose one residue of \(k\) modulo an integer greater than \(2q(h_2+1)\) at a bounded cost.
By [the dimension argument](Yin_C_F0630_v1.md#dimensions), any two members with this residue differing at most on those \(h_2+1\) stars then have equal \(k\).
One exposure leaves an event on the two cuts with probability bounded below by a fixed positive number.
Each member has at least \(c n^{h_2}\) successful ordered primary site choices on its eligible rows of the required degrees.
Averaging these counts fixes one ordered tuple, still with a constant positive probability of success.
The event now requires success of that tuple on the actual member.

Use [the positive probability primary cube](Yin_C_F0630_v1.md#grids) at each of these fixed rows.
Explicitly, on a specified row with the required degrees, fix the degree and order the marked neighbors randomly.
Keep the first \(b'\) marked positions variable, where \(b'\) is any sufficiently large fixed count independent of \(n\).
Condition by averaging on the degree and the remaining positions before imposing the event.
One choice leaves constant positive probability on an injection of \(b'\) symbols into an alphabet of at least \(n/20-2b_n\) and the remaining independent rows.
Here one can restrict to the required degrees since the event already requires them.
Replacing the injection by independent uniform symbols costs \(o(1)\).
The box inequality, followed by Jensen over the remaining rows, gives a pair of words such that all corners have the required success with constant positive probability on those remaining rows.
All \(2b'\) symbols can be taken distinct since collisions cost \(o(1)\).
Iterate this argument a fixed \(h_2\) times on the intersection of the preceding corner events.
Thus all primary rows and disjoint exchanges per row have been fixed, with a constant positive common exterior probability.

At \(z_*\) use [the simultaneous maximum grouping](Yin_C_F0624_v1.md#selection) for the two polynomial lists defining \(H_0,H_1\).
Their primary degrees are bounded by \(2dh_2 s_0\) by the rank bound on the changed stars.
For the second height all coordinate choices and the floor term use the same coefficient list across the cube.
Use the proof of that grouping with this degree and all sites together, partitioning into equal groups within each site.
Start with \(b'=bL\) per site for the required \(b\) axes and \(L\) sufficiently large.
The Fourier dimension bound on the supremum is polynomial in \(L\), the box power is fixed, and the coincidence loss is at most \(bh_2\,2^{-L}\).
Thus one common choice keeps the maximum for the second list within a fixed factor on all the new corners, and one can maximize the first on the new cube.
By a finite pigeonhole and a further section outside the secondary cut, fix these choices, including the new primary base, with probability \(p_0>0\) bounded below on the secondary product.
This lower bound depends on the initial tolerance and the fixed counts, and can be fixed before the reverse exchange tolerances.

At every retained member the two heights on any of its grouped corners are at most the corresponding base heights plus \(O(w)\).
Submean at the base for a maximizing entry from each list gives, off relative area \(O(w/g)\), both lower bounds within \(g\) of those heights on the base.
It follows that in (7) we can take \(M_0=e^{2g}\), \(M_1=e^{t+2g}\) and \(e^t\le e^{2g}\sigma_p\), since the coefficient list evaluation on probes of polynomial norm costs at most a polynomial in \(n\).
In particular \(M_1+|p(N)|M_0\le e^{t+5g}\).
All corner estimates follow from the same **base** lower bound.
The projected row representations apply off a further relative area \(O(w/g)\).

<a id="leaves"></a>
### A common member for the observations

Use [the positive return estimate (2)–(3)](Yin_C_F0630_v1.md#returns) on this secondary product, taking all eligible centers of the required degrees positive and constant further labels and scores.
There are at least \(n/6\) positive centers per retained member.
Fix the average reverse tolerance below \(p_0/(8\cdot36)\) and \(0<\lambda_0<\epsilon/8\).
These choices are compatible with the earlier estimates since the axes, the selection fraction and the lower bound \(p_0\) were computed independently of them.
The positive return estimate applies because (4) and the site prescriptions were tested in the reverse direction at \(t'\), simultaneously for all the primary lists selected here, with exactly those primary changes fixed throughout the exterior event.
They meet the common equations from the small matrices on that member, and every deletion required by the base.
Hence there is one member \(s\) and a single pool \(U\) of \(O(\log n)\) leaves such that at least \(c' n b_n\) distinct marked pairs \(i,l\) at \(s\) have a fixed exchange with \(l'\in U\) to \(t'\) in the event.
Here \(c'>0\) can be fixed from \(p_0\).
The reverse test passes simultaneously for the \(h_2\) sites off relative area \(\lambda_0\) per exchange.
The equal residue gives equal \(k\) by the dimension argument, so the common slots and the actual inverse differences (3) used in the derivatives are valid.

For each exchange (8) gives the bound \(e^{t+6g}\) in (9) or (10).
Divide by the nonzero changed weight at \(l\), of modulus at least \(1/(3n)\), obtaining
\[
                        |Y_{h,l}-c_{ill'}Y_{h,l'}|\le e^{t+9g}.
\]
The coefficient \(c_{ill'}\) is minus the ratio of the two increments, one removed and one inserted.
All possible such ratios for any \(l'\) are prescribed from the candidate differences before the marks.
On the common height and site representation tests, outside additional relative area at most \(2\lambda_0\), at least half the pairs pass simultaneously for all sites by Markov's inequality.

Use [the prescribed-coordinate implication](Yin_C_F0635_v1.md#statement) with dimension one, every kernel the whole line, one kept candidate per pair and mark fraction \(c'/2\).
Use \(1/100\) for the two small exponents, real parameter \(-t-9g\), and logarithm exponent six.
The test for rows with first coefficient one is automatic.
The degree and common denominator were checked after (10).
The marked implication was included before the first section, using the product of independent marks with the candidate ratios fixed and the indicated cuts.
The conclusion supplies (11) per site off a further vanishing relative area, with the same discrete pair construction by [grouping the observations](Yin_C_F0635_v1.md#fixed).
In particular the prediction space uses only the candidate vectors, a grouping of the leaves and the pool indices.
The number of possible individual pairs is bounded by \(\exp(C n\log n)\) with the candidates fixed, independently of the probe values.
Take the union of the lists and the intersection of the retained points over the fixed number of sites.
This proves the disk goal on the base, contradicting the choice of event.
Thus the asserted probability bound holds for every fixed \(\epsilon,\delta\), with a corresponding fixed \(\eta\).

<a id="transfer"></a>
## Using a fraction of the Gaussian tuples

The probability bound just proved need not permit a union over the growing number of tuples.
We give details of the order of quantifiers for (2).
Use \(k_n=\lceil(\log n)^{22}\rceil\) independent Gaussian tuples and the singular index \(l_n=\lceil(\log n)^9\rceil\) of the polynomial argument.
For each tuple and disk, require the disk goal including its site choices and the representations.
Its probability of failure on the disk is at most \(\delta\) plus the normalized area integral of the probability of failing goodness at \(z_*\).
This follows by integrating the estimate with goodness, since the goal itself is independent of \(z_*\).
Give a failed disk for that tuple its whole area as a loss.
For a passing disk charge the allowed relative area \(\epsilon\), choosing a successful list and its passing points measurably.
Sum and average over tuples.
On the fixed compact region the expected average area lost is at most
\[
                        C(\epsilon+\delta)+o(1).
\]
Indeed the total area of the covering disks is bounded, all the individual deficit tests have the indicated integrated estimates, and the simultaneous remaining input tests have failure probability \(o(1)\).
Use the same argument for the fixed finite list of multilinear parts and the required types.
Except on an area at most twice the average loss, at least half the tuples give the stated observations at each point.
For instance one can assign a point to its first covering disk before this estimate.
For any prescribed positive area and probability tolerances, choose \(\epsilon,\delta\) sufficiently small and use Markov's inequality.
Only after this choice fix the leaf fraction \(\eta\) and the associated constants for ordinary recovery.
The recovery estimates are imposed afterward on the original samples.
They need no conditional probability bound on the selected event.

We verify that the remaining estimates apply with this ordering.
Each site in (11) gives the scalar combination in [the uniform coefficient argument](Yin_C_F0648_v1.md#weights), with the coefficients \(p_\nu\) from the multilinear part and with \(P_X=P_Y=I\) there.
For (10) use [the uniform signed operators](Yin_C_F0655_v1.md#transfer) with the same raw convention.
In both cases normalize by \(\sigma_p\).
Equation (11) bounds the projected observation by \(e^{22g}\) after this normalization.
The uniform rational filter applies before choosing any successful subset, since even for all the individual pairs its exponent of order \(l_n g\) absorbs \(O(n\log n)\) and the number of tuples.
Its operator family uses only a fixed number of free scalar weights.
For the [ordinary forcing argument](Yin_C_F0647_v1.md#forcing) use only the sitewise masked sources and the common omissions and transverse columns.
The stable input and output multipliers for the observed scalar row recover that row and the output coordinates on the last quotient.
In the first option these are the multipliers in the proof of (10) of the site observations, in the second those of [the combined multiplier calculation](Yin_C_F0653_v1.md#recovery).
In particular this step has no need of an identity on the full marked coefficient.
The operators for arbitrary weights are the same ones as for the matched observations.
The sparse input bound \(e^{42g}\) and the common and individual recovery spaces therefore use the same estimates.
The tested probe columns are absent from those spaces.

By the representations at the \(h_2\) sites the estimates on a successful tuple give the corresponding coordinate estimate simultaneously for every physical coordinate.
In (9) this replaces the left row by the concatenated coordinate row, and in (10) the replacement is exactly by the signed pair of coordinate rows.
The coefficients summing these estimates cost at most \(e^{g/40}\).
Take the further exclusions contributed by all successful individual pairs on the disks for all the tuples.
Each pair had its own space determined without these probes.
The choice of which spaces to include may depend on them.
By [the many-probe dimension count](Yin_C_F0647_v1.md#assembly) and its paired version, the additional dimension beyond the common arbitrarily small fraction is bounded by \(O(k_n n^{16/100})=o(n)\), using at most \(n^{3/100}\) pairs per test and disk and the bounded number of types and parts.

Apply [the two coefficient recoveries](Yin_C_F0648_v1.md#interpolation) or [the version with shared variables](Yin_C_F0655_v1.md#interpolation).
Both estimates work on every successful subset of size at least \(k_n/2\), simultaneously, at a retained point.
Their remaining probabilistic exceptions have vanishing area in probability by their original bounds.
The weight for an occurrence of a probe misses the group restored by its leaf column, as in those proofs.
Consequently these are the same multilinear coefficient bounds for the derivative of the whole polynomial, even when the group also occurs in the opposite role in other terms.
No transfer of a bound on an individual summand is needed.
The resulting exponents \(200g\) and \(300g\) have slack for fixed factors in (2), after summing and undoing polarization.
Use [endpoint reversal](Yin_C_F0648_v1.md#dual) in the first case and the partner exchange in the second.
The threshold can be removed including at zero polynomial norm by the finite-menu argument after (35) of the polynomial tests.
Indeed at fixed tolerances the lists of all possible enlarged spaces are finite and can be fixed independently of the threshold, using the basis choices for the full menus before the tests.
The probability estimate with the floor is uniform in its deterministic positive value.
Take the floor so small that the expected area of the exceptional small nonzero values in that argument tends to zero.
This proves (2) for arbitrary fixed area, probability and dimension allowances.
Using a deterministic sequence of stages tending to zero gives the stated convergence in probability.

<a id="limit"></a>
## Passing to the determinant

Use just the fixed polynomial lists of [the higher derivative argument](Yin_C_F0650_v1.md#trace) or [the paired determinant test](Yin_C_F0654_v1.md#determinants).
The proof uses only a bound \(e^{O(g)}\) in (2) at the initial \(X\).
The prescribed hypotheses on the final complements and nonvanishing hold as in the smaller initial choice.
Take the sum of the final excluded spaces with those of [the fixed cutoff](Yin_C_F0639_v1.md#statement) or [the two signed cutoffs](Yin_C_F0653_v1.md#cutoffs), using a common further compression.
In the signed option ensure even remaining site dimension by one further real exclusion if necessary.

More explicitly, from any deterministic subsequence take a further deterministic one along which the area and dimension losses for these lists tend to zero almost surely.
Take the exhaustion over charts and disks by a diagonal choice with summable probabilities of exceeding the successive tolerances.
All almost sure background estimates hold along the same subsequence.
The common determinant bound at the fixed rank then has log size \(O(g)\) off vanishing area by [the array application](Yin_C_F0650_v1.md#arrays) or [the signed comparison](Yin_C_F0651_v1.md#statement).
These comparisons and the common flag argument give the almost sure weak limit on that subsequence.
The actual measures depend only on the original array.
This proves (1) by the subsequence criterion, also on the original space.
Finally use [the centered kernel estimate](Yin_C_F0510_v1.md#centering) on the same further subsequences and the uniform disk bounds for every finite power.
The convergence of the moments of the centered disk errors and weak convergence of the mean probabilities follow by boundedness.

## Current assessment

[Selected decision](#decision-positive-reviewed)

## Assessment history

### Decision positive-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:34 |
| status | open |
| reason | At fixed positive probability a primary cube and reverse exchanges retain a common event of fixed mass. The resulting single derivative comparison for a full flag awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two phase regimes](#statement) | Arbitrary fixed affine flags without action or concentration hypotheses in the two regimes, in probability with weak means and centered potential moments. |
| argument | [Rank and derivative criterion](#argument) | Whole proof including (2), recovery in probability and the subsequence argument. |
| support | [Only second directions](#axes) | Site conditions and leaf rows in the two cases. |
| support | [Uniform averaging](#exchange) | Reverse exchange tests at a member before imposing success. |
| support | [First variation](#derivative) | Single differentiation of both normalized polynomials giving (9) or (10). |
| support | [Site choices](#selection) | Two heights and a positive fraction of successful site lists. |
| support | [Cubes](#positive) | Intersection of the corner events without losing a power of the size. |
| support | [Scalar tests](#leaves) | The common member and dimension-one leaf recovery. |
| support | [Probe transfer](#transfer) | Integrated area on a fraction of tuples, filter and multilinear recovery. |
| support | [Conclusion](#limit) | Both determinant tests and subsequence extraction. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular samples in the two rational tiers. |
| dependency | [the joint flag, free and array hypotheses](Yin_C_F0628_v1.md#statement) | Array and free hypotheses, common flags and the final potential comparison. |
| dependency | [pairwise separation](Yin_C_F0647_v1.md#statement) | Pairwise condition only on nonconstant types. |
| dependency | [the exact off-diagonal signs](Yin_C_F0655_v1.md#statement) | Deterministic site changes, signs and negative diagonal exceptions. |
| dependency | [positive probability comparison for a strict numerator](Yin_C_F0633_v1.md#statement) | Scope of the earlier positive mass proof for one strict factor. |
| dependency | [the smaller initial choice](Yin_C_F0659_v1.md#slots) | Initial channels and omission of the auxiliary projection groups. |
| dependency | [the ordinary common units](Yin_C_F0628_v1.md#units) | Common bases for all multiplicities. |
| dependency | [the combined construction (S4)](Yin_C_F0653_v1.md#signed) | Paired coordinates and pure linked actions. |
| dependency | [the three-group calculation](Yin_C_F0655_v1.md#unprojected) | Smaller physical inverse and agreement on the final compression. |
| dependency | [the complementary rank argument](Yin_C_F0647_v1.md#probes) | Initial rank from the complementary minor argument. |
| dependency | [the polynomial tests (35)](Yin_C_F0648_v1.md#polynomials) | Polynomial tests, probe norms and threshold removal. |
| dependency | [the paired polarization](Yin_C_F0655_v1.md#polynomials) | Paired tests and polarization with identified arguments. |
| dependency | [paired insertions](Yin_C_F0654_v1.md#statement) | Directions prescribed for each pair and self-pair. |
| dependency | [(10) for the concatenated rows](Yin_C_F0647_v1.md#pivots) | Separate multiplicity observations and left row visibility. |
| dependency | [the paired scalar observation (9)](Yin_C_F0655_v1.md#second) | Linked actions, two scalar terms and the joint representation. |
| dependency | [reverse exchange distribution](Yin_C_F0630_v1.md#exchange) | Uniform rows, exchange distribution and average of failure indicators. |
| dependency | [the two-orientation prescription (8)](Yin_C_F0647_v1.md#prescription) | Independent orientations for the nonconstant targets. |
| dependency | [the restricted-ideal calculation](Yin_C_F0643_v1.md#fewer) | Prescribing just the subideals used on the active nonconstant classes. |
| dependency | [the pure common units](Yin_C_F0647_v1.md#support) | Coordinate products in the available target. |
| dependency | [the second prescription under the diagonal rank test](Yin_C_F0660_v1.md#directions) | Applicability of the second prescription without using the first matching. |
| dependency | [the single-list prescription on the combined signed tuple](Yin_C_F0655_v1.md#actions) | Combined signed identity drives, excluding the full-action requirement. |
| dependency | [the supplementary Gaussian ranges](Yin_C_F0631_v1.md#gaussian) | Permitted border lists and the ordinary equations. |
| dependency | [the additional rows (20)](Yin_C_F0631_v1.md#changes) | Imposing the two additional responses with a prescribed assignment. |
| dependency | [the one-list additional rows](Yin_C_F0626_v1.md#changes) | Extra conditions on the combined orientation. |
| dependency | [the averaged comparison for the joint test](Yin_C_F0633_v1.md#exchange) | Exchange weighting using the selected marks and the fresh rectangle. |
| dependency | [arbitrarily large fixed exponent in the interpolation argument](Yin_C_F0626_v1.md#rank) | Arbitrary fixed loss in the exponent against old-data choices. |
| dependency | [its two-list version](Yin_C_F0631_v1.md#rank) | Corresponding fresh interpolation count for two orientations. |
| dependency | [the polynomial transfer](Yin_C_F0648_v1.md#polarization) | Fixed probes, one power per independent polarized group. |
| dependency | [first derivative comparison](Yin_C_F0624_v1.md#derivative) | Small matrices for one primary list and the two orders of the resolvent identity. |
| dependency | [the Boolean derivative estimate](Yin_C_F0570_v1.md#statement) | Taking one derivative with all common forms chosen on the alternative. |
| dependency | [the observation from the determinant variation](Yin_C_F0648_v1.md#volume) | Left rows and the scalar leaf observation without the first directions. |
| dependency | [the relative normalization](Yin_C_F0655_v1.md#selection) | Coefficient heights and normalization of the signed test. |
| dependency | [the successive choices](Yin_C_F0647_v1.md#sampling) | Site choices with a uniform fraction and continuation of the row representations. |
| dependency | [the local oscillation estimate](Yin_C_F0500_v1.md#oscillation) | Area loss in the height and minor comparisons. |
| dependency | [primary selection by ordinary rows](Yin_C_F0643_v1.md#sites) | Positive fraction of successful lists before forming the signed row spans. |
| dependency | [discrete menus of leaf sets and spaces](Yin_C_F0647_v1.md#secondary) | Observation pairs and the number of possibilities for the coefficient estimates. |
| dependency | [the two cuts and exposure](Yin_C_F0633_v1.md#primary) | Independent marks on two disjoint cuts and their availability tests. |
| dependency | [cut and degree estimates](Yin_C_F0441_v1.md#statement) | Eligibility and marked incidences with the stated scalar weights. |
| dependency | [the dimension argument](Yin_C_F0630_v1.md#dimensions) | Finite residue comparison for the width of the Gaussian border. |
| dependency | [the positive probability primary cube](Yin_C_F0630_v1.md#grids) | Product selection with a fixed number of primary axes at positive mass. |
| dependency | [the simultaneous maximum grouping](Yin_C_F0624_v1.md#selection) | Grouping with simultaneous lower bounds for the coordinate list and maximum for the determinant. |
| dependency | [the positive return estimate (2)–(3)](Yin_C_F0630_v1.md#returns) | One member for a positive fraction of exchangeable marks. |
| dependency | [the prescribed-coordinate implication](Yin_C_F0635_v1.md#statement) | Scalar recovery with kernel the full line. |
| dependency | [grouping the observations](Yin_C_F0635_v1.md#fixed) | Construction of level-independent observation spaces. |
| dependency | [the uniform coefficient argument](Yin_C_F0648_v1.md#weights) | Uniform coefficient estimate at the successful observations. |
| dependency | [the uniform signed operators](Yin_C_F0655_v1.md#transfer) | Signed filter with variables in the two roles. |
| dependency | [ordinary forcing argument](Yin_C_F0647_v1.md#forcing) | Force and quotient estimates for the arbitrary weight family. |
| dependency | [the combined multiplier calculation](Yin_C_F0653_v1.md#recovery) | Common multiplier for a signed pair. |
| dependency | [the many-probe dimension count](Yin_C_F0647_v1.md#assembly) | Size of the further common projection and successful tuple transfer. |
| dependency | [the two coefficient recoveries](Yin_C_F0648_v1.md#interpolation) | Recovery of the multilinear coefficient estimates from the successful subsets. |
| dependency | [the version with shared variables](Yin_C_F0655_v1.md#interpolation) | Two-role version of coefficient recovery. |
| dependency | [endpoint reversal](Yin_C_F0648_v1.md#dual) | Endpoint exchange without any matching condition. |
| dependency | [the higher derivative argument](Yin_C_F0650_v1.md#trace) | Using (2) to control the common traces of every required order. |
| dependency | [the paired determinant test](Yin_C_F0654_v1.md#determinants) | Paired trace test with the same physical arguments and threshold loss. |
| dependency | [the fixed cutoff](Yin_C_F0639_v1.md#statement) | Reduction to fixed rank for unpaired actions. |
| dependency | [the two signed cutoffs](Yin_C_F0653_v1.md#cutoffs) | Logarithmic and fixed singular indices in the signed case. |
| dependency | [the array application](Yin_C_F0650_v1.md#arrays) | Applying the power trace bound on each further subsequence. |
| dependency | [the signed comparison](Yin_C_F0651_v1.md#statement) | Potential comparison respecting transposes and even orders. |
| dependency | [the centered kernel estimate](Yin_C_F0510_v1.md#centering) | Disk uniformity of centered potentials and passage to expectations. |

### Decision positive-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:46 |
| status | proved |
| reason | The independent review verifies the two sets of site and leaf prescriptions, the positive-mass selection, the shared coefficient recovery on a successful fraction of the probes and the subsequence argument for arbitrary fixed multiplicities. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two phase regimes](#statement) | Arbitrary fixed affine flags without action or concentration hypotheses in the two regimes, in probability with weak means and centered potential moments. |
| argument | [Rank and derivative criterion](#argument) | Whole proof including (2), recovery in probability and the subsequence argument. |
| support | [Only second directions](#axes) | Site conditions and leaf rows in the two cases. |
| support | [Uniform averaging](#exchange) | Reverse exchange tests at a member before imposing success. |
| support | [First variation](#derivative) | Single differentiation of both normalized polynomials giving (9) or (10). |
| support | [Site choices](#selection) | Two heights and a positive fraction of successful site lists. |
| support | [Cubes](#positive) | Intersection of the corner events without losing a power of the size. |
| support | [Scalar tests](#leaves) | The common member and dimension-one leaf recovery. |
| support | [Probe transfer](#transfer) | Integrated area on a fraction of tuples, filter and multilinear recovery. |
| support | [Conclusion](#limit) | Both determinant tests and subsequence extraction. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular samples in the two rational tiers. |
| dependency | [the joint flag, free and array hypotheses](Yin_C_F0628_v1.md#statement) | Array and free hypotheses, common flags and the final potential comparison. |
| dependency | [pairwise separation](Yin_C_F0647_v1.md#statement) | Pairwise condition only on nonconstant types. |
| dependency | [the exact off-diagonal signs](Yin_C_F0655_v1.md#statement) | Deterministic site changes, signs and negative diagonal exceptions. |
| dependency | [positive probability comparison for a strict numerator](Yin_C_F0633_v1.md#statement) | Scope of the earlier positive mass proof for one strict factor. |
| dependency | [the smaller initial choice](Yin_C_F0659_v1.md#slots) | Initial channels and omission of the auxiliary projection groups. |
| dependency | [the ordinary common units](Yin_C_F0628_v1.md#units) | Common bases for all multiplicities. |
| dependency | [the combined construction (S4)](Yin_C_F0653_v1.md#signed) | Paired coordinates and pure linked actions. |
| dependency | [the three-group calculation](Yin_C_F0655_v1.md#unprojected) | Smaller physical inverse and agreement on the final compression. |
| dependency | [the complementary rank argument](Yin_C_F0647_v1.md#probes) | Initial rank from the complementary minor argument. |
| dependency | [the polynomial tests (35)](Yin_C_F0648_v1.md#polynomials) | Polynomial tests, probe norms and threshold removal. |
| dependency | [the paired polarization](Yin_C_F0655_v1.md#polynomials) | Paired tests and polarization with identified arguments. |
| dependency | [paired insertions](Yin_C_F0654_v1.md#statement) | Directions prescribed for each pair and self-pair. |
| dependency | [(10) for the concatenated rows](Yin_C_F0647_v1.md#pivots) | Separate multiplicity observations and left row visibility. |
| dependency | [the paired scalar observation (9)](Yin_C_F0655_v1.md#second) | Linked actions, two scalar terms and the joint representation. |
| dependency | [reverse exchange distribution](Yin_C_F0630_v1.md#exchange) | Uniform rows, exchange distribution and average of failure indicators. |
| dependency | [the two-orientation prescription (8)](Yin_C_F0647_v1.md#prescription) | Independent orientations for the nonconstant targets. |
| dependency | [the restricted-ideal calculation](Yin_C_F0643_v1.md#fewer) | Prescribing just the subideals used on the active nonconstant classes. |
| dependency | [the pure common units](Yin_C_F0647_v1.md#support) | Coordinate products in the available target. |
| dependency | [the second prescription under the diagonal rank test](Yin_C_F0660_v1.md#directions) | Applicability of the second prescription without using the first matching. |
| dependency | [the single-list prescription on the combined signed tuple](Yin_C_F0655_v1.md#actions) | Combined signed identity drives, excluding the full-action requirement. |
| dependency | [the supplementary Gaussian ranges](Yin_C_F0631_v1.md#gaussian) | Permitted border lists and the ordinary equations. |
| dependency | [the additional rows (20)](Yin_C_F0631_v1.md#changes) | Imposing the two additional responses with a prescribed assignment. |
| dependency | [the one-list additional rows](Yin_C_F0626_v1.md#changes) | Extra conditions on the combined orientation. |
| dependency | [the averaged comparison for the joint test](Yin_C_F0633_v1.md#exchange) | Exchange weighting using the selected marks and the fresh rectangle. |
| dependency | [arbitrarily large fixed exponent in the interpolation argument](Yin_C_F0626_v1.md#rank) | Arbitrary fixed loss in the exponent against old-data choices. |
| dependency | [its two-list version](Yin_C_F0631_v1.md#rank) | Corresponding fresh interpolation count for two orientations. |
| dependency | [the polynomial transfer](Yin_C_F0648_v1.md#polarization) | Fixed probes, one power per independent polarized group. |
| dependency | [first derivative comparison](Yin_C_F0624_v1.md#derivative) | Small matrices for one primary list and the two orders of the resolvent identity. |
| dependency | [the Boolean derivative estimate](Yin_C_F0570_v1.md#statement) | Taking one derivative with all common forms chosen on the alternative. |
| dependency | [the observation from the determinant variation](Yin_C_F0648_v1.md#volume) | Left rows and the scalar leaf observation without the first directions. |
| dependency | [the relative normalization](Yin_C_F0655_v1.md#selection) | Coefficient heights and normalization of the signed test. |
| dependency | [the successive choices](Yin_C_F0647_v1.md#sampling) | Site choices with a uniform fraction and continuation of the row representations. |
| dependency | [the local oscillation estimate](Yin_C_F0500_v1.md#oscillation) | Area loss in the height and minor comparisons. |
| dependency | [primary selection by ordinary rows](Yin_C_F0643_v1.md#sites) | Positive fraction of successful lists before forming the signed row spans. |
| dependency | [discrete menus of leaf sets and spaces](Yin_C_F0647_v1.md#secondary) | Observation pairs and the number of possibilities for the coefficient estimates. |
| dependency | [the two cuts and exposure](Yin_C_F0633_v1.md#primary) | Independent marks on two disjoint cuts and their availability tests. |
| dependency | [cut and degree estimates](Yin_C_F0441_v1.md#statement) | Eligibility and marked incidences with the stated scalar weights. |
| dependency | [the dimension argument](Yin_C_F0630_v1.md#dimensions) | Finite residue comparison for the width of the Gaussian border. |
| dependency | [the positive probability primary cube](Yin_C_F0630_v1.md#grids) | Product selection with a fixed number of primary axes at positive mass. |
| dependency | [the simultaneous maximum grouping](Yin_C_F0624_v1.md#selection) | Grouping with simultaneous lower bounds for the coordinate list and maximum for the determinant. |
| dependency | [the positive return estimate (2)–(3)](Yin_C_F0630_v1.md#returns) | One member for a positive fraction of exchangeable marks. |
| dependency | [the prescribed-coordinate implication](Yin_C_F0635_v1.md#statement) | Scalar recovery with kernel the full line. |
| dependency | [grouping the observations](Yin_C_F0635_v1.md#fixed) | Construction of level-independent observation spaces. |
| dependency | [the uniform coefficient argument](Yin_C_F0648_v1.md#weights) | Uniform coefficient estimate at the successful observations. |
| dependency | [the uniform signed operators](Yin_C_F0655_v1.md#transfer) | Signed filter with variables in the two roles. |
| dependency | [ordinary forcing argument](Yin_C_F0647_v1.md#forcing) | Force and quotient estimates for the arbitrary weight family. |
| dependency | [the combined multiplier calculation](Yin_C_F0653_v1.md#recovery) | Common multiplier for a signed pair. |
| dependency | [the many-probe dimension count](Yin_C_F0647_v1.md#assembly) | Size of the further common projection and successful tuple transfer. |
| dependency | [the two coefficient recoveries](Yin_C_F0648_v1.md#interpolation) | Recovery of the multilinear coefficient estimates from the successful subsets. |
| dependency | [the version with shared variables](Yin_C_F0655_v1.md#interpolation) | Two-role version of coefficient recovery. |
| dependency | [endpoint reversal](Yin_C_F0648_v1.md#dual) | Endpoint exchange without any matching condition. |
| dependency | [the higher derivative argument](Yin_C_F0650_v1.md#trace) | Using (2) to control the common traces of every required order. |
| dependency | [the paired determinant test](Yin_C_F0654_v1.md#determinants) | Paired trace test with the same physical arguments and threshold loss. |
| dependency | [the fixed cutoff](Yin_C_F0639_v1.md#statement) | Reduction to fixed rank for unpaired actions. |
| dependency | [the two signed cutoffs](Yin_C_F0653_v1.md#cutoffs) | Logarithmic and fixed singular indices in the signed case. |
| dependency | [the array application](Yin_C_F0650_v1.md#arrays) | Applying the power trace bound on each further subsequence. |
| dependency | [the signed comparison](Yin_C_F0651_v1.md#statement) | Potential comparison respecting transposes and even orders. |
| dependency | [the centered kernel estimate](Yin_C_F0510_v1.md#centering) | Disk uniformity of centered potentials and passage to expectations. |
| review | [Independent review](../audits/reviews/Yin_R_F0668_v1.md#finding) | Independent review of convergence in probability on singular samples with arbitrary triangular extensions in two phase regimes. |
