---
author: Yin
---

# Singular evaluations with a subquadratic set of exceptional pairs

<a id="statement"></a>
## The limit on the original samples

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider any fixed affine realization
\[
           M_z=\begin{pmatrix}D-zI_m&C\\ B&Q\end{pmatrix},\qquad
           R_n=D(W)-C(W)Q(W)^\dagger B(W),\qquad
           R_\infty=D(s)-C(s)Q(s)^{-1}B(s).
\]
Here \(Q\) has order \(q\), \(s\) is a free standard semicircular family in a finite von Neumann algebra with a faithful normal trace, and \(Q(s)\) is injective.
Use its affiliated inverse and the Moore–Penrose inverse on every finite sample.
Allow arbitrary [strict flags of the three triangular groups](Yin_C_F0628_v1.md#actions), including silent layers, repetitions and arbitrary extensions.

Take the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\) on the matrix scale.
Assume (L-off) and (D-trunc).
Suppose there are deterministic signs \(\sigma_j\), unit complex numbers \(h_j(i)\), and a deterministic set \(\mathcal E\) of \(o(n^2)\) unordered pairs such that
\[
           \sigma_j (W_j)_{ki}=h_j(i)\bar h_j(k)(W_j)_{ik}
                  \quad (i\ne k,\ \{i,k\}\notin\mathcal E) .          \tag{1}
\]
All these data can vary with size.
On the exceptional pairs allow arbitrary upper laws under the stated independence, moment and tail assumptions.
There is no maximum degree bound on the exceptional set.

Then through all sizes with arbitrary coupling over sizes the eigenvalue probabilities of \(R_n\) converge weakly in probability to the Brown measure of \(R_\infty\), with algebraic multiplicities, masses \(1/(mn)\) and normalized free output trace.
Their mean probabilities converge weakly.
After subtracting the respective unit disk averages, the logarithmic potentials converge in probability in every local \(L^v,\ 1\le v<\infty\), and every positive finite moment of the norm error on each fixed disk tends to zero.
[The example below](#example) has exceptional pairs at every site and divergent ordinary disk averages on all large odd sizes.

<a id="argument"></a>
## Data shared across the changes

Use [the diagonal reduction](Yin_C_F0722_v1.md#diagonal).
The conclusions in probability and for the one-size integrals depend only on the marginals.
Along every subsequence use a further subsequence with the truncated square averages vanishing almost surely and work on such a fixed diagonal path.
Reassign \(o(n)\) exceptional diagonal sites to zero in the estimates so that the resulting diagonals \(w_j\) tend uniformly to zero.
Keep the original diagonals in the physical equations and in the completion.

Use [the readings (A) and (B)](Yin_C_F0775_v1.md#statement) for the two physical orientations and [the decomposition of the defect](Yin_C_F0775_v1.md#defect).
Write \(W_j^\circ\) for the zero-diagonal letters,
\(V_j=W_j^\circ-C_j,\ c_j=w_j+C_j\) for the fitted decomposition and
\[
   N_j=(A_j,B_j),\quad B_j=\sigma_j A_j^{\mathsf T},\quad
   N_{j,ik}=(A_j,h_j(i)\bar h_j(k) B_j),\qquad j>0.
\]
Use the drift \(N_0(i)\), the crossings \(\Gamma_{\alpha,ik}\), the local inverse blocks \(F_{i,ab}\) and the site sets \(O,D_0\) there.
For the second orientation use \(\sigma_j W_j^{\mathsf T}\) against \(B_j\).
Its remainder after using the drift and \(N_{j,ik}\) against \(V_j\) is the corresponding sum against \(\Gamma_{\alpha,ik}\) of bounded matrices \(\widetilde Y_\alpha\), up to a fixed number of scalar site matrices with rank sum \(O(\zeta n)+o(n)\).
This estimate is for the reassigned diagonal.
For now \(\zeta>0\) is fixed sufficiently small and so is an upper loss target \(\chi<1/10\) for availability in (B).
All arguments at a fixed level take place on regular compact regions of the spectral sheets.

Use the reference site \(o\), its corrected terminal \(\widehat F_o\), the noisy idempotent \(e\), \(L_i\) and its right inverse \(R_i\) on \(e\) from [the bordered reference calculation](Yin_C_F0767_v1.md#statement).
Here \(R_i\) with a site index is an input map.
Use \(a\le e\) on the active layers, the numerical projection \(\Pi\), the injection \(J\) in the physical orientation and \(\mathbf J\) in the pair.
Use \(a_*\) for the individual active dimension.
The case \(a_*=0\) follows from [the empty comparison](Yin_C_F0627_v1.md#assembly).
For \(a_*>0\) write \(\Phi\) for the flip and use [the active changes (4) and (5)](Yin_C_F0767_v1.md#active),
\[
 \mathcal B_i=\Phi(S_i),\qquad \Pi S_i^{-1}=\Pi(S^a)^{-1} L_i,\qquad
             S^a=a\Pi+(I-a)(I-\Pi).                                  \tag{2}
\]
On \(D_0^c\) use the matrix formulas with the actual unit profiles, including in \(L_i\), and with the same small shifts.
The [triangular inverse](Yin_C_F0767_v1.md#reverse) remains available there.
Only on \(D_0\) do we require the bounded expressions by paired paths.

At the anchor take [the finite lists between the active corners](Yin_C_F0767_v1.md#lists), identified with the numerical active slots by \(S^a,\Phi(S^a)\).
Use the [forward and reverse direction construction](Yin_C_F0707_v1.md#directions) there.
Indeed an invertible forward direction on these corners with a bounded reverse is obtained from the [local marked products](Yin_C_F0694_v1.md#words) at zero shift, evaluating the same expressions at the small anchor shifts and sandwiching by the two active selectors.
All its diagonal blocks remain invertible by continuity.
A reverse evaluated in the same manner is corrected by inversion of their product in the active corner using the characteristic polynomial.
This uses a common bounded degree clearing.
Composing these two directions with the finite input lists gives forward and reverse lists \(C_\tau,T_\tau\) with bounded expansions, products and flips, even through silent intermediate layers.
These lists and the common denominator for them do not require any choices of primary or secondary changes.

Use [the preparation order for the readings](Yin_C_F0775_v1.md#order) and [the sparse sampling](Yin_C_F0773_v2.md#sampling) for all letters used in changes.
In particular expose \(\mathcal E\), never changing such a position.
Use the independent Gaussian border lists without masking.
Resolve all candidate records incident to the ordinary omission \(O^c\) before the projection for sparse forces.
Use the common \(O\) with \(|O^c|=o(n)\) in probability as the initial site set, including for the additional independent probes.
The choices of this set, \(D_0,o\), the site profiles in (2), and the data for the common degree clearings use no remaining fair bit.
The unprobed choices for the determinant comparison are independent of level, with the matrices themselves evaluated at the indicated level.
The sparse projections and the constructions for [the overlapping response prescriptions](Yin_C_F0776_v1.md#statement) can use the prescribed level but precede the remaining choices of marks as specified there.
They do not change the initial site set.

<a id="classes"></a>
## Generating a fixed direction with one marked letter

Take the combined simple classes of [the signed reference calculation](Yin_C_F0653_v1.md#signed) on the active positions.
As in [the class decomposition](Yin_C_F0769_v1.md#classes) take pairwise annihilating input selectors summing to \(a\).
Indeed sandwich each local class selector by the remaining idempotent and apply the polynomial projection at zero and one with multiplicity at least the flag size.
The diagonal values are the prescribed class projections, and the final strictly triangular idempotent is zero.
Use the paired output selectors, by flipping with the transpose classes exchanged.
For each class choose a letter \(j\) nonzero on it.
All equivalent signed diagonal copies admit this mark.
Decompose each listed forward direction by these output selectors **before** choosing the sites below.

Take any permissible secondary center \(i\) and primary leaf \(\lambda\) in \(D_0\).
Use the finite lists in [the prescription columns (4)](Yin_C_F0776_v1.md#columns) and [the new paired paths (8)](Yin_C_F0776_v1.md#path),
\[
             K_{i\lambda}=F_{i,ab}N_{k,io}P\mathcal T_\lambda,
             \qquad K^{\rm new}_{i\lambda}=K_{i\lambda}+o(1).
\]
Here \(k>0\), \(P\) ranges over bounded reference input lists, and \(\mathcal T_\lambda\) ranges over [the corrected terminal list](Yin_C_F0775_v1.md#span).
The new paths are uniformly bounded expressions.
We claim that the maps
\[
           \Phi(R_i) N_j K^{\rm new}_{i\lambda} N_j R_\lambda          \tag{3}
\]
with bounded anchor output and input actions on their two sides generate an isomorphism between the two selectors of the chosen class with bounded reverse in the corresponding space.

First work on one diagonal copy at zero shifts, with the original \(K\).
Both end changes are invertible on that copy.
The joint images of the noises span its output.
Otherwise a nonzero row annihilating them all gives a constant row, which splits off a scalar constant diagonal factor by changes of row and column coordinates, or is a zero row contradicting fullness.
The scalar order case would have no noise.
The images of the inverse blocks together span the input by invertibility of the auxiliary substitution.
Consequently \(N_j F_{i,ab}N_{k,io}\) is nonzero for some \(a,b,k\), since the individual unit factors do not affect those images.
The projection of \(P\) onto that copy gives every input matrix, by the local simple algebra.
The terminal list spans every matrix from output to input there, with bounded coefficients.
After the nonzero right occurrence of \(N_j\), these intervening choices can therefore give a nonzero product through the left one.
Any list index omitted under (4) of the prescription has zero active diagonal everywhere and contributes nothing to this diagonal calculation.
Applying the outer local actions, which project onto all output and input matrices respectively, gives every matrix unit on the copy.

Equivalently, on each copy the determinant of a general sum after sandwiching by the two selectors is a nonzero polynomial in its scalar coefficients.
The product of these finitely many polynomials is nonzero.
The largest minimum absolute determinant on the coefficient unit ball has a positive uniform lower bound.
Indeed along a contrary sequence take limits of the regular level, phases and finitely many bounded lists.
All the separate spanning assertions persist by their bounded expansions, so the same product argument applies, with omitted indices contributing zero.
The shifts, terminal perturbations and the change to \(K^{\rm new}\) tend uniformly to zero in this comparison.
This proves simultaneous invertibility on the copies with a bounded triangular inverse.
A bounded reverse expression follows by composing with a local reverse invertible on those diagonal blocks, then applying the characteristic polynomial in the selected corner.
For the local reverse one may sandwich the already constructed reverse for the active corner by the class selectors, since its diagonal blocks identify the corresponding copies.

Apply the resulting isomorphism followed on the right by its reverse to any summand with this output selector.
It follows that the summand is a bounded sum using (3) and anchor actions supported on \(\Phi(a),a\).
Only the expression depends on \(i,\lambda\).
Its value is the fixed summand at the given level.

<a id="derivative"></a>
## Observing the two physical ends

Use [the physical insertion and extraction](Yin_C_F0707_v1.md#observations)
\[
 \mathcal C_i=(\mathcal B_i^+)^{-1}J,\quad
 \mathcal R_i=J^{\mathsf T}(S_i^+)^{-1},\quad
                    X=I_O^{\mathsf T}\mathcal R G\mathcal C I_O ,
\]
where \(I_O\) extends by zero and \(G\) is the transversely bordered inverse in fixed channel coordinates.
Use [the finite derivative test](Yin_C_F0690_v1.md#derivative) on \(X\) with both slots halved for the listed directions.
Put \(g_0=n/(\log n)^6,\ h=(\log n)^3\).
If the relative test with factor \(e^{400g_0}\) fails with probability bounded below along a subsequence at a prescribed regular level, keep one polarized multilinear part and one output summand at relative factor \(e^{300g_0}\) by the finite decompositions and the triangle inequality.
Use its mark \(j\).
In particular no joint successful section for several marks is required.
Write \(\sigma_*\) for the largest coefficient modulus of the unprobed polynomial of that part at the base, and use [one Gaussian tuple](Yin_C_F0720_v1.md#derivative) on the initial pairing variables.
For each occurrence \(\nu\) write
\[
   x_\nu=G\mathcal C I_O f_\nu,\quad
   y_\nu=G^{\mathsf T}\mathcal R^{\mathsf T} I_O g_\nu,\quad
   z_{\nu,l}=\binom{x_{\nu,l}}{y_{\nu,l}},\qquad
   \widehat z_{\nu,l}=\binom{x_{\nu,l}}{\bar h_j(l)y_{\nu,l}} .
\]
The probe forces have just the multipliers \(1,h_t,\bar h_t\) by (2).
Write \(p_\nu\) for the partial derivatives on this tuple at the base.

Select primary rows of all the \(\widehat z_{\nu,h_*}\) together, covering all but a sufficiently small fixed fraction of sites with bounded coefficients as detailed below.
For \(r\in D_0,\ \mu\in O\) and every bounded input path \(P_{ro}\) from the anchor, put \(T_{r\mu}=P_{ro}L_\mu\).
Then the row with blocks
\[
                  \binom{T^+_{r\mu}x_{\nu,\mu}}
                        {\bar h_j(r)T^-_{r\mu}y_{\nu,\mu}}            \tag{4}
\]
is a linear combination of the selected rows with sum of absolute coefficients at most \(e^{g_0}\), common to all occurrences.
To see this apply an arbitrary linear functional on these blocks.
Its measurements on the represented sites are bounded by a fixed multiple of its maximum modulus on the selected rows.
Use (A) with zero prediction and site phases \(\bar h_j(l)\), taking a factor \(\sqrt n\) in the initial threshold and passing to a limit for zero.
The resulting bound is at most \(e^{g_0}\) times that maximum since \(h=o(g_0)\).
Finite dimensional duality gives (4).

<a id="exchange"></a>
### From successful exchanges to scalar observations

Use [the Boolean derivative inequality (8)](Yin_C_F0664_v1.md#derivative) and [the maximum grouping at one level](Yin_C_F0720_v1.md#corner) with the actual physical solutions.
The common homogeneous equations at the alternative include the two annihilations for each occurrence and the bounded exclusions of that inequality.
The two extra matrix equations impose zero at the secondary leaves as in [the two-leaf comparison](Yin_C_F0631_v1.md#changes).
Use the prescribed width in the overlapping response result for the resulting bounds.
At equal border width the insertions, extractions, probes and coefficients are the same on the cube.

Take one successful secondary exchange in the row at \(i\), removing \(l\) and replacing it by \(u\), with alternative member \(t'\).
Write \(K=K^{\rm new}_{i\lambda}\).
For one selected primary center \(h_*\) let
\(I_{h_*}\alpha_0(y)+\beta_0(y)\pi_{h_*}\) denote the primary perturbation at the axis parameter \(y\).
Here \(I_i,\pi_i\) insert and extract physical site blocks.
The prescribed responses give
\[
  \pi_i G_{t'}\beta_0(y)=K^+ A_j,\qquad
  \alpha_0(y)G_{t'} I_i=
           \sigma_j\frac{h_j(\lambda)}{h_j(h_*)} A_j(K^-)^{\mathsf T}.
\]
Indeed at a primary increment \(d\) the two identity drives are \(\bar d,\sigma_j d\).
In transposing the second solution we use ordinary transpose, keeping \(y\) unchanged.
For the signed secondary increments \(d_{ik}\) in the row at \(i\), put
\[
 \begin{split}
 U_{i,k}&=\sum_\nu p_\nu y_{\nu,k}^{\mathsf T} A_j K^+ A_j x_{\nu,h_*},\\
 V_{i,k}&=\sum_\nu p_\nu y_{\nu,h_*}^{\mathsf T} A_j(K^-)^{\mathsf T} A_j x_{\nu,k}.
 \end{split}
\]
The two resolvent identities at the base give, as in [the physical exchange calculation](Yin_C_F0769_v1.md#exchange),
\[
  \left|\sum_{k\in\{l,u\}}d_{ik}
    \left(h_j(i)\bar h_j(k)U_{i,k}
                  +\frac{h_j(\lambda)}{h_j(h_*)} V_{i,k}\right)\right|
                                    \le e^{5g_0}\sigma_* .            \tag{5}
\]
In fact the first product uses the column coefficient \(\bar d_{ik}A_j\), the second uses the row coefficient \(d_{ik}A_j\) with the sign \(\sigma_j\).
After multiplication by \(\sigma_j\) the first weight is exactly \(h_j(i)\bar h_j(k)d_{ik}\) by (1) on both changed positions.
The annihilations remove the terms at the alternative and at the two secondary leaves in the corresponding differences.
The bound absorbs the prescription cost \(e^{C h}\) and polynomial factors.

Let \(\mathcal J\) exchange orientations and write
\[
 \begin{split}
  D_{i\lambda}&=(h_j(i) A_j K^+ A_j,\ h_j(\lambda) B_j K^- B_j),\\
  b_{i,k}&=\sum_\nu p_\nu
                \widehat z_{\nu,k}^{\mathsf T}\mathcal J D_{i\lambda}
                       \widehat z_{\nu,h_*}.
 \end{split}                                                         \tag{6}
\]
This gives precisely the expression in parentheses in (5), since the second term has two transposed noises and \(\sigma_j^2=1\).
In particular \(b_{i,k}\) is defined without requiring a mark at \(\{i,k\}\).
At a successful exchange,
\[
               |b_{i,l}+(d_{iu}/d_{il}) b_{i,u}|
                               \le e^{6g_0}\sigma_*,                 \tag{7}
\]
using \(|d_{il}|\ge1/(3n)\).
All entries of \(D_{i\lambda}\) over the fixed list indices form one center vector.
They may depend on the preparation at the given level and are fixed before the secondary marks.
They do not depend on \(h_*\).
For the different \(h_*\) use separate observations with the same center vector.

<a id="section"></a>
### Selection and predictions

We specify the order giving (4) and enough observations (7).
Use the ordinary mask on \(O\), without suppressing \(D_0^c\).
Choose \(\zeta\) and the contractions small in loss so the loss of available primary leaves and of eligible secondary centers in [the initial response restrictions](Yin_C_F0776_v1.md#loss) is at most \(\chi n+o(n)\) each.
This choice only needs the fixed lists for the corrections, with the smaller rank allowances permitted in preparing (A).
Make these preparations first with the stated \(\chi\), taking the missed fraction \(\eta>0\) in (A) for the probe tuple before the prediction rates.
Neither of the two small pools below must use all the available sites.

Choose disjoint primary leaf and secondary center pools of size \(\lfloor\alpha n\rfloor\) each within those respective sets in \(O\cap D_0\).
Use the rest of **all** \(O\) as both primary centers and secondary leaves.
Take \(\alpha>0\) sufficiently small compared with \(\eta\), then the further missed fractions in the two products small enough that (A) applies twice.
This is the arrangement of [the two disjoint cuts](Yin_C_F0755_v1.md#pools) with the limited availability needed only for the two small pools.
In particular a fixed positive loss in \(\chi\) does not consume any fixed part of \(\eta\).
The primary test only uses the sparse reading at the changed leaves.
The extra secondary leaf equations use the full physical rows and require no lower bound on the projections of these leaves in (B).
Forbid the boundedly many center-leaf conflicts of the secondary prescription.
Expose any remaining bits outside the cuts.

Use [the primary sampling and reverse weights](Yin_C_F0773_v2.md#primary).
Choose the primary row count by the dimension of the stacked blocks for (4).
The successive selection on the large pool gives a positive fraction of tuples covering all but the prescribed small fraction by bounded linear combinations, after the bad degree rows are omitted.
Use [the residue and rank argument](Yin_C_F0630_v1.md#dimensions) for the border width, first keeping a residue with modulus larger than twice the denominator order times the number of row centers including the secondary one.
Changes on this many centers preserve the width when both members have the selected residue.
Use the actual width in \(G\), with deterministic sublinear upper schedules, and the same independent lists on all compared members of equal width.
Take the fixed number of grouped axes after counting the common equations and deletions.
The [positive primary box](Yin_C_F0630_v1.md#grids) and the maximum grouping give a positive lower bound \(p_0\) on the section in the secondary product.
Here the packet length is a fixed additional parameter, chosen as follows.

At each primary leaf \(l\) take the vector of all
\((\mathcal T_l^+,h_j(l)\mathcal T_l^-)\) in common order.
They are determined before the fair bits.
Use packets on individual Boolean positions so every changed group contains a packet.
By the primary sampling assertion a sufficiently long fixed packet represents all but any prescribed small fraction of the full leaf pool with bounded coefficients.
Take the missed fraction small enough for a common leaf \(\lambda\) for the bounded number of packets, and impose disjointness and absence of sparse-support conflicts on the drawn symbols.
More explicitly, on the sampled row choose ordered disjoint packets of marked positions and resample the bounded set of symbols on those positions by uniform injections into the remaining alphabet.
Use two choices per packet in the box count.
The one-corner marginal and the repeated-box lower bound hold for packet alphabets by the same averaging, with a collision error \(O(1/b_n)\) for fixed packet length and grid width.
The positive box bound for the product draws depends on the number of positions **of packets**, not the number of symbols in each packet.
The perturbation rank in the grouping depends only on the number of row centers.
Thus the packet failure probability can be taken below the required box margin, using the incidence assertion there and then the conflict bound for the resulting fixed support size.
Group, fix the strings and the maximizing base by the bounded choices at one level, and take a section, also exposing the secondary pairs meeting the selected primary centers.
The good row margins for reverse weights absorb those boundedly many deleted partners.
The packet vectors and the symbols then specify \(\lambda\) before the surviving secondary product.

Take half the initial probability when computing the positive section bound.
Choose the tolerance in [the reverse average](Yin_C_F0776_v1.md#weights) small enough for this bound, the fixed label counts for the comparisons and the required missing fractions in [the sparse return argument](Yin_C_F0773_v2.md#returns).
Use constant scores and the bounded comparison labels.
The assignments disqualified by mutual conflict of the two leaves cost \(O(1/b_n)\) in this average.
The number of simultaneous extra leaf equations stays fixed.
Impose the preliminary estimates including the reverse average on the original members before taking the sections.
In particular a witness at an alternative uses the estimate on that member, by reversible counting.
No exterior estimate is conditioned on returning to the failed event.

The returns now give a common member and some center \(i_0\) in the secondary pool whose vector in (6) is represented on all but the prescribed fraction of the large pool by the vectors of successful centers.
Use at most \(O(n/b_n)\) selected centers and \(O(n/b_n)\) replacement leaves in total, with bounded length and coefficient moduli at most one at each represented leaf.
The vector can include a constant coordinate.
In (7) expand \(b_{i,u}\) as a linear function of the center entries, with the common values at \(u\) as unrestricted coefficients.
After representing \(i_0\), its measurements \(b_{i_0,l}\) thus satisfy the scalar observation for (A) within \(e^{8g_0}\sigma_*\) in Euclidean norm, modulo a prediction.
For the discrete choices use [the incidence menu](Yin_C_F0773_v2.md#menu), which costs \(\exp(O(n))\).
The ratios in (7) use only the incident records of the selected centers.
For the possibly adaptive numerical vectors use [the rational prediction calculation](Yin_C_F0774_v1.md#application).
Include their coordinates, those of \(i_0\) and the common replacement values in \(o(n)\) free parameters.
Each representation uses a nonsingular minor with bounded size and a bounded number of such coordinates, so has bounded local degree.
The discrete menu includes the minors at the same exponential cost.
This verifies [the enlarged prediction hypotheses](Yin_C_F0774_v1.md#statement) even though \(K^{\rm new}\) need not be expressible from the incident records.
Only its choice before the secondary bits was needed in the returns.

<a id="assembly"></a>
### Assembling the derivative

Write \(i=i_0\).
Apply (A) to (6), with rows given by the blocks
\(p_\nu(\mathcal J D_{i\lambda}\widehat z_{\nu,h_*})^{\mathsf T}\), phases \(\bar h_j(l)\) and root \(r=i\).
Use \(P_{io}=R_i H\), with \(H\) a bounded anchor input action supported by \(a\).
Only after this estimate on all selected primary rows, use (4) with \(r=\lambda\) and \(P_{\lambda o}=R_\lambda T\), for the same kind of action \(T\).
The estimate is valid at zero threshold by a decreasing limit.
It gives for \(k,\mu\in O\)
\[
 \left|\sum_\nu p_\nu(H_{ik}z_{\nu,k})^{\mathsf T}\mathcal J
                     N_j K^{\rm new}_{i\lambda}N_j T_{\lambda\mu}z_{\nu,\mu}
              \right|\le e^{20g_0}\sigma_*,
 \quad H_{ik}=R_i H L_k,\qquad T_{\lambda\mu}=R_\lambda T L_\mu .     \tag{8}
\]
The two factors \(\bar h_j(i),\bar h_j(\lambda)\) on the minus components cancel the factors in (6) by the exchange \(\mathcal J\).
All occurrences stay on the same tuple, and the coefficients used in the two applications of (A) can depend on its actual values.

For the selected direction summand \(C\) the physical coefficient at \(k,\mu\) is
\[
  \mathcal B_k^{-1}\mathbf J C\mathbf J^{\mathsf T} S_\mu^{-1}
   =\Phi(L_k)\Phi(S^a)^{-1}
                  \mathbf J C\mathbf J^{\mathsf T}(S^a)^{-1} L_\mu
\]
by (2).
By (3) it is a bounded sum of the coefficients
\(\Phi(H_{ik}) N_j K^{\rm new}_{i\lambda}N_j T_{\lambda\mu}\).
Thus [the physical contraction identity (11)](Yin_C_F0707_v1.md#observations) and (8) bound the derivative at every pair of physical endpoints in that summand.
Use [the Gaussian coefficient test](Yin_C_F0720_v1.md#probe) at relative threshold \(e^{-g_0}\) on this fixed summand before taking the successful sections.
Conditional on the unprobed data with the masks fixed it costs at most \(k' n e^{-2g_0/k'}\) for \(k'\) probe groups per test.
The polynomially many endpoint and list choices are harmless.
It follows that each derivative coefficient is bounded by \(e^{22g_0}\sigma_*\).
Summing on the polynomially many coordinates and endpoints, undoing polarization on the original unit balls and using the finite lists contradicts the failed event.
We have proved the relative derivative test at \(e^{400g_0}\) in probability at almost every prescribed level.

<a id="limit"></a>
## Comparison on the original completion

Here are the changes in [the determinant comparison for arbitrary flags](Yin_C_F0769_v1.md#limit).
Use [the actual completion](Yin_C_F0694_v1.md#statement) \(N_z\) and its changed middle square \(A\), with (2) on the middle group.
Use [the stack with site multipliers](Yin_C_F0757_v1.md#statement) for \(1,h_j,\bar h_j\) with [the diagonal and exterior provisions](Yin_C_F0762_v1.md#volume).
Those profiles are deterministic.
The changes in (2) meet the component hypotheses by their individual memberships.
For each direction extend the plus component and the ordinary transpose of the minus component by zero on the inactive slots.
They belong to the fixed individual active corner by the individual membership of each path, of the changes and of \(\Pi\), using the flip for the transposed component.
This also gives the required stable ideal inclusions in the insertion and extraction calculation.
The stack may use its own ordinary construction.
Its initial exclusions, including the axes of large diagonal entries, are taken with the full physical pencil.

Until now \(\chi,\zeta\) and all auxiliary thresholds have been fixed.
The derivative test was on \(O\), with a sublinear omission, even at those fixed thresholds.
Let \(\chi\downarrow0\) and \(\zeta\downarrow0\) sufficiently slowly by a deterministic diagonal choice on the conditional path.
For each fixed stage use integration of the pointwise failure probabilities on the compact regions, also imposing the size and norm events for that stage.
Increasing the initial sizes for the successive stages gives vanishing exceptional area in probability, sublinear losses in \(D_0\) and in the scalar rank remainder, and the same prescribed \(g_0\).
In this choice the lists, profile counts and degree bounds in the determinant comparison have fixed upper bounds, independent of the stage.
All additional errors bounded for each stage by \(e^{C h}\) were absorbed before this passage.
Use the finite-dimensional [rank and measurability conventions](Yin_C_F0583_v1.md#convention).
Null sets for the physical inverse and transversality can be discarded by the finite empirical spectrum, Gaussian tests and Fubini, including the finitely many corners of each fixed-size experiment.

Enlarge the common conjugation-invariant exclusion \(E\) of the stack to include the axes outside \(O\cap D_0\), the reassigned axes, and both denominator kernel images with the required multipliers.
For the full middle compression include also the direct output profiles on the site-coordinate images of \(\ker Q(W)^*\) and the adjoint input profiles on those of \(\ker Q(W)\), together with their conjugates.
Include all channel-coordinate ranges of the rank remainder after the active output changes, and their conjugates.
Indeed the scalar site matrices in that remainder are independent of level and of total rank \(o(n)\) in probability.
The output changes are sums of a bounded number of common channel matrices times diagonal profiles given by fixed products of \(h,\bar h,c\), by the explicit triangular inversion in (2).
It suffices to include the corresponding images of the original ranges by all these scalar profiles.
This costs \(o(n)\) dimensions in probability and uses no spectral level.
Add at most three real exclusions so \(N=n-\dim E\) is divisible by four.
Take a real isometry onto \(E^\perp\) and the associated active insertions \(\iota,\kappa\).
Then
\[
             D^0=\kappa^* A\iota,\qquad
             Z^{\rm act}=\iota^* A^{-1}\kappa
\]
give the compressed center and the compressed inverse, respectively.
By [the projected source equations](Yin_C_F0757_v1.md#sources) the latter is precisely the compression of \(X\).
The constant diagonal layers before completion are unchanged by (2).
They have sublinear nullities by the singular laws, so [the complementary square argument](Yin_C_F0707_v1.md#observations) gives \(\dim\ker X=o(n)\) in probability.

On the retained sites every forward term \(N_{ik}\) of the drift, ordinary crossings or \(\Gamma\) crossings has the expansion
\[
    \Pi\mathcal B_i N_{ik} S_k\Pi
             =\Pi\Phi(S^a)\Phi(R_i) N_{ik} R_k S^a\Pi
\]
by the finite lists at the anchor.
The middle path between the selectors expands in those lists with bounded separated site coefficients.
The remainder vanishes after compression, as does the completion correction by the kernel exclusions.
The two resulting corners are precisely \(D^0\) and \((D^0)^{\mathsf T}\), since the paired systems and changes are flips and the isometry is real.
The scalar coefficient matrices in the lists are bounded sums of compressions of \(V_j,\widetilde Y_\alpha\) and bounded diagonals, with bounded diagonal factors on either side.
Their squared Hilbert–Schmidt norms divided by \(n\) are tight by the original second moments and the indicated norm bounds.
Hence their positive logarithms over any \(o(n)\) largest singular values sum to \(o(n)\) in probability by concavity on the squares.

For the active diagonal products use [the ordinary cutoffs](Yin_C_F0627_v1.md#ordinary) on the fixed copies and the reassigned matrices \(W_j^\circ+w_j\) as in the diagonal provisions above.
They agree on the ordinary compression that kills the reassigned axes.
Interlacing transfers the retained log products and tails to the whole reassigned copies with the rank loss of that compression, since their unrestricted upper logarithmic tails are controlled by the second moments and bounded diagonals.
Replace the excluded bottom values by ones in the singular coordinates.
On the plus diagonal layer the input change in (2) is identity and the output change has bounded norm and bounded inverse with determinant of modulus one.
The latter preserves the repaired log product and the two positive tail estimates for the repaired copy and its inverse.
Compression with zero extension costs at most twice the layer order times \(\dim E\) in further rank.
[The two interlacing comparisons (13)](Yin_C_F0694_v1.md#tails) give the retained two tails and products up to \(o(n)\) in the actual compression.

Apply [the paired algebra and site grouping](Yin_C_F0707_v1.md#determinant) at \(o\) with the four corner lists above.
The [complementary minor computation](Yin_C_F0707_v1.md#minors) uses the **original** completion with unchanged constant diagonal blocks before completion.
Together with the two tail estimates this gives the determinant maximum comparison at sufficient sublinear rank by [the varying algebra estimate](Yin_C_F0692_v1.md#statement).
In [the level argument](Yin_C_F0707_v1.md#levels) the extra determinant prefactor has modulus one by (2).
The common degree clearing gives degree \(O(1+n-N)\) for the cleared inverse polynomial by the complementary minors.
For a rank \(k\) increment after extracting the volume the same expansion gives denominator degree \(O(1+k)\) and numerator degree \(O(n)\).
The site multipliers, basis sites for the degree clearings and final isometry are level independent.
Large original diagonal entries may occur in these minors without any bound on their positive logarithms.

Use [the coupled rank reduction](Yin_C_F0690_v1.md#statement) on the initial \(X\) with both slots halved.
The derivative estimate and sublinear nullity give logarithmic cost \(O(g_0)\) at rank \(2a_*\), also on \(Z^{\rm act}\) by the isometry.
For larger ranks [the stack transfer](Yin_C_F0757_v1.md#transfer) gives (7) of that reduction.
Reducing to \(O(\log n)\) costs \(o(n)\), and the remaining comparison costs \(O((1+g_0)\log n)=o(n)\).
Thus the maximum costs only \(o(n)\) at the common sufficient sublinear rank.

Take further deterministic subsequences with almost sure vanishing of the exceptional areas and relative rank losses and with the ordinary tails on a compact exhaustion.
[The ordinary and free determinant comparison](Yin_C_F0694_v1.md#degree) and [the passage from area](Yin_C_F0703_v2.md#limit) give convergence in local planar area of \(\log|\det(R_n-z)|/(mn)\), up to a common scalar, to the free potential.
[The centered kernel bound](Yin_C_F0510_v1.md#centering) gives local uniform integrability after subtracting the unit disk averages and bounds the remaining constants by convergence in area to a finite almost everywhere function.
Distributional Laplacians give vague convergence to the free Brown probability and hence weak convergence.
The same kernel bound gives convergence in all the centered local norms and in every positive finite moment of their errors.
The subsequence criterion, integration over the diagonal paths and bounded continuous tests prove the asserted probability and mean conclusions.

<a id="example"></a>
## Exceptional entries at every site and a silent middle layer

Consider a scalar output with
\[
  Q=\begin{pmatrix} x_2&x_2&x_1\\0&1&x_3\\0&0&x_2\end{pmatrix},
  \qquad B=(1,x_3,0)^{\mathsf T},\qquad C=(0,-x_3,1),\qquad
                   D=x_1+{\rm i}x_2 .
\]
Then \(Q(s)\) is injective by triangularity and atomlessness of \(s_2\).
The third component of \(Q(s)^{-1}B(s)\) vanishes and the second equals \(s_3\).
Thus \(R_\infty=s_1+{\rm i}s_2+s_3^2\).
The displayed denominator flag has a silent layer between copies of the noisy layer.

Take the complete graph on the first \(\lfloor n^{3/4}\rfloor\) sites, a matching covering all but at most one of the remaining sites, and the star joining site 1 to all other sites.
Their union \(\mathcal E\) has size \(O(n^{3/2})\).
Use independent fair signs on the upper entries of \(W_2\) multiplied by \({\rm i}/\sqrt n\).
Use the same law independently for \(W_1\) off \(\mathcal E\).
On \(\mathcal E\) take the independent upper entries
\[
       (W_1)_{ik}=
        \frac{{\rm i}\sqrt{1-e^{-4n^2}}\,\xi_{ik}
                           +e^{-2n^2}\eta_{ik}}{\sqrt n},\qquad i<k,
\]
with independent fair signs in both coordinates.
The real off-diagonal part has rank at least \(n-\lfloor n^{3/4}\rfloor-1\) by the matching principal submatrix.
Take \(W_{1,ii}=(2+i/n)e^{-n^2}\) with \(i\) here the integer index and the other diagonals zero.
On the third letter take independent real upper entries
\[
         \frac{\operatorname{Bernoulli}(p_n)-p_n}
                          {\sqrt{n p_n(1-p_n)}},\qquad p_n=d_n/n ,
\]
where \(d_n\to\infty\) arbitrarily slowly and \(1\le d_n\le n/2\) for large \(n\).
All three letters are independent.
Condition (1) holds with constant profiles one and signs \((-1,-1,1)\).
The off-diagonal second moments are \(1/n\), the strict upper moduli on the third letter are at most \(d_n^{-1/2}\), and both tail conditions follow.

As in [the odd skew calculation](Yin_C_F0751_v1.md#example), on every odd size \(W_2\) has a real unit vector \(u\) spanning its complex kernel.
Indeed after removal of \({\rm i}/\sqrt n\) it is real skew of odd order and its principal minors of order \(n-1\) are nonzero by reduction modulo two.
For \(\alpha=u^{\mathsf T}W_1u\) the imaginary skew part vanishes and the real off-diagonal contribution is at most \(\sqrt n e^{-2n^2}\) in absolute value.
Thus \(e^{-n^2}\le\alpha\le4e^{-n^2}\) for all large odd sizes.

For any input \(f\), solving \(Q(W)y=B(W)f\) forces
\[
         y_3=\alpha^{-1}uu^{\mathsf T} f,\qquad
         y_2=W_3 f-W_3 y_3 .
\]
In fact the last equation puts \(y_3\) in the kernel of \(W_2\), and testing the first against \(u\) fixes its scalar.
The residual for \(W_2 y_1\) is then orthogonal to \(u\), so a solution exists and the minimum norm solution has these same two components.
Consequently
\[
       R_n=W_1+{\rm i}W_2+W_3^2
                -\alpha^{-1}(I+W_3^2)uu^{\mathsf T}.
\]
The trace of the subtracted term is at least \(e^{n^2}/4\), since \(W_3\) is Hermitian.
The other terms have polynomial norm on every sample.
Thus \(\max_{\lambda\in\operatorname{spec}R_n}|\lambda|\ge e^{n^2}/(8n)\) on all sufficiently large odd sizes by the trace.
The unit disk average of \(\log|z-\lambda|\) is \(\log|\lambda|\) outside the disk and \((|\lambda|^2-1)/2\) inside by circular integration.
The ordinary normalized averages therefore diverge on those sizes on every sample.
The weak and centered conclusions hold through the full sequence in probability.

## Current assessment

[Selected decision](#decision-exceptional-pairs-reviewed)

## Assessment history

### Decision exceptional-pairs-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:55 |
| status | open |
| reason | The proposed comparison uses the full set of ordinary sites for both observations and charges the rank remainder only after the derivative test. The singular samples and the odd example await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Limit and centered norms](#statement) | All flags, (1) off a subquadratic set, arbitrary admissible diagonal, original samples, convergence in probability and the stated mean and moment consequences. |
| argument | [Common data](#argument) | Preparations for the changes at one regular point and for the final volume comparison. |
| argument | [Class generators](#classes) | A mark chosen on a fixed output summand and generation at any available endpoints. |
| argument | [Observed rows](#derivative) | The initial derivative test and common coefficients for the primary endpoint. |
| argument | [Two physical changes](#exchange) | The actual prescribed response and the scalar exchange formula. |
| argument | [Positive sections](#section) | Coverage and discrete choices for a sublinear family of numerical predictions. |
| argument | [Derivative](#assembly) | Both observations on one member and Gaussian testing before taking sections. |
| argument | [Volume comparison](#limit) | The order of rank losses, both tails and clearing degrees on the actual completion. |
| argument | [Odd samples](#example) | A silent layer between copies, an exceptional set of high degree and divergence of the ordinary averages. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Axis B for singular realizations. |
| dependency | [strict flags of the three triangular groups](Yin_C_F0628_v1.md#actions) | Flag setting and three-group order. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input law and triangular tail conventions. |
| dependency | [the diagonal reduction](Yin_C_F0722_v1.md#diagonal) | Further conditional subsequences for (D-trunc). |
| dependency | [the readings (A) and (B)](Yin_C_F0775_v1.md#statement) | Ordinary observations and sparse forces for the coefficient and response tests. |
| dependency | [the decomposition of the defect](Yin_C_F0775_v1.md#defect) | Actual retained crossings, small operator error and fixed rank allowance. |
| dependency | [the bordered reference calculation](Yin_C_F0767_v1.md#statement) | Reference terminal and paths on the noisy corner. |
| dependency | [the empty comparison](Yin_C_F0627_v1.md#assembly) | No active slots. |
| dependency | [the active changes (4) and (5)](Yin_C_F0767_v1.md#active) | Sitewise formulas for both physical slots. |
| dependency | [triangular inverse](Yin_C_F0767_v1.md#reverse) | Extension of the matrix formulas to all profiles and their clearing. |
| dependency | [the finite lists between the active corners](Yin_C_F0767_v1.md#lists) | Products, separation and bounded expansions through silent layers. |
| dependency | [forward and reverse direction construction](Yin_C_F0707_v1.md#directions) | From a local pair of inverse directions to the full paired corner. |
| dependency | [local marked products](Yin_C_F0694_v1.md#words) | Bounded invertibility on all active copies at zero shifts. |
| dependency | [the preparation order for the readings](Yin_C_F0775_v1.md#order) | Selection before the surviving bits with the common ordinary set. |
| dependency | [the sparse sampling](Yin_C_F0773_v2.md#sampling) | Candidate positions of slowly growing degree. |
| dependency | [the overlapping response prescriptions](Yin_C_F0776_v1.md#statement) | Actual two-orientation response targets and homogeneous restrictions. |
| dependency | [the signed reference calculation](Yin_C_F0653_v1.md#signed) | Combined simple classes in the two paired orientations. |
| dependency | [the class decomposition](Yin_C_F0769_v1.md#classes) | Projecting one output class at a time. |
| dependency | [the prescription columns (4)](Yin_C_F0776_v1.md#columns) | Original middle factors and omitted diagonal-zero indices. |
| dependency | [the new paired paths (8)](Yin_C_F0776_v1.md#path) | The bounded correction at the prescribed level and independence of the primary center. |
| dependency | [the corrected terminal list](Yin_C_F0775_v1.md#span) | Separate spanning on every active diagonal copy. |
| dependency | [the complementary square argument](Yin_C_F0707_v1.md#observations) | Fixed individual membership, contraction, source formulas and complementary nullity. |
| dependency | [the finite derivative test](Yin_C_F0690_v1.md#derivative) | List of polarized relative tests and their rank consequence. |
| dependency | [one Gaussian tuple](Yin_C_F0720_v1.md#derivative) | Masked Gaussian probes at the initial slots. |
| dependency | [the Boolean derivative inequality (8)](Yin_C_F0664_v1.md#derivative) | Boolean differentiation and the common homogeneous equations. |
| dependency | [the maximum grouping at one level](Yin_C_F0720_v1.md#corner) | Fixed-width grouping and bounds for the determinant and coefficients. |
| dependency | [the two-leaf comparison](Yin_C_F0631_v1.md#changes) | Two extra homogeneous restrictions at the alternative. |
| dependency | [the physical exchange calculation](Yin_C_F0769_v1.md#exchange) | Order of the two resolvent identities and of the physical contractions. |
| dependency | [the initial response restrictions](Yin_C_F0776_v1.md#loss) | Availability before fixing the tolerance for reverse failures. |
| dependency | [the two disjoint cuts](Yin_C_F0755_v1.md#pools) | Primary row coverage and removal of the selected centers from the secondary leaves. |
| dependency | [the primary sampling and reverse weights](Yin_C_F0773_v2.md#primary) | Representation by packets, exclusions and reverse incidence probabilities. |
| dependency | [the residue and rank argument](Yin_C_F0630_v1.md#dimensions) | Residues and rank costs at both ends of a change. |
| dependency | [positive primary box](Yin_C_F0630_v1.md#grids) | Product box and its one-corner marginal. |
| dependency | [the reverse average](Yin_C_F0776_v1.md#weights) | Weighted failures at alternatives and loss schedule for sparse supports. |
| dependency | [the sparse return argument](Yin_C_F0773_v2.md#returns) | Common member with successful exchanges at almost every required leaf. |
| dependency | [the incidence menu](Yin_C_F0773_v2.md#menu) | Discrete description by incident records. |
| dependency | [the rational prediction calculation](Yin_C_F0774_v1.md#application) | Numerical coordinates of adaptive vectors by local minors. |
| dependency | [the enlarged prediction hypotheses](Yin_C_F0774_v1.md#statement) | Simultaneous use for arbitrary admitted predictions in the observations. |
| dependency | [the Gaussian coefficient test](Yin_C_F0720_v1.md#probe) | Coefficient testing at the fixed point, independent of the successful sections. |
| dependency | [the determinant comparison for arbitrary flags](Yin_C_F0769_v1.md#limit) | Comparison with only active corners and possible silent layers. |
| dependency | [the actual completion](Yin_C_F0694_v1.md#statement) | Actual complementary square and singular realization. |
| dependency | [the stack with site multipliers](Yin_C_F0757_v1.md#statement) | Initial exclusions and stack with deterministic profile multipliers. |
| dependency | [the diagonal and exterior provisions](Yin_C_F0762_v1.md#volume) | Conditioning on the diagonal and using reassigned copies only in the retained estimates. |
| dependency | [rank and measurability conventions](Yin_C_F0583_v1.md#convention) | Finite choices of auxiliary lists and regular levels. |
| dependency | [the projected source equations](Yin_C_F0757_v1.md#sources) | Recovery of the compression of the bordered inverse. |
| dependency | [the ordinary cutoffs](Yin_C_F0627_v1.md#ordinary) | Ordinary retained log products. |
| dependency | [The two interlacing comparisons (13)](Yin_C_F0694_v1.md#tails) | Interlacing after bounded corrections of the bottom values. |
| dependency | [the paired algebra and site grouping](Yin_C_F0707_v1.md#determinant) | Passage from the paired center lists to site groupings. |
| dependency | [complementary minor computation](Yin_C_F0707_v1.md#minors) | Complementary minors in the original coordinates. |
| dependency | [the varying algebra estimate](Yin_C_F0692_v1.md#statement) | Determinant comparison at sufficient sublinear rank. |
| dependency | [the level argument](Yin_C_F0707_v1.md#levels) | Clearing and the common scalar in the comparison across levels. |
| dependency | [the coupled rank reduction](Yin_C_F0690_v1.md#statement) | Reduction at fixed ranks and from sufficient sublinear rank. |
| dependency | [the stack transfer](Yin_C_F0757_v1.md#transfer) | Simultaneous stack testing for the larger ranks. |
| dependency | [The ordinary and free determinant comparison](Yin_C_F0694_v1.md#degree) | Identification of the affiliated potential. |
| dependency | [the passage from area](Yin_C_F0703_v2.md#limit) | Exceptional area on compact exhaustions. |
| dependency | [The centered kernel bound](Yin_C_F0510_v1.md#centering) | Removal of constants and centered local moment convergence. |
| dependency | [the odd skew calculation](Yin_C_F0751_v1.md#example) | Odd skew kernel, disk averages and the underlying construction. |

### Decision exceptional-pairs-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:05 |
| status | proved |
| reason | Independent review verifies the physical comparison, disjoint cuts, predictions, rank and level arguments and odd-sample example. I made the full kernel profiles and the distinction between numerator and denominator degrees explicit as checked there. I adopt exactly the probability, mean and centered conclusions under (1). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Limit and centered norms](#statement) | All flags, (1) off a subquadratic set, arbitrary admissible diagonal, original samples, convergence in probability and the stated mean and moment consequences. |
| argument | [Common data](#argument) | Preparations for the changes at one regular point and for the final volume comparison. |
| argument | [Class generators](#classes) | A mark chosen on a fixed output summand and generation at any available endpoints. |
| argument | [Observed rows](#derivative) | The initial derivative test and common coefficients for the primary endpoint. |
| argument | [Two physical changes](#exchange) | The actual prescribed response and the scalar exchange formula. |
| argument | [Positive sections](#section) | Coverage and discrete choices for a sublinear family of numerical predictions. |
| argument | [Derivative](#assembly) | Both observations on one member and Gaussian testing before taking sections. |
| argument | [Volume comparison](#limit) | The order of rank losses, both tails and clearing degrees on the actual completion. |
| argument | [Odd samples](#example) | A silent layer between copies, an exceptional set of high degree and divergence of the ordinary averages. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Axis B for singular realizations. |
| dependency | [strict flags of the three triangular groups](Yin_C_F0628_v1.md#actions) | Flag setting and three-group order. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input law and triangular tail conventions. |
| dependency | [the diagonal reduction](Yin_C_F0722_v1.md#diagonal) | Further conditional subsequences for (D-trunc). |
| dependency | [the readings (A) and (B)](Yin_C_F0775_v1.md#statement) | Ordinary observations and sparse forces for the coefficient and response tests. |
| dependency | [the decomposition of the defect](Yin_C_F0775_v1.md#defect) | Actual retained crossings, small operator error and fixed rank allowance. |
| dependency | [the bordered reference calculation](Yin_C_F0767_v1.md#statement) | Reference terminal and paths on the noisy corner. |
| dependency | [the empty comparison](Yin_C_F0627_v1.md#assembly) | No active slots. |
| dependency | [the active changes (4) and (5)](Yin_C_F0767_v1.md#active) | Sitewise formulas for both physical slots. |
| dependency | [triangular inverse](Yin_C_F0767_v1.md#reverse) | Extension of the matrix formulas to all profiles and their clearing. |
| dependency | [the finite lists between the active corners](Yin_C_F0767_v1.md#lists) | Products, separation and bounded expansions through silent layers. |
| dependency | [forward and reverse direction construction](Yin_C_F0707_v1.md#directions) | From a local pair of inverse directions to the full paired corner. |
| dependency | [local marked products](Yin_C_F0694_v1.md#words) | Bounded invertibility on all active copies at zero shifts. |
| dependency | [the preparation order for the readings](Yin_C_F0775_v1.md#order) | Selection before the surviving bits with the common ordinary set. |
| dependency | [the sparse sampling](Yin_C_F0773_v2.md#sampling) | Candidate positions of slowly growing degree. |
| dependency | [the overlapping response prescriptions](Yin_C_F0776_v1.md#statement) | Actual two-orientation response targets and homogeneous restrictions. |
| dependency | [the signed reference calculation](Yin_C_F0653_v1.md#signed) | Combined simple classes in the two paired orientations. |
| dependency | [the class decomposition](Yin_C_F0769_v1.md#classes) | Projecting one output class at a time. |
| dependency | [the prescription columns (4)](Yin_C_F0776_v1.md#columns) | Original middle factors and omitted diagonal-zero indices. |
| dependency | [the new paired paths (8)](Yin_C_F0776_v1.md#path) | The bounded correction at the prescribed level and independence of the primary center. |
| dependency | [the corrected terminal list](Yin_C_F0775_v1.md#span) | Separate spanning on every active diagonal copy. |
| dependency | [the complementary square argument](Yin_C_F0707_v1.md#observations) | Fixed individual membership, contraction, source formulas and complementary nullity. |
| dependency | [the finite derivative test](Yin_C_F0690_v1.md#derivative) | List of polarized relative tests and their rank consequence. |
| dependency | [one Gaussian tuple](Yin_C_F0720_v1.md#derivative) | Masked Gaussian probes at the initial slots. |
| dependency | [the Boolean derivative inequality (8)](Yin_C_F0664_v1.md#derivative) | Boolean differentiation and the common homogeneous equations. |
| dependency | [the maximum grouping at one level](Yin_C_F0720_v1.md#corner) | Fixed-width grouping and bounds for the determinant and coefficients. |
| dependency | [the two-leaf comparison](Yin_C_F0631_v1.md#changes) | Two extra homogeneous restrictions at the alternative. |
| dependency | [the physical exchange calculation](Yin_C_F0769_v1.md#exchange) | Order of the two resolvent identities and of the physical contractions. |
| dependency | [the initial response restrictions](Yin_C_F0776_v1.md#loss) | Availability before fixing the tolerance for reverse failures. |
| dependency | [the two disjoint cuts](Yin_C_F0755_v1.md#pools) | Primary row coverage and removal of the selected centers from the secondary leaves. |
| dependency | [the primary sampling and reverse weights](Yin_C_F0773_v2.md#primary) | Representation by packets, exclusions and reverse incidence probabilities. |
| dependency | [the residue and rank argument](Yin_C_F0630_v1.md#dimensions) | Residues and rank costs at both ends of a change. |
| dependency | [positive primary box](Yin_C_F0630_v1.md#grids) | Product box and its one-corner marginal. |
| dependency | [the reverse average](Yin_C_F0776_v1.md#weights) | Weighted failures at alternatives and loss schedule for sparse supports. |
| dependency | [the sparse return argument](Yin_C_F0773_v2.md#returns) | Common member with successful exchanges at almost every required leaf. |
| dependency | [the incidence menu](Yin_C_F0773_v2.md#menu) | Discrete description by incident records. |
| dependency | [the rational prediction calculation](Yin_C_F0774_v1.md#application) | Numerical coordinates of adaptive vectors by local minors. |
| dependency | [the enlarged prediction hypotheses](Yin_C_F0774_v1.md#statement) | Simultaneous use for arbitrary admitted predictions in the observations. |
| dependency | [the Gaussian coefficient test](Yin_C_F0720_v1.md#probe) | Coefficient testing at the fixed point, independent of the successful sections. |
| dependency | [the determinant comparison for arbitrary flags](Yin_C_F0769_v1.md#limit) | Comparison with only active corners and possible silent layers. |
| dependency | [the actual completion](Yin_C_F0694_v1.md#statement) | Actual complementary square and singular realization. |
| dependency | [the stack with site multipliers](Yin_C_F0757_v1.md#statement) | Initial exclusions and stack with deterministic profile multipliers. |
| dependency | [the diagonal and exterior provisions](Yin_C_F0762_v1.md#volume) | Conditioning on the diagonal and using reassigned copies only in the retained estimates. |
| dependency | [rank and measurability conventions](Yin_C_F0583_v1.md#convention) | Finite choices of auxiliary lists and regular levels. |
| dependency | [the projected source equations](Yin_C_F0757_v1.md#sources) | Recovery of the compression of the bordered inverse. |
| dependency | [the ordinary cutoffs](Yin_C_F0627_v1.md#ordinary) | Ordinary retained log products. |
| dependency | [The two interlacing comparisons (13)](Yin_C_F0694_v1.md#tails) | Interlacing after bounded corrections of the bottom values. |
| dependency | [the paired algebra and site grouping](Yin_C_F0707_v1.md#determinant) | Passage from the paired center lists to site groupings. |
| dependency | [complementary minor computation](Yin_C_F0707_v1.md#minors) | Complementary minors in the original coordinates. |
| dependency | [the varying algebra estimate](Yin_C_F0692_v1.md#statement) | Determinant comparison at sufficient sublinear rank. |
| dependency | [the level argument](Yin_C_F0707_v1.md#levels) | Clearing and the common scalar in the comparison across levels. |
| dependency | [the coupled rank reduction](Yin_C_F0690_v1.md#statement) | Reduction at fixed ranks and from sufficient sublinear rank. |
| dependency | [the stack transfer](Yin_C_F0757_v1.md#transfer) | Simultaneous stack testing for the larger ranks. |
| dependency | [The ordinary and free determinant comparison](Yin_C_F0694_v1.md#degree) | Identification of the affiliated potential. |
| dependency | [the passage from area](Yin_C_F0703_v2.md#limit) | Exceptional area on compact exhaustions. |
| dependency | [The centered kernel bound](Yin_C_F0510_v1.md#centering) | Removal of constants and centered local moment convergence. |
| dependency | [the odd skew calculation](Yin_C_F0751_v1.md#example) | Odd skew kernel, disk averages and the underlying construction. |
| review | [Independent review](../audits/reviews/Yin_R_F0781_v1.md#finding) | Independent review of the singular sample limit with exceptional pairs and the example on odd sizes. |
