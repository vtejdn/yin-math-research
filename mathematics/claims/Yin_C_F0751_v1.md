---
author: Yin
---

# A common upper phase with arbitrary diagonal variations and singular samples

<a id="statement"></a>
## The limit on the singular samples

In [the singular problem of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take a fixed affine realization
\[
           M_z=\begin{pmatrix}D-zI_m&C\\ B&Q\end{pmatrix},\qquad
           R_n=D(W)-C(W)Q(W)^\dagger B(W),\qquad
           R_\infty=D(s)-C(s)Q(s)^{-1}B(s).
\]
Here \(Q\) has order \(q\), \(s\) is a free standard semicircular family in a finite von Neumann algebra with a faithful normal trace, and \(Q(s)\) is injective.
Use its affiliated inverse and the actual Moore–Penrose inverse at each finite size.
Allow arbitrary [upper triangular flags of \(Q^*\) and \(M_z\)](Yin_C_F0628_v1.md#actions), including noiseless strict factors, repetitions and nontrivial extensions.
Use the generic spectral parameter for the latter flag.

Use [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off), (D-trunc) and arbitrary coupling across sizes.
After a common deterministic diagonal unitary conjugation suppose that
\[
                  W_{j,il}=\chi_{j,n} X_{j,il}\quad(i<l),
                   \qquad |\chi_{j,n}|=1,                            \tag{1}
\]
where the phases are deterministic and the strict upper \(X_{j,il}\) are real, centered, of variance \(1/n\), with no further law condition.
Use Hermitian reflection for \(W\) and symmetric reflection with zero diagonal for \(X\).
There is **no** rate or separation condition on the phases, nor a bound on the number of values of a diagonal.
The order of the sites is common to the letters.

Then the eigenvalue probabilities of \(R_n\) with algebraic multiplicities and masses \(1/(mn)\) converge weakly in probability to the Brown probability of \(R_\infty\) in the normalized output trace.
Their mean probabilities converge weakly.
Logarithmic potentials after subtracting their respective unit disk averages converge in probability in every local \(L^v,\ 1\le v<\infty\), with convergence to zero of every positive finite moment of the norm of the error on each disk.
This includes all sizes.
The [example below](#example) allows an arbitrarily slowly growing expected degree on one letter, has a singular denominator at every odd size and has divergent ordinary unit disk averages along those sizes.
There is no assertion of almost sure convergence here.

This combines the unrestricted diagonal treatment of [the case with noise on every factor](Yin_C_F0722_v1.md#statement) with the arbitrary flags of [the one-shift case](Yin_C_F0726_v1.md#statement).
The two restrictions are removed together by testing only the active products and the actual grouped drives.

<a id="argument"></a>
<a id="diagonal"></a>
## Choosing coordinates for the diagonal variations

Conjugation on the sites preserves the hypotheses and conjugates the finite output by the same site change on every channel.
Pass to subsequences with fixed choices of a reference sign per letter.
Use \(+\) if \(|\Re\chi_j|\ge|\Im\chi_j|\), and \(-\) otherwise, suppressing \(n\) on the phases.
Condition first on the diagonal data as in [the conditional subsequence argument](Yin_C_F0701_v1.md#reduction).
Indeed from any subsequence one can take a further deterministic subsequence on which the average of the truncated diagonal squares tends to zero almost surely by (D-trunc) and Markov's inequality.
Only the within-size laws of errors and norms enter the assertion, so one may use conditional experiments with the original independent upper entries.
On each such path outside a null set omit \(o(n)\) sites to make all remaining diagonal moduli uniformly \(o(1)\).
These omissions are initial only for the estimates.

Write \(t_i\) for the real vector of negative-reference diagonals at the retained sites, with zero coordinates on the other letters.
After further subsequences and \(o(n)\) more omissions we can assume they affinely span a space of fixed dimension \(r\), and every proper affine hyperplane therein misses at least \(\delta n\) of them for some fixed \(\delta>0\).
Indeed whenever the minimum missed fraction has a subsequence tending to zero, omit those misses and decrease dimension.
Reassign the omitted data to retained values just for this list and set the positive-reference diagonals there to zero.
Use the original data in the physical inverses.

When \(r=0\) take the constant shift, no variation directions and all sites regular at that scale.
Use [the selection at two scales](Yin_C_F0749_v1.md#statement), including the scalar-mask convention in that case.
Use \(d_i\) for the positive-reference diagonal vector with zeros on the other letters.
Take the fixed preliminary normalization \(M_0\) for the identity drives and the later normalization \(M\) for the determinant and probes.
Measure both relative to the common reference \(c\), keeping the original weights in each normalization.
Write \(\tau_h\) for the columns of \(M^{-1}\) returned to the original letters, \(v_i=M(t_i-c)\), and \(\tau_h^0\) for the preliminary directions.
Thus \(t_i-c=\sum_h v_{ih}\tau_h\), with bounded \(v_i\) only required at sites regular at the later scale.
Both lists of directions tend to zero.
Use further conditional subsequences throughout.
The assertions in probability will follow by this further subsequence criterion.

<a id="directions"></a>
## Reference and active directions

Use [the signed reference on the three triangular groups](Yin_C_F0694_v1.md#selectors) with the [repeated terminal selectors](Yin_C_F0746_v1.md#selector).
The groups are \(Q^*,M_z,Q^*\).
The sites on both orientations use the same changes at \(c\), transposed in the indicated exchanged roles.
Take \(a\) to be the active channel order per orientation, with all copies of the nonconstant types in \(M_z\).
If \(a=0\) use the [empty comparison](Yin_C_F0627_v1.md#assembly).
Use \(e=e_c\) for the active input projection in the changed coordinates, and \(p_*=\Phi(e)\) on output, where \(\Phi\) is ordinary transpose followed by exchange of the two orientations.
In these coordinates they are the pure selectors.
For the undoubled physical coefficients \(A_j\), writing \(A_0\) before adding \(c\), put
\[
 \begin{split}
        D(c)&=\operatorname{diag}\big(A_0+\sum c_j A_j,
                                  (A_0+\sum c_j A_j)^{\mathsf T}\big),\\
        N_j&=\operatorname{diag}(A_j,\sigma_j A_j^{\mathsf T}),\\
        N_j^+&=\operatorname{diag}(\chi_j A_j,\bar\chi_j A_j^{\mathsf T}),
           \qquad N_j^-=\Phi(N_j^+),\\
        \Gamma_h&=N(\tau_h)R,\qquad
              N(t)=\sum_{j>0}t_j N_j,\quad R=\operatorname{diag}(I,-I).
 \end{split}                                                          \tag{2}
\]
Here \(\sigma_j\) is the reference sign.
Thus the paired physical noises on \(X_{j,il}\) use the plus order when \(i<l\) and minus otherwise, and the actual drift is
\(D_i=D(c)+N(d_i)+N(t_i-c)R\)
off the initial exceptional sites.
Write \(d=m+3q\) for the full single-orientation order.

Use the [paired algebra with both orders](Yin_C_F0722_v1.md#algebra) at \(c\), with enlarged noises \(N_j^\pm,\Gamma_h\), and denote its active input corner by \(\mathscr A_c\).
Use the reference substitution with inverse \(F\).
The algebra contains all normalized reference words with bounded expressions since the reference component has modulus at least \(1/\sqrt2\).
A pair of \(\Gamma\) signs can be commuted together and canceled.
On the input corner even a single remaining marker can be kept **before** a final selector.
The flip exchanges the two orders and fixes the extra noises.
These statements use no inverses of parameters measuring a phase difference.
On each individual orientation the enlarged noises belong to the span of the individual physical noises, which is retained.

For the repeated marked direction use
\[
  \rho_j=\bar\chi_j/\chi_j,\qquad
  P_j=N_j^-/\bar\chi_j
          =\operatorname{diag}(A_j,\rho_j^{-1} A_j^{\mathsf T}).
\]
Here \(P_j\) is the marker in the oblique factorization, distinct from the phase difference in the recovery equations.
Use the [choice of middle maps](Yin_C_F0746_v1.md#middle) to write the invertible active map and its reverse as
\[
          D_*=\sum_{j,a'} L_{j,a'} P_j K_{j,a'} P_j R_{j,a'},
             \qquad T_*D_*=e,\qquad D_*T_*=p_* .                     \tag{3}
\]
The two exterior inputs \(\Phi(L_{j,a'}),R_{j,a'}\) belong to \(\mathscr A_c\).
Take the finite generating lists \(C_\nu=D_*R_\nu,\ T_\nu=R_\nu T_*\) with \(R_\nu\) from this input corner, including bounded expansions for the flipped targets by the same algebra.
All choices have the same bounded degree and bounded expression convention on the regular compact sets and sheets.
The changed selectors keep identity diagonal blocks on the active factors and zero diagonal blocks on all other factors.
In particular the fixed algebra and multiplicity assertions used here follow from the corresponding signed reference calculation by the triangular changes, without any individual two-sided identity on the noiseless factors.

<a id="sites"></a>
## Actual inverses and the two cuts

Fix a prescribed regular level and use the [actual Gaussian border and initial inverse](Yin_C_F0698_v1.md#inverse) on \(W\) in these coordinates.
Use prefixes of independent transverse Gaussian lists of width \(k=\dim\ker Q(W)\).
For almost every level they give an invertible bordered matrix almost surely by Fubini, avoiding the finite sample spectrum, also for the finite compared configurations in the product experiments as in [the one-level sampling](Yin_C_F0722_v1.md#sites).
Use a deterministic sublinear upper schedule on the width outside failures of probability tending to zero.
Use the same Gaussian lists at equal widths.

Use [recovery on the ordinary sites](Yin_C_F0750_v1.md#inputs) with both preparations, the independent transverse lists up to the upper schedule and their conjugates in \(\mathcal E_0\).
Thus \(O=T^c\) is the common ordinary set with sublinear omission, chosen independently of the level and the probe groups.
Unlike the initial reassignment, this choice concerns the sites at which to read the inverse.
In the physical equations use the full solutions on the sample at **all** sites, with untested equations on the initial omissions.
Denote by \(G\) the actual inverse and \(X^{\rm act}\) its compression to the active sites on \(O\).
The full homogeneous unbordered matrix with drift \(D_i\), and its transpose, have nullity \(o(n)\) in probability.
Indeed the [ordinary singular estimate and flag bound](Yin_C_F0626_v1.md#variables) apply to the three groups on \(W\), and changing the initial diagonal sites costs only sublinear rank.
Use deterministic upper schedules along the conditional subsequences for these nullities.
For the prescription on \(O\), the omitted columns cost just their two triangular ranges in each scalar channel.
These translations, together with the independent space, have exactly the allowed form.
The estimates in the recovery of the drives and probe rows instead use the full columns, so there is no assumption of an independent choice of omitted-column coefficients for each product.

For each letter in (3) use the [two-candidate construction](Yin_C_F0441_v1.md#sampling) on its real upper entries.
Use the primary and secondary positions of the [two-scale selection](Yin_C_F0749_v1.md#compatibility).
The pairs in either cut are forward in the site order, without requiring the whole primary cut to precede the secondary one.
For every permitted exchange the forward edge increments \(d_{il}\) in \(W_j\) on changed positions satisfy
\[
           \bar d_{il}=\rho_j d_{il},\qquad
                   1/(3n)\le |d_{il}|\le 2n^2 .                       \tag{4}
\]
Here the notation for an edge is separate from \(d_i\) for the diagonal.

Use the [exposure of the two products](Yin_C_F0711_v1.md#sample) with these records.
By [the information used for the sparse projections](Yin_C_F0750_v1.md#compatibility), one can first resolve the records incident to the reserved rows, choose \(T\), expose its incident records and the required within-block records and make the projection exclusions on the primary pools.
There is no changing edge inside any of those blocks, or incident to a reserved or omitted site.
The lost fractions from \(T\) and high projections tend to zero.
Reveal the other letters and candidate pairs and resolve discarded marks before using the two remaining products.
The products have the common rates \(b_n/n,\ b_n\to\infty,\ b_n\le\log n\).
The fixed positive cut estimates and conditional binomial counts give a positive fraction of centers with a positive fraction of eligible leaves and with degrees bounded above and below by fixed multiples of \(b_n\).
On the primary cut impose this simultaneously for all \(r+2\) pools.
All pools have fixed positive lower fractions, and loss of \(o(n^2)\) candidate pairs gives only \(o(n)\) rows with a fixed positive fractional loss in any one pool.
The binomial counts lose arbitrarily small fixed fractions in probability.
These tests and the full incidence bounds are imposed on the samples before choosing any positive section.

<a id="response"></a>
## Using the actual grouped responses

Fix one letter \(j\) in (3).
At each primary center use one exchange in each of the \(r+2\) leaf pools together per Boolean position as in [the product of primary alphabets](Yin_C_F0713_v1.md#argument).
They include the \(r+1\) noncentral pools giving an invertible mask tuple at the preliminary scale and the extra central pool.
All primary groups have disjoint bounded supports at that center, avoiding repeated and forbidden positions as in the injection construction.
For the chosen letter denote a middle map by \(K_{a'}\) and its [affine correction (6)](Yin_C_F0746_v1.md#middle) at a secondary center by \(K_{a'}(i)\).
Suppress \(a'\) temporarily.
Use only secondary centers regular at both scales.
Take the fixed number of primary axes required by the [prescribed response at dispersed sites](Yin_C_F0747_v1.md#statement), including all common equations, deletions and additional rows of the Boolean test.
Use the full doubled order \(2d\) there and choose the preliminary number of Boolean positions large enough for these axes after grouping.

At the actual alternative after a secondary exchange use the primary increments \(\bar d_l\), with the corresponding signs of the changes, as the same scalar drives in both orientations.
The identity solutions in the doubled channels are the block diagonal lists for \(G_{\rm alt}\) and \(G_{\rm alt}^{\mathsf T}\), inserted in all physical coordinates.
Thus the [sparse force estimates (30)–(32)](Yin_C_F0750_v1.md#identity) apply, with (4) and one full tuple and central weight in each axis.
Taking \(L=e\) gives exactly hypothesis (1) of the prescription for every scalar row on the stacked solution entries.
The bounded number of extra equations use the solutions at the two secondary leaves and records of their edges to this center.
The [averaged version](Yin_C_F0747_v1.md#reverse) therefore applies on the original members, with arbitrary allowed deletions for the prescribed exchange.
The solution and common equations for each list are taken on the alternative before specifying the secondary row and leaves, using uniformity in the actual primary groups.
This does not request simultaneous success at every member obtained by changing marks.

Use the [two orientations of the resolvent calculation](Yin_C_F0722_v1.md#prescription) with \(K(i)\).
Write the primary increment at \(h\) as \(I_h\alpha_0(y)+\beta_0(y)\pi_h\) and the secondary one as \(I_i u_0+v_0\pi_i\), with \(I,\pi\) the corresponding site insertions and extractions.
At a successful exchange we have
\[
  \begin{split}
   \alpha_0(y)G_{\rm alt} v_0&=0,\qquad
                                  u_0G_{\rm alt}\beta_0(y)=0,\\
   \alpha_0(y)G_{\rm alt} I_i&=\rho_j^{-1} A_j(K(i)^-)^{\mathsf T},
                  \qquad \pi_i G_{\rm alt}\beta_0(y)=K(i)^+ A_j .
  \end{split}                                                          \tag{5}
\]
Indeed the first line uses the additional equations, while the second uses the two blocks of the prescribed value and \(d_l=\rho_j^{-1}\bar d_l\).
The prescribed coefficient cost is at most \(e^{129(\log n)^3}\).
By [the phase calculation](Yin_C_F0711_v1.md#phase) the two resulting contractions have scalar factors \(\rho_j,\rho_j^{-1}\).
In units of the forward weight they therefore use the single doubled coefficient \(\rho_j P_j K(i)P_j\).
It is identical at the two affected leaves since (6) in the affine correction depends on the center \(i\) alone.

<a id="point"></a>
## Positive probability at one level

Write \(g_0=n/(\log n)^6\).
For the [multilinear polynomials of the one-level test](Yin_C_F0720_v1.md#derivative) use \(O_1=O\).
Thus the probes are the independent circular Gaussian groups of variance \(1/n\) restricted to \(O\).
For one part \(p\) of positive degree take the full doubled vectors \(z_{\alpha,l}\) of the physical solutions and transpose solutions at the probe tuple, \(p_\alpha\) the partial derivatives on the occurrences of the pairings, and \(\sigma_p\) the maximum modulus of the coefficients in the probe variables at \(X^{\rm act}\).
The probe forces have exactly the fixed group form in the recovery lemma.
Write \(\mathcal J\) for exchange of the two orientations.
For active directions \(C=\operatorname{diag}(C^+,C^-)\) put
\[
           V_C(v,w)= C^+\otimes v w^{\mathsf T}
                    +(C^-)^{\mathsf T}\otimes w v^{\mathsf T}.
\]
We will obtain
\[
 \max_\xi |D p_{X^{\rm act}}(\xi)
                 [X^{\rm act} V_C(v,w)X^{\rm act}]|
                      \le e^{400g_0}\|p\|_{X^{\rm act}}               \tag{6}
\]
on the original unit balls including the site vectors, for the directions of the list and the required polynomial tests after polarization and summation.
The same estimates apply to the individual multilinear parts.
At each desired positive tolerance the failure has limiting upper probability at most that tolerance with the comparison allowance sufficiently small.
There is no further exclusion of sites in (6).

To see this first seek, for a given part \(p\) and a single letter \(j\), a common triple of site indices \(s_L,i_0,s_R\) giving the contraction estimates below **simultaneously** for all its middle maps and the finite exterior lists.
Use \(s_L,s_R\) also for the shifts at the indicated sites and write \(H_s=e_s e\), with \(s\) here a reference shift.
Suppose failure has probability bounded below.
Impose on the original samples the high probability events from the preceding arguments and the conditional Gaussian coefficient test below, before taking any sections.
Use the reverse tolerance sufficiently small for the retained lower probability and the fixed numbers of rows and labels, as specified below.

Take the [full row selection](Yin_C_F0698_v1.md#primary) at the point, with \(h_2\) the width of the rows of all entries of \(z_{\alpha,h}\).
As in [the successive distance argument](Yin_C_F0722_v1.md#point), a positive fraction of ordered \(h_2\)-tuples among the good primary centers represent all these rows on a positive fraction of centers with bounded coefficients.
At each step choose among a top small fixed fraction by distance from the earlier span, discarding that fraction.
When fewer positive distances remain, discard those and pad with distinct additional sites.
All later rows have distance at most the selected one at each step, giving the bounded coefficients by orthogonalization and back substitution.

Use [the recovery of active products](Yin_C_F0750_v1.md#active) on this represented set with zero prediction and the one tuple of probes.
For any scalar row on all occurrences, the observation norm there is bounded by \(C\sqrt n\) times the maximum modulus on the selected sites.
The recovered products therefore imply that the row of entries of \(H_{s_R} A z_{\alpha,\mu}\) over all occurrences is represented on the same \(h_2\) selected full rows with sum of absolute coefficients at most \(e^{g_0}\), for each \(\mu\in O,\ A\in\mathscr A_c\) in the finite list.
Indeed this scalar bound factors the evaluation through the selected rows with the maximum norm, and its dual norm is the sum of absolute values.
The first-transfer site \(s_R\) is chosen from the observation set using the common diagonal data for all the rows and all the listed words.
We only need the property on the retained base.
The selection of the tuple with positive frequency is on the samples themselves.

Apply [the positive section argument](Yin_C_F0664_v1.md#positive) as follows.

* Retain a residue of \(k\) modulo an integer greater than \(2q(h_2+1)\), so the compared stars have equal actual border widths by [the dimension estimate](Yin_C_F0630_v1.md#dimensions).
  Average on the initial event to fix a common ordered primary tuple with positive retained probability.
  The channel data, probes, border prefixes at equal width and site insertions are fixed on the retained products.
* Take the [positive probability cube](Yin_C_F0630_v1.md#grids) with the product of primary alphabets just described.
  The marked degrees diverge and the available alphabets in each pool have a fixed positive fraction of all sites.
  For fixed width the loss from replacing injections by independent choices and from forbidding coincidences is \(o(1)\).
  Each grouped position changes only the star at its center, with all weights still satisfying (4).
  Use [the grouping at a prescribed point](Yin_C_F0720_v1.md#corner) on the determinant and all cleared coefficient values.
  Their degree bound uses just the \(h_2\) stars.
  Common choices of grouped strings and primary base leave a positive section on the secondary product.
* On this section use [the positive returns with one insertion leaf](Yin_C_F0716_v1.md#argument).
  At the alternative member the reverse estimates give (5) with the two additional equations for the actual exchange, taking the tolerance sufficiently small for all the middle maps and selected primary rows.
  The grouped comparison and [Boolean derivative calculation](Yin_C_F0664_v1.md#derivative) use (5) in the two orders on the same pair of edges, with reciprocal weight cost at most \(3n\) and response cost \(e^{o(g_0)}\).
  The estimate follows exactly as for [the affine contractions (17)](Yin_C_F0723_v1.md#incidence), using (4)–(5) here in the phase calculation.
  Explicitly at a common base with a common replacement \(u\) there are at least \(\theta n b_n\) distinct successful marks \((i,l)\), for a fixed \(\theta>0\), on which
  \[
    \left|u_i^{\mathsf T}\big(Y_{a',h,l}-c_{ilu}Y_{a',h,u}\big)\right|
                  \le e^{10g_0}\sigma_p,\qquad
                  c_{ilu}=-d_{iu}/d_{il},\quad
                  u_i=(1,M_0(t_i-c)).                                \tag{7}
  \]
  The increments here include their signs.
  All labels \(a',h\) use the same successful marks.
  For **every** allowed center \(i\) and leaf \(l\), define the affine coefficient column by
  \[
       u_i^{\mathsf T}Y_{a',h,l}
          =\rho_j \sum_\alpha p_\alpha z_{\alpha,l}^{\mathsf T}
                    \mathcal J P_j K_{a'}(i)P_j z_{\alpha,h}.
                                                                         \tag{8}
  \]
  The entries of \(Y\) are the constant and linear coefficients of the prescribed formula in the preliminary coordinates.
  No choice of a particular success is used to define them.
  Both (7) and the grouping work also when \(\sigma_p=0\).

By the [common contraction estimate](Yin_C_F0720_v1.md#statement) there is a common center \(i_0\) regular at both scales and a common positive fraction of observed leaves with a predicted subspace \(Z\) of bounded dimension for all the labels.
The allowed centers and vectors are specified by the diagonal data in advance, with any further restrictions imposed on successful exchanges.
The menu for \(Z\) uses only the permitted incident records and independent data.
The selection event of the common contraction estimate is also imposed on the original samples before sections.

<a id="probe"></a>
## Using the single tuple

For a fixed label \(a'\) put \(D_{a',i_0}=\rho_j P_j K_{a'}(i_0)P_j\).
For \(t=\sigma_p>0\), or arbitrary \(t>0\) when \(\sigma_p=0\), take
\[
             \Theta_{\alpha,h}
                  =t^{-1} p_\alpha(\mathcal J D_{a',i_0}
                                                z_{\alpha,h})^{\mathsf T}.
\]
In the notation of [the derivative implication](Yin_C_F0720_v1.md#derivative), the leaf vector \(\pi_J\mathcal L_{\Theta_h}\omega\) at the tuple \(\omega\) has distance at most \(e^{22g_0}\) from \(Z\) by (7)–(8) and the common contraction estimate.
Use the active recovery on these leaves, with the predicted space and with the **actual same probe tuple** among the forces.
This gives a common shift \(s_L\) for the leaves and
\[
           \|\mathcal Y_{\Theta_h,H_{s_L} A'}\omega\|\le e^{75g_0}
\]
for the finite list of \(A'\) in the active input corner.
In fact the loss over the distance is at most \(\sqrt n e^{C(\log n)^{5/2}}\).
The rows \(\Theta\) may have been chosen using the probes.
The uniformity in the recovery lemma is precisely for such rows.
This supplies the bound used after (7) of [the single probe proof](Yin_C_F0720_v1.md#probe) directly at \(\omega\).
No estimate on all probe inputs is needed for this step.

Now apply the primary representations to obtain the value bound \(e^{76g_0}t\) at \(\omega\) for (5) of that derivative implication with \(H=H_{s_L}A'\) and right multiplier \(H_{s_R}A\).
All three indices \(s_L,i_0,s_R\) are common for the letter and the polynomial.
The corresponding site data and all multipliers for each possible triple are specified before the probes, since \(e_s\) depends on the selected site value and the fixed reference and not on the auxiliary normalization of the observation group.
There are at most \(n^3\) choices for this triple.
Thus the coefficient estimate in the single probe proof applies on the original samples before any selections.
Indeed the exceptional probability for one nonzero multilinear polynomial in \(k'\) groups to have modulus below \(e^{-g_0}\) times a largest coefficient is at most \(k'n e^{-2g_0/k'}\).
Each group occurs once, since \(\mathcal J\) pairs different orientations and both group variables of that occurrence are absent from its partial derivative.
The bound absorbs the polynomial menu over the sites and multipliers.
If \(\sigma_p=0\) send \(t\) to zero on the same event, using the common indices.
This proves the contraction estimates on the initial unit balls, as in (5)–(6) of that implication, with the unit phase removed, for
\[
           \Phi(H_{s_L} A') P_j K_{a'}(i_0)P_j H_{s_R} A .
                                                                         \tag{9}
\]
Existence of such a triple contradicts the retained failure on the base.
This proves the asserted probability estimate for finding a triple.

<a id="corner"></a>
## Recovering the prescribed directions

For one fixed polynomial test use the corresponding triples for all its marked letters by a finite union bound.
In each summand of (3) take (9) with \(A'=\Phi(L_{j,a'}),\ A=R_{j,a'}\).
The resulting sum \(\widetilde D\) is supported on \(p_*,e\) and differs from \(D_*\) by \(o(1)\) uniformly.
Indeed \(H_s=e+o(1)\) and \(K(i)-K=o(1)\), and all factors are bounded.
Moreover \(T_*\widetilde D\) has bounded expansion in \(\mathscr A_c\).
For \(K(i_0)\) this uses regularity of \(i_0\) also at the comparison scale, so \(N(t_{i_0}-c)R\) has a bounded expansion in the \(\Gamma_h\)'s.
The shifts \(s_L,s_R\) are regular for this scale in their respective first transfers.
Thus \(e_s\) has a bounded input expansion there, by the [inverse substitution change (9)](Yin_C_F0746_v1.md#prefix) with \(N(s-c)R\) in the same list.
The flip of these expressions uses the same paired algebra.
The exterior selectors provide both supports after multiplication.
By the characteristic polynomial the inverse on \(e\) of \(T_*\widetilde D\) is a bounded expression, since it is uniformly close to the unit of that corner.
For each prescribed \(C\) use
\[
                  C=\widetilde D(T_*\widetilde D)^{-1}T_*C
\]
on the active positions, multiplying just the final \(A\) in (9) by a bounded element of the algebra.
This uses bounded expressions in the original finite lists **after** the multilinear coefficient bounds.
Apply it also for each flipped target, to recover the other endpoint order.
We now have the prescribed directions for each multilinear part.
Summing and undoing polarization as in the derivative implication gives (6).
The adaptive representations need not agree across different tests.

The order of choices is important.
On a fixed regular compact use the preliminary positive pool fractions with the fixed losses permitted in the two-scale selection.
For a fixed failure lower bound they determine the primary selection fractions, axis counts, cube sizes and section lower bounds.
The reverse tolerance and the needed positive marked fraction and observation sizes can now be fixed.
Take the comparison allowance sufficiently small for those counts and the initial first transfers on the two observation sets.
The protected positive fractions are available at that choice.
After both preparations are fixed, use the [sublinear omission with fixed tolerance](Yin_C_F0750_v1.md#small) and the response implication at the resulting nearly full observation size.
All constants in their exponents are then fixed for sufficiently large sizes.
The mark pools and ordinary restrictions use diagonal and old records as above, and all choices of the reference and the common omission are independent of the level.
For measurability of the finite choices one can take rational tolerances in the minimizing objectives and use [real quantifier elimination](Yin_C_F0583_v1.md#convention) as in the affine contractions argument.
The selection of a positive fraction on the probes does not alter any of the initial domains.

<a id="limit"></a>
## The volume comparison on the original letters

Apply the [simultaneous stack estimate](Yin_C_F0705_v1.md#statement) on the original \(W\) in the reference coordinates using its own ordinary preparation, with a single site class.
The required inclusions for \(C_\nu^+\) and \((C_\nu^-)^{\mathsf T}\) follow by [the individual algebra calculation](Yin_C_F0694_v1.md#fixed), since each extra noise is a bounded combination in each individual orientation and the shift is a linear combination there.
Use the same [common real site exclusion](Yin_C_F0703_v2.md#limit) of the stack and primary omissions, including the two denominator kernel spaces on the sites, their conjugates and the reassigned sites and those irregular at the **comparison** scale.
Only the later scale needs this exclusion.
There is no exclusion of the whole reserved set or of all the preliminary irregular sites.
Make the remaining dimension divisible by four with at most three further real exclusions.
No spaces from the directional estimate (6) need to be added.
On this complement the actual inverse compresses to the active part \(Z\) of the inverse of the changed completion \(A\), as in [the physical source calculation](Yin_C_F0694_v1.md#sources).
The estimate \(\dim\ker X^{\rm act}=o(n)\) follows from the same calculation with just the kernel spaces and the initial ordinary site omissions, before the irregular exclusion, by the complementary square estimate on the fixed constant factors.

We verify the [center and volume calculation](Yin_C_F0709_v1.md#center) in these coordinates.
For a real isometry \(U\) onto the complement, take the indicated compression on both orientations of the original active square.
The drift part is the selector compression of
\[
 D(c)\otimes I
    +\sum_{\sigma_j=+1} N_j
                          \otimes U^{\mathsf T}\operatorname{diag}(W_{j,ii})U
    +\sum_h\Gamma_h\otimes U^{\mathsf T}\operatorname{diag}(v_{ih})U .
\]
This follows from (2), the formula for the drift and the site exclusions.
The diagonal site coefficients after compression have bounded norm by regularity.
Writing \(X_{j,\pm}\) for the strict triangles of \(X_j\), the noise part is the selector compression of
\[
                 \sum_{j,\pm}N_j^\pm\otimes U^{\mathsf T}X_{j,\pm}U .
\]
The two triangles are transposes, just as their channel coefficients are flips.
In particular the combined square is exactly the required pair of a matrix and its transpose.
Equivalently one can use \(X_j\) and \({\rm i}(X_{j,+}-X_{j,-})\) with the signed coefficients given by \(\Re\chi_j\) and \(\Im\chi_j\).
Both have the positive logarithmic tail bounds by [the ordinary estimates](Yin_C_F0627_v1.md#ordinary), each applied to a single Hermitian array.
Independence between these two matrices is unnecessary.
All channel terms have bounded expansions in the enlarged spaces, including the finitely many additional diagonal terms.
Thus the paired maximum volume basis, complementary minors and tail estimates there apply, with the original diagonal copies on \(W\).
The [level bounds](Yin_C_F0707_v1.md#levels) are unchanged since the new terms have finitely many level-independent scalar site matrices and bounded degree channel entries with common clearing, and the exclusion is independent of the level.
The determinant identity on this compression uses only (1) and the diagonal values, with no change made to a physical inverse.

For each fixed probability tolerance integrate the pointwise upper bound for failure of (6) over compact sets and their sheets.
One may use the reverse Fatou inequality on the bounded probabilities and then Markov's inequality for the exceptional area.
The choices of fractions and bounds on the data work across each regular compact, while taking limits in the pointwise assertions needs only almost every level.
Use decreasing tolerances with the comparison allowance tending to zero on a sufficiently slow deterministic sequence of stages on the conditional path.
All shifts, including the finitely many \(\tau_h\), then still tend to zero.
Both the relative dimension of the exclusion and exceptional area tend to zero in probability on a compact exhaustion.
Pass to further almost sure subsequences for these conclusions.
This order uses the bound on the regular coordinates of \(M(t_i-c)\) only at a fixed stage and then lets its exceptional fraction vanish.

Now [the two rank reductions and passage to the limit](Yin_C_F0709_v1.md#limit) apply with (6) on the original active balls, using both slots halved and initial rank \(2a\).
Indeed the compression is real, the stack estimate holds for the whole finite list, and the final dimension loss is sublinear.
The logarithmic cost to rank \(O(\log n)\) is \(o(n)\) by the stack estimate, and the cost at the remaining rank is \(O((1+g_0)\log n)=o(n)\).
Thus the inverse maximum has logarithm \(o(n)\) at the required sublinear ranks.
The center and level calculation gives local area convergence of \(n^{-1}\log|\det(R_n-z)|\) up to a common scalar to \(m U_{\mu^{\rm Br}_{R_\infty}}\).
Use the same [centered kernel estimate](Yin_C_F0510_v1.md#centering) for passage to local \(L^1\), the distributional Laplacian and the higher disk bounds.
The free determinant identity uses the actual realization at \(s\).
The further subsequence argument on each conditional path proves convergence of its scalar conditional failure probabilities.
Integrating them returns the assertion for the original laws, and boundedness of the centered disk norms gives all stated moments.
This uses no restriction on the coupling over the sizes.

<a id="example"></a>
## A sparse letter, silent layers and divergence of the ordinary averages

Take a scalar output and the fixed realization
\[
  Q=\begin{pmatrix}x_2&x_1\\0&x_2\end{pmatrix}
          \oplus\begin{pmatrix}1&x_3\\0&1\end{pmatrix},
  \qquad
  C=(0,1,x_3,0),\qquad B=(1,0,0,x_1)^{\mathsf T},\qquad
                   D=x_1+{\rm i}x_2 .
\]
Then \(Q(s)\) is injective by triangularity and atomlessness of \(s_2\), and
\[
                       R_\infty=s_1+{\rm i}s_2+s_3^2s_1 .
\]
Indeed the first triangular inverse has zero in its lower left and the other has \(-s_3\) in its upper right.
The denominator flag includes the repeated noisy factor and two noiseless identities.

On the first two letters take independent fair signs divided by \(\sqrt n\) with phases
\[
      \chi_1=e^{-2n^2}+{\rm i}\sqrt{1-e^{-4n^2}},\qquad \chi_2={\rm i}.
\]
Take \(W_{1,ii}=(2+i/n)e^{-n^2}\), with \(i\) here the integer index, and the other diagonals zero.
Let \(d_n\to\infty\) arbitrarily slowly with \(1\le d_n\le n/2\) for large \(n\).
For \(p_n=d_n/n\) take independent upper variables on the third letter of the form
\[
        e^{{\rm i}\pi/7}\,
                 \frac{\operatorname{Bernoulli}(p_n)-p_n}
                               {\sqrt{n p_n(1-p_n)}} .
\]
They are independent of the first two letters and have absolute values at most \(d_n^{-1/2}\).
Thus (L-off) holds, and (D-trunc) follows directly.
Here \(d_n\) is the degree parameter before centering, with expected degree \((n-1)p_n\).

For every odd size \(W_2\) has a real unit kernel vector \(u\) spanning its complex kernel, as in [the skew example](Yin_C_F0732_v1.md#example).
Indeed the real skew matrix after removing \({\rm i}/\sqrt n\) is singular and every even principal submatrix reduces modulo two to identity plus an all-ones matrix of square zero.
The imaginary skew part of \(W_1\) vanishes in \(\alpha=u^{\mathsf T}W_1u\).
The diagonal contribution lies between \(2e^{-n^2}\) and \(3e^{-n^2}\), and the other real part has norm at most \(\sqrt n e^{-2n^2}\).
Consequently \(e^{-n^2}\le\alpha\le4e^{-n^2}\) on all sufficiently large odd sizes.

For the first summand of \(Q\), solving on an input \((f,0)\) forces the second component of the solution to be \(\alpha^{-1}uu^{\mathsf T}f\).
It must lie in the kernel of \(W_2\), and testing the first equation against \(u\) fixes its scalar.
The residual in that equation lies in \(\operatorname{ran}W_2\).
Every solution has the same second component, including the minimum norm solution.
The inverse on the other summand is exact, so on those odd sizes
\[
        R_n=W_1+{\rm i}W_2+W_3^2W_1-\alpha^{-1}uu^{\mathsf T}.
\]
The first three terms have polynomial norm on every sample by the entry bounds.
The trace gives
\[
           \max_{\lambda\in\operatorname{spec}R_n}|\lambda|
                 \ \ge\ |\operatorname{Tr} R_n|/n
                 \ \ge\ e^{n^2}/(8n)
\]
for all sufficiently large odd sizes.
The unit disk average of \(\log|z-\lambda|\) is \(\log|\lambda|\) outside the disk and \((|\lambda|^2-1)/2\) inside by circular integration.
Thus the ordinary disk averages of the normalized potentials diverge along the odd sizes on every sample.
The weak and centered conclusions above still hold on the full sequence in probability.

## Current assessment

[Selected decision](#decision-common-phase-limit-reviewed)

## Assessment history

### Decision common-phase-limit-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:45 |
| status | open |
| reason | The proposed argument combines the two preparations, the actual identity responses and the paired derivative comparison through singular sizes. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Convergence and its scope](#statement) | Common deterministic upper phases per letter and size, arbitrary flags, (L-off), (D-trunc) and the actual Moore–Penrose convention. |
| argument | [Conditional paths](#diagonal) | Small shifts on retained sites and two scales. |
| argument | [Marked directions](#directions) | Algebra on the moving active corner. |
| argument | [Sampling](#sites) | Initial actual inverse, exposure and eligible pools. |
| argument | [Prescriptions](#response) | Actual scalar drives, support and the equations at a secondary center. |
| argument | [One level](#point) | Positive sections, common successful marks and affine contractions. |
| argument | [Probe tuple](#probe) | Leaf representations and extraction of the multilinear coefficients. |
| argument | [Prescribed directions](#corner) | Inversion after the common contractions and the tolerance order. |
| argument | [Volume and limit](#limit) | Real compression, estimates in area and centered convergence. |
| argument | [Example](#example) | A fixed denominator singular at every odd size and divergence of the ordinary disk averages. |
| support | [the singular problem of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations for a fixed affine realization. |
| dependency | [upper triangular flags of \(Q^*\) and \(M_z\)](Yin_C_F0628_v1.md#actions) | The strict factors in the three groups, including the nonconstant copies. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | The triangular array normalization. |
| dependency | [the case with noise on every factor](Yin_C_F0722_v1.md#statement) | Earlier conclusion requiring noise on every factor. |
| dependency | [the one-shift case](Yin_C_F0726_v1.md#statement) | Earlier conclusion with one prevailing diagonal value per letter. |
| dependency | [the conditional subsequence argument](Yin_C_F0701_v1.md#reduction) | Conditional paths without a coupling restriction. |
| dependency | [the selection at two scales](Yin_C_F0749_v1.md#statement) | Mask choices at two scales and their common reference. |
| dependency | [the signed reference on the three triangular groups](Yin_C_F0694_v1.md#selectors) | The signed reference and changes on both orientations. |
| dependency | [repeated terminal selectors](Yin_C_F0746_v1.md#selector) | Repeated final colors and preservation of the active diagonal blocks. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | Comparison without an active position. |
| dependency | [paired algebra with both orders](Yin_C_F0722_v1.md#algebra) | The two orders, extra noises and the enlarged paired algebra. |
| dependency | [affine correction (6)](Yin_C_F0746_v1.md#middle) | Middle factors in the corner sum and their affine correction. |
| dependency | [actual Gaussian border and initial inverse](Yin_C_F0698_v1.md#inverse) | The actual inverse, active slots and transposed placements. |
| dependency | [the one-level sampling](Yin_C_F0722_v1.md#sites) | Border prefixes and invertibility at prescribed levels. |
| dependency | [recovery on the ordinary sites](Yin_C_F0750_v1.md#inputs) | Equations with real small diagonals and a common omission for probes and drives. |
| dependency | [ordinary singular estimate and flag bound](Yin_C_F0626_v1.md#variables) | Full nullity through the triangular groups. |
| dependency | [two-candidate construction](Yin_C_F0441_v1.md#sampling) | Two realizations at each strict upper entry. |
| dependency | [two-scale selection](Yin_C_F0749_v1.md#compatibility) | Uniform lower fractions in the two cuts. |
| dependency | [exposure of the two products](Yin_C_F0711_v1.md#sample) | Exposure and degree bounds for the two products of marks. |
| dependency | [the information used for the sparse projections](Yin_C_F0750_v1.md#compatibility) | Which projection exclusions precede the changes. |
| dependency | [the product of primary alphabets](Yin_C_F0713_v1.md#argument) | One primary choice per pool in every grouped position. |
| dependency | [prescribed response at dispersed sites](Yin_C_F0747_v1.md#statement) | The hypothesis and target for the actual stacked list. |
| dependency | [sparse force estimates (30)–(32)](Yin_C_F0750_v1.md#identity) | The estimate for every scalar row on that list. |
| dependency | [averaged version](Yin_C_F0747_v1.md#reverse) | Selection of the secondary row on a fixed alternative member. |
| dependency | [two orientations of the resolvent calculation](Yin_C_F0722_v1.md#prescription) | Simultaneous prescription on the actual and transposed columns. |
| dependency | [the phase calculation](Yin_C_F0711_v1.md#phase) | The two coefficients of the oblique resolvent identity. |
| dependency | [the derivative implication](Yin_C_F0720_v1.md#derivative) | Contraction polynomials, initial balls and polarization. |
| dependency | [full row selection](Yin_C_F0698_v1.md#primary) | Choosing the full physical rows before the first change. |
| dependency | [the successive distance argument](Yin_C_F0722_v1.md#point) | Bounded representations on a positive fraction at a prescribed point. |
| dependency | [the recovery of active products](Yin_C_F0750_v1.md#active) | Prepending a common shifted selector at both observations. |
| dependency | [the positive section argument](Yin_C_F0664_v1.md#positive) | Retained configurations before and after the star changes. |
| dependency | [the dimension estimate](Yin_C_F0630_v1.md#dimensions) | Equal widths from the residue and the rank of the changed stars. |
| dependency | [positive probability cube](Yin_C_F0630_v1.md#grids) | Primary injections and a positive probability cube. |
| dependency | [the grouping at a prescribed point](Yin_C_F0720_v1.md#corner) | Relative determinant and coefficient comparisons on that cube. |
| dependency | [the positive returns with one insertion leaf](Yin_C_F0716_v1.md#argument) | A common replacement leaf for many successful marks. |
| dependency | [Boolean derivative calculation](Yin_C_F0664_v1.md#derivative) | The two orders after the correction on the alternative. |
| dependency | [the affine contractions (17)](Yin_C_F0723_v1.md#incidence) | The affine labels and recovery with three common indices. |
| dependency | [common contraction estimate](Yin_C_F0720_v1.md#statement) | A simultaneous center and incident-record prediction on the leaves. |
| dependency | [the single probe proof](Yin_C_F0720_v1.md#probe) | The multilinear coefficient estimate after bounding the tuple directly. |
| dependency | [inverse substitution change (9)](Yin_C_F0746_v1.md#prefix) | Rewriting the shifted selector in the enlarged corner. |
| dependency | [sublinear omission with fixed tolerance](Yin_C_F0750_v1.md#small) | Keeping the response tolerance fixed on a sublinear omission schedule. |
| dependency | [real quantifier elimination](Yin_C_F0583_v1.md#convention) | Measurable choices in the finite tests. |
| dependency | [simultaneous stack estimate](Yin_C_F0705_v1.md#statement) | The single-class estimate on the physical letters. |
| dependency | [the individual algebra calculation](Yin_C_F0694_v1.md#fixed) | Direct and transposed entries in fixed unshifted spaces. |
| dependency | [common real site exclusion](Yin_C_F0703_v2.md#limit) | Kernel and omission exclusions in the real compression. |
| dependency | [the physical source calculation](Yin_C_F0694_v1.md#sources) | From the actual bordered inverse to the active part of the completion. |
| dependency | [center and volume calculation](Yin_C_F0709_v1.md#center) | The paired center and maximum-volume basis with extra terms. |
| dependency | [the ordinary estimates](Yin_C_F0627_v1.md#ordinary) | Logarithmic tails for the two Hermitian combinations of the triangles. |
| dependency | [level bounds](Yin_C_F0707_v1.md#levels) | Level-independent compression and degrees in the spectral variable. |
| dependency | [the two rank reductions and passage to the limit](Yin_C_F0709_v1.md#limit) | Inverse maximum and local area comparison up to a scalar. |
| dependency | [centered kernel estimate](Yin_C_F0510_v1.md#centering) | Disk bounds, centering and the weak and mean limits. |
| dependency | [the skew example](Yin_C_F0732_v1.md#example) | Odd nullity and the lower-left equation of the Moore–Penrose inverse. |

### Decision common-phase-limit-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:56 |
| status | proved |
| reason | The independent review verifies the actual inverses and exchanges, the probe calculation on the original balls, the paired volume comparison and the example. The conclusion through every size is in probability for the stated common-phase model. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Convergence and its scope](#statement) | Common deterministic upper phases per letter and size, arbitrary flags, (L-off), (D-trunc) and the actual Moore–Penrose convention. |
| argument | [Conditional paths](#diagonal) | Small shifts on retained sites and two scales. |
| argument | [Marked directions](#directions) | Algebra on the moving active corner. |
| argument | [Sampling](#sites) | Initial actual inverse, exposure and eligible pools. |
| argument | [Prescriptions](#response) | Actual scalar drives, support and the equations at a secondary center. |
| argument | [One level](#point) | Positive sections, common successful marks and affine contractions. |
| argument | [Probe tuple](#probe) | Leaf representations and extraction of the multilinear coefficients. |
| argument | [Prescribed directions](#corner) | Inversion after the common contractions and the tolerance order. |
| argument | [Volume and limit](#limit) | Real compression, estimates in area and centered convergence. |
| argument | [Example](#example) | A fixed denominator singular at every odd size and divergence of the ordinary disk averages. |
| support | [the singular problem of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations for a fixed affine realization. |
| dependency | [upper triangular flags of \(Q^*\) and \(M_z\)](Yin_C_F0628_v1.md#actions) | The strict factors in the three groups, including the nonconstant copies. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | The triangular array normalization. |
| dependency | [the case with noise on every factor](Yin_C_F0722_v1.md#statement) | Earlier conclusion requiring noise on every factor. |
| dependency | [the one-shift case](Yin_C_F0726_v1.md#statement) | Earlier conclusion with one prevailing diagonal value per letter. |
| dependency | [the conditional subsequence argument](Yin_C_F0701_v1.md#reduction) | Conditional paths without a coupling restriction. |
| dependency | [the selection at two scales](Yin_C_F0749_v1.md#statement) | Mask choices at two scales and their common reference. |
| dependency | [the signed reference on the three triangular groups](Yin_C_F0694_v1.md#selectors) | The signed reference and changes on both orientations. |
| dependency | [repeated terminal selectors](Yin_C_F0746_v1.md#selector) | Repeated final colors and preservation of the active diagonal blocks. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | Comparison without an active position. |
| dependency | [paired algebra with both orders](Yin_C_F0722_v1.md#algebra) | The two orders, extra noises and the enlarged paired algebra. |
| dependency | [affine correction (6)](Yin_C_F0746_v1.md#middle) | Middle factors in the corner sum and their affine correction. |
| dependency | [actual Gaussian border and initial inverse](Yin_C_F0698_v1.md#inverse) | The actual inverse, active slots and transposed placements. |
| dependency | [the one-level sampling](Yin_C_F0722_v1.md#sites) | Border prefixes and invertibility at prescribed levels. |
| dependency | [recovery on the ordinary sites](Yin_C_F0750_v1.md#inputs) | Equations with real small diagonals and a common omission for probes and drives. |
| dependency | [ordinary singular estimate and flag bound](Yin_C_F0626_v1.md#variables) | Full nullity through the triangular groups. |
| dependency | [two-candidate construction](Yin_C_F0441_v1.md#sampling) | Two realizations at each strict upper entry. |
| dependency | [two-scale selection](Yin_C_F0749_v1.md#compatibility) | Uniform lower fractions in the two cuts. |
| dependency | [exposure of the two products](Yin_C_F0711_v1.md#sample) | Exposure and degree bounds for the two products of marks. |
| dependency | [the information used for the sparse projections](Yin_C_F0750_v1.md#compatibility) | Which projection exclusions precede the changes. |
| dependency | [the product of primary alphabets](Yin_C_F0713_v1.md#argument) | One primary choice per pool in every grouped position. |
| dependency | [prescribed response at dispersed sites](Yin_C_F0747_v1.md#statement) | The hypothesis and target for the actual stacked list. |
| dependency | [sparse force estimates (30)–(32)](Yin_C_F0750_v1.md#identity) | The estimate for every scalar row on that list. |
| dependency | [averaged version](Yin_C_F0747_v1.md#reverse) | Selection of the secondary row on a fixed alternative member. |
| dependency | [two orientations of the resolvent calculation](Yin_C_F0722_v1.md#prescription) | Simultaneous prescription on the actual and transposed columns. |
| dependency | [the phase calculation](Yin_C_F0711_v1.md#phase) | The two coefficients of the oblique resolvent identity. |
| dependency | [the derivative implication](Yin_C_F0720_v1.md#derivative) | Contraction polynomials, initial balls and polarization. |
| dependency | [full row selection](Yin_C_F0698_v1.md#primary) | Choosing the full physical rows before the first change. |
| dependency | [the successive distance argument](Yin_C_F0722_v1.md#point) | Bounded representations on a positive fraction at a prescribed point. |
| dependency | [the recovery of active products](Yin_C_F0750_v1.md#active) | Prepending a common shifted selector at both observations. |
| dependency | [the positive section argument](Yin_C_F0664_v1.md#positive) | Retained configurations before and after the star changes. |
| dependency | [the dimension estimate](Yin_C_F0630_v1.md#dimensions) | Equal widths from the residue and the rank of the changed stars. |
| dependency | [positive probability cube](Yin_C_F0630_v1.md#grids) | Primary injections and a positive probability cube. |
| dependency | [the grouping at a prescribed point](Yin_C_F0720_v1.md#corner) | Relative determinant and coefficient comparisons on that cube. |
| dependency | [the positive returns with one insertion leaf](Yin_C_F0716_v1.md#argument) | A common replacement leaf for many successful marks. |
| dependency | [Boolean derivative calculation](Yin_C_F0664_v1.md#derivative) | The two orders after the correction on the alternative. |
| dependency | [the affine contractions (17)](Yin_C_F0723_v1.md#incidence) | The affine labels and recovery with three common indices. |
| dependency | [common contraction estimate](Yin_C_F0720_v1.md#statement) | A simultaneous center and incident-record prediction on the leaves. |
| dependency | [the single probe proof](Yin_C_F0720_v1.md#probe) | The multilinear coefficient estimate after bounding the tuple directly. |
| dependency | [inverse substitution change (9)](Yin_C_F0746_v1.md#prefix) | Rewriting the shifted selector in the enlarged corner. |
| dependency | [sublinear omission with fixed tolerance](Yin_C_F0750_v1.md#small) | Keeping the response tolerance fixed on a sublinear omission schedule. |
| dependency | [real quantifier elimination](Yin_C_F0583_v1.md#convention) | Measurable choices in the finite tests. |
| dependency | [simultaneous stack estimate](Yin_C_F0705_v1.md#statement) | The single-class estimate on the physical letters. |
| dependency | [the individual algebra calculation](Yin_C_F0694_v1.md#fixed) | Direct and transposed entries in fixed unshifted spaces. |
| dependency | [common real site exclusion](Yin_C_F0703_v2.md#limit) | Kernel and omission exclusions in the real compression. |
| dependency | [the physical source calculation](Yin_C_F0694_v1.md#sources) | From the actual bordered inverse to the active part of the completion. |
| dependency | [center and volume calculation](Yin_C_F0709_v1.md#center) | The paired center and maximum-volume basis with extra terms. |
| dependency | [the ordinary estimates](Yin_C_F0627_v1.md#ordinary) | Logarithmic tails for the two Hermitian combinations of the triangles. |
| dependency | [level bounds](Yin_C_F0707_v1.md#levels) | Level-independent compression and degrees in the spectral variable. |
| dependency | [the two rank reductions and passage to the limit](Yin_C_F0709_v1.md#limit) | Inverse maximum and local area comparison up to a scalar. |
| dependency | [centered kernel estimate](Yin_C_F0510_v1.md#centering) | Disk bounds, centering and the weak and mean limits. |
| dependency | [the skew example](Yin_C_F0732_v1.md#example) | Odd nullity and the lower-left equation of the Moore–Penrose inverse. |
| review | [Independent review](../audits/reviews/Yin_R_F0755_v1.md#finding) | Independent review of the common-phase limit with arbitrary diagonal variations and singular samples. |
