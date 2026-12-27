---
author: Yin
---

# Convergence in probability on every size for a strict numerator and noisy denominator factors

<a id="statement"></a>
## No condition on the entry phases or on the probability of singularity

In [the Moore–Penrose question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider fixed affine pencils in selfadjoint letters,
\[
 M_z=\begin{pmatrix}D_{\rm out}-z&C\\ B&Q\end{pmatrix},\qquad
 R_n=D_{\rm out}(W)-C(W) Q(W)^\dagger B(W),\qquad
 R_\infty=D_{\rm out}(s)-C(s) Q(s)^{-1} B(s) .
\]
Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off) and (D-trunc).
Thus the strict upper entries in each letter are centered with second absolute moment \(1/n\), with arbitrary pseudovariances.
Use any coupling across sizes and allow deterministic subsequences.
Let \(s\) be a free standard semicircular family in a finite von Neumann algebra with faithful normal trace.
Assume

* \(Q(s)\) is injective, and every strict diagonal factor of \(Q\) has at least one nonzero noise coefficient,
* \(M_z\) is [strictly expanding](Yin_C_F0424_v1.md#statement) off finitely many levels.

Use the affiliated inverse, normalized output trace and algebraic multiplicities, assigning mass \(1/(mn)\) to each finite eigenvalue for output order \(m\).
Then
\[
                         \mu_{R_n}\ \Longrightarrow\
                           \mu^{\rm Br}_{R_\infty}
                                   \quad\text{in probability}.        \tag{1}
\]
The mean measures converge weakly.
Logarithmic potentials centered by their respective unit disk means converge in probability in \(L^v_{\rm loc}\) for all finite \(v\ge1\).
Every positive finite moment of each centered disk norm error tends to zero.
There is no hypothesis on the rate or positivity of a transpose defect, even on a subsequence on which the strict upper entries are all discrete.
The conclusion includes the finite samples where \(Q(W)\) is singular, without conditioning on a rank event.

<a id="argument"></a>
<a id="setup"></a>
## Choosing the same coordinates on the two cuts

The [constant-type argument](Yin_C_F0621_v1.md#constant) suffices when \(M_z\) is equivalent to a constant tuple.
A tuple without active noises is of that kind.
In the remaining proof drop all letters absent from the realization.
From any deterministic subsequence take a further one on which the finitely many [phase distances for compatible signs](Yin_C_F0561_v1.md#statement) have limits.
If every such limit is positive, including the case of no compatible signs, use [the separated comparison](Yin_C_F0633_v1.md#statement).
It remains to consider a vanishing distance for one fixed signing, with sign \(\tau\) on the transposed middle form and signs \(\sigma_j\) on the noises.

Use [the nearly signed preparation and prescription](Yin_C_F0683_v1.md#statement).
It provides the two deterministic gauges, the marked active letter \(*\), the middle form \(K_j\), its output change by \(G^{-1}\), the further triangular changes, the fit \(\zeta\in[0,1]\) independent of level and the first and second ordinary sets.
Here \(G\) denotes the channel fit.
The gauges preserve (1) by simultaneous unitary conjugation including the Moore–Penrose inverse.
Write \(W\) for the resulting letters.
All channel changes use only fixed specifications and diagonal data.
Their degrees over the level field are bounded independently of size.
The [shifted selector](Yin_C_F0683_v1.md#units) is exactly the bounded word selector required in [the reduction to measured rows](Yin_C_F0682_v1.md#statement).
The extra polynomial factor in its construction leaves that property intact.
All estimates use regular compact sets and the fixed finite exclusions for the tests being used.

For the comparison take \(O=T^c\) and \(A_{\rm res}\) from the **second** ordinary preparation and put \(O_1=O\setminus A_{\rm res}\).
Use its [enlarged output space](Yin_C_F0683_v1.md#sites), including conjugates and the border columns in both orientations.
Take the schedule slowly enough for [the simultaneous site and operator estimates](Yin_C_F0684_v1.md#statement) on this same set, including \(m_n\gg(\log n)^{10}\) in those estimates.
Indeed for each fixed ordinary stage \(m_n\) is a positive fraction of \(n\), and the all-site estimates use only the independent specifications, omitted columns and endpoint tests of that preparation.
The masked Gaussian probes used below can be added in (3) there without changing these sites and are absent in (4) there.
For the prescription itself retain the equations on the original larger ordinary set and use the available sites of the second preparation.
In particular no source for the prescription is moved by the final choice of the mask.
Discarding any remaining unavailable sites from the two cuts loses only \(o(n)\) rows or columns.
The marked estimates use the cut and degree requirements before taking sections.

Use the [initial inverse in three groups](Yin_C_F0664_v1.md#initial)
\[
      X=I^*J^*G_s JI,\qquad
      \Delta=\det G_s^{-1},\qquad k=\dim\ker Q(W).                     \tag{2}
\]
Here \(s\) in a subscript denotes a sample member.
The inverse \(G_s\) has the rank-\(k\) Gaussian border of that construction with common Gaussian prefixes and the current channel coordinates.
The real coordinate map \(J\) inserts the whole middle group, and \(I\) inserts \(O_1\) on each channel.
We distinguish \(G_s\) from \(G\).
By [the raw source equations](Yin_C_F0659_v1.md#slots), the two orientations on a middle source have the required physical equations.
Indeed before changing coordinates the border is eliminated on the raw middle source by Gaussian transversality, and the triangular changes preserve the corresponding calculation.
It also suffices to leave every border output in the allowed Gaussian spans.
On restricting to \(O\), the missing input columns contribute only omitted columns.
The right sides on \(O_1\) of the physical equations for the probes are the raw sitewise insertions.
For the second orientation the coefficients are the signed transposes evaluated at \(Z_j=\sigma_j W_j^{\mathsf T}\), so here they give the actual transpose even on the diagonals.

At the end we use a common real compression off the omitted and reserved sites, the individual site images of both kernel spaces and their conjugates, and further spaces specified below.
The [middle inverse identity](Yin_C_F0628_v1.md#middle) then identifies the compression of \(X\) with that of the changed completed inverse.
Indeed the last input group of the unbordered solution in the original coordinates lies in \(\ker(Q(W)^*)\).
Terms from that group in the middle input vanish on the retained rows.
Source terms added in the other outside equation do not affect solvability there because their site coordinates are perpendicular to the corresponding kernel images.
These arguments use only the triangular form, and are unchanged by the invertible fit on the middle output.
All fixed exclusions have dimension \(o(n)\) almost surely.
At every nonsingular level the standard rank comparison in [the array determinant test](Yin_C_F0667_v1.md#arrays) gives \(\dim\ker X=o(n)\) eventually.
In the present single-type case one can also use directly that the compression of an invertible matrix to a space of codimension \(o(n)\) has nullity \(o(n)\).

<a id="goal"></a>
## The finite derivative tests

Use [the list for the sum of constrained and weighted perturbations](Yin_C_F0667_v1.md#statement) for a single type of multiplicity one, with sign \(\tau\), weight \(\zeta\) and fixed rank as specified below.
For each of its fixed forms we will prove
\[
  \max_\xi |D p_X(\xi)[X V X]|
              \le e^{o(n)}\|p\|_X,\qquad
       V=u w^{\mathsf T}+\tau w u^{\mathsf T},\
            \zeta u w^{\mathsf T},\ \zeta w u^{\mathsf T}.              \tag{3}
\]
Here \(\|p\|_X\) uses the full initial unit balls and the indicated identifications of variables.
Use \(u,w\) in the initial unit ball of the middle channels on \(O_1\), requiring only \(w\) in the final retained space.
This covers either restricted endpoint for the joint term by swapping the two arguments.
The additional dimensions excluded in (3) are \(o(n)\) in probability and the area lost tends to zero in probability on each bounded region.
We prove the assertion with arbitrarily small fixed area and probability tolerances, then decrease them in stages.
The tests for the three insertions use the same \(X\).

Use [polarization with shared variables](Yin_C_F0655_v1.md#polynomials), taking a single multilinear part of positive degree \(s_0\) in the pairings, of degree one in each of \(2s_0\) independent probe groups.
Write \(\omega\) for the tuple of groups, with
\[
          N_\nu=g_\nu^{\mathsf T} X f_\nu,\qquad
          p_\nu=\frac{\partial p}{\partial N_\nu}.
\]
Index occurrences separately so that in the corresponding monomial \(p_\nu\) uses only groups different from those in \(g_\nu,f_\nu\).
A group can change roles between monomials.
For a sampled tuple take independent full complex circular Gaussian coordinates with variance \(1/n\), then restrict, using each independent list just once.
Write
\[
           x_\nu=G_s JI f_\nu,\qquad
           y_\nu=G_s^{\mathsf T} JI g_\nu ,
\]
using columns on both sides.
Subscripts on these columns at sites denote restriction.
Use \(A_*=\widetilde A^+_*,\ A_*'=\sigma_* A_*^{\mathsf T}\), the two current physical marked matrices.
Take \(j,i\) with \((K_*)_{ji}\ne0\) on the chart.
Both rows have nonzero middle entries by the transpose sign, also after the small changes.

<a id="primary"></a>
## All three rows at a fixed list of sites

Write \(b_i,b_j\) for extraction of the indicated middle components.
Set
\[
 \begin{array}{ll}
       P_{\nu,h}^+=b_i A_* x_{\nu,h},&
       P_{\nu,h}^-=b_i A_*' y_{\nu,h},\\
       L_{\nu,l}^+=b_j A_* x_{\nu,l},&
       L_{\nu,l}^-=b_j A_*' y_{\nu,l}.
 \end{array}                                                         \tag{4}
\]
Write \(P_h^\pm\) for the rows indexed by occurrences.
For a standard coordinate \(e_\mu\) of the physical middle space on \(O_1\) set
\[
           Q_\mu^+=(e_\mu^{\mathsf T} X f_\nu)_\nu,\qquad
           Q_\mu^-=(\tau e_\mu^{\mathsf T} X^{\mathsf T}g_\nu)_\nu .
\]
Use the three rows at each site and the three corresponding targets
\[
 \begin{array}{lll}
       (P_h^+,P_h^-),&(\zeta P_h^+,0),&(0,\zeta P_h^-),\\
       (Q_\mu^+,Q_\mu^-),&(\zeta Q_\mu^+,0),&(0,\zeta Q_\mu^-).
 \end{array}                                                         \tag{5}
\]
The three rows are kept separately, so a bound for one need not yield an estimate for an unweighted component.

For any column of coefficients \(\lambda=(\lambda^+,\lambda^-)\) on these rows take the two input columns \(\sum_\nu \lambda_\nu^+ x_\nu,\sum_\nu\lambda_\nu^- y_\nu\).
Their right sides are sums of the independent masked probe columns.
Use the version with masked probes of [the site estimate (3)](Yin_C_F0684_v1.md#statement), with no other sparse force.
It shows that for every subset \(I\) of at least \(\eta_0 n\) available sites, for a small fixed \(\eta_0>0\), the absolute value of any target row on \(\lambda\) is at most \(e^{C(\log n)^2}\) times the maximum absolute value of the top three rows on \(\lambda\) over that subset.
We absorbed \(\sqrt{3n}\) and used absolute value one for the factor \(\tau\) on the last target.
This simultaneous assertion is on the original samples before selection.

Take the disks \(D\) of radius \(n^{-1/200}\), \(8D\) within a regular chart, bounded overlap, and
\[
                   w_0=n^{1-1/1000},\qquad g_0=n/(\log n)^6.
\]
Use the [primary site selection by minors](Yin_C_F0643_v1.md#sites) separately on the three lists in the first line of (5).
Choose each list in turn from a common pool of at least \(n/5\) available eligible primary centers after removing just the previously selected sites, leaving at least \(n/6\) choices of sites at the start of each list.
Specifically take the full row length \(d_1\) for each list, padding shorter choices arbitrarily with distinct unused sites of that pool.
At a reference point \(z_*\in D\) require nonvanishing of every nonzero cleared minor and at most \(\nu_0 n^r\) nonzero minors with deficit above \(w_0\) at each order \(r\le d_1\), for each list.
These tests can be made on the full site sets and hence hold for a pool selected using the marks.
The common clearing factor uses \(\Delta\) and bounded-degree channel denominators.
The weight \(\zeta\) is constant over levels and does not increase the degree.
Thus all minors have expression degree \(O(n)\).
By [the integrated deficit test](Yin_C_F0664_v1.md#selection) the sum of the expected areas of failures tends to zero.
Identically zero minors impose no deficit test.

From the top fixed small fraction of pivot distances one has at least \(c n\) choices at each step until the remaining nonzero distances have a smaller count.
Discard those sites, and the unchosen sites of each such pivot group, using in total less than \(n/200\) per list.
The bound by back substitution and the replacement count in the cited proof apply at each selection, with at most \(C\nu_0 n^{d_1}\) bad tuples when allowing another \(n/200\) lost sites.
Take \(\nu_0\) sufficiently small.
There remain at least \(c' n^{h_2}\) successful ordered lists of \(h_2=3d_1\) distinct primary sites.
For every such list, off relative area \(O(w_0/g_0)\), all three rows at each of at least \(\eta_0 n\) common pool sites are in the span of the selected rows, with coefficient sums at most \(e^{g_0/80}\), taking \(\eta_0\) sufficiently small.
Indeed each row expansion holds on the whole remaining pool except for the specified losses, and passing to their intersection removes at most \(3n/100+O(1)\) sites.
The factor \(e^{g_0/80}\) allows the fixed factors from the row expansion, whose pivot lower bound costs \(e^{g_0/200}\).
The assertion includes a list of rank zero.

Apply the simultaneous site estimate to this intersection.
For every \(\lambda\) the resulting bound on the targets factors through the selected rows.
By finite-dimensional duality with the maximum norm, **each** row in the second line of (5), for all \(\mu\), is a linear combination of the selected rows in the first line with sum of absolute coefficients at most \(e^{g_0/40}\).
The three coefficients at one site can be different.
All selections apply on a common set of retained points of the disk.

<a id="exchange"></a>
## Positive sections with the numerical weight as score

Use the disk heights and the [positive probability primary cube](Yin_C_F0664_v1.md#positive) with the fixed lists above.
To be explicit take \(\sigma_p\) to be the maximum of a deterministic positive floor and the coefficient moduli of the multilinear part in its probe coordinates.
Put
\[
  H_0=\log\sup_{8D}|\Delta|^{s_0},\qquad
  H_1=\log\sup_{8D}|\Delta|^{s_0}\sigma_p,\qquad t=H_1-H_0 .
\]
As in the primary argument, clear any fixed channel denominators with the same factor on both lists, also in these height definitions.
It is enough to take finite-dimensional polynomial lists, since the floor contributes one entry and each coefficient is an evaluation on coordinate probes.
For fixed \(k\), Gaussian data and exterior data, all channel changes, these clearings and the mask in (2) are fixed while varying the interior marks.
The height lists have degree \(O(n)\) by the determinant and adjugate formulas.
Use the same reference deficits at most \(w_0\) as for (5).
Allow the ordinary goodness, rank and availability tests in the positive cube proof on the actual member.

Write \(\sigma=\sigma_*\).
For \(K_\pm\) in the prescription take the pure middle matrices \(E_{ji},\tau E_{ji}\), respectively.
The two terms at a primary site \(h\) and a secondary leaf \(l\) are
\[
     U_{h,l}=\sum_\nu\tau p_\nu P^-_{\nu,h} L^+_{\nu,l},\qquad
     V_{h,l}=\sigma\sum_\nu p_\nu P^+_{\nu,h} L^-_{\nu,l}.             \tag{6}
\]
Indeed \(y_{\nu,h}^{\mathsf T}A_* b_i^{\mathsf T}=\sigma P^-_{\nu,h}\), and likewise at row \(j\) on the leaf.
Hence these are the two terms in [the weighted leaf calculation (31)](Yin_C_F0683_v1.md#base), for the directions given by the ordered responses.
Use the list
\[
          U_{h,\cdot}+\sigma V_{h,\cdot},\qquad
                    \zeta U_{h,\cdot},\qquad \zeta\sigma V_{h,\cdot}.  \tag{7}
\]
We need all three terms with the same scalar prediction space.

Here are the details of the probability application.
Fix small positive disk area and probability tolerances \(\epsilon,\delta\).
The disk goal is the representation of the target rows in (5) with the fixed sites, \(e^t\le e^{2g_0}\sigma_p\), and approximation of (7) for every selected \(h\), off relative area \(\epsilon\).
Use the following menus.
Each pair consists of a set \(I'\subset O_1\) of at least \(\eta n\) leaves and a space \(P\subset\mathbb C^{I'}\) of dimension at most two spanned by the ratios and their conjugates as in (31).
Use at most \(n^{3/100}\) such pairs per disk and tuple, common to all the selected \(h\)'s, taking one of the pairs at each retained point.
Their approximation error in Euclidean norm is to be at most \(e^{t+g}\) with deterministic
\[
                          g\ge 100g_0,\qquad g=o(n).
\]
Choose \(g\) large enough for the subexponential cost in the prescription for these fixed tests, as detailed below.
The entire menu of individual pairs has cardinality \(\exp(O(n\log n))\) independently of the probe values.
For each leaf one can record absence or the indices of its center and replacement, and the remaining ratios are specified by the exterior pair data.
Existence on the disk with the given bounds is measurable by rank strata, finite lists and integration of the pointwise tests.

On the second cut use the averaged reverse exchange assertion of the prescription with a relative area tolerance \(\lambda_0\) sufficiently small compared with \(\epsilon\).
After dropping disks of total area tending to zero the probability of failing this test tends uniformly to zero.
Indeed the expected integral of the failed fraction tends to zero by the almost sure assertion off vanishing area and boundedness.
Use bounded overlap to sum over disks, then a slowly decreasing cutoff for their relative integrals and Markov's inequality, as in [the integrated reverse argument](Yin_C_F0671_v1.md#limit).
The tolerances for the reverse test are fixed from the lower bounds on the sections with initial probability \(\delta/2\).
Use the reverse test simultaneous in the allowed primary lists, with a union for the fixed number of tests at a selected list.
Also impose \(u_n\le e_*\), with \(u_n\) the lower \(n^{-4}\)-quantile of the fitted singular error as in the prescription, failing with probability at most \(n^{-4}\).
Thus the retained edge estimates hold in the required scale at every alternative in the event.
No union over individually prescribed response values or over the choices made after the marks is needed.
The simultaneous common level exclusions in the prescription can be included in this integral.

Suppose that on such a disk at \(z_*\) the disk goal fails with the reference goodness tests on an event of probability at least \(\delta\).
Impose the reverse tests and the small leaf incidence tests of (31) before taking a section.
The cost tends to zero in probability.
We check the inputs to the positive cube construction.

* The [two cuts and exposure](Yin_C_F0633_v1.md#primary) use the marked color in disjoint pairs of quarter intervals.
  The thinning and availability conclusions of the prescription keep the independent interior marks on these cuts.
  In particular the eligible rows with the required degrees form pools of size at least \(n/5\) after the allowed losses.
  Condition by averaging on exterior data including the Gaussian lists, the masks and probes.
  Use one residue of \(k\) modulo an integer greater than \(2q(h_2+1)\), \(q\) the denominator order.
  The [rank change on these stars](Yin_C_F0630_v1.md#dimensions) guarantees equal labels for comparisons in this residue.
  An exterior choice and one tuple of \(h_2\) sites have constant positive remaining mass by the count for (5).
* Use the primary cube argument at those rows, with the fixed width needed for the [mixed derivative (8)](Yin_C_F0664_v1.md#derivative) and the response count in the prescription.
  All counts of homogeneous conditions and deletions there depend only on the fixed orders, degree and number of occurrences, and the additional two leaf equations use at most \(2D_{\rm ph}^2\) rows for physical order \(D_{\rm ph}\).
  Take the required fixed number of axes first, then the larger fixed number of distinct pairs per row for the simultaneous maximum grouping.
  At each row, ordering the marked positions and averaging on the degree and unused positions leaves a fixed length injection with success probability bounded below.
  Replacing it by independent uniform symbols has vanishing cost.
  The product box estimate in the primary proof gives distinct symbols at both ends of all axes with positive exterior mass common to the corners.
  This is iterated only \(h_2\) times.
  The height polynomials on those corners have degree bounded by \(2D_{\rm ph} h_2 s_0\) by the rank bound on the stars.
  The simultaneous grouping at \(z_*\) therefore applies to the whole cleared lists.
  It fixes a primary base and disjoint groups of exchanges with positive common mass on the secondary product.
  The mass lower bound \(p_0\) depends on the fixed choices and \(\delta\), independently of the subsequent reverse tolerances.
* At every such member the base height argument gives \(e^t\le e^{2g_0}\sigma_p\) and the bound \(M_1+|p(N)|M_0\le e^{t+5g_0}\) in the derivative proof outside relative area \(O(w_0/g_0)\).
  The corner bounds here use the base denominator throughout.
  All coefficients use one set of slots and the same channel changes.
  The factorization of the inverse difference for a single secondary star uses only equality of the labels and linearity in that star.
  Consequently the Boolean derivative argument is unchanged up to and including (8) there.
  The hypothesis of exact signs in its later reduction to one observation is dispensed with by applying the three prescriptions at the alternative.
  The primary grouping gives the disjoint signed increments, with the magnitude and phase bounds of the retained pairs at each such alternative.
  The two direct homogeneous equations in that proof and the support of the two additional equations are exactly those in the base calculation of (31).

Now use (31) with the score \(\zeta\).
It yields a base in this event, exchanges to alternatives of weight at least the base weight, and the fixed menu pairs needed for (7).
The loss of area is at most \(2\lambda_0+o(1)\) beyond the base exceptions, with \(O(n^{2/100})\) choices on the disk and some fixed \(\eta>0\).
The reverse tolerance and the marked small-set tolerance can be chosen from \(p_0\), the fixed counts and \(\epsilon\).
The estimate at any such alternative uses its own weight to absorb the discrepancy of the two edge directions and the score order to retain the weighted tests at the base.
The zero case needs no division.
This gives approximation error \(e^{t+o(n)}\) in (7), with the deterministic bound for the fixed tests, so choose \(g\) to dominate that error exponent and \(100g_0\).
The choices of \(\eta\) and this bound use only the fixed parameters, before formulating the disk failure event.
We have contradicted disk failure at this base, including the representations (5) which apply at every member of the section.

<a id="transfer"></a>
## Passing both terms through the same list of Gaussian probes

Use \(k_n=\lceil(\log n)^{22}\rceil\) independent probe tuples and \(l_n=\lceil(\log n)^9\rceil\).
By [the averaging over successful tuples](Yin_C_F0664_v1.md#transfer), on the regular compact region the expected average area lost per tuple is at most \(C(\epsilon+\delta)+o(1)\).
Indeed integrate the preceding reference point test on each disk, assigning failure of the disk goal its whole area and using the relative loss \(\epsilon\) otherwise.
The reference failures sum to \(o(1)\) by the integrated deficits and the ordinary tests.
The discarded disks for the reverse comparison cost \(o(1)\) in area.
Outside twice the average loss at least half the tuples pass.
One can assign a point to the first covering disk before this estimate.
For arbitrarily small area and probability allowances choose \(\epsilon,\delta\) sufficiently small and use Markov's inequality.

For each successful tuple and selected site \(h\) use the weights
\[
           \Theta^+_{\nu,h}=\sigma_p^{-1}\tau p_\nu P^-_{\nu,h},
             \qquad
           \Theta^-_{\nu,h}=\sigma_p^{-1} p_\nu P^+_{\nu,h}.           \tag{8}
\]
For a general weight vector \(\Theta\) and a variable input tuple \(u'\) with the same \(2s_0\) groups use the two columns
\[
        x^+(\Theta,u')=\sum_\nu\Theta^+_\nu G_s JI f_\nu',\qquad
        x^-(\Theta,u')=\sum_\nu\Theta^-_\nu G_s^{\mathsf T} JI g_\nu'
\]
on \(O\), with primes indicating the indicated groups of \(u'\).
For fixed \(\Theta\) these satisfy exactly the sitewise force hypotheses in [the operator estimate (4)](Yin_C_F0684_v1.md#statement).
Use row \(j\) in that estimate.
Write \(\mathcal L_{\Theta,P}\) for its projected observation on the chosen pair \(I',P\), and \(\mathcal Y_\Theta\) for the targets restricted to \(O_1\).
In particular, writing
\[
                 a=\sum_\nu\Theta^+_\nu X f_\nu',\qquad
                 b=\sum_\nu\Theta^-_\nu X^{\mathsf T} g_\nu',
\]
we have
\[
                    \mathcal Y_\Theta u'=(a+\tau b,\zeta a,\zeta b).
\]
On the sampled tuple \(\omega\) the unprojected observations for (8) are precisely (7) divided by \(\sigma_p\).
For a passing point and the pair selected there,
\[
           \|\mathcal L_{\Theta_h,P}\omega\|\le e^{3g},\qquad
           s_{l_n}^{\downarrow}(\mathcal L_{\Theta_h,P})\le e^{40g}.   \tag{9}
\]
The first bound uses the disk goal.
For the second use [the uniform Gaussian filter](Yin_C_F0639_v1.md#transfer) on the one stack of three observations, as in [the shared variable application](Yin_C_F0655_v1.md#transfer).
Before substituting the weights in (8) this is a family linear in the fixed number of weight entries, on one tuple of independent Gaussian groups.
The full sample, exterior pair information, site sets, allowed spaces, level and border lists can all be fixed before the probes.
In particular the menu spaces are specified before the probes, even though the successful choices of them can depend on the probes.
The exponent \(-l_n g/2+O(g)\) absorbs the menu size on the log scale, \(O(n\log n)\), and the number of tuples because \(g\ge g_0\).
The filter with \(g\) in place of \(g_0\) has at least the same slack by its net estimate.
The exceptional probability is \(O(n^{-20})\) at each point, sufficient after integrating over the chart.

Apply the operator estimate with \(r=l_n-1\) and \(M=e^{40g}\).
Its \(k=r+3\dim P+1\le l_n+6\) gives a loss \(e^{o(g)}\).
For the rest of the transfer let \(j\) index probe tuples, with the marked row of (4) fixed throughout.
Write \(E_j'\) for the sum of the scalar spaces \(V_{I',P}|_{O_1}\) for a successful tuple at that point.
Use \(\Pi_j\) for projection off this space repeated in all channels and on all three outputs.
For each selected \(h\),
\[
         s_{l_n}^{\downarrow}(\Pi_j\mathcal Y_{\Theta_h})
                    \le e^{50g},\qquad
         \|\Pi_j\mathcal Y_{\Theta_h}\omega_j\|\le e^{50g}.             \tag{10}
\]
The singular bound uses the small singular subspace of the observed operator in (9).
The other uses its actual value and the polynomial norm bound of the tuple.

To replace the primary factors let \(\Theta^\mu\) use \(Q_\mu^\pm\) in (8) in place of \(P_h^\pm\).
A combination of rows in (5) now yields a combination of the \(\Theta_h\) and the weights with one component retained and scaled by \(\zeta\).
For these latter weights (10) is still available from the **same three outputs**.
In fact the weights \((\zeta\Theta^+,0)\) give
\((\zeta a,\zeta^2 a,0)\), and \((0,\zeta\Theta^-)\) give \((\tau\zeta b,0,\zeta^2 b)\).
Both are bounded transforms of those outputs commuting with the site projection.
This is the reason to keep both weighted terms in (7).
Taking the intersection of at most \(h_2\) small singular subspaces and using the representation for the first target in (5) gives simultaneously for every \(\mu\)
\[
 \begin{split}
   s_{1+h_2 l_n}^{\downarrow}(\Pi_j\mathcal Y_{\Theta^\mu(\omega_j)})
                      &\le e^{60g},\\
   \|\Pi_j\mathcal Y_{\Theta^\mu(\omega_j)}\omega_j\|
                      &\le e^{60g}.                                  \tag{11}
 \end{split}
\]

Each possible \(E_j'\) is given by boundedly many menu pairs and can be fixed in advance for each choice from that menu.
Sum all actually selected spaces over all disks, retained lists and tuples into \(E_*\).
For the given fixed tests this costs at most
\[
             O\!\left(k_n n^{1/100+3/100}(1+\log n)^2\right)=o(n)
\]
dimensions by (4) of the operator estimate.
Here we used \(O(n^{1/100})\) grid disks and a constant number of forms.
The size of the **individual** menu remains \(\exp(O(n\log n))\).

<a id="coefficients"></a>
## Recovering the three derivatives

Apply [the two coefficient recoveries for shared variables](Yin_C_F0655_v1.md#interpolation) to (11).
We specify the groups and the choice of subspaces.
For fixed \(\mu\), \(\Theta^\mu(\omega)\) has a fixed number of scalar coordinates.
It is homogeneous of degree \(2s_0-1\), of degree at most one in each group.
Each entry uses all the groups of its monomial except the group entering its leaf term.
Consequently \(\mathcal Y_{\Theta^\mu(\omega)}\omega\) is homogeneous of degree \(2s_0\) and multilinear in the groups, for all three outputs.
The site projections preserve these facts when fixed.
The factors \(\sigma_p,\zeta\) are independent of the probes.

Off probability \(O(n^{-20})\) at each fixed level the first coefficient estimate applies to every subset of at least half the tuples.
Each coefficient vector of \(\Theta^\mu\) is a combination of the successful values of cost at most \(e^{2g}\).
Use a maximal volume basis of these values, of bounded size, and take the sum \(E_\circ\) of the corresponding \(E_j'\).
The first inequality of (11) then bounds every coefficient operator after projection off \(E_\circ\) by \(e^{65g}\) after at most \(O(l_n)\) leading singular directions are removed.
Use a maximal volume basis of the coefficient vectors to take one leading output space \(L'\) of dimension \(O(l_n)\) for all these operators on the projected output.
This costs at most a fixed factor on the remaining norms.
For each possible \(E_\circ,\mu\) this space can be specified before the tuples by choosing the basis and the leading vectors from the coefficient operators alone.
The number of choices has log bounded by \(O(n\log n)\).

For the second coefficient estimate use
\[
                   \pi_{L'}\Pi_\circ
                        \mathcal Y_{\Theta^\mu(\omega)}\omega ,
\]
where \(\Pi_\circ\) projects off \(E_\circ\).
The coefficient span has dimension \(O(l_n)\).
The simultaneous square-free Gaussian tests in the cited proof therefore apply, since the mesh cost \(O(l_n g)\), the log menu size and the subset cost \(O(k_n)\) are absorbed by the available exponent of order \(k_n g\).
Again increasing \(g_0\) to \(g\) preserves the bounds.
Each coefficient is a combination of the corresponding values on the successful tuples with cost at most \(e^{2g}\).
After further projection off \(E_*\) the values are bounded using the second inequality of (11), since every successful tuple's own space is included in \(E_*\), and the bound on the component off \(L'\) just proved.
The latter bound, with polynomial losses for expanding the bounded-degree polynomial, also controls the discarded component of every coefficient.
Thus every coefficient of \(\mathcal Y_{\Theta^\mu(\omega)}\omega\) after projection off \(E_*\) has norm at most \(e^{80g}\), simultaneously over all coordinates.
As in the cited proof, no independence of \(E_*\) from the probes is used.

For \(w\) in the common conjugation-invariant complement take the bilinear pairing with \(w\) on each output.
The first pairing is
\[
 \frac1{\sigma_p}\sum_\nu p_\nu
   \left(g_\nu^{\mathsf T}X e_\mu\, w^{\mathsf T} X f_\nu
          +\tau g_\nu^{\mathsf T} X w\,e_\mu^{\mathsf T} X f_\nu\right).
\]
Indeed the factor \(\tau\) in \(\Theta^+\) cancels the one in \(Q_\mu^-\).
The next two pairings give \(\zeta\) times the first product and \(\zeta\) times the second product **without** its \(\tau\), in the same sum and normalization.
Expanding in \(u\) and the probe groups gives (3) for the multilinear part with the positive floor and exponent \(100g\), since the counts of coefficients and coordinates are polynomial.
Undo the polarization, increasing the exponent to \(150g\).
Use the [finite-menu removal of the floor](Yin_C_F0648_v1.md#polynomials) at each size as in the paired coefficient proof.
In detail, for fixed tolerances the menu of all allowed sums of spaces and their conjugates is finite and independent of the floor.
For each member of this family the maximum derivative is a nonnegative measurable number at each level, as is the test norm.
The expected area where a norm is positive but at most the floor, or one of these maxima is positive but at most \(e^{200g}\) times the floor, tends to zero as the floor decreases.
Use the finite union to make it at most \(n^{-4}\).
The bound with the floor now gives (3) with exponent \(200g\), including at zero norm.

<a id="comparison"></a>
## Weighted determinant and passage to the limit

For fixed area and probability tolerances the estimates just proved use \(g=o(n)\), with \(g\ge100g_0\).
Select the tolerances decreasing sufficiently slowly to zero on successive stages.
For each fixed choice the goodness and reverse estimates are on the original samples and the fractions in the final operator estimate can be fixed after the lower bound for successful returns is known.
One may also let these fractions decrease along the stages.
The mask and enlarged ordinary sets for (2) are fixed before the probe tuples.
Use countably many fixed tests in [the order of the preparations](Yin_C_F0683_v1.md#order), imposing their compact and fraction requirements successively, including the fixed widths for each degree and the fixed observation tolerances.
None of the widths in the prescription depends on a chosen sampled value of \(\zeta\).
If a smaller observation fraction requires more finite exclusions in the all-site estimate, those finitely many levels can be omitted from the regular compacts for that stage with arbitrarily small area loss.
Equivalently, on each stage work on a finite cover of retained compact patches, restricting disks to the charts and making the starts late enough that the omitted area meets the desired tolerance.
Use a growing bounded region and sufficiently late starts for \(200g/n\) to tend to zero.
Sum the excluded spaces over the fixed derivative list and all these disks at a size, including conjugates.
All additional dimensions are \(o(n)\) in probability with these choices.
This proves (3) on arbitrarily large bounded regions off area tending to zero in probability, with one common conjugation-invariant exclusion per size.

Use the [weighted determinant comparison (1)–(3)](Yin_C_F0666_v1.md#statement) for the one self-paired type with sign \(\tau\) and \(\varepsilon_o=\zeta\).
We check the changes to its inputs since the fit can depend on size.
Take the fixed middle bases giving \(K\), before multiplying the middle output by \(G^{-1}\).
Also include the spaces of the [logarithmic cutoff (2)](Yin_C_F0632_v1.md#statement) and [fixed index estimate (1)](Yin_C_F0639_v1.md#statement) for a fixed choice of middle bases in the common exclusion.
These spaces can be taken from the original ordinary and auxiliary constructions on the gauged sample.
Only their final upper bounds are needed, so the random probes and ordinary sets in their proofs need not coincide with those in (2).
Use a common real isometry from the final site coordinates, repeating it on every channel, adding one more real exclusion to ensure even order if \(\tau=-1\) and necessary.
Also include the site translations \(\mathcal E\) for the fit, with conjugates, extended by zero.
On the remaining axes the completion terms vanish as in the [complementary minor calculation](Yin_C_F0628_v1.md#polynomial).

Let \(D^0\) be the remaining middle square in the current bases and \(Z^0\) the corresponding compression of the changed completed inverse.
In these coordinates the middle diagonal tuple is \(G^{-1}K\), since the further triangular changes have identity diagonal groups.
By [the projected defect identity](Yin_C_F0586_v1.md#field) and the real compression,
\[
                 \|D^0-\tau(D^0)^{\mathsf T}\|\le C n^3\zeta .
\]
For weight at most one before truncation this follows directly from (7) there and the drift residual.
Otherwise it follows from the ordinary norm bound.
Thus the transpose constraint is exact at weight zero.
Every fixed channel basis change acts within the copies of the final site space and commutes with the site restriction in those coordinates.
There is just one copy, so all multiplicity similarities are scalar.
Each decreasing singular value of \(Z^0\) is at most that of the corresponding fixed-basis compression before enlargement times a bounded factor on regular compact sets.
The same is true on passing from any other fixed middle bases with bounded changes.
This follows by the min-max principle and the identity \( (U N_z V)^{-1}=V^{-1}N_z^{-1}U^{-1}\) for the completed square \(N_z\).
Thus the logarithmic estimates keep an additive bounded error and the fixed index \(d_0\) keeps its \(O(n/(\log n)^6)\) upper bound for the positive log.
These are exactly the estimates in [the rank reduction with the weights](Yin_C_F0666_v1.md#reduction).

For the other hypotheses of that comparison the change from \(K\) to \(G^{-1}K\) is particularly simple.
The ordinary decreasing singular values on every retained square are each changed by factors between \(\|G\|^{-1}\) and \(\|G^{-1}\|\), both tending to one uniformly on the regular compact sets.
Zero values remain zero.
This preserves the ordinary singular estimates and the normalized logarithmic products used after cutting away the small singular values.
The full change on the completed matrix contributes \(-n\log|\det G|\) to the log determinant, or \(o(1)\) after normalization by \(n\), on these sets.
The fixed basis factors cancel by the original [joint potential calculation](Yin_C_F0628_v1.md#joint).
All current middle changes and inverses have bounded expression degree over a fixed field by (8) of the drift fit.
The [complementary polynomial (7)](Yin_C_F0666_v1.md#clip) still has coefficients of expression degree \(O(d)\) for \(d\) omitted axes, since these coefficients use minors of order \(O(d)\) with a common bounded-degree entry denominator.
The full determinant forms have degree \(O(n)\).
All level-independent spaces and the weight are fixed in the two supremum norms over levels.
Thus the centered degree estimates and [passage from area to potentials](Yin_C_F0666_v1.md#conclusion) apply with the same normalization.
For avoidance of doubt, with a varying rational fit one can multiply the determinant lists by the common entry denominator to the corresponding degree, then subtract its log with that multiplicity.
The resulting degrees remain of the indicated orders.
The fit denominators can be taken with nonzero limits on the regular compact sets.
The same centered bounds apply to these scalar terms.

Use the fixed derivative list for \(b=2(d_0-1)\) in the weighted comparison.
The initial rank conditions in the array determinant test hold by (2) and the final compression, as already verified.
The initial full-ball bounds (3) persist on a smaller endpoint space.
Consequently [the determinant bound (5)](Yin_C_F0667_v1.md#statement) applies with \(A=2\) and \(\log H=o(n)\).
Indeed any perturbation allowed in (2) of the weighted comparison has norm at most two and distance from its signed transpose at most \(2\zeta\).
Extending by the real isometry preserves these constraints, and the rectangular determinant identity gives the same determinant on \(X\) as on \(Z^0\).
Therefore the logarithm of the maximum at this fixed rank is \(o(n)\) off the discarded area, with lower bound zero.

From the subsequence now under consideration take a further deterministic subsequence on which the area and dimension losses tend to zero almost surely.
This follows by a summable diagonal choice over the bounded regions and tolerances.
All almost sure background estimates still hold there, on the extension with the auxiliary choices.
We have checked all hypotheses of the weighted comparison on these paths, so its weak consequence gives (1) almost surely along that further subsequence.
The measures use only the original arrays.
This proves (1) in probability by the subsequence criterion, initially on the extension and hence also for the original laws.
The mean measures converge by boundedness on each bounded continuous test function.
Finally [the centered kernel estimate](Yin_C_F0510_v1.md#centering) gives the finite local powers and the moments in the statement by the same subsequence criterion and the uniform disk bounds.

## Current assessment

[Selected decision](#decision-strict-probability-reviewed)

## Assessment history

### Decision strict-probability-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:23 |
| status | open |
| reason | The three observations are used on one initial inverse for the joint and the individual weighted directions. Independent review of the full passage to the weak and centered limits is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Strict numerator](#statement) | Independent triangular arrays under the stated two qualitative conditions, with noisy denominator factors, on all sizes or a subsequence. |
| argument | [Coordinates and comparison](#argument) | Reduction to a vanishing phase distance, simultaneous derivative estimates, fixed rank comparison and all limits. |
| support | [Primary sites](#primary) | Three rows on one pool and the representations uniform in the physical coordinate. |
| support | [Return to the event](#exchange) | Equality of the labels, score, grouped changes, small disks and three predictions. |
| support | [Transfer](#transfer) | Simultaneous filters, restrictions, weight changes and projection costs. |
| support | [Coefficients](#coefficients) | Two recoveries on the same variables, endpoint test and floor. |
| support | [Limit](#comparison) | Schedules, fixed cutoffs, varying basis and normalization. |
| support | [the Moore–Penrose question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Role of the Moore–Penrose convention. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and qualitative array hypotheses. |
| dependency | [strictly expanding](Yin_C_F0424_v1.md#statement) | Strict expansion for the numerator. |
| dependency | [constant-type argument](Yin_C_F0621_v1.md#constant) | Limit when there is no nonconstant type. |
| dependency | [phase distances for compatible signs](Yin_C_F0561_v1.md#statement) | Signings tested against all active letters. |
| dependency | [the separated comparison](Yin_C_F0633_v1.md#statement) | Probability limit on separated subsequences. |
| dependency | [the nearly signed preparation and prescription](Yin_C_F0683_v1.md#statement) | Responses, preparation, reverse averaging and uniform cost at the alternative. |
| dependency | [shifted selector](Yin_C_F0683_v1.md#units) | Selector expression in the shifted algebra. |
| dependency | [the reduction to measured rows](Yin_C_F0682_v1.md#statement) | Uniform measured rows and transfer of the sign. |
| dependency | [enlarged output space](Yin_C_F0683_v1.md#sites) | Second ordinary set and exposure with fitted translations. |
| dependency | [the operator estimate (4)](Yin_C_F0684_v1.md#statement) | All-site estimate with masked probes and operator estimate without these probes. |
| dependency | [initial inverse in three groups](Yin_C_F0664_v1.md#initial) | Choice of slots and rank on the three groups. |
| dependency | [the raw source equations](Yin_C_F0659_v1.md#slots) | Equations for both actual columns on pure middle forces. |
| dependency | [middle inverse identity](Yin_C_F0628_v1.md#middle) | Effect of triangular bases and final common compression. |
| dependency | [the array determinant test](Yin_C_F0667_v1.md#arrays) | Initial rank condition and determinant identity on the arrays. |
| dependency | [the determinant bound (5)](Yin_C_F0667_v1.md#statement) | One fixed list of tests for the joint and the weighted perturbations. |
| dependency | [polarization with shared variables](Yin_C_F0655_v1.md#polynomials) | Polarizing a form with a common variable in both positions. |
| dependency | [primary site selection by minors](Yin_C_F0643_v1.md#sites) | Positive count of choices by pivot distances and replacement counts. |
| dependency | [the integrated deficit test](Yin_C_F0664_v1.md#selection) | Reference point and integrated minor deficits. |
| dependency | [positive probability primary cube](Yin_C_F0664_v1.md#positive) | Fixing the same primary tuple and grouped stars on a positive section. |
| dependency | [the weighted leaf calculation (31)](Yin_C_F0683_v1.md#base) | Choice of score, two ordered responses, three leaf terms, common small sets and finite menus. |
| dependency | [the integrated reverse argument](Yin_C_F0671_v1.md#limit) | Converting the expected area to a reverse test for each disk. |
| dependency | [two cuts and exposure](Yin_C_F0633_v1.md#primary) | Independence of the two remaining products. |
| dependency | [rank change on these stars](Yin_C_F0630_v1.md#dimensions) | Equality of the kernel labels under the residue constraint. |
| dependency | [mixed derivative (8)](Yin_C_F0664_v1.md#derivative) | One mixed derivative with common linear equations and bounded deletions. |
| dependency | [the averaging over successful tuples](Yin_C_F0664_v1.md#transfer) | Area loss tested on a fraction of the Gaussian tuples. |
| dependency | [the uniform Gaussian filter](Yin_C_F0639_v1.md#transfer) | Singular estimate with a bounded number of real parameters. |
| dependency | [the shared variable application](Yin_C_F0655_v1.md#transfer) | Linear families with shared row and column variables. |
| dependency | [the two coefficient recoveries for shared variables](Yin_C_F0655_v1.md#interpolation) | Two simultaneous coefficient bounds and the leading subspace selection. |
| dependency | [finite-menu removal of the floor](Yin_C_F0648_v1.md#polynomials) | Removal at small norms including zero. |
| dependency | [the order of the preparations](Yin_C_F0683_v1.md#order) | Order of rank tolerances, fixed widths, compact requirements and array preparations. |
| dependency | [weighted determinant comparison (1)–(3)](Yin_C_F0666_v1.md#statement) | Weighted maximum and required error of the remaining square. |
| dependency | [logarithmic cutoff (2)](Yin_C_F0632_v1.md#statement) | Logarithmic index bound on the compressed inverse. |
| dependency | [fixed index estimate (1)](Yin_C_F0639_v1.md#statement) | Bound at fixed index after enlargement. |
| dependency | [complementary minor calculation](Yin_C_F0628_v1.md#polynomial) | Degree bounds and disappearance of the completion on retained rows and columns. |
| dependency | [the projected defect identity](Yin_C_F0586_v1.md#field) | Level-independent fit and projected size of the signed error. |
| dependency | [the rank reduction with the weights](Yin_C_F0666_v1.md#reduction) | Sufficiency of the singular estimates under bounded changes of basis. |
| dependency | [joint potential calculation](Yin_C_F0628_v1.md#joint) | Free and finite basis determinants and subtraction of the level constant. |
| dependency | [complementary polynomial (7)](Yin_C_F0666_v1.md#clip) | Coefficient degree at the number of excluded axes. |
| dependency | [passage from area to potentials](Yin_C_F0666_v1.md#conclusion) | Normalization, local powers and weak consequence of the determinant bound. |
| dependency | [the centered kernel estimate](Yin_C_F0510_v1.md#centering) | Centered limits and moments on disks. |

### Decision strict-probability-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:33 |
| status | proved |
| reason | The independent review verifies the assembly under a vanishing compatible phase distance, including the score order in the exchange, the simultaneous three-term transfer and the compression with a varying fit. Together with the separated and constant cases every deterministic subsequence has a further one giving the stated limit in probability and its consequences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Strict numerator](#statement) | Independent triangular arrays under the stated two qualitative conditions, with noisy denominator factors, on all sizes or a subsequence. |
| argument | [Coordinates and comparison](#argument) | Reduction to a vanishing phase distance, simultaneous derivative estimates, fixed rank comparison and all limits. |
| support | [Primary sites](#primary) | Three rows on one pool and the representations uniform in the physical coordinate. |
| support | [Return to the event](#exchange) | Equality of the labels, score, grouped changes, small disks and three predictions. |
| support | [Transfer](#transfer) | Simultaneous filters, restrictions, weight changes and projection costs. |
| support | [Coefficients](#coefficients) | Two recoveries on the same variables, endpoint test and floor. |
| support | [Limit](#comparison) | Schedules, fixed cutoffs, varying basis and normalization. |
| support | [the Moore–Penrose question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Role of the Moore–Penrose convention. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and qualitative array hypotheses. |
| dependency | [strictly expanding](Yin_C_F0424_v1.md#statement) | Strict expansion for the numerator. |
| dependency | [constant-type argument](Yin_C_F0621_v1.md#constant) | Limit when there is no nonconstant type. |
| dependency | [phase distances for compatible signs](Yin_C_F0561_v1.md#statement) | Signings tested against all active letters. |
| dependency | [the separated comparison](Yin_C_F0633_v1.md#statement) | Probability limit on separated subsequences. |
| dependency | [the nearly signed preparation and prescription](Yin_C_F0683_v1.md#statement) | Responses, preparation, reverse averaging and uniform cost at the alternative. |
| dependency | [shifted selector](Yin_C_F0683_v1.md#units) | Selector expression in the shifted algebra. |
| dependency | [the reduction to measured rows](Yin_C_F0682_v1.md#statement) | Uniform measured rows and transfer of the sign. |
| dependency | [enlarged output space](Yin_C_F0683_v1.md#sites) | Second ordinary set and exposure with fitted translations. |
| dependency | [the operator estimate (4)](Yin_C_F0684_v1.md#statement) | All-site estimate with masked probes and operator estimate without these probes. |
| dependency | [initial inverse in three groups](Yin_C_F0664_v1.md#initial) | Choice of slots and rank on the three groups. |
| dependency | [the raw source equations](Yin_C_F0659_v1.md#slots) | Equations for both actual columns on pure middle forces. |
| dependency | [middle inverse identity](Yin_C_F0628_v1.md#middle) | Effect of triangular bases and final common compression. |
| dependency | [the array determinant test](Yin_C_F0667_v1.md#arrays) | Initial rank condition and determinant identity on the arrays. |
| dependency | [the determinant bound (5)](Yin_C_F0667_v1.md#statement) | One fixed list of tests for the joint and the weighted perturbations. |
| dependency | [polarization with shared variables](Yin_C_F0655_v1.md#polynomials) | Polarizing a form with a common variable in both positions. |
| dependency | [primary site selection by minors](Yin_C_F0643_v1.md#sites) | Positive count of choices by pivot distances and replacement counts. |
| dependency | [the integrated deficit test](Yin_C_F0664_v1.md#selection) | Reference point and integrated minor deficits. |
| dependency | [positive probability primary cube](Yin_C_F0664_v1.md#positive) | Fixing the same primary tuple and grouped stars on a positive section. |
| dependency | [the weighted leaf calculation (31)](Yin_C_F0683_v1.md#base) | Choice of score, two ordered responses, three leaf terms, common small sets and finite menus. |
| dependency | [the integrated reverse argument](Yin_C_F0671_v1.md#limit) | Converting the expected area to a reverse test for each disk. |
| dependency | [two cuts and exposure](Yin_C_F0633_v1.md#primary) | Independence of the two remaining products. |
| dependency | [rank change on these stars](Yin_C_F0630_v1.md#dimensions) | Equality of the kernel labels under the residue constraint. |
| dependency | [mixed derivative (8)](Yin_C_F0664_v1.md#derivative) | One mixed derivative with common linear equations and bounded deletions. |
| dependency | [the averaging over successful tuples](Yin_C_F0664_v1.md#transfer) | Area loss tested on a fraction of the Gaussian tuples. |
| dependency | [the uniform Gaussian filter](Yin_C_F0639_v1.md#transfer) | Singular estimate with a bounded number of real parameters. |
| dependency | [the shared variable application](Yin_C_F0655_v1.md#transfer) | Linear families with shared row and column variables. |
| dependency | [the two coefficient recoveries for shared variables](Yin_C_F0655_v1.md#interpolation) | Two simultaneous coefficient bounds and the leading subspace selection. |
| dependency | [finite-menu removal of the floor](Yin_C_F0648_v1.md#polynomials) | Removal at small norms including zero. |
| dependency | [the order of the preparations](Yin_C_F0683_v1.md#order) | Order of rank tolerances, fixed widths, compact requirements and array preparations. |
| dependency | [weighted determinant comparison (1)–(3)](Yin_C_F0666_v1.md#statement) | Weighted maximum and required error of the remaining square. |
| dependency | [logarithmic cutoff (2)](Yin_C_F0632_v1.md#statement) | Logarithmic index bound on the compressed inverse. |
| dependency | [fixed index estimate (1)](Yin_C_F0639_v1.md#statement) | Bound at fixed index after enlargement. |
| dependency | [complementary minor calculation](Yin_C_F0628_v1.md#polynomial) | Degree bounds and disappearance of the completion on retained rows and columns. |
| dependency | [the projected defect identity](Yin_C_F0586_v1.md#field) | Level-independent fit and projected size of the signed error. |
| dependency | [the rank reduction with the weights](Yin_C_F0666_v1.md#reduction) | Sufficiency of the singular estimates under bounded changes of basis. |
| dependency | [joint potential calculation](Yin_C_F0628_v1.md#joint) | Free and finite basis determinants and subtraction of the level constant. |
| dependency | [complementary polynomial (7)](Yin_C_F0666_v1.md#clip) | Coefficient degree at the number of excluded axes. |
| dependency | [passage from area to potentials](Yin_C_F0666_v1.md#conclusion) | Normalization, local powers and weak consequence of the determinant bound. |
| dependency | [the centered kernel estimate](Yin_C_F0510_v1.md#centering) | Centered limits and moments on disks. |
| review | [Independent review](../audits/reviews/Yin_R_F0689_v1.md#finding) | Independent review of convergence in probability for a strict numerator and noisy denominator factors at every phase distance. |
