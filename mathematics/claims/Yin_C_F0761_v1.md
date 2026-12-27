---
author: Yin
---

# Arbitrary upper phases for singular samples when every strict layer carries noise

<a id="statement"></a>
## The empirical probability and the centered potentials

In the [singular evaluation question of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take a fixed affine realization
\[
           M_z=\begin{pmatrix}D-zI_m&C\\ B&Q\end{pmatrix},\qquad
           R_n=D(W)-C(W)Q(W)^\dagger B(W),\qquad
           R_\infty=D(s)-C(s)Q(s)^{-1}B(s).
\]
Here \(Q\) has order \(q\), \(s\) is a free standard semicircular family in a finite von Neumann algebra with a faithful normal trace, and \(Q(s)\) is injective.
Use its affiliated inverse and the actual Moore–Penrose inverse at each finite size.
Assume every strict layer in the [flags on the three triangular groups](Yin_C_F0628_v1.md#actions) \(Q^*,M_z,Q^*\) carries noise, including any constant layer.
Use the generic spectral parameter for \(M_z\).
Arbitrary multiplicities and extensions between layers are allowed.

Take the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), with **zero diagonals**, arbitrary coupling over the sizes and
\[
                W_{j,ik}=\chi_{ik,j} X_{ik,j}\quad(i<k),\qquad
                |\chi_{ik,j}|=1 .
\]
The \(X_{ik,j}\) are real, centered, of variance \(1/n\), with no other law assumption beyond the given independence and (L-off).
Allow an arbitrary deterministic phase for each pair, letter and size.
On reversing the order use the conjugate phase.

Then the empirical eigenvalue measures of \(R_n\) converge weakly in probability through all sizes to the Brown probability of \(R_\infty\), with no condition on how frequently the sampled denominator is singular.
Use algebraic multiplicities, masses \(1/(mn)\) and the normalized free channel trace.
The mean probabilities converge weakly.
Logarithmic potentials after subtracting their respective unit disk averages converge locally in every finite \(L^v,\ v\ge1\), in probability and with convergence to zero of every positive finite moment of the norm error on each disk.
This does not address arbitrary diagonals or an almost sure conclusion.
The case with a [single phase per letter](Yin_C_F0751_v1.md#statement) allows arbitrary (D-trunc) and arbitrary flags.

<a id="argument"></a>
<a id="notation"></a>
## Reference and site maps

A development agent for Yin prepared the two-end contraction and the volume comparison on 2026-12-27.
We use the following numbering for their inputs, with \(h=(\log n)^3\).

* Use (1) of the [positive return estimate](Yin_C_F0755_v1.md#statement) for each successful exchange on the common member.
* Use the deterministic signs and diagonal unitaries of [the phase choice (8)](Yin_C_F0756_v1.md#gauges) and the [joint fit (2)–(4)](Yin_C_F0756_v1.md#statement).
  In particular \(q_{ik,j}=\sigma_j\bar\chi_{ik,j}/\chi_{ik,j}\), the diagonal entries of \(H_j\) are written \(h_j(i)\), \(\omega_j=\min(t_j,1)\), and \(B_j=\sigma_j A_j^{\mathsf T}\) in the two signed orientations.
  The \(A_j\) are the fixed physical coefficient matrices before the final sitewise changes.
* Use [the observation (9)](Yin_C_F0758_v1.md#transport), [the path maps (16) and paired pencil (19)](Yin_C_F0758_v1.md#paths) and the [site and sparse bounds (22)](Yin_C_F0758_v1.md#full) with [their order of preparations](Yin_C_F0758_v1.md#regular).
  The large ordinary set \(O_1\) excludes the final omissions and reserve and has complement of size \(o(n)\).
  The root set \(D_1\) is the [profile restriction](Yin_C_F0760_v1.md#roots) on the deterministic regular sites \(D_{\rm reg}\).
  It misses at most \(C_g\epsilon_1 n+o(n)\) sites for a fixed sufficiently small \(\epsilon_1>0\).
  It is used in observations of roots and in the choice of the two small pools.
  It places no restriction on the endpoints in \(O_1\).
* Take [the reference identifications (23)–(26)](Yin_C_F0759_v1.md#frames) with reference \(o\in D_{\rm reg}\) and site maps \(L_i\).
  Distinguish these identifications from the low rank remainders in (3) of the joint fit.
  Let \(a\) be the total number of active channel coordinates per orientation, with all nonconstant copies.
  If \(a=0\) the [empty comparison](Yin_C_F0627_v1.md#assembly) suffices.
  Write \(J\) for injection of these positions into the three groups and \(\Pi=\operatorname{diag}(JJ^{\mathsf T},JJ^{\mathsf T})\) on the paired channels.
  Use [the active changes (36)](Yin_C_F0759_v1.md#changes), \(S_i,\mathcal B_i=\Phi(S_i)\), with \(\Phi\) transpose followed by exchange of the two orientations.
* Use [the primary groups (27)](Yin_C_F0760_v1.md#packets) with their common profile representative \(\lambda\), and the [two orientations of the response (28)–(31)](Yin_C_F0760_v1.md#response).
  In particular for each tested letter \(j\), with \(N_j=\operatorname{diag}(A_j,B_j)\), the middle maps from (28) have the form
  \[
               K_{i\lambda}=L_i^{-1}\widetilde K\,\Phi(L_\lambda)^{-1},
                             \qquad \widetilde K=U N_j V
  \]
  with \(U,V\) from a fixed finite list of reference terminal words.
  The pure minus target weighted by \(\omega_j\) is available on the same pair of members.

<a id="derivative"></a>
## Contracting both physical ends

Use the actual [bordered inverse and physical insertions](Yin_C_F0707_v1.md#observations) in the fixed channel coordinates.
In particular for \(I\) inserting \(O_1\) use the initial matrix \(X=I^{\mathsf T}\mathcal R G\mathcal C I\), where
\(\mathcal R_i=J^{\mathsf T}(S_i^+)^{-1}\) and \(\mathcal C_i=(\mathcal B_i^+)^{-1}J\).
These physical maps are distinct from the maps used to compare solution lists.
Take the probe groups and a multilinear polynomial part \(p\) as in [the single probe proof](Yin_C_F0720_v1.md#derivative).
At each occurrence \(\nu\) of a pairing use
\[
 x_\nu=G\mathcal C I f_\nu,\qquad
 y_\nu=G^{\mathsf T}\mathcal R^{\mathsf T}I g_\nu,\qquad
 z_{\nu,l}=(x_{\nu,l},y_{\nu,l})^{\mathsf T},\qquad
 \widehat z_{\nu,l}=(x_{\nu,l},h_j(l)^{-1}y_{\nu,l})^{\mathsf T}.
\]
Here a parenthesis with transpose denotes stacking the two columns.
The letter \(j\) in the hat is the mark under test.
The physical forces at the single probe tuple are in the permitted independent masked lists with the multipliers \(1,h_k,\bar h_k\), by (24), (36) and their flips.
This holds before the second ordinary restriction, using the mask of \(O_1\) as specified above.
We use (22) directly on this tuple for both ends.
No inverse bound on an unobserved scalar site is assumed.

Fix a prescribed regular level outside the null sets of the [physical inverse argument](Yin_C_F0722_v1.md#sites).
Write \(p_\nu\) for the partial derivatives on the common base, \(\sigma_p\) for its largest multilinear coefficient modulus before probing and \(g_0=n/(\log n)^6\).
The primary row selection uses all occurrences of \(\widehat z_{\nu,h_0}\) on one row.
For any \(r\in D_1,\ \mu\in O_1\) and bounded input path \(R_{r\mu}\), the row with blocks
\[
        \left(R^+_{r\mu} x_{\nu,\mu},\,
                           h_j(r)^{-1}R^-_{r\mu} y_{\nu,\mu}\right)
                                                                        \tag{37}
\]
is a combination of the selected primary rows with sum of absolute coefficients at most \(e^{g_0}\).
Indeed test any linear functional on the row, using its coefficients as \(\rho,\upsilon\) on the stacks.
On the represented set of primary sites its measurements with \(p_l=\overline{h_j(l)}\) are bounded by a fixed multiple of their maximum at the selected sites.
Use (22) with \(Z_0=0\), multiplying by \(\sqrt n\) in (9), and extend from good roots to \(D_1\) by the profile device for (26) with the analogous formula for input paths.
First use fixed reference words, so the profile dependence is only that of \(L_r^{-1}\) and \(\overline{h_j(r)}\).
Then take bounded sums in the reference lists.
This proves the estimate on every functional, hence the row representation by duality.
The zero case follows by decreasing the positive threshold to zero.

For different primary sites use the same packet representative \(\lambda\).
At a returning exchange from secondary center \(i\) with removed leaf \(l\) and replacement \(u\), impose (31) at the alternative \(t'\) using each target in (29).
Keep the two extra matrix equations of [the two-leaf comparison](Yin_C_F0664_v1.md#axes), each equal to zero.
The [Boolean derivative inequality (8)](Yin_C_F0664_v1.md#derivative) and [corner bounds at a point](Yin_C_F0720_v1.md#corner) apply with our packets.
The perturbation in a grouped axis still has one primary row and one primary column, the signed sums over the changed leaves in that group.
When the border width agrees, the initial insertions and extractions, the probes and all polynomial coefficients are fixed throughout the cube.
Take the common equations at the alternative on the same supports as in those arguments, using both the column and the row homogeneous annihilations for every occurrence.
The number of common equations and the deletion bound depend only on the physical order and polynomial list, before the choice of the number of axes.
Use the resulting \(b\) before choosing the packet length.

Specifically, writing the primary increment as \(I_{h_0}\alpha_0(y)+\beta_0(y)\pi_{h_0}\), the two targets imply
\[
 \alpha_0(y)G_{t'} I_i
       =\sigma_j\frac{h_j(\lambda)}{h_j(h_0)}A_j(K^-_{i\lambda})^{\mathsf T},
 \qquad
         \pi_i G_{t'}\beta_0(y)=K^+_{i\lambda} A_j .
\]
The factor \(\sigma_j\) is from the second drive in (30), with no conjugation of \(y\).
The two resolvent identities at the base then give
\[
 \left|\sum_{k\in\{l,u\}}d_{ik}
      \left(q_{ik,j}U_{i,k}
                  +\frac{h_j(\lambda)}{h_j(h_0)}V_{i,k}\right)\right|
                                      \le e^{5g_0}\sigma_p ,           \tag{38}
\]
after absorbing an overall sign, where \(d_{ik}\) are the signed secondary increments and
\[
 \begin{split}
 U_{i,k}&=\sum_\nu p_\nu y_{\nu,k}^{\mathsf T}
                       A_j K^+_{i\lambda} A_j x_{\nu,h_0},\\
 V_{i,k}&=\sum_\nu p_\nu y_{\nu,h_0}^{\mathsf T}
                       A_j(K^-_{i\lambda})^{\mathsf T} A_j x_{\nu,k}.
 \end{split}
\]
Indeed the second change has row coefficients \(d_{ik}A_j\) and column coefficients \(\bar d_{ik} A_j\), irrespective of the numerical order of the sites.
The first product on the left of (38) comes from that column, the second from that row.
The fixed powers of \(e^{C h}\) are absorbed in \(e^{g_0}\).
The same estimate holds for the weighted pure minus target, which keeps only the second term with weight \(\omega_j\).

Divide (38) by \(d_{il}\) and multiply by the unit scalar \(h_j(i)/q_{il,j}\).
The coefficient wanted on \(V_{i,l}\) is \(h_j(l)h_j(\lambda)/h_j(h_0)\).
Its discrepancy is at most \(C n\omega_j\) by (4).
Subtract the appropriate multiple of the pure estimate at this *same* exchange to correct it, leaving the coefficient on \(U_{i,l}\) equal to \(h_j(i)\).
The multiplier has modulus at most \(C n\), or is taken zero when \(\omega_j=0\).
Only the removed leaf needs this prescribed coefficient.
The two coefficients at the replacement leaf may be arbitrary known functions of the two records and the deterministic phase data.
This gives (1) with \(L\le e^{10g_0}\sigma_p\) and left scalar
\[
   h_j(i)U_{i,l}+
         \frac{h_j(l)h_j(\lambda)}{h_j(h_0)}V_{i,l}
     =h_j(l)\sum_\nu p_\nu\widehat z_{\nu,l}^{\mathsf T}
                          \mathcal J D^0_{i\lambda}\widehat z_{\nu,h_0},
\]
where \(\mathcal J\) exchanges orientations.
For use in (1) divide the entire scalar, including the replacement terms, by \(h_j(l)\).
Thus the matrix of the contraction is
\[
             D_{i\lambda}^{\,0}
                =\operatorname{diag}\big(h_j(i)A_j K^+_{i\lambda} A_j,\,
                                  h_j(\lambda)B_j K^-_{i\lambda}B_j\big).
                                                                        \tag{39}
\]
The dependence on \(i\) in (39) and in both replacement contractions uses the fixed profile list \(1,h_k(i),\bar h_k(i)\), by (26).
In particular take these profiles as the vectors in (1), and expand the replacement terms in the same list, with the corresponding scalar contractions at \(u\) as \(V_{b,u}\).
Their numerical channel coefficients can be kept in the common contractions.
All coefficients for the menu are determined by the two records and deterministic data, including the polynomially many choices of \(\lambda,h_0\).
This identity is defined for every leaf even if it is never marked to the chosen center.

<a id="comparison"></a>
## A common member and the derivative estimate

Use independent transverse Gaussian lists and the allowed changes with their original records as in the paired comparison.
Take deterministic sublinear upper schedules on the needed kernel dimensions.
The width used in \(G\) itself is the actual kernel dimension.
Resolve the records determining the omissions and the sparse tests before keeping the two remaining products of marks.
Use [the incidence and menu rule](Yin_C_F0755_v1.md#menu) for the observation on the leaves.
The \(o(n)\) centers removed for its exposure can be discarded in counting the observed leaves, keeping a fixed slack in the required missing fraction.
In particular the number of untested leaves can be kept below \(\epsilon_1 n\) by using smaller cut and selection tolerances at the outset.

Take as coefficient directions on active slots the [paired lists from a reference corner](Yin_C_F0707_v1.md#directions) using (25) at \(o\), with the idempotent and active changes (36) there.
Use the local marked direction at \(o\) and its inverse from that construction and then all the normalized words of the enlarged algebra between the selectors.
The marked direction is invertible on the active corner for sufficiently small complex shifts by continuity from zero.
Its inverse in that corner is a bounded polynomial correction of the reverse map, by the same construction.
It follows that the resulting input, output and two intervening lists generate their four corner spaces with bounded multiplication, flip and conversions, by (25)–(26) and the finite polynomial lists there.
Call the forward and reverse lists \(C_\nu,T_\nu\) as in that calculation.
They have a common bounded degree clearing in the spectral field generators.

Use the [finite derivative list](Yin_C_F0690_v1.md#derivative) for these directions with both slots halved and initial site set \(O_1\).
Fix a positive lower bound for failure of the relative derivative estimate for one polarized part at a prescribed level, with the exponent, for example, \(400g_0\).
The following argument is on each such sequence of sizes.
We use a single base for all the channel products associated with one mark.
For each fixed letter occurring on an active layer impose a separate candidate experiment conditional on the original entries.
They have their original marginals.
Test the simultaneous preliminary events for the finitely many experiments, including the reverse assertions at the prescribed tolerance, before taking any sections.

There is a reduction allowing use of just one marked letter in this argument.
Partition the active positions into the combined classes of [the signed reference changes](Yin_C_F0653_v1.md#signed).
Use the reference word for each class selector on input at zero shift, and the shifted spectral idempotent for that class at \(o\) as in (36).
One may do this separately within the active input, evaluating the zero-shift words in that corner with its unit.
The polynomials are congruent to one on the characteristic factors of the class and zero on the others, so the resulting selector has the exact diagonal blocks of the class.
Choose one \(j\) active on that class.
We explain why each direction on the active positions is a bounded sum of directions assigned to individual letters, where each assigned term can be generated using *any* successful pair of roots \(i,\lambda\in D_1\) for its own letter.

For fixed \(i,\lambda,j\) and each (28), the products at the reference
\[
     \Phi(L_i)^{-1} N_j K_{i\lambda} N_j L_\lambda^{-1}
           =\widetilde N_{j,ii}\,\widetilde K\,\widetilde N_{j,\lambda\lambda}
                                                                        \tag{40}
\]
can be multiplied on the left and right by bounded reference output and input expressions.
Their span after allowing these actions contains a map invertible between the input and output class selectors just described, with a bounded inverse in the corresponding reverse space.
To verify this it suffices to obtain nonsingularity on every diagonal copy of the class, sandwiching the finite products by those two selectors.
At zero shifts, each of the three occurrences of the noise on a copy has nonzero rank.
For the first and last this follows from invertibility of the corresponding blocks of (24) and their flips.
For the middle occurrence in (28) it follows from the choice of \(j\).
The projections of the finite lists of the two outer actions and of \(U,V\) separately to a single diagonal copy span the full matrix spaces there by the same simple action argument as in (23).
Therefore the sandwiched products on that copy span every matrix, since multiplication before, after and between the three nonzero matrices gives every matrix unit.
For each copy the determinant of their general linear combination is thus a nonzero polynomial in its scalar coefficients, including the copies in the opposite orientation.
The product of these finitely many polynomials is nonzero.
Choose one combination making every diagonal block invertible, with coefficients in the unit ball by scaling.
The maximum of the minimum absolute determinant on that ball has a positive uniform lower bound by compactness, including all the phase choices in (24).
Here one can use just the local ordinary words at \(o\) for the four actions, since they already span on each diagonal copy.
The same bound with a fixed factor holds for the small shifts.
Triangularity gives a bounded inverse between the class selectors.
To see its membership, first choose a reverse map inverted on the diagonal class at zero by the same simultaneous polynomial argument, or sandwich the ordinary reverse list and choose a nonsingular combination there.
Multiply by the inverse of the resulting endomorphism in the class corner, a bounded polynomial by the characteristic polynomial.
This proves the assertion.

For the partition itself one can use pairwise annihilating input selectors summing to the active unit.
Construct them successively inside the complement of the preceding ones by the same spectral projection, with the residual complement as the last selector.
At zero they are the original coordinate selectors.
Take for the output selectors their flips with the class labels interchanged by the signed transpose pairing.
This gives the stated corresponding diagonal blocks.
Consequently write each listed forward direction as a sum by applying these output selectors on the left.
Each term \(C\) has all its output in one class, and (40) followed by the inverse just obtained and \(C\) on the right generates the term with bounded coefficients.
The \(C\)'s themselves are fixed from the reference data, before selecting either root.
This avoids intersecting the successful sections for different letters.
If the relative estimate fails with positive probability for a listed direction, by the finite sums and the triangle inequality one such fixed \(C\) has failure probability bounded below with, say, exponent \(300g_0\).

Use that one letter \(j\) and that failed event for the positive section.
At every eligible comparison impose the simultaneous alternative tests for the finite list (29), the primary rows, and their fixed bounded deletions and extra equations.
Use only eligible secondary centers in \(D_1\cap O_1\), where the response assertion applies.
The actual solution lists and common rows on the alternative precede selection of the secondary row and exchange.
Take the initial lower probability fixed before choosing the length of the primary groups and the constants in the return test, as in the grouped construction.
The common equations at the alternative are independent of the particular secondary exchange, as required by [the Boolean computation](Yin_C_F0664_v1.md#derivative).
The choice of \(\lambda\) uses the already chosen primary words and the exposed data.
The [two pools](Yin_C_F0755_v1.md#pools), [packet construction](Yin_C_F0760_v1.md#packets) and [return estimate](Yin_C_F0755_v1.md#returns) therefore yield a common member and a center index \(i\in D_1\) with the estimate from (1) for (39) on more than \((1-\epsilon_1)n\) leaves.
Take the labels in (1) to include all the selected \(h_0\)'s and the list indices in (28).
Before that section keep a residue of the kernel dimension modulo an integer greater than \(2q(h_2+1)\), with \(h_2\) the width of the full selected rows.
This fixes the compared border widths since the changes are on \(h_2\) primary stars and one secondary star.
The scores after taking the residue can be constant.
The secondary pairs meeting the selected primary centers can be exposed before the secondary sampling by averaging, retaining a positive section and using the enlarged preliminary degree range of the two-pool proof.
This leaves the four sets of used endpoints disjoint.
The thresholds are chosen in the order specified there using half the supposed failure probability as the preliminary lower bound.
The averaged reverse test is imposed at the original members before the section.
In particular no symmetry of the event under an exchange, and no small failure probability conditioned on a fixed cube, is used.

Apply (22) to the observed scalar on the single tuple, with \(p_l=\overline{h_j(l)}\) and the menu \(Z_0\) just obtained.
For a fixed selected \(h_0\) and \(D^0_{i\lambda}\), the two rows are given by the occurrence coefficients
\[
                 p_\nu(\mathcal J D^0_{i\lambda}
                                      \widehat z_{\nu,h_0})^{\mathsf T}.
\]
Use \(r=i\) and any bounded input path \(H_{ik}\) to a secondary endpoint \(k\in O_1\).
The root can be taken to be \(i\) by the profile extension for \(D_1\), first for the fixed transported actions and then by linearity.
As in (37) the arbitrary rows can depend on the probe outcome.
After this use of (22), replace the selected primary blocks by the representations (37) for \(r=\lambda,\ \mu\in O_1\).
All occurrences in an individual replacement use the same coefficients.
The result is
\[
 \left|\sum_\nu p_\nu
    (H_{ik}z_{\nu,k})^{\mathsf T}\mathcal J
           N_j K_{i\lambda} N_j R_{\lambda\mu} z_{\nu,\mu}\right|
                                    \le e^{20g_0}\sigma_p              \tag{41}
\]
for bounded paths of the displayed kinds.
Indeed the two extra phase multipliers on the minus components in (37) are \(1/h_j(i)\) and \(1/h_j(\lambda)\).
The exchange \(\mathcal J\) pairs these with exactly the two scalars in (39).
All estimates include \(\sigma_p=0\) by the positive threshold limit.

By (36) the physical coefficient of \(C\) at the site units \(k,\mu\) is
\[
      \mathcal B_k^{-1}\mathbf J C\mathbf J^{\mathsf T} S_\mu^{-1}
         =\Phi(L_k)\mathcal B_o^{-1}\mathbf J C
                             \mathbf J^{\mathsf T} S_o^{-1}L_\mu,
                      \qquad\mathbf J=\operatorname{diag}(J,J).
\]
Use (40) with its exterior actions to express this as a bounded sum of
\(\Phi(H_{ik})N_j K_{i\lambda} N_j R_{\lambda\mu}\).
The first exterior path is indeed an output action from \(i\) to \(k\), and its flip is an admissible input path from \(k\) to \(i\).
Thus (41) bounds the derivative in this physical coefficient at every pair of site units, by [the physical contraction identity](Yin_C_F0707_v1.md#observations).

For each such fixed \(C\) and each pair of endpoints the derivative before probing is a multilinear polynomial in the probe groups.
Use [the elementary Gaussian coefficient test](Yin_C_F0720_v1.md#probe), which has failure at most \(k' n e^{-2g_0/k'}\) for \(k'\) groups at relative threshold \(e^{-g_0}\).
This preliminary event can be imposed before the sections, conditional on the unprobed data, since the *assembled* \(C\)'s are fixed there.
There are only polynomially many endpoint and coefficient choices.
The masks were fixed without probes.
No union over the predicted spaces or the observed weights is needed in this last step.
It bounds every derivative coefficient by \(e^{21g_0}\sigma_p\).
Summing on the polynomially many coordinates and endpoints, undoing polarization on the original unit balls and using the same fixed coefficient lists gives the relative bound with exponent \(300g_0\), contradicting the failed event.
The use of the probes among the translations at both ends eliminates the intermediate operator recovery in this application.
We have thus obtained the derivative estimate on the initial active balls, with logarithmic cost \(400g_0\), in probability at almost every prescribed level.

<a id="limit"></a>
## Determinant comparison and limit in the noisy case

Take the [actual completion](Yin_C_F0694_v1.md#statement) \(N_z\) and denote by \(A\) its middle square after the fixed changes and the additional sitewise changes (36) on the middle diagonal group.
Use the [initial exclusion and deterministic multiplier conventions](Yin_C_F0757_v1.md#statement) for \(E_*\) with the list \(1,h_j,\overline{h_j}\).
The ordinary construction for this stack can be separate from the two ordinary preparations for (22).
The changes (36) satisfy its hypotheses by the formulas for insertion and extraction in the reference identifications.
The two matrices in its slots for each listed direction are the plus component and the ordinary transpose of the minus component, each halved.
They belong to the fixed active corner on individual orientations by the individual membership after (26), (36), the flip, and the same individual selector calculation as in the paired lists.
In particular one extends from the pure active slots by zero using \(J\) and its transpose.
Choose a conjugation-invariant exclusion \(E\) of dimension \(o(n)\) in probability containing \(E_*\), the axes off \(O_1\) and the two denominator kernel images with the stated profile multipliers.
The [physical and adjoint source calculation](Yin_C_F0757_v1.md#sources) applies on its orthogonal complement.
Also exclude all channel-coordinate ranges of the last term of (19) after the active output changes, and their conjugates.
This can be done without any dependence on level by (3), (24) and (36).
Indeed on active rows the output changes use only the fixed reference matrices and the multipliers \(1,h_j,\bar h_j\).
Take the sum of the corresponding range images, using all the indicated multipliers.
The required contribution from (19) is therefore zero after compression.
All these exclusions come after the derivative estimate.
Add at most three real exclusions so \(N=n-\dim E\) is divisible by four.
Use a real isometry \(U\) onto \(E^\perp\) and the usual active insertions \(\iota,\kappa\) on this isometry.
Write
\[
               D^0=\kappa^* A\iota,\qquad
               Z^{\rm act}=\iota^*A^{-1}\kappa .
\]
The compression of \(X\) is \(Z^{\rm act}\) by the same kernel calculation, since \(O_1^c\) is excluded.

In the paired center, each term of (19) remaining after compression belongs to the reference corner as in (25).
Indeed for its coefficient \(N_{ik}\) the change before compression gives
\[
      \Pi\mathcal B_i N_{ik} S_k\Pi
                      =\Pi\mathcal B_o\widetilde N_{ik} S_o\Pi .
\]
The corrections in the actual completion vanish there by the kernel exclusions.
The pair of the two corners is exactly \(\operatorname{diag}(D^0,(D^0)^{\mathsf T})\) because the site isometry is real and the two physical systems and changes are flips.
Expansion of the generators after (25) shows that the site coefficients in this representation are bounded sums of compressions of the original letters, the \(Y_b\)'s in (3) and bounded diagonals, each multiplied on both sides by bounded diagonal functions.
The extra indicators of \(D_{\rm reg}\) may be included in these functions.
Thus they have the [positive logarithmic tail bound](Yin_C_F0694_v1.md#tails), using the last assertion of the proof of (3).

Here is the change for the ordinary diagonal products.
The full changed diagonal copy of an active type on \(n\) sites is \(L M^a_z(W)\), where \(M^a_z\) is its fixed representative and \(L\) is site diagonal with bounded inverse and norm and \(|\det L|=1\).
This follows from (23), (24), (36) and the fact that the plus input diagonal block is identity.
Uniformity is on each regular compact.
Start with the [ordinary cutoffs and products](Yin_C_F0627_v1.md#ordinary) before the extra site exclusions.
Use their retained two logarithmic tails on the original copy after omitting a sublinear number \(\ell\) of its bottom values.
If the cutoffs are first taken on an ordinary compression, the same statement on the full square follows by singular value interlacing with the lost row and column dimensions added to \(\ell\), using the full positive tail for the leading values.
Replace just these \(\ell\) values by ones in singular coordinates and then multiply by \(L\).
The result and its inverse have the positive logarithmic tail bound, and the modulus of its determinant is precisely the original retained product.
The rank change before compression is at most \(\ell\).
Embedding the compressed changed block with zero on the excluded axes costs at most another \(2p_a\dim E\) in rank for order \(p_a\).
The [two interlacing comparisons (13)](Yin_C_F0694_v1.md#tails) therefore give both retained tails on each compressed block and the same log product up to \(o(n)\) after increasing the bottom cutoff by \(2p_a\dim E\).
All constant diagonal copies are unchanged before compression.
Their nullities are \(o(n)\) by the original singular laws, so the [complementary square argument](Yin_C_F0707_v1.md#observations) gives \(\dim\ker X=o(n)\).
It uses only these constant copies, the sublinear dimension losses and the rank of the completion correction.

Use the [paired algebra and site grouping](Yin_C_F0707_v1.md#determinant) at \(o\) with the lists of the derivative argument.
The two outputs of the pairing are the active coefficient matrices and their reverse transposes with common site variables, as required in that argument.
The finite generating lists give bounded multiplication, inverse-direction and flip expressions, so the maximum volume basis there works even when the evaluated dimensions drop.
The [complementary minors](Yin_C_F0707_v1.md#minors) have the same bounds because (36) keeps the upper flag and leaves every constant diagonal layer unchanged.
Together with the above tail verification these give its determinant comparison (1) by [the varying algebra estimate](Yin_C_F0692_v1.md#statement).
In particular the inverse polynomial has degree \(O(1+\dim E)\) after the common clearing.
For the [level calculation](Yin_C_F0707_v1.md#levels), the only change in the prefactor is a product of phase determinants of modulus one.
There is a common denominator of bounded degree for the full sitewise entries by (24), (36) and triangular inversion.
The active factors in the inverse of (36) are given explicitly after (36), and the inverses of the diagonal blocks on the full flag use (24) or identity.
The one power per changed minor of order \(O(k)\) thus still gives degree \(O(k+1)\) for the clearing at rank \(k\).
Neither inverses used for individual path expansions nor choices made in the derivative argument occur in these fixed coefficient lists.

Finally apply the [coupled rank comparison](Yin_C_F0690_v1.md#statement) on the initial \(X\) at rank \(2a\), with the two slots \(\tfrac12 C_\nu^+\) and \(\tfrac12(C_\nu^-)^{\mathsf T}\), and transfer to \(Z^{\rm act}\) by the real isometry.
The initial rank and derivative hypotheses were proved above.
Thus the maximum at this fixed rank costs \(O(g_0)\) in the logarithm.
For the larger ranks the simultaneous stack estimate supplies (7) of the coupled rank comparison on the actual compression.
Its reduction to \(O(\log n)\) costs \(o(n)\), and its remaining fixed-rank comparison costs \(O((1+g_0)\log n)=o(n)\).
Thus the determinant maximum contributes \(o(n)\) at the common sufficient sublinear rank.

The argument at a prescribed level works at almost every level on the regular charts, including the full rank requirements at the finitely many members used for a fixed-size comparison.
For the physical inverses take the usual full measure set by Fubini using the finite empirical spectrum at each size and the Gaussian transversality at the actual width.
The corner configurations can also be taken there by the original product law, since every binary word on a fixed retained finite product has positive conditional probability.
The fixed finite width tests, parameter choices, inverse rank strata and section failures use the [measurability convention](Yin_C_F0583_v1.md#convention).
Integrating failure probabilities over a compact region and using Markov's inequality gives an exceptional area tending to zero in probability.
From each subsequence take a further deterministic one with almost sure vanishing area and relative dimension losses and the required ordinary tail bounds on a compact exhaustion.
The [ordinary and free determinant identities and level comparison](Yin_C_F0694_v1.md#degree) and [passage from area](Yin_C_F0703_v2.md#limit) then give convergence in local planar area of the normalized log determinant of the output up to a common scalar to the free potential.
The normalization here is \(1/(mn)\).
The [centered kernel bound](Yin_C_F0510_v1.md#centering) gives local uniform integrability after subtracting the unit disk mean and bounds the remaining constants by convergence in area to a finite almost everywhere function.
Taking distributional Laplacians gives vague convergence to the free Brown probability and hence weak convergence.
The same kernel bound gives convergence in each centered local norm and every positive finite moment of its error.
The subsequence criterion and bounded continuous tests give the stated probability and mean conclusions.

## Current assessment

[Selected decision](#decision-pair-phase-limit-reviewed)

## Assessment history

### Decision pair-phase-limit-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:39 |
| status | open |
| reason | The proposed comparison uses the common leaf profile, the actual paired drives and a single reference list to treat arbitrary phases on noisy layers. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Limit for arbitrary angles](#statement) | Independent real directions rotated arbitrarily on each edge, zero diagonal, noise on each strict layer, probability and centered limits on all sizes. |
| argument | [Coordinates](#argument) | Preparations, joint fit and path conventions. |
| argument | [Contractions](#derivative) | Primary representations, paired exchanges, phase correction and common labels. |
| argument | [Common member](#comparison) | Obtaining the prescribed directions and extracting derivatives at the actual probe tuple. |
| argument | [Volume and limit](#limit) | Sitewise changes, the two tails, real compression, singular comparison and consequences for measures. |
| support | [singular evaluation question of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Actual singular evaluations. |
| dependency | [flags on the three triangular groups](Yin_C_F0628_v1.md#actions) | Fixed flags over the extension at the generic level. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | The normalized triangular array model. |
| dependency | [single phase per letter](Yin_C_F0751_v1.md#statement) | Earlier one-direction result with a different restriction on the geometry. |
| dependency | [positive return estimate](Yin_C_F0755_v1.md#statement) | Form of the joint return on a common sample. |
| dependency | [the phase choice (8)](Yin_C_F0756_v1.md#gauges) | Deterministic signs and unit phases on the sites. |
| dependency | [joint fit (2)–(4)](Yin_C_F0756_v1.md#statement) | Common linear fit of the signed transpose differences. |
| dependency | [the observation (9)](Yin_C_F0758_v1.md#transport) | Near-full observations on the first ordinary set. |
| dependency | [the path maps (16) and paired pencil (19)](Yin_C_F0758_v1.md#paths) | Maps between sites and the full physical pencil. |
| dependency | [site and sparse bounds (22)](Yin_C_F0758_v1.md#full) | Absolute precision on the ordinary sites. |
| dependency | [their order of preparations](Yin_C_F0758_v1.md#regular) | Record choices, parameter order and actual forces. |
| dependency | [profile restriction](Yin_C_F0760_v1.md#roots) | Deterministic regularity needed to evaluate a specified root. |
| dependency | [the reference identifications (23)–(26)](Yin_C_F0759_v1.md#frames) | Finite generators, separated scalar coefficients and conversions. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | The empty active corner. |
| dependency | [the active changes (36)](Yin_C_F0759_v1.md#changes) | Bounded triangular changes, their inverse blocks and the site profiles. |
| dependency | [packet construction](Yin_C_F0760_v1.md#packets) | Fixed widths and the common primary profile. |
| dependency | [two orientations of the response (28)–(31)](Yin_C_F0760_v1.md#response) | The two responses, the pure weighted direction and the reverse average. |
| dependency | [complementary square argument](Yin_C_F0707_v1.md#observations) | Physical sources and contractions, nullity via constant layers. |
| dependency | [the single probe proof](Yin_C_F0720_v1.md#derivative) | The multilinear derivatives and original balls. |
| dependency | [physical inverse argument](Yin_C_F0722_v1.md#sites) | Choice of regular levels and actual widths. |
| dependency | [the two-leaf comparison](Yin_C_F0664_v1.md#axes) | Extra homogeneous equations at the two affected leaves. |
| dependency | [the Boolean computation](Yin_C_F0664_v1.md#derivative) | Differentiating a grouped change using the two resolvent identities. |
| dependency | [corner bounds at a point](Yin_C_F0720_v1.md#corner) | Relative determinant bound and coefficient maxima at the chosen point. |
| dependency | [the incidence and menu rule](Yin_C_F0755_v1.md#menu) | Preliminary incident-record sets and their size. |
| dependency | [paired lists from a reference corner](Yin_C_F0707_v1.md#directions) | Forward and reverse lists on the reference corner. |
| dependency | [finite derivative list](Yin_C_F0690_v1.md#derivative) | Sufficiency of the finite polarized derivative tests. |
| dependency | [the signed reference changes](Yin_C_F0653_v1.md#signed) | Assignment of a marked noise to each combined class. |
| dependency | [two pools](Yin_C_F0755_v1.md#pools) | Two products using a common large set of sites. |
| dependency | [return estimate](Yin_C_F0755_v1.md#returns) | Positive probability returning to the same member on almost all leaves. |
| dependency | [the elementary Gaussian coefficient test](Yin_C_F0720_v1.md#probe) | Recovery of the coefficients at a single independent probe tuple. |
| dependency | [actual completion](Yin_C_F0694_v1.md#statement) | The actual completion, two denominator kernels and initial active coordinates. |
| dependency | [initial exclusion and deterministic multiplier conventions](Yin_C_F0757_v1.md#statement) | Simultaneous singular test with fixed deterministic scalar functions. |
| dependency | [physical and adjoint source calculation](Yin_C_F0757_v1.md#sources) | Identification of the compression on the complement of the enlarged kernel spaces. |
| dependency | [two interlacing comparisons (13)](Yin_C_F0694_v1.md#tails) | Positive tails and interlacing after the rank changes. |
| dependency | [ordinary cutoffs and products](Yin_C_F0627_v1.md#ordinary) | Cutoffs and retained products on the original letters. |
| dependency | [paired algebra and site grouping](Yin_C_F0707_v1.md#determinant) | Maximum-volume basis and pairing with common site variables. |
| dependency | [complementary minors](Yin_C_F0707_v1.md#minors) | Complementary minors in the physical triangular flags. |
| dependency | [the varying algebra estimate](Yin_C_F0692_v1.md#statement) | Determinant comparison at the selected sublinear rank. |
| dependency | [level calculation](Yin_C_F0707_v1.md#levels) | Bounded degree of the rank-dependent expression after clearing. |
| dependency | [coupled rank comparison](Yin_C_F0690_v1.md#statement) | From the small rank comparison to the required determinant maximum. |
| dependency | [measurability convention](Yin_C_F0583_v1.md#convention) | Measurable finite-dimensional rank and coefficient tests. |
| dependency | [ordinary and free determinant identities and level comparison](Yin_C_F0694_v1.md#degree) | Identification of the free and finite determinants and level averaging. |
| dependency | [passage from area](Yin_C_F0703_v2.md#limit) | Passage from exceptional area to conditional limits. |
| dependency | [centered kernel bound](Yin_C_F0510_v1.md#centering) | Centered disk norms and the weak and mean conclusions. |

### Decision pair-phase-limit-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:49 |
| status | proved |
| reason | The independent review verifies the actual two exchanges, the common choices on a positive section, both endpoint contractions, the active volume and the passage to the centered limit for zero diagonal and noise on every strict layer. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Limit for arbitrary angles](#statement) | Independent real directions rotated arbitrarily on each edge, zero diagonal, noise on each strict layer, probability and centered limits on all sizes. |
| argument | [Coordinates](#argument) | Preparations, joint fit and path conventions. |
| argument | [Contractions](#derivative) | Primary representations, paired exchanges, phase correction and common labels. |
| argument | [Common member](#comparison) | Obtaining the prescribed directions and extracting derivatives at the actual probe tuple. |
| argument | [Volume and limit](#limit) | Sitewise changes, the two tails, real compression, singular comparison and consequences for measures. |
| support | [singular evaluation question of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Actual singular evaluations. |
| dependency | [flags on the three triangular groups](Yin_C_F0628_v1.md#actions) | Fixed flags over the extension at the generic level. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | The normalized triangular array model. |
| dependency | [single phase per letter](Yin_C_F0751_v1.md#statement) | Earlier one-direction result with a different restriction on the geometry. |
| dependency | [positive return estimate](Yin_C_F0755_v1.md#statement) | Form of the joint return on a common sample. |
| dependency | [the phase choice (8)](Yin_C_F0756_v1.md#gauges) | Deterministic signs and unit phases on the sites. |
| dependency | [joint fit (2)–(4)](Yin_C_F0756_v1.md#statement) | Common linear fit of the signed transpose differences. |
| dependency | [the observation (9)](Yin_C_F0758_v1.md#transport) | Near-full observations on the first ordinary set. |
| dependency | [the path maps (16) and paired pencil (19)](Yin_C_F0758_v1.md#paths) | Maps between sites and the full physical pencil. |
| dependency | [site and sparse bounds (22)](Yin_C_F0758_v1.md#full) | Absolute precision on the ordinary sites. |
| dependency | [their order of preparations](Yin_C_F0758_v1.md#regular) | Record choices, parameter order and actual forces. |
| dependency | [profile restriction](Yin_C_F0760_v1.md#roots) | Deterministic regularity needed to evaluate a specified root. |
| dependency | [the reference identifications (23)–(26)](Yin_C_F0759_v1.md#frames) | Finite generators, separated scalar coefficients and conversions. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | The empty active corner. |
| dependency | [the active changes (36)](Yin_C_F0759_v1.md#changes) | Bounded triangular changes, their inverse blocks and the site profiles. |
| dependency | [packet construction](Yin_C_F0760_v1.md#packets) | Fixed widths and the common primary profile. |
| dependency | [two orientations of the response (28)–(31)](Yin_C_F0760_v1.md#response) | The two responses, the pure weighted direction and the reverse average. |
| dependency | [complementary square argument](Yin_C_F0707_v1.md#observations) | Physical sources and contractions, nullity via constant layers. |
| dependency | [the single probe proof](Yin_C_F0720_v1.md#derivative) | The multilinear derivatives and original balls. |
| dependency | [physical inverse argument](Yin_C_F0722_v1.md#sites) | Choice of regular levels and actual widths. |
| dependency | [the two-leaf comparison](Yin_C_F0664_v1.md#axes) | Extra homogeneous equations at the two affected leaves. |
| dependency | [the Boolean computation](Yin_C_F0664_v1.md#derivative) | Differentiating a grouped change using the two resolvent identities. |
| dependency | [corner bounds at a point](Yin_C_F0720_v1.md#corner) | Relative determinant bound and coefficient maxima at the chosen point. |
| dependency | [the incidence and menu rule](Yin_C_F0755_v1.md#menu) | Preliminary incident-record sets and their size. |
| dependency | [paired lists from a reference corner](Yin_C_F0707_v1.md#directions) | Forward and reverse lists on the reference corner. |
| dependency | [finite derivative list](Yin_C_F0690_v1.md#derivative) | Sufficiency of the finite polarized derivative tests. |
| dependency | [the signed reference changes](Yin_C_F0653_v1.md#signed) | Assignment of a marked noise to each combined class. |
| dependency | [two pools](Yin_C_F0755_v1.md#pools) | Two products using a common large set of sites. |
| dependency | [return estimate](Yin_C_F0755_v1.md#returns) | Positive probability returning to the same member on almost all leaves. |
| dependency | [the elementary Gaussian coefficient test](Yin_C_F0720_v1.md#probe) | Recovery of the coefficients at a single independent probe tuple. |
| dependency | [actual completion](Yin_C_F0694_v1.md#statement) | The actual completion, two denominator kernels and initial active coordinates. |
| dependency | [initial exclusion and deterministic multiplier conventions](Yin_C_F0757_v1.md#statement) | Simultaneous singular test with fixed deterministic scalar functions. |
| dependency | [physical and adjoint source calculation](Yin_C_F0757_v1.md#sources) | Identification of the compression on the complement of the enlarged kernel spaces. |
| dependency | [two interlacing comparisons (13)](Yin_C_F0694_v1.md#tails) | Positive tails and interlacing after the rank changes. |
| dependency | [ordinary cutoffs and products](Yin_C_F0627_v1.md#ordinary) | Cutoffs and retained products on the original letters. |
| dependency | [paired algebra and site grouping](Yin_C_F0707_v1.md#determinant) | Maximum-volume basis and pairing with common site variables. |
| dependency | [complementary minors](Yin_C_F0707_v1.md#minors) | Complementary minors in the physical triangular flags. |
| dependency | [the varying algebra estimate](Yin_C_F0692_v1.md#statement) | Determinant comparison at the selected sublinear rank. |
| dependency | [level calculation](Yin_C_F0707_v1.md#levels) | Bounded degree of the rank-dependent expression after clearing. |
| dependency | [coupled rank comparison](Yin_C_F0690_v1.md#statement) | From the small rank comparison to the required determinant maximum. |
| dependency | [measurability convention](Yin_C_F0583_v1.md#convention) | Measurable finite-dimensional rank and coefficient tests. |
| dependency | [ordinary and free determinant identities and level comparison](Yin_C_F0694_v1.md#degree) | Identification of the free and finite determinants and level averaging. |
| dependency | [passage from area](Yin_C_F0703_v2.md#limit) | Passage from exceptional area to conditional limits. |
| dependency | [centered kernel bound](Yin_C_F0510_v1.md#centering) | Centered disk norms and the weak and mean conclusions. |
| review | [Independent review](../audits/reviews/Yin_R_F0765_v1.md#finding) | Independent review of the singular sample limit at arbitrary pair phases with every strict layer noisy. |
