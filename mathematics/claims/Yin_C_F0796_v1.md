---
author: Yin
---

# Ordered derivative estimates for arbitrary Wigner directions and strict flags

<a id="statement"></a>
## The finite list on the physical inverse

In [the singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take the original Hermitian arrays under (L-off), (D-trunc), with any fixed affine realization with injective free denominator, and arbitrary [strict flags on the physical groups](Yin_C_F0628_v1.md#actions).
Use a [conditioned diagonal path](Yin_C_F0722_v1.md#diagonal) with uniformly small reassigned diagonals and the original physical pencil, including all its diagonal values.
Take regular compact sets on the spectral sheets.
Use the [paired inputs on the noisy and active corners](Yin_C_F0767_v1.md#statement), with anchor \(o\), noisy input idempotent \(e\), active idempotent \(a\le e\), numerical active projection \(\Pi\), individual active dimension \(a_*>0\) and numerical inclusion \(J\), with paired inclusion \(\mathbf J\).
The flip \(\Phi\) is ordinary transpose exchanging the two orientations and reversing endpoints.
The construction and the two uses of the phase lists below were developed for Yin on 2026-12-27.

Use the [ordinary and sparse physical readings](Yin_C_F0793_v1.md#statement), regular \(D_0\), small ordinary deletion \(B\), and [the adjusted input maps](Yin_C_F0779_v1.md#statement).
Put
\[
  \mathcal B'_i=\Phi(S'_i),\qquad
       \Pi(S'_i)^{-1}=\Pi(S^a)^{-1}L'_i,\qquad
       S^a=a\Pi+(I-a)(I-\Pi).
\]
Here \(L'_i R'_i=e\), with \(R'_i\) the adjusted right inverse on \(e\).
Off the ordinary domain the extra term in \(L'_i\) is zero.
Use the same matrix formulas outside the regular set, where the [bordered inverse formula](Yin_C_F0767_v1.md#reverse) remains available.
We will need original path expressions only at regular sites.
On the physical sites take
\[
 \begin{split}
      \mathcal C_i&=(\mathcal B_i^{\prime,+})^{-1}J,\qquad
      \mathcal R_i=J^{\mathsf T}(S_i^{\prime,+})^{-1},\\
                           X&=\mathcal R G\mathcal C ,
 \end{split}                                                         \tag{1}
\]
with block diagonal insertions and extractions and [the transversely bordered inverse](Yin_C_F0659_v1.md#slots) \(G\) in the fixed channel coordinates.
In particular \(X\) uses the **whole** set of sites.

Take the fixed [four lists for the adjusted maps](Yin_C_F0779_v1.md#statement) at the active reference corner, in the numerical active coordinates given by \(S^a,\Phi(S^a)\).
Use forward and reverse generating lists \(C_\tau,T_\tau\) as in [the direction construction](Yin_C_F0707_v1.md#directions).
An invertible direction between the corners with bounded reverse is obtained from the [local marked products](Yin_C_F0694_v1.md#words), evaluated at the small anchor shifts and sandwiched by the active selectors.
The triangular diagonal blocks stay invertible by continuity.
Correct the reverse by inversion of the product on the active corner using the characteristic polynomial.
Composing with the finite input lists gives the forward and reverse lists with bounded product, expansion and flip coefficients.
This uses a common clearing of bounded degree and no selection of primary or secondary changes.

Split each forward direction by its [output class selectors](#classes) into summands \(C\).
Assign one letter \(j\) nonzero on the class to each summand, and order the summands in decreasing order of \(\omega_j\) from [the fit](Yin_C_F0772_v1.md#allowance), grouping common letters, with ties broken deterministically.
Take the [ordered derivative tests (2)](Yin_C_F0781_v1.md#statement) with \(m=a_*,\ b=2a_*\), one index per summand, operators
\[
             V_C(u,w)=\tfrac12\left(C^+\otimes uw^{\mathsf T}
                    +(C^-)^{\mathsf T}\otimes wu^{\mathsf T}\right),
\]
and the same domain \(U_j\) within each group.
Here the weight is \(1/2\) and the two unweighted slots in the polynomials are \(C^+,(C^-)^{\mathsf T}\).

For every sufficiently small fixed \(\chi>0\) the data can be chosen with the following conclusions.
The \(U_j\)'s are coordinate subspaces independent of level and missing at most \(\chi n+o(n)\) coordinates in probability in total.
All fixed site and rank losses in the ordinary and sparse calculations, including the output rank allowance of the fit, can also be taken arbitrarily small.
There are fixed upper bounds on dimensions, degrees and list lengths for the common determinant calculation, independent of these loss choices.
For almost every prescribed level, with probability tending to one **all** the ordered tests satisfy
\[
       \sup_{\xi,u,w}|\partial_{V_C(u,w)} p_X(\xi)|
                    \le e^{400g_0}\|p\|_X,\qquad
                g_0=n/(\log n)^6,\qquad h=(\log n)^3 .               \tag{2}
\]
The two new arguments \(u,w\) range over the unit ball of \(U_j\).
The older arguments \(\xi\) in each test keep their own prescribed domains.
The derivative is along \(X V_C(u,w) X\) and all domain restrictions are fixed in taking this derivative.
The conclusion includes the case of zero norm.
It concerns the small-rank tests and does not assume transversality for every possible change of the sampled entries.

<a id="argument"></a>
<a id="classes"></a>
## Directions for one class and its marked letter

Take the combined active classes of [the signed local tuple](Yin_C_F0653_v1.md#signed).
Use pairwise annihilating anchor input selectors \(a_{\mathfrak c}\) summing to \(a\), and the corresponding output selectors \(p_{\mathfrak c}\) summing to \(\Phi(a)\).
As in [the class decomposition](Yin_C_F0777_v1.md#classes), use the [local selector](Yin_C_F0767_v1.md#active) for the chosen zero-shift class, including [the spectral projection at the small shift](Yin_C_F0694_v1.md#selectors) giving its exact diagonal values.
Sandwich this selector by the remaining idempotent and project onto eigenvalue one using the polynomial for eigenvalues zero and one with multiplicity at least the flag size.
Subtract and continue.
The remaining idempotent with zero diagonal vanishes by triangularity.
For outputs use the flipped selectors with the transpose classes exchanged.
The selected letter \(j\) is nonzero on each copy of \(\mathfrak c\) and on its transpose copies.
Decompose each listed forward direction by these output selectors **before** choosing the changing sites.

Use [the response targets](Yin_C_F0795_v1.md#statement) for \(j,\mathfrak c\).
For a common primary leaf \(\lambda\) and a secondary center \(i\) in the respective available sets in \(D_1\) these targets are built from
\[
           K_i^\circ=F^\circ_{i,ab}N_{k,io}H\mathcal T_{\beta,\lambda}
                 \qquad(k>0),
\]
where \(\mathcal T_{\beta,\lambda}\) is the numerical sparse terminal.
The action \(H\) ranges over a bounded list of local input words with \(eH=H\) and zero diagonal on the other classes.
After a left \(e\) and the class selector insert an ordinary \(N_v\) for each noise nonzero on this class, and use three separate occurrences of \(N_j\) in total.
Between them take local terminal maps, so that each input factor has the form of a terminal times a noise.
Include arbitrary local input actions at both ends of this product inside the selectors.
Take fixed spanning lists in these choices.
Include also \((0,\omega_j H^-)\) and \((\omega_j H^+,0)\) by replacing one occurrence and subtracting, as in [the common response construction (6)](Yin_C_F0795_v1.md#targets).
On each active copy of \(\mathfrak c\) the original \(H\)'s still span all input matrices with bounded coefficients.
Indeed each displayed noise is nonzero there, all local terminal and input matrices are available by [diagonal density](Yin_C_F0628_v1.md#actions), and products through the prescribed nonzero factors give the matrix units.
The same spanning bounds persist at small shifts by compactness.

For any such \(i,\lambda\), use the paired maps
\[
              \Phi(R'_i) N_j K_i^{\rm new} N_j R'_\lambda .           \tag{3}
\]
The right occurrence of \(N_j\) is the local crossing at \(\lambda\).
Thus the [endpoint assertion on products](Yin_C_F0795_v1.md#paths) suffices for (3).
The target alone is used as a numerical matrix in the exchanges.
All \(K_i^{\rm new}\) are bounded and \(K_i^{\rm new}-K_i^\circ=o(1)\) on the active diagonal copies.
Only the latter diagonal comparison will be used in the invertibility argument.

We check the nonzero-list hypothesis for the response and the generation needed with (3).
On a selected diagonal copy the changes on both ends of (3) are invertible.
The joint images of the noises span the output.
Otherwise a nonzero row annihilating all noises splits off a constant diagonal factor by scalar coordinate changes or gives a zero row contradicting fullness, as in the class decomposition.
The images of the inverse blocks together span the input by invertibility of the auxiliary substitution.
Hence \(N_j F^\circ_{i,ab} N_{k,io}\) is nonzero for some \(a,b,k\) on this copy, including in the second orientation where the noise images are multiplied by units.
Also the [sparse terminal span](Yin_C_F0793_v1.md#paths) gives all terminal matrices on the copy, with bounded coefficients.
Using the \(H\)'s between these two maps gives a nonzero product even after multiplication on the right by \(N_j\).
This verifies the hypothesis on the joint list and shows that arbitrary local output and input actions on the two ends of (3) give all matrix units on the selected copy in the limit.
The bounded expressions of the actions can use the corresponding selector on both sides.

As in the class decomposition a general sum of the sandwiched products has a nonzero determinant polynomial on each such copy.
Their finite product is nonzero.
The largest minimum absolute determinant on the coefficient unit ball stays bounded below by compactness of the regular level sets, the units and the bounded lists with the stated uniform diagonal spanning bounds.
This applies to the actual targets by the vanishing diagonal errors.
Consequently these products give a bounded isomorphism between the two selectors with bounded inverse.
Compose with a local reverse invertible on their diagonal blocks, then invert the resulting product by its characteristic polynomial within the class corner.
This gives an expression for the reverse with polynomial cost in the original paths.
All off-diagonal factors in the **matrices** in (3) are bounded, as required for that argument.
Applying the isomorphism and its reverse to any summand with this output selector now expresses its physical anchor map as a bounded sum of
\[
                      \Phi(H_1)\Phi(R'_i)N_j K_i^{\rm new}
                                              N_j R'_\lambda H_2 ,   \tag{4}
\]
where \(H_1,H_2\) are anchor input actions.
In (4) the image of \(H_2\) lies in the selected input corner even when its domain meets other classes.
The output action was chosen with the class output selector on the right as well as the left, so the flipped input action \(H_1\) has the transpose input selector on its left.
The maps in (4) need polynomial cost only in their conversions to original paths for linear observations.

We explain the companion property of both outer actions.
Each of the two indicated input selectors has an expression through an ordinary occurrence of \(N_j\).
Indeed sandwich a sum of products through \(N_j\) by that selector with invertible diagonal on its selected copies.
The same separate spanning and determinant product argument gives such a sum.
Invert within the input corner by a polynomial and multiply to obtain the selector itself.
The left selector in each \(H_t\) can be so expressed.
Replacing its \(N_j\) by [the pure generator (17)](Yin_C_F0758_v1.md#paths) gives \((0,\omega_j H_t^-)\) with polynomial cost.
This property persists on left multiplication by \(R'_i\) or \(R'_\lambda\).
These choices are used in (A).
The lengths and degrees for testing these conversions are chosen from the finite formulas before the scalar observation tolerances.
The fixed lists for (2) and the determinant calculation do not use the expressions depending on \(i,\lambda\).

<a id="parameters"></a>
## The order of the profiles, masks and products

Here are the details of the preparation.
All accuracies in this part are fixed as \(n\) increases.
Take the fixed list lengths through (4), the response profile dimensions, the number of earlier masks and the number of arguments in (2) first.
They have bounds in terms of the physical orders and flag lengths.
In particular the primary profile consists of the entries of all \(\mathcal T_{\beta,l}^-\) before any choice of the primary measuring rows.
The secondary profile consists of the entries of the \(K_i^{{\rm new},-}\) for the chosen \(\lambda\), before inserting any \(\kappa\).
Use the union over the required bounded lists, including companions.
Neither dimension counts the axes of a response as new channels.

Use [the two angular representations](Yin_C_F0789_v1.md#statement).
Prescribe a small target loss on each small pool, then take the eligibility loss per exceptional input and the absolute loss of available sites small enough from the dimension bounds there.
Use [the joint sampling of the candidates](Yin_C_F0783_v2.md#sampling) at a sufficiently slowly divergent degree \(b_n\).
The eligibility choices between \(D_1\) and its exterior use [the integrated direction tests](Yin_C_F0786_v1.md#changes), including [the additional test at an outside receiver](Yin_C_F0794_v1.md#supplement).
Use their full formal scalar lists with all required adjugate coefficients.
These are specified by numerical data, before any candidate records, varying only with the prescribed law and diagonal path, independently of level.
They do not require \(\lambda\), the actual sparse terminal entries or a row functional.
For the supplementary test one can check the candidates on the entire proposed graph at the outset and defer freezing the additionally disallowed bits to the time specified there.
Take the clipping parameters sufficiently small for the indicated loss per exceptional input.
The two-endpoint failures of the fit cost \(o(nb_n)\) incidences in probability on the regular square.
They may be treated as deletions after the numerical tests there.
Use the same convention in \(D_0\setminus D_1\) for any additionally applicable fit test.
The preliminary subquadratic exceptions can be charged off \(o(n)\) exceptional inputs first.

Choose the profile allowances, trace costs, fit and domain losses as in [the order of the two physical comparisons](Yin_C_F0792_v1.md#order).
In particular the choice of the initial rank allowances in [the restricted response columns](Yin_C_F0795_v1.md#targets) needs just the above fixed dimensions and the loss of available centers.
Choose the profile extensions for the common set \(D_1\) of [the first direction comparison](Yin_C_F0794_v1.md#fill) on \(D_0\).
On \(D_1\) use the further prescribed-root extension of [the algebraic phase comparison](Yin_C_F0785_v1.md#roots), with the original profile \(\bar h_j\) on this domain.
Call the resulting large deterministic set \(D_2\subset D_1\).
Take the intersection over the finite lists.
It suffices for \(D_2\) to miss an arbitrarily small further fixed fraction of sites, as it will be used to select two **small** pools.
All these sets and the ordinary common profile spaces for the tests can be specified from the numerical data with the indicated upper bounds on their dimensions.
Each loss can be made small enough for its required application by using the corresponding smaller input losses.
In particular the root extensions do not need a bound on the loss outside the domain of the extension in terms of the missed fraction in a later scalar observation.

Choose the allowed missed fraction \(\eta>0\) in (A) for the ordinary widths, before the constants in the prediction menus.
Take two disjoint prospective pools of size \(\lfloor\rho n\rfloor\) in \(D_2\), sampled uniformly without using the upper data, with \(\rho>0\) sufficiently small compared with \(\eta,\chi\) and the reserved upper bound on the ordinary deletion.
Use their **entire union** as \(B\).
Use \(D=D_0\setminus B\) in the ordinary construction.
Choose \(o\in D_2\setminus B\) with the required lower weights at the finitely many ordinary and sparse calculations, using [the common anchor choice](Yin_C_F0788_v1.md#weights).
The choices of \(D_2\) use the common profiles before specializing \(o\), including in the prescribed-root extension.
The ordinary multipliers in (1) are now fixed from the numerical data independently of the upper entries and Gaussian lists.
The [bounded scalar profiles](Yin_C_F0779_v1.md#profiles) suffice for all the physical sources.
The sparse calculations use \(D_0\) and their own numerical choices independently of \(B\), except for the common anchor.
For a fixed possible anchor one may make each such calculation on the full preliminary graph, using no prospective pool.

For the ordinary calculation take a bank of Gaussian tuples as in [the probe estimate](Yin_C_F0784_v1.md#statement).
Use the ordinary omissions \(T_j\) of [the two physical constructions](Yin_C_F0792_v1.md#statement) in order of decreasing \(\omega_j\), allowing changes of all unresolved letters with exactly one endpoint in \(B\).
Take \(U_j\) to be the coordinates on \(D\setminus T_j\).
The omission can use all the bank and the earlier masks.
For a fixed comparison on letter \(j\), the choices through that group are made without the remaining \(j\) bits.
The later masks are not used in that group.
The omissions are sublinear in probability and are independent of spectral level.
By the choices of \(D_0,\rho\) the sum of the codimensions is as stated.
The width and support bounds of the separate sparse comparisons can be enlarged at the same fixed fit with their own smaller observation tolerances.

<a id="pools"></a>
### Available sites and the two cuts

For a fixed mark use the sparse construction with its own omission, all other letters at their actual values, and the independent auxiliary bits of that mark.
It uses the full preliminary graph before restricting to either cut.
Resolve the bits incident to its omission as in (B), and apply any supplementary freezes.
Determine its available sites and the permitted response centers, including the restricted row spaces for the corrections.
The [losses for force sites](Yin_C_F0793_v1.md#separation) and (5) of the restricted response calculation can be taken below the prescribed small fraction.
This is before choosing the common target leaf.
The contractions in the response are common over all terminal entries as formal coefficients.
Use only these available sets for this mark when taking sections.
In particular do not expose the indicators for other marks whose sparse tests used the actual \(j\)-th letter.

With probability tending to one each prospective pool loses at most a small fixed fraction to its corresponding availability test.
Likewise at each exceptional input the positions with too little eligibility occupy at most a small fixed fraction of either prospective pool, apart from the original \(o(n)\) exceptional inputs.
Here are details justifying the choices even if \(\rho\) is much smaller than the absolute losses.
Take \(|D_2|\ge3n/4\).
For a set missing at most \(\chi_0 n\) available sites, uniform sampling leaves at most \(3\chi_0\lfloor\rho n\rfloor\) missing in each pool except with exponentially small probability for any fixed positive \(\chi_0,\rho\).
Use the same hypergeometric bound for an eligibility exclusion of size \(\kappa_0 n\) at each exceptional input.
The union over all inputs is harmless.
For the availability sets, at fixed level one can condition on the data for **all possible anchors**, specifying a set for each by the full sparse calculation independently of the prospective pools.
Apply the sampling bound to every set meeting the size hypothesis, at most a fixed multiple of \(n\) sets.
This does not require the availability estimate to hold simultaneously for all possible anchors.
For the actual choice from the numerical data and \(B\), the high probability estimate follows at that choice by independence of \(B\) from the arrays and the uniform fixed bounds.
Equivalently, if the conditional failure probabilities did not tend uniformly to zero over the allowed numerical choices, a deterministic sequence of such choices would contradict the estimates at those bounds.
For fixed stages the same argument applies to the ordinary comparisons with \(B\) prescribed.

Take an actual primary leaf pool and an actual secondary center pool of half the respective prospective sizes, rounded down, on their available parts.
The fraction of excluded positions at any retained exceptional input due to insufficient eligibility is at most \(6\kappa_0+o(1)\) in either actual pool.
Choose this within the tolerance of the angular representation.
For the common large pool take **all** sites outside \(B\), omitting the sublinear supports required by the two constructions, the initial excessive-loss inputs and the \(o(n)\) large inputs with excessive failures at the fixed small tolerances.
Delete also any required sublinear supports in the small pools.
In the large pool use \(D_1\) for the ordinary inputs and **retain its exterior** as exceptional inputs.
In particular a fixed loss in \(D_1\) has not been charged against \(\eta\).
Use primary centers in the large pool with the primary leaves, and secondary leaves in the large pool with the secondary centers.
The two cuts have disjoint unordered pairs as in [the two-cut calculation](Yin_C_F0755_v1.md#pools).
At a good center forbid the boundedly many center-leaf conflicts in the response prescription.
Use the reverse weights on the remaining good-degree rows.
The two leaves' mutual conflict is charged in the reverse estimate.

Resolve any bits not used in the two products.
All restrictions just used for the current mark can be made before the surviving bits of these products.
In particular the ordinary omissions through the current group, including those of earlier groups, use no such bits.
The sublinear omissions cost \(o(nb_n)\) incidences under the degree cap.
Use the [uniform incidence estimate](Yin_C_F0789_v1.md#incidences) at any needed smaller large-pool loss, with separate bad inputs for each common profile assignment.
All the good-row, representation and return estimates below are used with that quantifier.
No family of unexceptional rows simultaneous for all assignments is required.

<a id="probe"></a>
## Reduction to one failed insertion

Suppose along a subsequence (2) fails with probability bounded below.
Keep one index, mark and class in the bounded lists, passing to further subsequences among their finitely many combinatorial types if needed.
All formulas on the earlier domains use only the \(X\) of (1) on the same sampled member.
By [the bank reduction to a positive event](Yin_C_F0784_v1.md#relative), there is a polarized multilinear part and a pair of coordinate endpoints in \(U_j\) such that at the independently indexed tuple the derivative is larger in modulus than
\[
                            e^{299g_0}\sigma_* ,                     \tag{5}
\]
on an event of probability bounded below.
Here \(\sigma_*\) is the maximum coefficient modulus of that part **before** evaluation on the probes, on its argument domains at the member.
The witness for the failed unprobed test is selected before the uniform tuple index.
This conclusion includes zero \(\sigma_*\).
It uses the estimate for all masks simultaneously on the bank, with the current and earlier masks in their own arguments.
At a fixed mask choice the unprobed coefficients and admissible endpoint derivatives use no bank entries, by (1).
The index can be held through the following comparisons.
We will obtain an upper bound at every pair of current endpoints, so those witnessing (5) need not be fixed by a positive-probability section.

Use the notation of [the physical contraction formula (11)](Yin_C_F0707_v1.md#observations) for the pairing occurrences of this polynomial.
With the respective masks included in the argument columns \(f_\nu,g_\nu\), write
\[
  x_\nu=G\mathcal C f_\nu,\qquad
  y_\nu=G^{\mathsf T}\mathcal R^{\mathsf T}g_\nu,\qquad
  z_{\nu,k}=\binom{x_{\nu,k}}{y_{\nu,k}} .
\]
Keep every identification in the chosen polarization.
Let \(p_\nu\) denote the partial derivatives with respect to the pairing occurrences at the base tuple.
Only the indexed tuple is used for the estimates on actual solutions, as in [the several-mask observation](Yin_C_F0784_v1.md#readings).
In particular its marginal before these selections is the single-tuple law.
No estimate on the physical solutions at every tuple is needed.

<a id="primary"></a>
## The primary representation and the positive section

On the primary leaf pool fix the common vector of the entries of all \(\mathcal T_{\beta,l}^-\) at leaf \(l\).
Use the primary comparison with the actual signed ratio \(q_{l k}=\sigma_j\bar d_{l k}/d_{l k}\) at exceptional centers \(k\) in the large pool and the prescribed \(h_j(l)\bar h_j(k)\) at ordinary ones.
Choose \(\lambda\) in the large set of common primary targets there.
Write
\[
           \kappa_k=h_j(\lambda)p_k^{\rm pri},
                  \qquad p_k^{\rm pri}=\bar h_j(k)\quad(k\in D_1)
\]
using the completed phase on exceptional inputs.
Here and in the secondary calculation extend the phases also to unused sites, keeping the prescribed profile on \(D_1\) and for example one at unused exceptional sites.
These phases satisfy [the short description and observation requirements](Yin_C_F0789_v1.md#menu).
They are fixed before the primary measurement rows are selected.
For \(\mathfrak t={\rm pri},{\rm sec}\) use
\[
         z^{\mathfrak t}_{\nu,k}=
                      (x_{\nu,k},p_k^{\mathfrak t} y_{\nu,k})^{\mathsf T}
\]
in block-column notation.

Select primary rows of all the \(z^{\rm pri}_{\nu,k}\) together, with a fixed number of centers determined by the dimensions.
Use [the successive selection on the large pool](Yin_C_F0755_v1.md#pools) to cover all but the prescribed small fraction by combinations with bounded coefficients.
The fraction of successful ordered tuples has a positive fixed lower bound.
For each such tuple, \(r\in D_2,\ \mu\in D\setminus T_j\) and every required prefix with its \(j\) companion, the stacked blocks
\[
        \binom{(P_{ro}L'_\mu)^+x_{\nu,\mu}}
                     {\bar h_j(r)(P_{ro}L'_\mu)^-y_{\nu,\mu}}          \tag{6}
\]
are a linear combination of the selected rows, with sum of absolute coefficients at most \(e^{g_0}\), common to all occurrences.
To see this apply any linear functional on these blocks.
On the represented sites its original measurements with phase \(p^{\rm pri}_k\) are bounded by a fixed multiple of its largest absolute value on the selected rows.
The loss outside those sites is below \(\eta n\), by the small size of \(B\) and the large-pool tolerance.
Apply (A) with zero prediction and a factor \(\sqrt n\) in the threshold.
Use [the algebraic list estimate](Yin_C_F0785_v1.md#statement) for that phase, which is exactly the required root profile on \(D_1\).
The resulting factor is at most \(e^{g_0}\) since \(h=o(g_0)\), and a zero threshold follows by decreasing positive thresholds.
Finite-dimensional duality gives (6).

We specify the section and probability choices for using the response prescriptions.
Use [the bounded rank and residue comparison](Yin_C_F0630_v1.md#dimensions) with a modulus larger than twice the denominator order times the number of row centers, including one secondary center.
A change on that many row centers between members with the same residue preserves the border width.
Use the actual width with its independent unmasked Gaussian lists and a deterministic sublinear upper schedule.
At equal widths all these lists, the physical coordinates and the probes in (1) are unchanged.
The masks through the current insertion remain fixed on the product.

Use [the Boolean derivative inequality (8)](Yin_C_F0664_v1.md#derivative) for the fixed pairing list and [maximum grouping at one level](Yin_C_F0720_v1.md#corner).
The common equations at the alternative include the homogeneous annihilations for both orientations of each occurrence, the other homogeneous equations of that inequality and its bounded deletions.
The two additional matrix equations impose zero at the assigned secondary leaves as in [the two-leaf comparison](Yin_C_F0631_v1.md#changes).
Use the width in the response prescription for the resulting fixed bounds.
For the primary comparison use [the positive box](Yin_C_F0630_v1.md#grids) and [the packet calculation](Yin_C_F0783_v2.md#packets) with the angular representation on that pool.
We give details on the order since a positive event alone does not control every changed member.

1. For the fixed lower probability in (5) use a smaller fixed lower bound after imposing the preliminary events of probability tending to one.
   Fix a residue and the ordered tuple by averaging, retaining the positive fraction of successful tuples for the chosen \(\lambda\).
   The primary phases and the small-pool vectors for that target were fixed before this comparison.
   Use boundedly many Boolean positions of **packets** for each selected row.
   The degree of the cleared list on this cube depends on the number of row centers and the channel and pairing orders, by the rank bound.
   The fixed grouping length and the positive box constants are independent of the number of symbols in one packet.
2. Use the [primary part of the angular representation](Yin_C_F0789_v1.md#returns) with the resulting positive margin.
   Choose a sufficiently long fixed packet to represent the same target at \(\lambda\) with the prescribed bounded coefficients at each changed position.
   The large-pool failures in the incidence calculation can be taken below the required row margin.
   The two draws per packet use uniform injections from the remaining alphabet of a good row, with the original one-corner marginals.
   The cost for coincident symbols and forbidden partners, including across selected rows, is \(O(1/b_n)\) at these fixed sizes.
   Impose disjoint leaf supports between axes and the required absence of support conflicts.
   Every changed group contains a changed packet.
   This gives (1) in [the physical row test](Yin_C_F0794_v1.md#statement) on each resulting axis with \(\kappa_{h_*}\) at primary center \(h_*\).
   It uses the actual drives even on the ordinary part, by the companion comparison there.
3. Group the primary axes and take the determinant maximizer on the grouped cube.
   For the polarized part \(p\) of pairing degree \(s\) use the maximum of the coefficient moduli of \(\Delta^s p_X\) in the grouping, \(\Delta=\det G^{-1}\).
   With \(F\) the ratio of \(\Delta\) to its value at the base, this gives the bounds \(|F|^s\le1\) and \(|F^s p_{X}(\Omega)|\le n^{O(1)}\sigma_*\) on all corners for the indexed tuple \(\Omega\), with \(\sigma_*\) at that base.
   The argument also covers an identically zero coefficient maximum.
   Use the bounded choices of grouped strings and the maximizing base to take a positive section, retaining (5) at its members.
   Expose the secondary positions meeting the selected primary centers, by averaging.
   This removes at most a fixed number of partners per secondary row and makes the endpoint sets disjoint.
4. The resulting section in the secondary product has a fixed positive lower probability \(p_0\).
   All preceding lower bounds can first be calculated with the smaller initial event probability.
   Take the tolerance of [the reverse failure estimate](Yin_C_F0795_v1.md#weights) small enough for \(p_0\), the fixed labels and the required accuracy in [the sparse return argument](Yin_C_F0773_v2.md#returns).
   The sparse widths and packet lengths are now fixed, so the scalar observation for (B) can use its own sufficiently small tolerance.
   All the preliminary high probability estimates, including the reverse average, are imposed on the original members before the positive section is taken, with those choices.
   The reverse failure bound is for the sum over good centers divided by \(n\).
   It is used at the alternative on that member by reversible counting.
   The conflict loss between leaves is \(O(1/b_n)\).
   Use the bounded comparison labels and constant scores.
   In particular the maximizing base data required for the Boolean derivative comparison are available on returns to the section.
   This order requires no conditional success estimate on a rectangle obtained by fixing a successful section.

<a id="exchange"></a>
## Exchange at the second end

For each primary row \(h_*\) and a successful secondary exchange in the row at \(i\), let \(l\) be the removed leaf, \(u\) the replacement and \(t'\) the alternative.
Write \(K_i=K_i^{\rm new}\) here and \(I_i,\pi_i\) for site insertion and extraction on the physical channels.
Use the primary perturbation at that center in the form
\(I_{h_*}\alpha_0(y)+\beta_0(y)\pi_{h_*}\).
The response at \(t'\) gives, with the homogeneous conditions just specified,
\[
      \pi_i G_{t'}\beta_0(y)=K_i^+ A_j,\qquad
      \alpha_0(y)G_{t'} I_i=\sigma_j\kappa_{h_*} A_j(K_i^-)^{\mathsf T}.
\]
Indeed the two identity drives for a primary increment \(d\) at that row are \(\bar d,\sigma_j d\).
The second identity uses ordinary transpose with no conjugation of the axis parameters.
The choices of \(y\) can be different for different target matrices.

Use the same two resolvent identities as in [the physical exchange calculation](Yin_C_F0777_v1.md#exchange).
For the signed increments \(d_{ik}\) on \(k\in\{l,u\}\) put \(q_{ik}=\sigma_j\bar d_{ik}/d_{ik}\) and write
\[
 \begin{split}
 U_{i,k}&=\sum_\nu p_\nu y_{\nu,k}^{\mathsf T} A_j K_i^+ A_j x_{\nu,h_*},\\
 V_{i,k}&=\sum_\nu p_\nu y_{\nu,h_*}^{\mathsf T}
                                    A_j(K_i^-)^{\mathsf T} A_j x_{\nu,k}.
 \end{split}
\]
The bound at this exchange is
\[
       \left|\sum_{k\in\{l,u\}}d_{ik}
                  (q_{ik} U_{i,k}+\kappa_{h_*} V_{i,k})\right|
                                  \le e^{5g_0}\sigma_* .             \tag{7}
\]
To see the substitution, replace the primary factors at the base by their values at \(t'\) and the resolvent differences across the secondary change.
The annihilations at \(t'\) remove the unperturbed terms, and the two leaf conditions leave just the contributions at \(i\) of the two displayed response identities.
The column coefficient is \(\bar d_{ik}A_j\), the row coefficient \(d_{ik}A_j\).
After multiplying by \(\sigma_j\), the former gives \(d_{ik}q_{ik}\), the latter \(d_{ik}\kappa_{h_*}\) after the transpose identity.
Thus (7) uses the **actual** signed ratios in both orders.
Apply the Boolean inequality with the corner bounds just obtained, absorbing \(e^{C h}\) and polynomial factors into the displayed cost.
The simultaneous response test at the alternative applies to all required choices of \(K_i\), including the pure companions, on this exchange.

For a removed leaf \(l\in D_1\) set \(q^*_{il}=h_j(i)\bar h_j(l)\).
Use also (7) with the pure plus companion, for which the expression in parentheses at \(k\) is \(q_{ik}\omega_j U_{i,k}\).
When \(\omega_j>0\) add this entire relation with coefficient
\[
                        \frac{q^*_{il}-q_{il}}{q_{il}\omega_j}.
\]
The coefficient has modulus at most \(C_8 n\) by [the fitted endpoint bound](Yin_C_F0792_v1.md#statement) and \(|d_{il}|\ge1/n\).
At \(\omega_j=0\) the ratio is exact and the additional term can be omitted.
For an exceptional removed leaf use \(q^*_{il}=q_{il}\) and omit the extra term.
In both cases division by \(d_{il}\) gives a bound \(e^{6g_0}\sigma_*\) for
\[
              q^*_{il} U_{i,l}+\kappa_{h_*} V_{i,l}
                        +a_{ilu} U_{i,u}+b_{ilu}\kappa_{h_*}V_{i,u}.
                                                                    \tag{8}
\]
Here \(a_{ilu},b_{ilu}\) use just the two actual records and numerical data.
For example \(b_{ilu}=d_{iu}/d_{il}\) and \(a_{ilu}=b_{ilu} q_{iu} q^*_{il}/q_{il}\).
This procedure changes the coefficient at the removed leaf inside a relation on **both** leaves.
There is no use of a separate bound at either one.

<a id="prediction"></a>
## The secondary representation and prediction

Use as the common center row \(Y_i\) the entries of all \(K_i^-\) in the indicated list order.
These values at \(\lambda\) use the primary target but do not depend on the primary row \(h_*\).
They precede the surviving secondary bits.
The entries of \(K_i^+\) are constant in \(i\).
Thus the first two terms of (8) are a common linear functional at \(l\) of
\[
                              (q^*_{il},Y_i).
\]
Its coefficients may depend on \(h_*\) and on the actual solution values.
Apply the [secondary representation on a positive fraction](Yin_C_F0789_v1.md#returns) with the [conjugate ratio convention](Yin_C_F0789_v1.md#physical).
In detail divide this row by \(q^*_{il}\), use the ordinary unit \(\bar h_j(i)h_j(l)\) on regular inputs and the conjugate actual ratio on the others, and multiply the represented target back by its target unit.
For a common target \(i_0\) in the secondary pool we obtain the row
\[
                       (h_j(i_0)p^{\rm sec}_l,Y_{i_0}),
                  \qquad p^{\rm sec}_l=\bar h_j(l)\quad(l\in D_1).
\]
Use the extended prescribed values on unused ordinary sites.
The exceptional part uses its own completed list.
In particular it need not agree with the primary list.

The representation holds at a common member of the section on all but a prescribed small fraction of the large pool.
Take that fraction small enough for (A).
The same finite choice covers all target labels, using the required simultaneous reverse conditions and a union at the corresponding smaller reverse tolerance.
It needs at most \(O(n/b_n)\) selected centers and \(O(n/b_n)\) replacement leaves.
Apply the bounded coefficients to (8), using the replacement terms as predictions.
Writing \(i=i_0\) and \(\mathcal J\) for the exchange of orientations, the predicted scalar at \(l\) is
\[
 \begin{split}
  b_{i,l}
     &=\sum_\nu p_\nu (z^{\rm sec}_{\nu,l})^{\mathsf T}
                          \mathcal J D_{i\lambda}z^{\rm pri}_{\nu,h_*},\\
  D_{i\lambda}
     &=\left(h_j(i) A_j K_i^+ A_j,\ h_j(\lambda) B_j K_i^- B_j\right).
 \end{split}                                                         \tag{9}
\]
Indeed the first block after the exchange uses \(h_j(i)p^{\rm sec}_l\) on \(U_{i,l}\).
The other gives \(\kappa_{h_*}V_{i,l}\), using \(B_j=\sigma_j A_j^{\mathsf T}\) twice and \(\sigma_j^2=1\).
The Euclidean error in this prediction is at most \(e^{8g_0}\sigma_*\).

Here are the parameters of the prediction when the secondary vectors depend on the auxiliary construction.
At the replacements \(u\) keep the coefficients of the linear forms on the fixed center entries as unrestricted variables, including their dependence on the selected primary row.
The number per replacement is bounded.
Use [the incidence menu](Yin_C_F0773_v2.md#menu) for the two records in each occurrence and for the selected locations.
Use the [short-block description](Yin_C_F0789_v1.md#menu) for the target phases on the entire large pool.
In particular the conditional disk centers for this use of the angular result are computed from the numerical eligibility laws, independently of any realized selected edges.
The representation coefficients are given on nonsingular minors of bounded size.
The coordinates of the selected centers and target, and the replacement coefficients, use \(O(n/b_n)+O(1)\) variables of bounded local degree in [the rational prediction calculation](Yin_C_F0774_v1.md#application).
The phases themselves need only their separate \(O(\log n)\) real parameters and the prescribed exponential discrete choices.
The incident records of the selected centers and these numerical choices therefore suffice for the menu of the algebraic list estimate.
No formula in those records is required for the actual adaptive center entries.
The predictions are used separately at each primary row on the common tuple.

<a id="assembly"></a>
## Recovering the failed derivative on its prescribed domains

Apply (A) to (9), with the rows given by the blocks
\(p_\nu(\mathcal J D_{i\lambda}z^{\rm pri}_{\nu,h_*})^{\mathsf T}\), the secondary phase list and root \(i=i_0\in D_2\).
Use \(P_{io}=R'_i H_1\) from (4).
For each \(k\in D\setminus T_j\) this replaces \(z^{\rm sec}_{\nu,l}\) by the block in (6) at \(r=i,\ \mu=k\), with the indicated prefix.
It gives an absolute bound \(e^{9g_0}\sigma_*\) for the resulting scalar without a prediction, at all selected primary rows.
Use a decreasing threshold if \(\sigma_*=0\).
Now apply (6) at \(r=\lambda\in D_2\) with \(P_{\lambda o}=R'_\lambda H_2\), which is allowed by its companion property.
The common coefficients there apply to all occurrences simultaneously.
Putting
\[
           H_{ik}=R'_i H_1 L'_k,\qquad
                   T_{\lambda\mu}=R'_\lambda H_2 L'_\mu ,
\]
we obtain, for every \(k,\mu\) in the current mask,
\[
 \left|\sum_\nu p_\nu(H_{ik}z_{\nu,k})^{\mathsf T}\mathcal J
                N_j K_i^{\rm new} N_j T_{\lambda\mu} z_{\nu,\mu}\right|
                                      \le e^{20g_0}\sigma_* .         \tag{10}
\]
The two root values \(\bar h_j(i),\bar h_j(\lambda)\) cancel the two units multiplying the channel products in (9), respectively, because of the exchange \(\mathcal J\).
The endpoints \(k,\mu\) only need the domain of the current insertion, regardless of earlier masks.
All these estimates use the same member, including in the case where the earlier masks differ.

For the specified summand \(C\) the physical coefficient is
\[
 (\mathcal B'_k)^{-1}\mathbf J C\mathbf J^{\mathsf T}(S'_\mu)^{-1}
   =\Phi(L'_k)\Phi(S^a)^{-1}\mathbf J C\mathbf J^{\mathsf T}
                                      (S^a)^{-1} L'_\mu ,
\]
by [the active extraction identity (2)](Yin_C_F0779_v1.md#argument) and its flip.
The middle anchor map is exactly the one expanded in (4).
This realizes the displayed coefficient by the matrices
\(\Phi(H_{ik}) N_j K_i^{\rm new} N_j T_{\lambda\mu}\) in (10).
By the physical contraction identity and the product rule for the pairing occurrences, the derivative on the indexed tuple is bounded at every coordinate endpoint pair by \(e^{22g_0}\sigma_*\), including the fixed factor \(1/2\).
It contradicts (5) on the retained section.

All uses of the estimates for the physical equations and the response ranks were at their original marginals before taking the sections.
The unit profiles prescribed on \(D_1\) leave a common choice of roots \(i,\lambda\) in \(D_2\) for the two different phase lists.
Only these two root evaluations and their corresponding current mask were required for (10).
The contradiction proves (2) for the finite ordered list.

## Current assessment

[Selected decision](#decision-ordered-physical-tests-reviewed)

## Assessment history

### Decision ordered-physical-tests-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:19 |
| status | open |
| reason | The candidate uses one group per mark on the same inverse, with distinct primary and secondary phase lists and predictions on whole exchanges. Independent verification is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered tests](#statement) | All prescribed relative bounds for the same uncompressed inverse with the indicated domain for each argument. |
| argument | [Generation](#argument) | One marked letter on each output summand, with protected outer actions and the right terminal crossing. |
| argument | [Order](#parameters) | Site loss, domains and probes chosen before individual comparison events. |
| argument | [Cuts](#pools) | Full sparse preparations, sampling prospective sets, and conditioning for one current mark. |
| argument | [Failed insertion](#probe) | One indexed tuple with the existing masks held fixed through the actual changes. |
| argument | [Primary measurements](#primary) | Representation, homogeneous constraints, packet margin and positive box. |
| argument | [Actual exchange](#exchange) | Signed two-endpoint formula and use of the pure plus estimate on the entire relation. |
| argument | [Prediction](#prediction) | Secondary measurements with a separate completed phase list and a bounded description. |
| argument | [Assembly](#assembly) | Two readings at the prescribed roots and the derivative on all current coordinate endpoints. |
| support | [the singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations through fixed affine realizations. |
| dependency | [diagonal density](Yin_C_F0628_v1.md#actions) | Physical groups, active and silent copies and diagonal density. |
| dependency | [conditioned diagonal path](Yin_C_F0722_v1.md#diagonal) | Subsequences with the small reassigned diagonals and actual full pencils. |
| dependency | [paired inputs on the noisy and active corners](Yin_C_F0767_v1.md#statement) | Reference selectors, paired corners and bounded inverses. |
| dependency | [ordinary and sparse physical readings](Yin_C_F0793_v1.md#statement) | Two terminal readings with the ordinary companion hypothesis and the nonconflicting sparse support. |
| dependency | [four lists for the adjusted maps](Yin_C_F0779_v1.md#statement) | Augmented maps and their finite lists, bounded expansions and conversion costs. |
| dependency | [bordered inverse formula](Yin_C_F0767_v1.md#reverse) | Right inverse on the noisy corner, including at the continued site parameters. |
| dependency | [the transversely bordered inverse](Yin_C_F0659_v1.md#slots) | Actual inverse with the independent border lists. |
| dependency | [the direction construction](Yin_C_F0707_v1.md#directions) | Directions obtained from mutually inverse corner maps and the finite input lists. |
| dependency | [local marked products](Yin_C_F0694_v1.md#words) | Local invertible direction between selected copies. |
| dependency | [the fit](Yin_C_F0772_v1.md#allowance) | Common fit with positive rank allowances and the weights for ordering. |
| dependency | [ordered derivative tests (2)](Yin_C_F0781_v1.md#statement) | Derivative list, variable domains and fixed rank parameters. |
| dependency | [the signed local tuple](Yin_C_F0653_v1.md#signed) | Classes on the two orientations and the class of the flip. |
| dependency | [the class decomposition](Yin_C_F0777_v1.md#classes) | Class decomposition and individual diagonal spanning argument used with the new targets. |
| dependency | [the response targets](Yin_C_F0795_v1.md#statement) | Prescriptions on the identity responses at the actual alternative, at the joint list width. |
| dependency | [the restricted response columns](Yin_C_F0795_v1.md#targets) | Common restrictions, center loss, companion targets and their dependence on the chosen leaf. |
| dependency | [endpoint assertion on products](Yin_C_F0795_v1.md#paths) | Products with the right noise and their polynomial path costs. |
| dependency | [sparse terminal span](Yin_C_F0793_v1.md#paths) | Numerical terminals with constant plus component and full span on each diagonal copy. |
| dependency | [the pure generator (17)](Yin_C_F0758_v1.md#paths) | Pure companion of a displayed ordinary occurrence. |
| dependency | [the two angular representations](Yin_C_F0789_v1.md#statement) | Two products, target accuracies on the small and large sets and the conditional direction data. |
| dependency | [the joint sampling of the candidates](Yin_C_F0783_v2.md#sampling) | Actual candidate differences, fair choices and marginal laws. |
| dependency | [the integrated direction tests](Yin_C_F0786_v1.md#changes) | Uniform supplementary tests with losses measured per exterior label. |
| dependency | [the additional test at an outside receiver](Yin_C_F0794_v1.md#supplement) | Formal profiles of the receiver and eligibility before specialization. |
| dependency | [the order of the two physical comparisons](Yin_C_F0792_v1.md#order) | Order of the fixed parameters for ordinary and sparse comparisons. |
| dependency | [the first direction comparison](Yin_C_F0794_v1.md#fill) | Common domain for the completed first directions on the prescribed level. |
| dependency | [the algebraic phase comparison](Yin_C_F0785_v1.md#roots) | Prescribed roots on a smaller subset of the domain with given phases. |
| dependency | [the common anchor choice](Yin_C_F0788_v1.md#weights) | Choice after the numerical estimates, including simultaneous lower weights. |
| dependency | [bounded scalar profiles](Yin_C_F0779_v1.md#profiles) | Deterministic site multipliers independent of the sampled letters and probes. |
| dependency | [the probe estimate](Yin_C_F0784_v1.md#statement) | Bank of tuples available before the ordered omissions. |
| dependency | [the fitted endpoint bound](Yin_C_F0792_v1.md#statement) | Two constructions, the timing of the omissions and the error on each changing interior pair. |
| dependency | [losses for force sites](Yin_C_F0793_v1.md#separation) | Initial availability of sparse supports independent of the conflict threshold. |
| dependency | [the successive selection on the large pool](Yin_C_F0755_v1.md#pools) | Choice of primary rows and disjoint cuts using the common large pool. |
| dependency | [uniform incidence estimate](Yin_C_F0789_v1.md#incidences) | Separate bad inputs for each common profile assignment. |
| dependency | [the bank reduction to a positive event](Yin_C_F0784_v1.md#relative) | Detection of a failed coefficient despite probe-dependent masks. |
| dependency | [the physical contraction formula (11)](Yin_C_F0707_v1.md#observations) | Contraction through the physical inverse with the two paired components. |
| dependency | [the several-mask observation](Yin_C_F0784_v1.md#readings) | One marginal probe tuple for the actual solution estimates with multiple masks. |
| dependency | [short-block description](Yin_C_F0789_v1.md#menu) | Short description of both phase lists and the corresponding prediction coordinates. |
| dependency | [the algebraic list estimate](Yin_C_F0785_v1.md#statement) | Admissible phases and their observation on the prescribed root set. |
| dependency | [the bounded rank and residue comparison](Yin_C_F0630_v1.md#dimensions) | Keeping the actual border width on the compared members. |
| dependency | [the Boolean derivative inequality (8)](Yin_C_F0664_v1.md#derivative) | Common homogeneous constraints, bounded deletions and the derivative on the Boolean cube. |
| dependency | [maximum grouping at one level](Yin_C_F0720_v1.md#corner) | Simultaneous choice of determinant maximum and relative bound for the polarized part. |
| dependency | [the two-leaf comparison](Yin_C_F0631_v1.md#changes) | Two additional homogeneous conditions at the secondary leaves. |
| dependency | [the positive box](Yin_C_F0630_v1.md#grids) | Positive section on fixed groups of axes. |
| dependency | [the packet calculation](Yin_C_F0783_v2.md#packets) | Packet alphabets, conflicts and cost at fixed lengths. |
| dependency | [secondary representation on a positive fraction](Yin_C_F0789_v1.md#returns) | Primary packets at the common target and secondary return with separate accuracies. |
| dependency | [the physical row test](Yin_C_F0794_v1.md#statement) | Actual drives, common packet coefficients and regular companion correction. |
| dependency | [the reverse failure estimate](Yin_C_F0795_v1.md#weights) | Small mean failure at the exchanged member, chosen after the positive margin. |
| dependency | [the sparse return argument](Yin_C_F0773_v2.md#returns) | Reversible counting with good rows and the finite set of centers and replacements. |
| dependency | [the physical exchange calculation](Yin_C_F0777_v1.md#exchange) | Two resolvent identities and their physical endpoint factors, using the new two ratios here. |
| dependency | [conjugate ratio convention](Yin_C_F0789_v1.md#physical) | Secondary normalization and correction of the whole exchange relation. |
| dependency | [the incidence menu](Yin_C_F0773_v2.md#menu) | Discrete incidence choices at the selected centers and replacements. |
| dependency | [the rational prediction calculation](Yin_C_F0774_v1.md#application) | Rational degrees with the additional sublinear group of prediction variables. |
| dependency | [the active extraction identity (2)](Yin_C_F0779_v1.md#argument) | Left and right physical maps at the chosen direction. |

### Decision ordered-physical-tests-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:29 |
| status | proved |
| reason | The independent review verifies the ordered test on the full inverse including zero norms, the two phase lists and the selection order. The local selector wording now specifies the small-shift projection checked in the review before the remaining-corner projection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered tests](#statement) | All prescribed relative bounds for the same uncompressed inverse with the indicated domain for each argument. |
| argument | [Generation](#argument) | One marked letter on each output summand, with protected outer actions and the right terminal crossing. |
| argument | [Order](#parameters) | Site loss, domains and probes chosen before individual comparison events. |
| argument | [Cuts](#pools) | Full sparse preparations, sampling prospective sets, and conditioning for one current mark. |
| argument | [Failed insertion](#probe) | One indexed tuple with the existing masks held fixed through the actual changes. |
| argument | [Primary measurements](#primary) | Representation, homogeneous constraints, packet margin and positive box. |
| argument | [Actual exchange](#exchange) | Signed two-endpoint formula and use of the pure plus estimate on the entire relation. |
| argument | [Prediction](#prediction) | Secondary measurements with a separate completed phase list and a bounded description. |
| argument | [Assembly](#assembly) | Two readings at the prescribed roots and the derivative on all current coordinate endpoints. |
| support | [the singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations through fixed affine realizations. |
| dependency | [diagonal density](Yin_C_F0628_v1.md#actions) | Physical groups, active and silent copies and diagonal density. |
| dependency | [conditioned diagonal path](Yin_C_F0722_v1.md#diagonal) | Subsequences with the small reassigned diagonals and actual full pencils. |
| dependency | [paired inputs on the noisy and active corners](Yin_C_F0767_v1.md#statement) | Reference selectors, paired corners and bounded inverses. |
| dependency | [ordinary and sparse physical readings](Yin_C_F0793_v1.md#statement) | Two terminal readings with the ordinary companion hypothesis and the nonconflicting sparse support. |
| dependency | [four lists for the adjusted maps](Yin_C_F0779_v1.md#statement) | Augmented maps and their finite lists, bounded expansions and conversion costs. |
| dependency | [bordered inverse formula](Yin_C_F0767_v1.md#reverse) | Right inverse on the noisy corner, including at the continued site parameters. |
| dependency | [the transversely bordered inverse](Yin_C_F0659_v1.md#slots) | Actual inverse with the independent border lists. |
| dependency | [the direction construction](Yin_C_F0707_v1.md#directions) | Directions obtained from mutually inverse corner maps and the finite input lists. |
| dependency | [local marked products](Yin_C_F0694_v1.md#words) | Local invertible direction between selected copies. |
| dependency | [the fit](Yin_C_F0772_v1.md#allowance) | Common fit with positive rank allowances and the weights for ordering. |
| dependency | [ordered derivative tests (2)](Yin_C_F0781_v1.md#statement) | Derivative list, variable domains and fixed rank parameters. |
| dependency | [the signed local tuple](Yin_C_F0653_v1.md#signed) | Classes on the two orientations and the class of the flip. |
| dependency | [the class decomposition](Yin_C_F0777_v1.md#classes) | Class decomposition and individual diagonal spanning argument used with the new targets. |
| dependency | [Local selector](Yin_C_F0767_v1.md#active) | Input projection with the prescribed exact diagonal blocks at the current shifts. |
| dependency | [Spectral projection at the small shift](Yin_C_F0694_v1.md#selectors) | Lift of the zero-shift prescription before restricting to the remaining corner, as checked in the review. |
| dependency | [the response targets](Yin_C_F0795_v1.md#statement) | Prescriptions on the identity responses at the actual alternative, at the joint list width. |
| dependency | [the restricted response columns](Yin_C_F0795_v1.md#targets) | Common restrictions, center loss, companion targets and their dependence on the chosen leaf. |
| dependency | [endpoint assertion on products](Yin_C_F0795_v1.md#paths) | Products with the right noise and their polynomial path costs. |
| dependency | [sparse terminal span](Yin_C_F0793_v1.md#paths) | Numerical terminals with constant plus component and full span on each diagonal copy. |
| dependency | [the pure generator (17)](Yin_C_F0758_v1.md#paths) | Pure companion of a displayed ordinary occurrence. |
| dependency | [the two angular representations](Yin_C_F0789_v1.md#statement) | Two products, target accuracies on the small and large sets and the conditional direction data. |
| dependency | [the joint sampling of the candidates](Yin_C_F0783_v2.md#sampling) | Actual candidate differences, fair choices and marginal laws. |
| dependency | [the integrated direction tests](Yin_C_F0786_v1.md#changes) | Uniform supplementary tests with losses measured per exterior label. |
| dependency | [the additional test at an outside receiver](Yin_C_F0794_v1.md#supplement) | Formal profiles of the receiver and eligibility before specialization. |
| dependency | [the order of the two physical comparisons](Yin_C_F0792_v1.md#order) | Order of the fixed parameters for ordinary and sparse comparisons. |
| dependency | [the first direction comparison](Yin_C_F0794_v1.md#fill) | Common domain for the completed first directions on the prescribed level. |
| dependency | [the algebraic phase comparison](Yin_C_F0785_v1.md#roots) | Prescribed roots on a smaller subset of the domain with given phases. |
| dependency | [the common anchor choice](Yin_C_F0788_v1.md#weights) | Choice after the numerical estimates, including simultaneous lower weights. |
| dependency | [bounded scalar profiles](Yin_C_F0779_v1.md#profiles) | Deterministic site multipliers independent of the sampled letters and probes. |
| dependency | [the probe estimate](Yin_C_F0784_v1.md#statement) | Bank of tuples available before the ordered omissions. |
| dependency | [the fitted endpoint bound](Yin_C_F0792_v1.md#statement) | Two constructions, the timing of the omissions and the error on each changing interior pair. |
| dependency | [losses for force sites](Yin_C_F0793_v1.md#separation) | Initial availability of sparse supports independent of the conflict threshold. |
| dependency | [the successive selection on the large pool](Yin_C_F0755_v1.md#pools) | Choice of primary rows and disjoint cuts using the common large pool. |
| dependency | [uniform incidence estimate](Yin_C_F0789_v1.md#incidences) | Separate bad inputs for each common profile assignment. |
| dependency | [the bank reduction to a positive event](Yin_C_F0784_v1.md#relative) | Detection of a failed coefficient despite probe-dependent masks. |
| dependency | [the physical contraction formula (11)](Yin_C_F0707_v1.md#observations) | Contraction through the physical inverse with the two paired components. |
| dependency | [the several-mask observation](Yin_C_F0784_v1.md#readings) | One marginal probe tuple for the actual solution estimates with multiple masks. |
| dependency | [short-block description](Yin_C_F0789_v1.md#menu) | Short description of both phase lists and the corresponding prediction coordinates. |
| dependency | [the algebraic list estimate](Yin_C_F0785_v1.md#statement) | Admissible phases and their observation on the prescribed root set. |
| dependency | [the bounded rank and residue comparison](Yin_C_F0630_v1.md#dimensions) | Keeping the actual border width on the compared members. |
| dependency | [the Boolean derivative inequality (8)](Yin_C_F0664_v1.md#derivative) | Common homogeneous constraints, bounded deletions and the derivative on the Boolean cube. |
| dependency | [maximum grouping at one level](Yin_C_F0720_v1.md#corner) | Simultaneous choice of determinant maximum and relative bound for the polarized part. |
| dependency | [the two-leaf comparison](Yin_C_F0631_v1.md#changes) | Two additional homogeneous conditions at the secondary leaves. |
| dependency | [the positive box](Yin_C_F0630_v1.md#grids) | Positive section on fixed groups of axes. |
| dependency | [the packet calculation](Yin_C_F0783_v2.md#packets) | Packet alphabets, conflicts and cost at fixed lengths. |
| dependency | [secondary representation on a positive fraction](Yin_C_F0789_v1.md#returns) | Primary packets at the common target and secondary return with separate accuracies. |
| dependency | [the physical row test](Yin_C_F0794_v1.md#statement) | Actual drives, common packet coefficients and regular companion correction. |
| dependency | [the reverse failure estimate](Yin_C_F0795_v1.md#weights) | Small mean failure at the exchanged member, chosen after the positive margin. |
| dependency | [the sparse return argument](Yin_C_F0773_v2.md#returns) | Reversible counting with good rows and the finite set of centers and replacements. |
| dependency | [the physical exchange calculation](Yin_C_F0777_v1.md#exchange) | Two resolvent identities and their physical endpoint factors, using the new two ratios here. |
| dependency | [conjugate ratio convention](Yin_C_F0789_v1.md#physical) | Secondary normalization and correction of the whole exchange relation. |
| dependency | [the incidence menu](Yin_C_F0773_v2.md#menu) | Discrete incidence choices at the selected centers and replacements. |
| dependency | [the rational prediction calculation](Yin_C_F0774_v1.md#application) | Rational degrees with the additional sublinear group of prediction variables. |
| dependency | [the active extraction identity (2)](Yin_C_F0779_v1.md#argument) | Left and right physical maps at the chosen direction. |
| review | [Independent review](../audits/reviews/Yin_R_F0800_v1.md#finding) | Independent review of the ordered derivative estimates with arbitrary entry directions and strict flags. |
