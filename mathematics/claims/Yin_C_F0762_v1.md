---
author: Yin
---

# Arbitrary entry laws on singular sizes with noise on every strict layer

<a id="statement"></a>
## The limit without an angle or rate condition

In the [singular evaluation question of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take a fixed affine realization
\[
           M_z=\begin{pmatrix}D-zI_m&C\\ B&Q\end{pmatrix},\qquad
           R_n=D(W)-C(W)Q(W)^\dagger B(W),\qquad
           R_\infty=D(s)-C(s)Q(s)^{-1}B(s).
\]
Here \(Q\) has order \(q\), \(s\) is a free standard semicircular family in a finite von Neumann algebra with a faithful normal trace, and \(Q(s)\) is injective.
Use its affiliated inverse and the actual Moore–Penrose inverse at each finite size.
Assume every strict layer of [the three-group flags](Yin_C_F0628_v1.md#actions) \(Q^*,M_z,Q^*\) carries noise, including any constant layer, with the generic spectral parameter for \(M_z\).
Arbitrary multiplicities and extensions between layers are allowed.

Take the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\) on the matrix scale.
Assume (L-off) and (D-trunc).
There are no restrictions on pseudovariances, angular supports or dependence between the real and imaginary parts at one position.
No lower bound is imposed on the rate of decay in the two hypotheses or on the probability of invertibility of a sampled denominator.

Then the eigenvalue probabilities of \(R_n\) converge weakly in probability through all sizes to the Brown probability of \(R_\infty\), with algebraic multiplicities, masses \(1/(mn)\) and normalized free output trace.
Their mean probabilities converge weakly.
The logarithmic potentials after subtracting their respective unit disk averages converge in probability in all local \(L^v,\ 1\le v<\infty\), with convergence to zero of every positive finite moment of the norm errors on fixed disks.
These conclusions hold under any coupling across sizes.
They concern the fixed realization, and the proof uses the noise on every layer in both individual equations.

<a id="argument"></a>
<a id="separation"></a>
## Three phase data with different uses

We extend [the probability comparison on pair-dependent lines](Yin_C_F0761_v1.md#statement).
For an upper law on a line, the phase ratio of every nonzero change of that entry is already fixed by its position.
For general laws the proof needs three separate quantities.

1. In validating the measured equations on almost all pairs we use one deterministic phase from the law at each pair.
2. In choosing one deterministic unitary \(H_j\) on the sites for each letter we use the preceding phases only.
3. In the actual changes and in each separate internal experiment we use ratios from the two candidates in **that experiment**.
   We compare each to the site ratios from \(H_j\) by a direct bound on the changes in the original entries.

In particular the proof never replaces the observed array by a matrix on the lines picked in step 1.
The coefficients in the fit can be unbounded, so qualitative proximity of two phase families would not be sufficient for this use.

Pass to further conditional subsequences by [the diagonal reduction](Yin_C_F0722_v1.md#diagonal).
Indeed one may first use the one-size product of the given diagonal and upper laws and then, along any subsequence, pass to a further one where the average truncated squared diagonals tends to zero almost surely.
At every such path reassign \(o(n)\) initial sites to zero in the diagonal tests so that the resulting real entries \(w_{j,i}\) satisfy \(\max_{i,j}|w_{j,i}|\to0\).
Use \(W^\circ_j\) for the actual matrix with its diagonal removed and put
\[
             W_j^\sharp=W_j^\circ+\operatorname{diag}_i w_{j,i}.
\]
These choices are independent of all the upper records.
Include the reassigned sites in the initial omissions, so every retained equation of the actual inverse has this diagonal.
We keep the physical \(W\) in the inverses, the completion and the determinant comparison.
The deterministic truncation of the diagonal on a fixed path changes ranks by \(o(n)\) in every fixed affine pencil and its transpose.

For \(i<k\) let \(\Delta\) be the difference of two independent copies of \(W_{j,ik}\).
Use [the weighted direction median](Yin_C_F0584_v1.md#switch) **before** choosing the sign.
More precisely let \(a^0_{ik,j}\) be the projection to the unit circle of the two coordinate medians of \(\bar\Delta/\Delta\) under the probability law weighted by
\[
           |\Delta|^2{\bf1}_{1/n\le|\Delta|\le 2\gamma_n}
\]
and normalized by its total mass.
Use the cited tie convention and define reversed entries by conjugation.
Take \(\gamma_n\downarrow0\) sufficiently slowly to have mass \((2+o(1))/n\) off \(o(n^2)\) pairs.
This uses centering, the absolute second moments and (L-off), since the lower cutoff loses at most \(1/n^2\) and the upper tail is bounded by the two individual tails times a fixed constant.
Set a unit value on the excluded pairs.
These are the phases in the [unsigned validation argument](Yin_C_F0674_v1.md#sites), which uses no closeness to a constant phase.

For each letter choose \(\sigma_j\in\{1,-1\}\) by the majority of the signs of the real parts of \(a^0_{ik,j}a^0_{kl,j}a^0_{li,j}\) on distinct triples, using the conventions of [the phase selection](Yin_C_F0756_v1.md#gauges).
Apply the deterministic quantile and median construction there to
\[
          q^0_{ik,j}=\sigma_j a^0_{ik,j},\qquad
          H_j=\operatorname{diag}_i h_j(i)
\]
with \(H_j\) denoting the resulting unitary.
The deterministic conclusion of (8) there uses only conjugate symmetry, modulus one and the majority rule.
Equivalently each \(a^0\) can be written as \(\bar\chi/\chi\) for some unit \(\chi\) when applying that deterministic calculation.

<a id="fit"></a>
## Fit on the strict upper data

Apply the [linear fit (2)–(4)](Yin_C_F0756_v1.md#statement) to
\[
      F_j=\sigma_j(W_j^\circ)^{\mathsf T} H_j-H_j W_j^\circ .
\]
Here is why its probabilistic assertions hold for arbitrary complex laws.
In the [matching argument](Yin_C_F0756_v1.md#matching) the magnitudes thresholded are the actual \(|(F_j-F_j')_{ik}|\).
After conditioning on unordered copies of this letter at a pair one has just a single fair swap, for complex entries as well.
On the disjoint matching square the swapped position alone changes the row by that complex scalar times the coefficient.
If both versions are within the row tolerance, division by the complex difference gives the same distance estimate for a coordinate unit vector.
The projection trace and the polynomial tests in real and imaginary parts are unchanged.
The test for the deterministic sum of failure probabilities uses only two fresh copies and the triangle inequality.
Thus the deterministic erasures, cutoffs \(t_j\ge0\), representative entries and the summable endpoint estimates follow without any line hypothesis.
In particular the early choice of the sign affects no validation probability.

For [the joint coordinate and diagonal construction](Yin_C_F0756_v1.md#coordinates) we have exactly
\[
          F_j^{\mathsf T}=-\sigma_j F_j,\qquad
          |(F_j)_{ik}|\le2|W_{j,ik}|,\qquad
          \mathbb E(F_j)_{ik}=0 .
\]
These assertions hold for the two terms from the **same** entry because they use Hermitian reflection.
They give all the Hilbert–Schmidt, tail, signed and failed-edge bounds used in that construction.
The remaining calculation with a maximum-volume basis on each bounded ball is deterministic and over complex coefficients.
Consequently we have the same bounded matrix \(P\), small deterministic diagonals \(C_j\), fitted terms \(D_j=(\sigma_j-1)H_j C_j\) and actual decomposition
\[
           F_j=D_j+\sum_b P_{bj}Y_b+\mathcal L_j,                     \tag{1}
\]
with precisely the rank and output space assertions of that fit, and the same estimates for every combination at every positive threshold.
Here \(\mathcal L_j\) denotes a remainder of sublinear rank.
The only matrices in the list \(Y_b\) without a fixed norm bound are the designated \(F_j\)'s.
They satisfy the same positive logarithmic tail condition in probability by their second moments.

For any oriented change \(d\ne0\) in the \(ik\) position of letter \(j\) in **either** candidate experiment define
\[
             q(d)=\sigma_j\bar d/d,\qquad
             \omega_j=\min(t_j,1).
\]
On pairs outside the erasure whose two candidates pass the edge test, subtraction gives
\[
       |\sigma_j\bar d\,h_j(k)-h_j(i)d|\le 2t_j,\qquad
       |q(d)-h_j(i)/h_j(k)|\le C n\omega_j
                             \quad (|d|\ge1/(3n)).                    \tag{2}
\]
The second inequality uses the trivial bound two if \(t_j>1\).
The reversed change has the conjugate ratio.
The loss of candidate positions remains \(o(n^2)\) in probability by [the two record experiments](Yin_C_F0758_v1.md#regular), since they have the stated domination on whole entries.
There is no assertion relating \(q(d)\) to the deterministic \(q^0_{ik,j}\) in (2).

<a id="transfer"></a>
## Transport and the diagonal in the paired equation

Use [the two measured equations and (9)–(11)](Yin_C_F0758_v1.md#transport) with the actual \(W^\sharp\) and its signed transpose \(Z^\sharp\).
Choose the deterministic signs and site phases as above.
The first preparation, the estimates on a single orientation and the two transfers use arbitrary Hermitian entries under the standing array hypotheses.
In particular the physical inverse has only supplied the measured columns, and neither of its actual norms is bounded in this argument.
The localized observations in [the transfer proof](Yin_C_F0758_v1.md#argument) use the vertical injection of the noise maps on the full dual, the singular laws of the original and transposed tuples and of the fixed principal complements, and the same vector and tall rectangle estimates on the independent upper entries.
The reassignment has sublinear rank, and the uniformly small remaining real diagonal makes an operator norm error tending to zero in these fixed-threshold tests.
In the source equations and filter, where the tolerance is not fixed, retain the actual diagonal on the retained rows and use ordinary old diagonal terms.
Specifically the [individual linear-precision calculation](Yin_C_F0683_v1.md#transport) uses the actual diagonal in each ordinary equation and the full Hermitian marginal law, including in its source variation.
The arbitrary phase version of the [site validation](Yin_C_F0671_v1.md#validation) ignores the diagonal on its disjoint rectangles.
No single-entry direction is required there beyond the median argument verified above.

One change in the observation menus must also be made.
Besides deterministic \(p_l\) for the two end observations, allow the [one-incident-site lists](Yin_C_F0631_v1.md#row) when \(Z_0=0\) in (9).
Each such list is given by the records incident to one prescribed site.
The number of possible labels is polynomial before seeing those records.
Take that site out of the fresh restrictions in the two transfers and expose all its incident records in each fixed experiment.
This costs only a bounded rank in additions to the old variables and a bounded number of extra omitted observations, as in the incident phase version of the individual calculation.
All row and column restrictions of the fresh independent rectangles avoid this site.
The conditional count for each prescribed choice therefore still uses the original independent upper laws on those rectangles and absorbs the polynomial choices.
The localized observation norm is unchanged by the unit phases.
The full intertwining equation is needed only modulo sublinear rank, and the observation itself only off \(o(n)\) exceptional roots.
In particular no entrywise bound at the one exposed site is inferred from this step.
In the last observation on the second system the phase drops out of the tolerance and multiplies only the prediction space, which is zero for this new menu.
For nonzero predictions use the earlier deterministic phases and the same restrictions on the exposed prediction centers.
Thus this extra list never increases the family of output spaces needed for the rank approximation.

In the notation of [the bilinear forms (12)–(15)](Yin_C_F0758_v1.md#forms), on disjoint rectangles the relation with site maps \(R_i,D_i\) gives
\[
      v_i(A_j C,T)=q^0_{ik,j}\,u_k(C,T B_j)
                   +O(\theta e^{K_1 h}),\qquad h=(\log n)^3,           \tag{3}
\]
off \(o(n^2)\) pairs.
Here \(A_j\) is the original channel coefficient, \(B_j=\sigma_j A_j^{\mathsf T}\), and the \(D_i\) in the site maps are distinct from the fitted diagonal matrices \(D_j\) in (1).
Indeed the coefficient on the reflected entry is \(\sigma_j u_k(C,T B_j)\), so the unsigned validation uses exactly the phase displayed in (3).
The arbitrary site weights may depend on the whole sample, including the incident observations.
The deterministic phase selection gives (13) with bilinear forms \(d_j(C,T)\), linear precision and no bound on their sizes.
Use the individual right inverses there to replace the two site maps by combinations of \(h_j(i)\), including on the exceptional sites at the same rank cost.
These replacements use the linear forms on the entire algebras and are unchanged by the extra small diagonal.

For clarity fix arguments \(C,T\), abbreviate \(d_j=d_j(C,T)\), and let
\[
           b_i=v_i(A_0 C,T)-u_i(C,T B_0).
\]
The full equation after substitution gives
\[
  \operatorname{diag}_i\left(b_i-\sum_j(\sigma_j-1)h_j(i) w_{j,i} d_j\right)
                    \ \doteq\ \sum_j d_j F_j .                       \tag{4}
\]
As in the paired comparison, \(\doteq\) means a sublinear rank error plus operator norm error at most \(\theta e^{K_2 h}\) for a fixed \(K_2\).
The off-diagonal entries are exactly those of (14) there, using \(W^\circ\).
For the diagonal the extra term on the right before transposition to the left is
\(\sum_j(\sigma_j u_i(C,T B_j)-v_i(A_j C,T))w_{j,i}\).
Substitution of the two common forms gives the displayed signs.
It costs only the stated error since the \(w_{j,i}\) are bounded and the exceptional sites contribute diagonal rank.
This step would not permit dropping the terms in \(w_{j,i}\) on the basis of smallness alone.

Choose the deterministic rank allowance of the linear fit after these estimates, including all the lost ranks as in the paired comparison.
The estimate of that fit treats any diagonal, so (4) gives
\[
  \|P d\|\le\theta e^{K_3 h},\qquad
  b_i=\sum_j(\sigma_j-1)h_j(i)c_j(i)d_j+O(\theta e^{K_3 h}),\qquad
                  c_j(i)=w_{j,i}+(C_j)_{ii} ,                        \tag{5}
\]
with a further \(o(n)\) exceptional sites in the second assertion.
Here \(d=(d_j)_j\).
Consequently the drift relation is (15) there with
\[
           A_0(i)=A_0+\sum_j c_j(i) A_j,\qquad
                   B_0(i)=B_0+\sum_j \sigma_j c_j(i) B_j .
\]
Indeed the two added drift terms contribute
\(\sum_j(1-\sigma_j)h_j(i)c_j(i)d_j\) to the difference.
After conditioning, all the profile functions needed for the deterministic removal in that argument are still fixed, with \(c_j(i)\to0\) uniformly.
This applies also to the positive signs, for which \(C_j=0\) but \(w_{j,i}\) need not vanish.

Use [the paired generators (16) and products (18)](Yin_C_F0758_v1.md#paths).
Nothing changes in the estimates on a path or in the flip.
The center identity (19) uses the new \(N_0(i)\) and now has
\[
                        V_j^{\rm site}=W_j^\circ-C_j .              \tag{6}
\]
To see this on the plus orientation, the shift on the diagonal and (6) restore \(W^\sharp_j\).
On the minus orientation use (1) at \(i,k\), with the coefficient \(h_j(k)^{-1} B_j\) on the \(j\)-th residual and the corresponding rows of \(P\) in the generators \(\Gamma\).
Including the conjugation by \(H_j\) on the term (6), the scalar matrix before adding the shifted drift is
\[
       H_j(W_j^\circ-C_j)H_j^{-1}+(F_j-D_j)H_j^{-1}
                  =\sigma_j(W_j^\circ)^{\mathsf T}-\sigma_j C_j .
\]
Adding the shifted part \(\operatorname{diag}_i \sigma_j c_j(i)\) thus restores \(Z^\sharp_j\) exactly.
The fitted shift may be complex and the identities use transpose without conjugating it.

In the [return to all ordinary sites](Yin_C_F0758_v1.md#full) the required matrix families for (10)–(11) there now include the extra diagonal profiles.
They satisfy the hypotheses of [the preparation for linear families](Yin_C_F0683_v1.md#thin), with its arbitrary diagonal coefficients given on this path and each off-diagonal block using just its own pair and the given site profiles.
The site maps after replacement still belong to the same fixed-dimensional spans of \(h_j\).
Hence all estimates with the unbounded measured rows, including the splitting on the sparse supports, apply to the actual solution equations restricted to the first ordinary set.
The supplementary forces there use the initial omitted columns and the independent lists with the same masks.
The second ordinary test uses the same translated equation with its original drift, the actual diagonal on retained sites and the same vertical noise injection.
In particular the input vectors are not estimated by the norms of the unbounded original solutions.
The [two-class comparison](Yin_C_F0700_v1.md#statement) allows the small diagonal term either as the actual diagonal of the letters or by its vanishing norm in the fixed-threshold rectangular tests.
The subsequent exterior iteration uses the actual diagonal as a bounded same-site term.
It follows that (22) in the paired comparison holds with the same absolute error convention, also for the raw incident-record phases.

<a id="records"></a>
## Changing a marked entry

Use the [reference identifications](Yin_C_F0759_v1.md#frames) with (5), and the [positions and changes](Yin_C_F0760_v1.md#packets) with the same deterministic \(D_1\) and profiles.
The new \(c_j(i)\) still use only independent data and are uniformly small.
The phases \(h_j(i)\) are fixed before sampling.
All column and row profile bounds use just the same finite lists and their bounded products.
Their costs and the available-site restrictions can be chosen in the order of those proofs.
The phase before changing a position need not agree with the phase of a change.
Here is the verification that (2) suffices for all realized changes.

* Use the [weighted candidate construction](Yin_C_F0441_v1.md#sampling) on the original complex letters and the [internal experiments](Yin_C_F0631_v1.md#fresh) on those same laws.
  Retain all the upper pair data with their actual conjugates in reverse order.
  Their cut, degree and magnitude tests already use (L-off), centering and the second absolute moments.
  Include the small discrepancy tests for both candidate values, as in (2), and the edge tests of both ordinary preparations.
  The lost pairs have density tending to zero, and these tests can be resolved before the retained marks, keeping the conditional product.
  The [common representation on the primary groups](Yin_C_F0760_v1.md#packets) depends only on the predetermined \(h_j\) profiles and the available positions.
* In the [directions test (32)–(35)](Yin_C_F0760_v1.md#count), use \(p_r=q(d_{ir,v})\) for the actual **internal** candidate difference in letter \(v\), setting the value to one when it is zero.
  This is the incident-record list permitted above, one per site and color.
  The scalar factor after division is precisely \(p_r\) because the second increment is \(\sigma_v\bar d_{ir,v}\).
  On a primary support, (30) of the paired response has ratio \(\sigma_j d_{h_0l}/\bar d_{h_0l}\), which is \(q(\bar d_{h_0l})\) from the **exterior** candidates.
  By (2) this last ratio differs from \(h_j(l)/h_j(h_0)\) by at most \(C n\omega_j\).
  The pure minus path of (29) there bounds the corresponding weighted evaluation.
  Thus it gives the replacement at this leaf without charging the size of either unmeasured row.
  At the roots where the internal candidate bound holds, (2) also gives the change from \(p_r\) to \(h_v(i)/h_v(r)\), using the left multiples with \(\operatorname{diag}(0,\omega_v B_v)\) in that argument.
  For the full row of the joint matrix \(P\), the minus-only multiples by \(\Gamma\) use the modulus of \(p_r\) alone.
  The two experiments have thus made separate comparisons with deterministic functions.
  Only after those replacements does one extend the estimates to every root of \(D_1\) by the profile test.
* The [interpolation and reverse average](Yin_C_F0760_v1.md#correction) use (6) in the paired center, keeping the sublinear rank term in (1) on the actual tuple.
  All other coefficient images are bounded combinations of (35) there, now using the new drift for the same-site term.
  The same-site identity uses just the local output identity and noise images, available for the new small shifts.
  The full unbordered nullity remains sublinear by [the ordinary singular estimate](Yin_C_F0626_v1.md#variables).
  The full equations on retained sites involve bounded diagonals, and discarded input and output sites cost only their dimensions in rank.
  All affine changes retain the same bounded-degree description with fixed site data.
  The internal experiment uses the full displaced candidates of the complex law and the two records in any selected additional equations are old.
  No equality between the two experiments' directions has entered the node test.

For the [two-end calculation (37)–(39)](Yin_C_F0761_v1.md#derivative) use the actual \(q(d_{ik})\) in (38) at both affected leaves.
The primary row and column use (30) with their separate physical weights as above.
The forward and reflected secondary weights are exactly \(d_{ik}\) and \(\bar d_{ik}\) in the equation based at its center, irrespective of how the change in the upper triangle was sampled.
At the distinguished removed leaf \(l\), division by \(d_{il}\) and multiplication by \(h_j(i)/q(d_{il})\) give the desired coefficient of the first contraction.
For the second, the discrepancy is bounded by
\[
  \left|\frac{h_j(i)}{q(d_{il})}-h_j(l)\right|
               \left|\frac{h_j(\lambda)}{h_j(h_0)}\right|
                       \le C n \omega_j .
\]
Thus using the pure minus target at this exchange costs at most another polynomial factor, with zero discrepancy when \(\omega_j=0\).
The terms at the replacement leaf have two coefficients depending only on the two records and predetermined data.
Although we used a center's incident records in the separate interpolation, this last prediction uses just the prescribed [small set of exposed centers](Yin_C_F0755_v1.md#menu).
There is no predicted random phase left on the observed leaf.
The profiles varying with \(i\) in (39) are still \(1,h_k(i),\bar h_k(i)\), by the explicit endpoint identifications at the reference.
The resulting contraction with these profiles is defined on **every** leaf before testing whether its pair was marked.

The [common member and single-tuple derivative estimate](Yin_C_F0761_v1.md#comparison) now applies to this prediction with \(p_l=\overline{h_j(l)}\) on the observed leaves and on the primary rows.
These are the deterministic phases.
The two inputs to the Gaussian estimate are the assembled directions before probing and the bound on that tuple after the two observations.
There is no union over candidate values depending on probes.
The same fixed width, tolerances, conditional sections and ordered rank savings therefore give the derivative bound on the initial active balls at almost every prescribed level in probability.

<a id="volume"></a>
## Exceptional diagonal entries and singular logarithms

We give two further checks for [the determinant comparison](Yin_C_F0761_v1.md#limit) in the presence of arbitrary diagonal outliers.
First, the [simultaneous stack estimate with deterministic site multipliers](Yin_C_F0757_v1.md#statement) for zero diagonals extends in this application.
Use its own ordinary construction with the prescribed functions \(1,h_j,\bar h_j\).
Use [the two Gaussian tests with the actual diagonals](Yin_C_F0705_v1.md#exterior) for the initial omissions, including the sites with diagonal modulus above one.
These omissions are sublinear under (D-trunc).
One can include the other reassigned sites before choosing the stages, taking their schedules sufficiently slowly on the conditional path.
In [the profile estimate (5)](Yin_C_F0757_v1.md#gaussian) use the triangles and the full zero-diagonal matrices \(W_j^\circ\) only.
In particular project off the high left directions and the columns indexed by \(F\) of those matrices.
Their rank and norm bounds are exactly the ones used there.
The exterior inequality thus obtained is for
\[
           \sum_j W^\circ_{j,I,[n]}Y_j+\sum_t(D_t G_0)_I H_t
\]
in its notation for the two Gaussian lists and arbitrary input matrices.
This is precisely the required replacement of (8)–(9) of the two Gaussian tests.
The remaining diagonal terms on the ordinary rows are bounded terms on those sites, as in [the quotient estimate with (D-trunc)](Yin_C_F0705_v1.md#visibility).
The source systems still use the full physical pencil, with the original kernel spaces and the enlarged exclusions.
The [profile proof on the source equations](Yin_C_F0757_v1.md#sources), the [deleted-row count and Gaussian transfer](Yin_C_F0757_v1.md#transfer) use only the exterior consequence, the original marginal hypotheses and the prescribed profile conditions.
In particular the diagonal entries are held fixed in the latter tests and enter as old coefficients.
The profile list is fixed independently of the arrays, and the varying channel factors are allowed parameters.
This proves the same stack bound for the actual completion with these site changes and all subsequent common compressions.

Second, include the reassigned axes in the final common real exclusion \(E\).
Thus the paired center on the retained square is unchanged by reassignment, including after the sitewise changes which preserve the individual site fibers.
Use (1) and (6) for the center expansion and remove the ranges of the last remainder as in the paired comparison.
The deterministic scalar profiles remain independent of the spectral level.
The positive logarithmic tails needed there hold for \(W^\circ_j\), \(Y_b\) in (1) and the bounded shifted diagonals by their second moments or norm bounds.
This uses no control of positive logarithms on the original excluded diagonal entries.

For the retained products on each active diagonal copy, take [the ordinary cutoffs](Yin_C_F0627_v1.md#ordinary) before the additional sitewise changes.
Use the full \(W^\sharp\) here.
On any ordinary compression vanishing on the reassigned axes the diagonal copy has the same entries as for \(W\) after compression.
The upper logarithms on the whole reassigned copy have uniformly integrable tails in the same sense, since the new diagonal is bounded and the zero-diagonal inputs have the required positive tails.
By singular value interlacing the retained two-tail and product assertions transfer to the whole reassigned copy after increasing the bottom cutoff by the lost row and column dimensions.
Indeed removing \(r\) dimensions on each side compares the decreasing lists at indices displaced by at most \(2r\).
The added or lost retained negative terms are controlled by the original retained negative tail, and leading positive terms by the full new positive tail.
Equivalently one obtains the retained lower tail by this comparison and the log product from weak singular convergence and clipping as in the ordinary cutoffs argument.

Use this copy for the bounded-correction calculation of the paired comparison.
Replace the excluded bottom singular values by ones in singular coordinates and then multiply by the sitewise output diagonal block, of bounded norm and bounded inverse with determinant of modulus one.
The latter assertions hold at the new small shifts by [the same triangular identities](Yin_C_F0759_v1.md#changes).
Compression and zero extension change rank by at most twice the excluded dimension times the block order.
The actual active diagonal block on the compressed center agrees with the compression using \(W^\sharp\).
The same interlacing argument with the corrected copy proves the retained tail and log product estimate there.
For the constant layers only the nullity bound is needed, and it survives reassignment and the rank of the actual completion correction.

Finally the [complementary minors](Yin_C_F0707_v1.md#minors) and [level argument](Yin_C_F0707_v1.md#levels) are on the **original** completion.
Exceptional entries can have arbitrary size in those minors.
Only their number and dependence on the level are counted.
The varying insertion, extraction and determinant factors have the same common degree clearing and the same absolute phase determinants as in the paired comparison.
The remaining site coefficients, including all diagonal shifts, are level independent.
Thus the same two rank reductions and comparison on the original balls give convergence in area up to a common scalar, on integrating the pointwise probability estimates on each compact and taking the slow schedules.
The scalar is removed by centering, as in [the kernel estimate](Yin_C_F0510_v1.md#centering).
The normalized limiting potential is that of the indicated free evaluation by the same determinant identity.
The conditional further subsequence criterion gives the claimed convergence in probability after integrating the diagonal paths.
The centered norm errors on fixed disks have all the stated moment limits by their uniform bounds, and bounded continuous tests give the mean weak convergence.

## Current assessment

[Selected decision](#decision-arbitrary-entries-reviewed)

## Assessment history

### Decision arbitrary-entries-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:50 |
| status | open |
| reason | The proposed argument uses the median phases only for rank validation, the actual candidate ratios for exchanges and the fitted diagonal in the paired equations. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Limit for arbitrary entries](#statement) | Independent Hermitian letters under (L-off) and (D-trunc) with noise on every strict layer. Probability, mean weak and centered potential conclusions only. |
| argument | [Three uses of phases](#argument) | Conditioning and the deterministic medians for the rank estimate. |
| argument | [Actual changes](#fit) | Linear fit on the off-diagonal data, the two candidate experiments and the ratio error. |
| argument | [Measured equation](#transfer) | Incident phases, the signed difference with the actual diagonal, the common forms and the shifted center. |
| argument | [Prescriptions](#records) | Internal and exterior differences at distinct positions, prediction and the physical derivative. |
| argument | [Volume](#volume) | Profile transfer, the full original completion and removal of exceptional diagonal sites in the retained products. |
| support | [singular evaluation question of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations for the fixed realization. |
| dependency | [the three-group flags](Yin_C_F0628_v1.md#actions) | The three flags, including repeated noisy layers. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry and coupling conventions. |
| dependency | [the probability comparison on pair-dependent lines](Yin_C_F0761_v1.md#statement) | The one-line calculation to be extended, including the fixed free determinant. |
| dependency | [the diagonal reduction](Yin_C_F0722_v1.md#diagonal) | Preliminary reassignment and conditioning. |
| dependency | [the weighted direction median](Yin_C_F0584_v1.md#switch) | Truncated tilt, unit projection and coordinate medians. |
| dependency | [unsigned validation argument](Yin_C_F0674_v1.md#sites) | Validation for complex letters before signing. |
| dependency | [the phase selection](Yin_C_F0756_v1.md#gauges) | The deterministic sign and diagonal unitary for the two-site relation. |
| dependency | [linear fit (2)–(4)](Yin_C_F0756_v1.md#statement) | Precise joint conclusions to be verified for the complex law. |
| dependency | [matching argument](Yin_C_F0756_v1.md#matching) | Fair swaps on disjoint squares and erasures. |
| dependency | [the joint coordinate and diagonal construction](Yin_C_F0756_v1.md#coordinates) | Rank coordinates, diagonal parts and actual residuals. |
| dependency | [the two record experiments](Yin_C_F0758_v1.md#regular) | Record exposures and candidate domination. |
| dependency | [the two measured equations and (9)–(11)](Yin_C_F0758_v1.md#transport) | The transport hypotheses and absolute precision. |
| dependency | [the transfer proof](Yin_C_F0758_v1.md#argument) | The localized observation and full intertwining estimates. |
| dependency | [individual linear-precision calculation](Yin_C_F0683_v1.md#transport) | Right actions, actual diagonal terms and the measured column. |
| dependency | [site validation](Yin_C_F0671_v1.md#validation) | Use on disjoint rectangles with arbitrary weights. |
| dependency | [one-incident-site lists](Yin_C_F0631_v1.md#row) | One row of exposed phases and retention of independent records. |
| dependency | [the bilinear forms (12)–(15)](Yin_C_F0758_v1.md#forms) | Actual combination before passing to the fitted diagonal. |
| dependency | [the paired generators (16) and products (18)](Yin_C_F0758_v1.md#paths) | Paths, shifts, reversal and the pencil center. |
| dependency | [return to all ordinary sites](Yin_C_F0758_v1.md#full) | The common measured equation and force transfer. |
| dependency | [the preparation for linear families](Yin_C_F0683_v1.md#thin) | Fixed dimensional output preparation for arbitrary pair laws. |
| dependency | [two-class comparison](Yin_C_F0700_v1.md#statement) | Initial test allowing arbitrary supported and prescribed columns. |
| dependency | [reference identifications](Yin_C_F0759_v1.md#frames) | Bounded inverse frames and separated site coefficients. |
| dependency | [common representation on the primary groups](Yin_C_F0760_v1.md#packets) | The common primary profile and support eligibility. |
| dependency | [weighted candidate construction](Yin_C_F0441_v1.md#sampling) | The weighted candidates on actual complex entries. |
| dependency | [internal experiments](Yin_C_F0631_v1.md#fresh) | Independent displaced candidates on the interpolation tests. |
| dependency | [directions test (32)–(35)](Yin_C_F0760_v1.md#count) | The two pure corrections and full directional counts. |
| dependency | [interpolation and reverse average](Yin_C_F0760_v1.md#correction) | Rank charge on actual input changes and old records. |
| dependency | [the ordinary singular estimate](Yin_C_F0626_v1.md#variables) | Sublinear nullity and triangular flags. |
| dependency | [two-end calculation (37)–(39)](Yin_C_F0761_v1.md#derivative) | Resolvent identities at the actual exchange. |
| dependency | [small set of exposed centers](Yin_C_F0755_v1.md#menu) | The predicted space on the selected incident records. |
| dependency | [common member and single-tuple derivative estimate](Yin_C_F0761_v1.md#comparison) | Single-tuple test, common directions and the initial unit balls. |
| dependency | [the determinant comparison](Yin_C_F0761_v1.md#limit) | Volume and level comparison being extended. |
| dependency | [simultaneous stack estimate with deterministic site multipliers](Yin_C_F0757_v1.md#statement) | Statement and ordinary preparation for prescribed profiles. |
| dependency | [the two Gaussian tests with the actual diagonals](Yin_C_F0705_v1.md#exterior) | Exterior quantities on the zero-diagonal matrices under (D-trunc). |
| dependency | [the profile estimate (5)](Yin_C_F0757_v1.md#gaussian) | Gaussian corrections on both ranges. |
| dependency | [the quotient estimate with (D-trunc)](Yin_C_F0705_v1.md#visibility) | The bounded diagonal term on ordinary sites. |
| dependency | [profile proof on the source equations](Yin_C_F0757_v1.md#sources) | Enlarging the kernel spaces for insertion and extraction. |
| dependency | [deleted-row count and Gaussian transfer](Yin_C_F0757_v1.md#transfer) | The remaining tests on the physical operator. |
| dependency | [the ordinary cutoffs](Yin_C_F0627_v1.md#ordinary) | Two retained tails after ordinary compression. |
| dependency | [the same triangular identities](Yin_C_F0759_v1.md#changes) | Modulus-one determinants and uniform bounds. |
| dependency | [complementary minors](Yin_C_F0707_v1.md#minors) | Number of exceptional entries in each minor. |
| dependency | [level argument](Yin_C_F0707_v1.md#levels) | Scalar cost and common degree clearing for the original completion. |
| dependency | [the kernel estimate](Yin_C_F0510_v1.md#centering) | Centering, weak convergence and moment bounds. |

### Decision arbitrary-entries-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:59 |
| status | proved |
| reason | The independent review verifies the two laws of the changes, the incident phase observations, the sign of the diagonal correction and the use of the actual original completion on all samples. The constant after (4) is denoted by K throughout that sentence to correct a notation slip. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Limit for arbitrary entries](#statement) | Independent Hermitian letters under (L-off) and (D-trunc) with noise on every strict layer. Probability, mean weak and centered potential conclusions only. |
| argument | [Three uses of phases](#argument) | Conditioning and the deterministic medians for the rank estimate. |
| argument | [Actual changes](#fit) | Linear fit on the off-diagonal data, the two candidate experiments and the ratio error. |
| argument | [Measured equation](#transfer) | Incident phases, the signed difference with the actual diagonal, the common forms and the shifted center. |
| argument | [Prescriptions](#records) | Internal and exterior differences at distinct positions, prediction and the physical derivative. |
| argument | [Volume](#volume) | Profile transfer, the full original completion and removal of exceptional diagonal sites in the retained products. |
| support | [singular evaluation question of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations for the fixed realization. |
| dependency | [the three-group flags](Yin_C_F0628_v1.md#actions) | The three flags, including repeated noisy layers. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry and coupling conventions. |
| dependency | [the probability comparison on pair-dependent lines](Yin_C_F0761_v1.md#statement) | The one-line calculation to be extended, including the fixed free determinant. |
| dependency | [the diagonal reduction](Yin_C_F0722_v1.md#diagonal) | Preliminary reassignment and conditioning. |
| dependency | [the weighted direction median](Yin_C_F0584_v1.md#switch) | Truncated tilt, unit projection and coordinate medians. |
| dependency | [unsigned validation argument](Yin_C_F0674_v1.md#sites) | Validation for complex letters before signing. |
| dependency | [the phase selection](Yin_C_F0756_v1.md#gauges) | The deterministic sign and diagonal unitary for the two-site relation. |
| dependency | [linear fit (2)–(4)](Yin_C_F0756_v1.md#statement) | Precise joint conclusions to be verified for the complex law. |
| dependency | [matching argument](Yin_C_F0756_v1.md#matching) | Fair swaps on disjoint squares and erasures. |
| dependency | [the joint coordinate and diagonal construction](Yin_C_F0756_v1.md#coordinates) | Rank coordinates, diagonal parts and actual residuals. |
| dependency | [the two record experiments](Yin_C_F0758_v1.md#regular) | Record exposures and candidate domination. |
| dependency | [the two measured equations and (9)–(11)](Yin_C_F0758_v1.md#transport) | The transport hypotheses and absolute precision. |
| dependency | [the transfer proof](Yin_C_F0758_v1.md#argument) | The localized observation and full intertwining estimates. |
| dependency | [individual linear-precision calculation](Yin_C_F0683_v1.md#transport) | Right actions, actual diagonal terms and the measured column. |
| dependency | [site validation](Yin_C_F0671_v1.md#validation) | Use on disjoint rectangles with arbitrary weights. |
| dependency | [one-incident-site lists](Yin_C_F0631_v1.md#row) | One row of exposed phases and retention of independent records. |
| dependency | [the bilinear forms (12)–(15)](Yin_C_F0758_v1.md#forms) | Actual combination before passing to the fitted diagonal. |
| dependency | [the paired generators (16) and products (18)](Yin_C_F0758_v1.md#paths) | Paths, shifts, reversal and the pencil center. |
| dependency | [return to all ordinary sites](Yin_C_F0758_v1.md#full) | The common measured equation and force transfer. |
| dependency | [the preparation for linear families](Yin_C_F0683_v1.md#thin) | Fixed dimensional output preparation for arbitrary pair laws. |
| dependency | [two-class comparison](Yin_C_F0700_v1.md#statement) | Initial test allowing arbitrary supported and prescribed columns. |
| dependency | [reference identifications](Yin_C_F0759_v1.md#frames) | Bounded inverse frames and separated site coefficients. |
| dependency | [common representation on the primary groups](Yin_C_F0760_v1.md#packets) | The common primary profile and support eligibility. |
| dependency | [weighted candidate construction](Yin_C_F0441_v1.md#sampling) | The weighted candidates on actual complex entries. |
| dependency | [internal experiments](Yin_C_F0631_v1.md#fresh) | Independent displaced candidates on the interpolation tests. |
| dependency | [directions test (32)–(35)](Yin_C_F0760_v1.md#count) | The two pure corrections and full directional counts. |
| dependency | [interpolation and reverse average](Yin_C_F0760_v1.md#correction) | Rank charge on actual input changes and old records. |
| dependency | [the ordinary singular estimate](Yin_C_F0626_v1.md#variables) | Sublinear nullity and triangular flags. |
| dependency | [two-end calculation (37)–(39)](Yin_C_F0761_v1.md#derivative) | Resolvent identities at the actual exchange. |
| dependency | [small set of exposed centers](Yin_C_F0755_v1.md#menu) | The predicted space on the selected incident records. |
| dependency | [common member and single-tuple derivative estimate](Yin_C_F0761_v1.md#comparison) | Single-tuple test, common directions and the initial unit balls. |
| dependency | [the determinant comparison](Yin_C_F0761_v1.md#limit) | Volume and level comparison being extended. |
| dependency | [simultaneous stack estimate with deterministic site multipliers](Yin_C_F0757_v1.md#statement) | Statement and ordinary preparation for prescribed profiles. |
| dependency | [the two Gaussian tests with the actual diagonals](Yin_C_F0705_v1.md#exterior) | Exterior quantities on the zero-diagonal matrices under (D-trunc). |
| dependency | [the profile estimate (5)](Yin_C_F0757_v1.md#gaussian) | Gaussian corrections on both ranges. |
| dependency | [the quotient estimate with (D-trunc)](Yin_C_F0705_v1.md#visibility) | The bounded diagonal term on ordinary sites. |
| dependency | [profile proof on the source equations](Yin_C_F0757_v1.md#sources) | Enlarging the kernel spaces for insertion and extraction. |
| dependency | [deleted-row count and Gaussian transfer](Yin_C_F0757_v1.md#transfer) | The remaining tests on the physical operator. |
| dependency | [the ordinary cutoffs](Yin_C_F0627_v1.md#ordinary) | Two retained tails after ordinary compression. |
| dependency | [the same triangular identities](Yin_C_F0759_v1.md#changes) | Modulus-one determinants and uniform bounds. |
| dependency | [complementary minors](Yin_C_F0707_v1.md#minors) | Number of exceptional entries in each minor. |
| dependency | [level argument](Yin_C_F0707_v1.md#levels) | Scalar cost and common degree clearing for the original completion. |
| dependency | [the kernel estimate](Yin_C_F0510_v1.md#centering) | Centering, weak convergence and moment bounds. |
| review | [Independent review](../audits/reviews/Yin_R_F0766_v1.md#finding) | Independent review of the singular sample limit for arbitrary Hermitian entry laws with noise on every strict layer. |
