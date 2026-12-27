---
author: Yin
---

# Moore–Penrose evaluations under qualitative Lindeberg and diagonal truncation

<a id="statement"></a>
## Convergence on the entire sequence in probability

For [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take a fixed affine realization
\[
  M_z=\begin{pmatrix}D-zI_m&C\\ B&Q\end{pmatrix},\qquad
  R_n=D(W)-C(W)Q(W)^\dagger B(W),\qquad
  R_\infty=D(s)-C(s)Q(s)^{-1}B(s).
\]
Here \(D,Q\) have orders \(m,q\), and \(s\) is a free standard semicircular family in a finite von Neumann algebra with a faithful normal tracial state.
Assume \(Q(s)\) injective.
Use its affiliated inverse there and the Moore–Penrose inverse of the specified finite denominator at every size.

Take the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\) on the matrix scale.
Use (L-off) and (D-trunc), namely for every letter \(j\) and fixed \(\epsilon>0\),
\[
 \frac1n\sum_{i<k}\mathbb E\big[|W_{j,ik}|^2
                                \mathbf1_{\{|W_{j,ik}|>\epsilon\}}\big]\to0,
 \qquad
 \frac1n\sum_i\mathbb E\min(|W_{j,ii}|^2,1)\to0 .
\]
Allow arbitrary entry directions, pseudovariances, rates of these limits and couplings over sizes.
There is no restriction on the strict flags, including repetitions, silent layers and arbitrary triangular extensions.

Then through all dimensions
\[
      \mu_n=\frac1{mn}\sum_{a=1}^{mn}\delta_{\lambda_a(R_n)}
             \ \Longrightarrow\ \mu=\mu^{\rm Br}_{R_\infty}
                           \qquad\text{weakly in probability}.       \tag{1}
\]
The eigenvalues use algebraic multiplicities and the free output uses the normalized matrix trace.
The mean probabilities converge weakly to the same limit.
Write \(U_\nu(z)=\int\log|z-w|\,d\nu(w)\) and \(U_\nu^\circ=U_\nu-\pi^{-1}\int_{|z|\le1}U_\nu(z)\,dA(z)\).
For every disk \(D_R\), \(1\le v<\infty\) and \(0<r<\infty\),
\[
             \mathbb E\,\|U_{\mu_n}^\circ-U_\mu^\circ
                                  \|_{L^v(D_R)}^r\longrightarrow0.   \tag{2}
\]
In particular the centered potentials converge in probability in these local spaces.
The [example below](#example) has almost imaginary entries supported on different lines on a positive fraction of the pairs, a singular denominator at every odd size, and divergent uncentered disk averages on all large odd sizes.

The result concerns this finite realization and the indicated mode of convergence.
It does not settle almost sure convergence under the two qualitative conditions, or invariance of singular finite evaluations under a change of realization.
The determinant argument with ordered subspaces and its application here were developed for Yin on 2026-12-27.

<a id="argument"></a>
<a id="physical"></a>
## The original completion on a fixed regular region

By [the diagonal reduction](Yin_C_F0722_v1.md#diagonal) we can pass in every subsequence to one with the truncated square averages vanishing almost surely.
All the claimed modes depend only on the one-size laws.
Thus we may use the product over sizes and work conditionally on a diagonal path with these limits, taking the original independent upper laws.
Reassign \(o(n)\) exceptional diagonal sites to zero in the estimates so that the resulting diagonals \(w_j\) tend uniformly to zero.
Write \(W_j^\circ\) for the zero-diagonal matrices and \(W_j^\sharp=W_j^\circ+w_j\).
Use the original \(W_j\) in the completion and both physical systems.

Use [the three physical groups and strict flags](Yin_C_F0628_v1.md#statement) for \(Q^*,M_z,Q^*\) over the fixed finite extension of the level field.
Take constant representatives for the constant types.
For \(K=\ker Q(W), L=\ker Q(W)^*\) and a level-independent partial isometry \(F_0\) from \(K\) onto \(L\) use the actual completion
\[
 N_z=\begin{pmatrix}
 D(W)-zI&C(W)\pi_{K^\perp}\\
 \pi_{L^\perp}B(W)&Q(W)+F_0
 \end{pmatrix}.
\]
In particular \(\det N_z=\det(Q(W)+F_0)\det(R_n-zI)\) by the Schur complement.
No size bound on the inverse of the finite denominator on its range is assumed.
The [ordinary singular laws and empty comparison](Yin_C_F0627_v1.md#assembly) give \(\dim K=\dim L=o(n)\), and suffice directly if there are no active copies.
Let \(a_*>0\) be the total active channel dimension in one orientation, counting all nonconstant copies.
Take one fixed compact regular region of positive area together with the required sheets.
We return to the whole plane [at the end](#area).

Use [the ordered derivative estimate](Yin_C_F0796_v1.md#statement), including its input and output changes \(S'_i,\mathcal B'_i\), insertion and extraction, full inverse \(X=\mathcal R G\mathcal C\), and fixed forward and reverse lists \(C_\tau,T_\tau\) at the active reference.
The fixed-channel equations have the paired noises \(N_j=(A_j,B_j)\), \(B_j=\sigma_j A_j^{\mathsf T}\), in the two orientations.
The fit and [the paired identity (1)–(2)](Yin_C_F0788_v1.md#statement) give, with \(V_j=W_j^\circ-C_j,\ c_j=w_j+C_j\), drift and noise coefficients
\[
 \begin{split}
 N_0(i)&=\left(A_0+\sum c_j(i) A_j,\,
                              B_0+\sum\sigma_j c_j(i) B_j\right),\\
 N_{j,ik}&=(A_j,h_j(i)\bar h_j(k)B_j),\\
 \Gamma_{\nu,ik}&=\left(0,\sum_j P_{\nu j}\bar h_j(k) B_j\right).
 \end{split}                                                         \tag{3}
\]
Here \(C_j\) is the numerical diagonal fit, distinct from the forward list.
With the reassigned diagonals the actual paired coefficient on the regular square equals
\[
          \delta_{ik}N_0(i)+\sum_j V_j(i,k)N_{j,ik}
                             +\sum_\nu Y_\nu(i,k)\Gamma_{\nu,ik}      \tag{4}
\]
up to a fixed number of scalar site matrices of total rank at most \(O(\chi n)+o(n)\) times channel matrices.
Indeed take the rank allowance in [the fit](Yin_C_F0772_v1.md#allowance) sufficiently small at fixed loss \(\chi\).
The \(Y_\nu\)'s are the bounded matrices or original differences in [the coefficient decomposition](Yin_C_F0756_v1.md#coordinates).
The scalar site coefficients, including the scalar remainders, are independent of level and of the sheet.
The channel matrices may depend on the spectral parameter.
For the remaining sites we shall exclude the corresponding coordinate axes.
On the plus part (4) is simply the physical pencil with the reassigned diagonals.
The full second part before removing the remainder is its ordinary transpose with exchanged sites.

<a id="uniform"></a>
## Letting the loss of sites tend to zero

We detail the uniformity needed here.
For each fixed stage use the ordered derivative estimate at \(g_0=n/(\log n)^6\) and its [preparation order](Yin_C_F0796_v1.md#parameters).
Let the upper bounds on site losses for the masks, on \(D_0^c\) and on the ranks in (4) decrease to zero.
The following choices give **uniform boundedness on this fixed compact** for the channel data of the determinant comparison.

* Fix the simultaneous initial substitution for the compact, as in [the local inverse calculation](Yin_C_F0788_v1.md#substitution).
  Fix also sufficiently small positive allowances for the preliminary profile losses and trace losses of the **ordinary** calculation.
  They need only meet its extension and signal tolerances and leave a positive fraction of possible anchors.
  They are not ranks to be deleted in the determinant argument.
  More explicitly the weights of [the profile projections](Yin_C_F0780_v1.md#projection) and [the successive matrix bounds](Yin_C_F0778_v1.md#statement) are used to recover the ordinary direct lists outside a sublinear omission, on \(D=D_0\setminus B\) with the full chosen \(D_0\) and small prospective pools \(B\).
  The weights and their exceptional sets are not further restrictions of that mask.
  Fixed trace allowances also suffice for the sparse comparison since the angular target only needs a fixed small **relative** loss in each pool, by [the sampling of the available sets](Yin_C_F0796_v1.md#pools).
  The profile dimensions and the upper bounds on \(Y_\nu\)'s column energies stay fixed.
* The estimates for [the separated scalar profiles](Yin_C_F0788_v1.md#limit) and the anchor evaluations now have fixed upper bounds.
  The channels and \(L'_p\) of [the ordinary map (1)](Yin_C_F0793_v1.md#ordinary) use these bounded forms.
  No coefficient in the conversion of a small discrepancy to a pure path is used to bound the norm of the resulting map.
  Take the fit allowances, domain losses and the fraction for \(B\) as small as needed at successive stages within the reserved bounds.
  The shifts \(c_j\) tend to zero by choosing the initial size of each stage sufficiently large.
  The unit phases, coefficient matrices \(P\) and operator bounds for the bounded \(Y_\nu\)'s have uniform bounds by their construction.
  All fixed constants in the ordinary numerical maps therefore remain bounded.
* By [the adjusted input construction](Yin_C_F0779_v1.md#statement) the changes, their inverses, individual memberships and the bounds on the list expansions and products are uniform.
  The maximum-volume selections for [the bounded generating lists](Yin_C_F0779_v1.md#lists) need only the fixed dimensions, bounds on the local matrices and their inverse denominators on the compact.
  The common clearing has bounded degree throughout.
  All the counts and constants of a particular angular comparison, including the probabilities of its sections and the sizes of its response lists, are used before passage to the next stage.
  They do not enter the norm and degree bounds on the fixed lists for the determinant.

At each fixed stage, integration of the pointwise probabilities in (2) of the ordered estimate gives exceptional area tending to zero in probability, on all the finitely many sheets.
Use the [finite-dimensional measurability conventions](Yin_C_F0583_v1.md#convention).
All spectral null sets for transversality and the physical inverse can be discarded by the characteristic determinant, Gaussian tests and Fubini.
Increase the initial sizes for the successive stages so the exceptional areas and the additional relative rank errors tend to zero in probability.
This deterministic choice on the conditioned path needs no rate in (L-off).
The masks, the scalar profiles of the determinant changes and the remainders in (4) are independent of level.
In particular the masks may use the probes from the ordered estimate.
No phase completion in an interpolation at one prescribed level is used to define these masks or changes.

<a id="compression"></a>
## A common compression of the original inverse

Use the middle input and output changes on \(N_z\), including the original fixed field changes from the flag, and denote the resulting square by \(A\).
We apply [the simultaneous stack estimate](Yin_C_F0757_v1.md#statement) with the actual diagonal provisions of [the exterior and volume calculation](Yin_C_F0762_v1.md#volume).
Here are the hypotheses in this application.

1. The sitewise changes preserve the groups and individual spaces.
   Their insertions and extractions in (1) of the ordered estimate have expansions on a bounded number of deterministic unit profiles, by [the profile calculation](Yin_C_F0779_v1.md#profiles).
   Include their conjugates and the constant unit.
   Conditional on the diagonal and prospective pools these profiles are independent of the upper entries and Gaussian lists.
   The stack can use its own ordinary construction.
   The array in the exterior estimate is \(W_j^\circ\), with the original diagonals held fixed in the remaining equations and the exceptional axes initially excluded.
   Thus the argument for the actual diagonals applies with these profiles in place of its original shorter list.
   One can condition on the whole sequence of the independent prospective draws here, using common deterministic profile counts and bounds.
2. On the active slots take \(C_\tau^+/2,(C_\tau^-)^{\mathsf T}/2\) for the **summed** forward directions before splitting by output class.
   Extended by zero, these lie in the fixed individual active corner.
   Indeed the adjusted generators and their flips preserve the individual memberships, as do the changes and their inverses.
   For the transposed minus component first take the flip.
   The [fixed active corner inclusions](Yin_C_F0707_v1.md#observations) therefore give the required stable noise ideal memberships after insertion and extraction.
   This uses the fixed individual algebras and no separation condition on the actual laws.

Take a common real exclusion, that is, a conjugation-invariant site space \(E\).
Include the stack's initial exclusions, the axes outside the ordinary regular domain and all the ordered masks' missing axes, the reassigned axes, and all site images of \(K,L\) under the indicated profile multipliers.
Include also the scalar ranges of the remainders in (4) after left multiplication by the output changes and their complex conjugates.
For this use the scalar profiles from the full changes, including in the middle blocks.
Those profiles have fixed counts independent of level, by the finite triangular inversion and the maximum-volume separation of the adjusted generators.
Multiplication on the input side does not enlarge these output ranges.
Thus the dimension is \(o(n)\) in probability.
Enlarge by at most three real exclusions so \(N=n-\dim E\) is divisible by four.
All these choices use no spectral level.
Let \(U\) be a real isometry onto \(E^\perp\) and \(\iota,\kappa\) the corresponding active input and output insertions in the changed middle square.
Write
\[
           D^0=\kappa^* A\iota,\qquad
                   Z=\iota^* A^{-1}\kappa .
\]
Then
\[
              Z=(I_{a_*}\otimes U)^{\mathsf T} X (I_{a_*}\otimes U).
                                                                    \tag{5}
\]
Indeed [the projected source equations](Yin_C_F0757_v1.md#sources) apply to the full physical pencil, since all the kernel images and adjoint multiplier images are included in \(E\).
No invariance of \(E\) under the diagonal multipliers is needed.
In the center the completion corrections disappear between the two compressions for the same reason.
Explicitly the terms involving \(C(W)\pi_K\) vanish on undoing the input coordinates on the retained slots, those with range in \(L\) vanish on output, and \(F_0\) acts only between these kernel spaces.
The input for this center uses \(S'_k\Pi=R'_k S^a\Pi\), and the output uses its flip.
For these applications include also the site profiles of these direct maps and their conjugates on the two kernel spaces, in addition to the inverse profiles used in (5).
Their fixed number again costs \(o(n)\) in probability.

The complementary square of \(A\) is the triangular constant square up to adjoining \(O(\dim E)\) coordinates and the rank of the completion correction.
The constant diagonal layers are unchanged before completion and have sublinear nullities by their singular laws.
The [complementary kernel argument](Yin_C_F0698_v1.md#inverse) thus gives \(\dim\ker Z=o(n)\) in probability.
Indeed \(A^{-1}\kappa\) injects that kernel into the kernel of the complementary square.
This argument uses the original diagonal values, whose exceptional axes were put in \(E\).

<a id="rank"></a>
## Reducing the ranks on that same compression

For the forward list set
\[
  \mathcal D(F)=\tfrac12\sum_\tau \left(
                  C_\tau^+\otimes F_\tau+
                  (C_\tau^-)^{\mathsf T}\otimes F_\tau^{\mathsf T}\right),
   \quad K_k(Z)=\max_F|\det(I+\mathcal D(F)Z)| ,
\]
where the \(N\)-square site coefficients have norms at most one and ranks at most \(k\).
By (5) and the sublinear loss of dimension and nullity, each compression of \(X\) to a single ordered domain has rank at least \(a_* n-o(n)\).
Thus it meets (1) of [the ordered derivative criterion](Yin_C_F0781_v1.md#statement).
By [the common compression calculation](Yin_C_F0781_v1.md#compression) the ordered estimate with the stated endpoints of each insertion gives
\[
                              \log K_{2a_*}(Z)=O(1+g_0).
\]
Here one first takes the different site variables for the output summands of a fixed \(C_\tau\) and sets them equal to \(U F_\tau U^{\mathsf T}\).
The isometry into every tested domain is real.
It preserves the norm, rank and ordinary transpose restrictions.
After summing, the rectangular determinant identity gives exactly the displayed maximum with the common \(Z\).

Apply [the coupled rank reduction](Yin_C_F0690_v1.md#statement) to the summed list.
By [the stack transfer](Yin_C_F0757_v1.md#transfer) on this same compression we have its hypothesis (7).
For any sublinear starting rank the [successive reductions](Yin_C_F0690_v1.md#sequence) to \(O(\log n)\) therefore cost \(o(n)\) in logarithms.
The remaining cost is \(O((1+g_0)\log n)=o(n)\).
In particular
\[
                          \log K_k(Z)=o(n)                            \tag{6}
\]
at every sufficiently large sublinear rank, off the indicated exceptional areas.
The upper estimates and rank statements may be read along further subsequences with almost sure success in the sense of the area and rank errors above.
Use the same subsequence for the finitely many stated comparisons.

<a id="center"></a>
## Coefficients and volume of the paired center

On the sites surviving the common exclusions a term \(N_{ik}\) of (4), including the local drift, has
\[
 \Pi\mathcal B'_i N_{ik} S'_k\Pi
       =\Pi\Phi(S^a)\Phi(R'_i) N_{ik} R'_k S^a\Pi .                  \tag{7}
\]
The right side is a bounded expression at the reference corners.
Use [the bounded separated expansions](Yin_C_F0779_v1.md#lists) on the original regular domain, followed by compression by the real isometry.
For each such term this gives a fixed number of list elements multiplied by compressions of the site matrices with bounded deterministic diagonal factors on either side.
For a local drift use bounded diagonal matrices.
For the noise terms use \(V_j,Y_\nu\) with the actual coefficients of (4).
The ranges of its rank remainders after the changes were removed in \(E\).
Consequently the two represented matrices are exactly \(D^0,(D^0)^{\mathsf T}\), by the physical transpose identity before removing the remainder and the flip of the changes.
There is no assertion that a multiplier commutes with the site compression.

The positive logarithms over any \(o(n)\) largest singular values of each site coefficient sum to \(o(n)\) in probability.
Indeed the normalized squared Hilbert–Schmidt norms are tight by the original second moments, norm bounds for the bounded \(Y_\nu\)'s and the uniform scalar bounds.
For the implication with simultaneous sublinear choices along paths one can take these norms bounded on a further almost surely successful subsequence.
For the letters themselves this follows by truncation at a sufficiently slowly decreasing threshold using (L-off), then the variance estimate on the independent truncated squares.
The sum of their variances divided by \(n^2\) is at most the squared threshold times the expected sum of squares divided by \(n^2\).
The tail has normalized expectation \(o(1)\).
The entire differences are bounded in normalized squared norm by a fixed multiple of this same quantity for the letters.
Concavity on the squared singular values now proves the positive logarithm assertion.

For the active diagonal products take [the ordinary cutoffs](Yin_C_F0627_v1.md#ordinary) on the fixed copies.
Use the \(W_j^\sharp\) copies for the bounded changes as in the actual diagonal calculation.
Indeed compression killing the reassigned axes gives the original ordinary comparison there.
Interlacing transfers the retained log products and the retained negative tails to the uncompressed reassigned copies after enlarging the bottom cutoff by the lost row and column dimensions.
The positive tails on the whole reassigned copies follow from the preceding estimate and bounded diagonals.
Replace the excluded bottom singular parameters by ones in the singular coordinates.
Each resulting copy and its inverse have the positive logarithmic tail bound.
On the plus diagonal layer the new input change is identity and the new output change has bounded norm and bounded inverse with determinant of modulus one by [the active diagonal calculation](Yin_C_F0767_v1.md#active) and the strictly triangular adjustment.
Thus the repaired product in absolute value and both tail bounds persist.
Compression with zero extension costs at most twice the layer order times \(\dim E\) in further rank.
The [two interlacing comparisons (13)](Yin_C_F0694_v1.md#tails), including the finite triangular inverse for the upper entries, give the retained two tails and products up to \(o(n)\).
Write \(\Sigma\) for the product from the ordinary retained active copies before the last changes.

Apply [the paired algebra and site grouping](Yin_C_F0707_v1.md#determinant) at \(o\) with (7) for its center expansion.
The four lists here have bounded expansion, products and flip with the chosen direction and reverse, the properties used in that construction.
The site order \(N/2\) after grouping is even.
In the [complementary minor computation](Yin_C_F0707_v1.md#minors) the free square remains upper triangular in the original flag order.
Its constant diagonal blocks are unchanged before completion and are independent of level.
Every completion or exceptional diagonal correction has disappeared on the free square.
If \(p=m+q\) and \(d_0\) is the middle flag length, at most \(2d_0(1+p\dim E)\) complementary entries of a surviving term can depend on level.
Indeed a downward step must meet one of the exceptional axes, and the total change of the block index is zero.
The number of unfilled free active rows has the same bound.

Use the notation
\[
            P_0(Y)=\det(A-\kappa D^0\iota^*+\kappa Y\iota^*).
\]
The preceding minor argument gives the inverse polynomial \(G_0\) in \(P_0(Y)=\det Y\,G_0(Y^{-1})\) on invertible flag-upper-triangular arguments.
Let \(B_*\) be its absolute maximum on the reverse list ball as there.
The [varying-algebra comparison](Yin_C_F0692_v1.md#statement) now applies, using the coefficient tails, both retained tails, bounded products and involution above.
The degrees on increment lines are \(O(k)\) at site rank \(k\), and the inverse polynomial has degree \(O(1+\dim E)\).
In particular [the comparison of the two balls and removal of the grouping](Yin_C_F0694_v1.md#comparison) gives, for a sufficiently large sublinear rank \(k\),
\[
      \log|\det A|+\log K_k(Z)=\log\Sigma+\log B_*+o(n).              \tag{8}
\]
The left side uses the identity
\(\max_F|P_0(D^0+\mathcal D(F))|=|\det A|K_k(Z)\).
On the right the auxiliary determinant volume cancels in the grouping.
One can take the same sufficient rank over the good sets on the fixed compact by the [uniform rank choice](Yin_C_F0692_v1.md#uniform).
This is within the range of (6).

<a id="area"></a>
## Dependence on the level and the limiting probability

Use [the level calculation for the changed completion](Yin_C_F0707_v1.md#levels).
We verify the dependence required here.
There is one common clearing of bounded degree for all the fixed lists, the site changes and their inverses, from the adjusted input construction.
In particular its degree does not count the sites separately.
All scalar profiles, selected basis sites and restrictions used in these formulas are independent of level and of sheet.
The flip uses ordinary transpose.
The completed pencil \(N_z\) is affine in \(z\), with no dependence on the auxiliary choices of directions.
The original unbounded diagonal entries may occur in its coefficients.

By the count of complementary entries and of inverse factors, after clearing, the vector of coefficients for \(G_0\) on the reverse ball has degree \(O(1+\dim E)\) in the field generators.
The same is true of its common denominator.
Its norm on that ball is fixed across levels and sheets as a norm on polynomials, with \(B_*>0\) at the regular successful levels by the comparison.
Thus the [scalar level estimate (14)](Yin_C_F0694_v1.md#degree) gives \(n^{-1}\log B_*=b_n+o(1)\) with one real scalar over this region.
For the perturbed completed determinant of rank \(O(k)\) the corresponding denominator has degree \(O(1+k)\) and the numerator degree \(O(n)\) by the minor expansion.
The determinant factor of every additional sitewise change on the middle group has modulus one.
The fixed field changes and ordinary volume therefore give exactly the same logarithms as in [the finite and free determinant identities](Yin_C_F0627_v1.md#assembly).

Combining (6) and (8) with those identities as in (16) of the scalar level estimate gives
\[
           U_{\mu_n}(z)-b'_n\ \longrightarrow\ U_\mu(z)
                  \quad\text{in area on the fixed region} .           \tag{9}
\]
Here \(U_{\mu_n}=(mn)^{-1}\log|\det(R_n-zI)|\).
In the normalization of (16) there, writing \(\ell\) for the free log determinant with normalized channel trace and summing the constant middle copies of orders \(p_i\), the scalar is
\[
 b'_n=\frac1m\left(b_n+q\ell(Q(s))
     -\sum_{i\ {\rm constant}}p_i\ell(M_i(s))
     -\frac1n\log|\det(Q(W)+F_0)|\right).
\]
No ordinary moment bound on its terms is required.
All area conclusions are along further subsequences with the preceding area and rank errors tending to zero almost surely.
Equivalently (9) holds up to constants in probability, by the subsequence criterion.

For clarity one may take different constructions on the successive regular regions.
Take a nested compact exhaustion up to planar null sets and include a common compact of positive area in every region.
Use the finite charts of the field and the regularity exclusions as in the scalar level calculation.
For the auxiliary substitution one can exclude the zeros and poles of the least weighted coefficients once, and choose its small parameter separately for each compact.
For every sequence of sizes pass to one further subsequence on which (9) holds almost surely on every fixed member of the countable exhaustion.
This is possible on a common space adjoining the needed countably many auxiliary samples, since the finite and free potentials do not change with these choices.
The difference of the constants in (9) for any two fixed regions tends to zero.
Indeed the two errors converge in area on the common set of positive area, and their difference is constant in \(z\).
Use the scalar from the first region on all of them.
Taking a compact large enough to miss arbitrarily little of a given disk proves convergence in local planar area with that same scalar.
This argument needs no uniform bound on the auxiliary inverses over the growing exhaustion.

By [the centered logarithmic kernel bound](Yin_C_F0510_v1.md#centering), \(U_{\mu_n}^\circ\) is uniformly bounded in local \(L^2\).
Consequently the unit disk averages of \(U_{\mu_n}-b'_n\) stay bounded on this path, since otherwise on a subsequence the functions would diverge in measure on the unit disk, contrary to (9) and finiteness almost everywhere of \(U_\mu\).
Uniform integrability now gives local \(L^1\) convergence after subtracting \(b'_n\).
Taking distributional Laplacians and dividing by \(2\pi\) gives vague convergence to \(\mu\), hence weak convergence since \(\mu\) is a probability.
The [passage from area to the unaugmented model](Yin_C_F0703_v2.md#limit) uses only this weak conclusion and the subsequence criterion.
Thus the original eigenvalue probabilities converge in probability on the conditioned sequence and then on the original sequence by integration and the initial diagonal reduction.
Every coupling gives the same one-size conclusions.
Bounded continuous tests give the limit of the means.
Finally the centered kernel bound gives convergence in every finite local \(L^v\) along almost surely weakly convergent subsequences and a deterministic bound for these centered norm errors.
This proves (2) for every stated moment.

<a id="example"></a>
## Dense variation of the entry lines with divergent ordinary averages

Use the [triangular realization with a silent middle layer](Yin_C_F0777_v1.md#example)
\[
 Q=\begin{pmatrix}x_2&x_2&x_1\\0&1&x_3\\0&0&x_2\end{pmatrix},\qquad
 B=(1,x_3,0)^{\mathsf T},\qquad C=(0,-x_3,1),\qquad D=x_1+{\rm i}x_2 .
\]
Then \(Q(s)\) is injective by triangularity and atomlessness of \(s_2\).
The third component of \(Q(s)^{-1}B(s)\) is zero and the second is \(s_3\).
Thus the free output is \(s_1+{\rm i}s_2+s_3^2\).

Let \(a_n=e^{-2n^2}\).
For \(i<k\) put
\[
  W_{1,ik}=n^{-1/2}\big(\delta_{ik}' a_n+
                      {\rm i}\sqrt{1-a_n^2}\big)\epsilon_{ik},
  \qquad W_{2,ik}={\rm i}\,n^{-1/2}\epsilon'_{ik}
\]
with independent fair signs and the prescribed numbers \(\delta'_{ik}=1\) when both indices are in the first \(\lfloor n/2\rfloor\) sites and \(-1\) otherwise.
Use \(W_{1,ii}=(2+i/n)e^{-n^2}\), where \(i\) is the site index, and zero diagonals on the other letters.
Take \(W_3\) independent with real independent strict upper entries
\[
       \frac{\operatorname{Bernoulli}(p_n)-p_n}
                         {\sqrt{n p_n(1-p_n)}},\qquad
       p_n=d_n/n,\qquad d_n\to\infty,\quad d_n\le n/2
\]
for all large sizes.
Complete the three letters by Hermitian reflection.
All second absolute moments off the diagonal are \(1/n\).
The third upper magnitudes are at most \(d_n^{-1/2}\), so even arbitrarily slow divergence of \(d_n\) suffices for the stated conditions.

There are two distinct lines for the first letter, each on a positive fraction of the entries.
For either sign \(\sigma\), on the first half of the sites every upper ratio \(\sigma\overline{W_{1,ik}}/W_{1,ik}\) is the same unit \(q_0\ne1\).
If all three edges of a triangle \(i<k<l\) there agreed with \(h(i)\bar h(k),h(k)\bar h(l),h(i)\bar h(l)\), respectively, then \(q_0^2=q_0\).
Thus at least one pair in every such triangle must fail the site-ratio identity.
For \(s'=\lfloor n/2\rfloor\) this costs at least \(\binom{s'}3/(s'-2)\) failed pairs.
A subquadratic set of exceptional pairs cannot account for this model.

For every odd size \(W_2\) has kernel spanned by a real unit vector \(u\).
Indeed after removal of \({\rm i}/\sqrt n\) it is a real skew matrix, and each principal submatrix of order \(n-1\) is invertible modulo two since its reduction has zero diagonal and ones off the diagonal in even order.
In particular \(Q(W)\) is singular.
For \(\alpha=u^{\mathsf T}W_1u\) the imaginary skew part vanishes and the real off-diagonal part contributes at most \(\sqrt n a_n\).
Hence \(e^{-n^2}\le\alpha\le4e^{-n^2}\) for all sufficiently large odd sizes.

The equations \(Q(W)y=B(W)f\) require \(y_3\in\ker W_2\) and testing the first row against \(u\) gives \(y_3=\alpha^{-1}uu^{\mathsf T} f\).
The second row gives \(y_2=W_3 f-W_3 y_3\).
The remaining residual for \(W_2 y_1\) is perpendicular to \(u\), so a solution exists and the minimum norm solution has these same last two components.
Consequently
\[
          R_n=W_1+{\rm i}W_2+W_3^2
                         -\alpha^{-1}(I+W_3^2)uu^{\mathsf T}.
\]
The trace of the subtracted term is at least \(e^{n^2}/4\), whereas all other terms have polynomial norm on every sample.
Thus an eigenvalue has modulus at least \(e^{n^2}/(8n)\) on all large odd sizes by the trace.
The normalized unit disk integral of \(\log|z-w|\) equals \(\log|w|\) for \(|w|\ge1\) and \((|w|^2-1)/2\) otherwise by circular integration.
It follows that the ordinary unit disk average of \(U_{\mu_n}\) diverges to \(+\infty\) along the odd sizes on every sample.
The probability and centered moment statements (1)–(2) hold through all sizes.

## Current assessment

[Selected decision](#decision-full-probability-limit-reviewed)

## Assessment history

### Decision full-probability-limit-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:29 |
| status | open |
| reason | The proposed full probability limit combines the ordered derivative bounds with one common compression and the original determinant volumes. Independent verification is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All-size limit](#statement) | Every fixed affine realization with injective free denominator, weak convergence in probability and of the means and all finite centered disk norm moments. |
| argument | [Physical data](#argument) | Conditioning, original completion, drift, signed channels and low-rank terms for arbitrary laws. |
| argument | [Uniformity](#uniform) | Fixed regular compact sets, fixed numerical bounds and vanishing site and rank losses. |
| argument | [Compression](#compression) | Common real exclusion, actual source systems and the kernel images. |
| argument | [Two ranks](#rank) | Ordered tests on the same inverse before imposing a shared compression, followed by reduction for the summed list. |
| argument | [Volume](#center) | Paired center, tails, retained logarithms and determinant in the varying algebra. |
| argument | [Level](#area) | Degree counts, agreement of potentials up to constants, passage to all disks and the original laws. |
| support | [Example](#example) | Dense failures of every site ratio and ordinary disk averages on odd dimensions. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Matrix and rational operator contract. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Underlying Hermitian input and independence conventions only. |
| dependency | [the diagonal reduction](Yin_C_F0722_v1.md#diagonal) | Subsequences with the small reassigned diagonals and actual full pencils. |
| dependency | [the three physical groups and strict flags](Yin_C_F0628_v1.md#statement) | Three-group flag, completion and formal adjoint conventions. |
| dependency | [the finite and free determinant identities](Yin_C_F0627_v1.md#assembly) | Nullity limits, comparison with no active layers and free and ordinary volumes. |
| dependency | [the ordered derivative estimate](Yin_C_F0796_v1.md#statement) | Derivative bounds on the full physical inverse at the prescribed regular levels. |
| dependency | [the paired identity (1)–(2)](Yin_C_F0788_v1.md#statement) | Drift on the reassigned array and the fitted paired residual. |
| dependency | [the fit](Yin_C_F0772_v1.md#allowance) | Fixed rank allowances for all upper laws and vanishing diagonal shifts. |
| dependency | [the coefficient decomposition](Yin_C_F0756_v1.md#coordinates) | Bounded matrix or original difference, small coordinate matrix and scalar rank losses. |
| dependency | [preparation order](Yin_C_F0796_v1.md#parameters) | Order of the fixed dimensions and shrinking site and rank allowances. |
| dependency | [the local inverse calculation](Yin_C_F0788_v1.md#substitution) | Choice on a compact independently of subsequent loss parameters. |
| dependency | [the profile projections](Yin_C_F0780_v1.md#projection) | Bounds on the ordinary projections at fixed numerical tolerances. |
| dependency | [the successive matrix bounds](Yin_C_F0778_v1.md#statement) | Successive numerical estimates before changing the fixed physical exclusions. |
| dependency | [the sampling of the available sets](Yin_C_F0796_v1.md#pools) | Separation of absolute availability and relative pool tolerances. |
| dependency | [the separated scalar profiles](Yin_C_F0788_v1.md#limit) | Formal scalar terms prior to path conversion and their weighted bounds. |
| dependency | [the ordinary map (1)](Yin_C_F0793_v1.md#ordinary) | Bounded deterministic input correction. |
| dependency | [the adjusted input construction](Yin_C_F0779_v1.md#statement) | Changes and their inverses, individual memberships, product bounds and common clearing. |
| dependency | [the bounded separated expansions](Yin_C_F0779_v1.md#lists) | Bounded coefficient expansions and separation over all regular index pairs. |
| dependency | [finite-dimensional measurability conventions](Yin_C_F0583_v1.md#convention) | Finite-dimensional choices and exceptional level sets. |
| dependency | [the simultaneous stack estimate](Yin_C_F0757_v1.md#statement) | Deterministic unit profiles and arbitrary further common compressions. |
| dependency | [the exterior and volume calculation](Yin_C_F0762_v1.md#volume) | Actual diagonal treatment in the stack and ordinary singular tail transfers. |
| dependency | [the profile calculation](Yin_C_F0779_v1.md#profiles) | Deterministic scalar unitaries for insertion and extraction. |
| dependency | [fixed active corner inclusions](Yin_C_F0707_v1.md#observations) | Stable memberships for the summed slots and their transpose. |
| dependency | [the projected source equations](Yin_C_F0757_v1.md#sources) | Equality with the compressed inverse without invariance of the common exclusion. |
| dependency | [complementary kernel argument](Yin_C_F0698_v1.md#inverse) | Nullity of the inverse corner controlled by the complementary square. |
| dependency | [the ordered derivative criterion](Yin_C_F0781_v1.md#statement) | Rank hypotheses and determinant estimates for separate endpoints in order. |
| dependency | [the common compression calculation](Yin_C_F0781_v1.md#compression) | Transfer to the real common space and use of shared site increments for summed maps. |
| dependency | [the coupled rank reduction](Yin_C_F0690_v1.md#statement) | Site ranks, singular stack and bounded-rank reduction. |
| dependency | [the stack transfer](Yin_C_F0757_v1.md#transfer) | Simultaneous large-rank estimate after imposing the common exclusion. |
| dependency | [successive reductions](Yin_C_F0690_v1.md#sequence) | Vanishing logarithmic error from the dyadic steps and the final logarithmic rank. |
| dependency | [the ordinary cutoffs](Yin_C_F0627_v1.md#ordinary) | Original active singular log products and retained tails. |
| dependency | [the active diagonal calculation](Yin_C_F0767_v1.md#active) | Constant diagonal layers and determinant moduli on active layers. |
| dependency | [two interlacing comparisons (13)](Yin_C_F0694_v1.md#tails) | Finite triangular inverse and transfer to the volume of the represented center. |
| dependency | [the paired algebra and site grouping](Yin_C_F0707_v1.md#determinant) | Fixed-order paired algebra and its grouping of scalar sites. |
| dependency | [complementary minor computation](Yin_C_F0707_v1.md#minors) | Bounded exceptional degrees in the inverse polynomial. |
| dependency | [varying-algebra comparison](Yin_C_F0692_v1.md#statement) | Determinant comparison at the indicated tail and degree hypotheses. |
| dependency | [the comparison of the two balls and removal of the grouping](Yin_C_F0694_v1.md#comparison) | List and coefficient balls with the same represented center and canceling auxiliary factor. |
| dependency | [uniform rank choice](Yin_C_F0692_v1.md#uniform) | Common sufficient sublinear rank on the compact. |
| dependency | [the level calculation for the changed completion](Yin_C_F0707_v1.md#levels) | Clearing and extraction of the fixed field-volume factor. |
| dependency | [scalar level estimate (14)](Yin_C_F0694_v1.md#degree) | Common scalar on the compact and the normalization by the finite denominator. |
| dependency | [the centered logarithmic kernel bound](Yin_C_F0510_v1.md#centering) | Uniform bounds on the centered kernels and continuity in each disk norm. |
| dependency | [passage from area to the unaugmented model](Yin_C_F0703_v2.md#limit) | From area estimates to weak convergence in the original experiment. |
| dependency | [triangular realization with a silent middle layer](Yin_C_F0777_v1.md#example) | Exact finite solution calculation used with a new array violating the site-ratio hypothesis densely. |

### Decision full-probability-limit-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:40 |
| status | proved |
| reason | The independent review verifies the whole probability theorem and example, including uniformity on fixed regions, both rank reductions and removal of the scalar. The text makes explicit the reviewed distinction between scalar site and channel data and the output normalization of the scalar. The qualitative almost sure assertion remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All-size limit](#statement) | Every fixed affine realization with injective free denominator, weak convergence in probability and of the means and all finite centered disk norm moments. |
| argument | [Physical data](#argument) | Conditioning, original completion, drift, signed channels and low-rank terms for arbitrary laws. |
| argument | [Uniformity](#uniform) | Fixed regular compact sets, fixed numerical bounds and vanishing site and rank losses. |
| argument | [Compression](#compression) | Common real exclusion, actual source systems and the kernel images. |
| argument | [Two ranks](#rank) | Ordered tests on the same inverse before imposing a shared compression, followed by reduction for the summed list. |
| argument | [Volume](#center) | Paired center, tails, retained logarithms and determinant in the varying algebra. |
| argument | [Level](#area) | Degree counts, agreement of potentials up to constants, passage to all disks and the original laws. |
| support | [Example](#example) | Dense failures of every site ratio and ordinary disk averages on odd dimensions. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Matrix and rational operator contract. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Underlying Hermitian input and independence conventions only. |
| dependency | [the diagonal reduction](Yin_C_F0722_v1.md#diagonal) | Subsequences with the small reassigned diagonals and actual full pencils. |
| dependency | [the three physical groups and strict flags](Yin_C_F0628_v1.md#statement) | Three-group flag, completion and formal adjoint conventions. |
| dependency | [the finite and free determinant identities](Yin_C_F0627_v1.md#assembly) | Nullity limits, comparison with no active layers and free and ordinary volumes. |
| dependency | [the ordered derivative estimate](Yin_C_F0796_v1.md#statement) | Derivative bounds on the full physical inverse at the prescribed regular levels. |
| dependency | [the paired identity (1)–(2)](Yin_C_F0788_v1.md#statement) | Drift on the reassigned array and the fitted paired residual. |
| dependency | [the fit](Yin_C_F0772_v1.md#allowance) | Fixed rank allowances for all upper laws and vanishing diagonal shifts. |
| dependency | [the coefficient decomposition](Yin_C_F0756_v1.md#coordinates) | Bounded matrix or original difference, small coordinate matrix and scalar rank losses. |
| dependency | [preparation order](Yin_C_F0796_v1.md#parameters) | Order of the fixed dimensions and shrinking site and rank allowances. |
| dependency | [the local inverse calculation](Yin_C_F0788_v1.md#substitution) | Choice on a compact independently of subsequent loss parameters. |
| dependency | [the profile projections](Yin_C_F0780_v1.md#projection) | Bounds on the ordinary projections at fixed numerical tolerances. |
| dependency | [the successive matrix bounds](Yin_C_F0778_v1.md#statement) | Successive numerical estimates before changing the fixed physical exclusions. |
| dependency | [the sampling of the available sets](Yin_C_F0796_v1.md#pools) | Separation of absolute availability and relative pool tolerances. |
| dependency | [the separated scalar profiles](Yin_C_F0788_v1.md#limit) | Formal scalar terms prior to path conversion and their weighted bounds. |
| dependency | [the ordinary map (1)](Yin_C_F0793_v1.md#ordinary) | Bounded deterministic input correction. |
| dependency | [the adjusted input construction](Yin_C_F0779_v1.md#statement) | Changes and their inverses, individual memberships, product bounds and common clearing. |
| dependency | [the bounded separated expansions](Yin_C_F0779_v1.md#lists) | Bounded coefficient expansions and separation over all regular index pairs. |
| dependency | [finite-dimensional measurability conventions](Yin_C_F0583_v1.md#convention) | Finite-dimensional choices and exceptional level sets. |
| dependency | [the simultaneous stack estimate](Yin_C_F0757_v1.md#statement) | Deterministic unit profiles and arbitrary further common compressions. |
| dependency | [the exterior and volume calculation](Yin_C_F0762_v1.md#volume) | Actual diagonal treatment in the stack and ordinary singular tail transfers. |
| dependency | [the profile calculation](Yin_C_F0779_v1.md#profiles) | Deterministic scalar unitaries for insertion and extraction. |
| dependency | [fixed active corner inclusions](Yin_C_F0707_v1.md#observations) | Stable memberships for the summed slots and their transpose. |
| dependency | [the projected source equations](Yin_C_F0757_v1.md#sources) | Equality with the compressed inverse without invariance of the common exclusion. |
| dependency | [complementary kernel argument](Yin_C_F0698_v1.md#inverse) | Nullity of the inverse corner controlled by the complementary square. |
| dependency | [the ordered derivative criterion](Yin_C_F0781_v1.md#statement) | Rank hypotheses and determinant estimates for separate endpoints in order. |
| dependency | [the common compression calculation](Yin_C_F0781_v1.md#compression) | Transfer to the real common space and use of shared site increments for summed maps. |
| dependency | [the coupled rank reduction](Yin_C_F0690_v1.md#statement) | Site ranks, singular stack and bounded-rank reduction. |
| dependency | [the stack transfer](Yin_C_F0757_v1.md#transfer) | Simultaneous large-rank estimate after imposing the common exclusion. |
| dependency | [successive reductions](Yin_C_F0690_v1.md#sequence) | Vanishing logarithmic error from the dyadic steps and the final logarithmic rank. |
| dependency | [the ordinary cutoffs](Yin_C_F0627_v1.md#ordinary) | Original active singular log products and retained tails. |
| dependency | [the active diagonal calculation](Yin_C_F0767_v1.md#active) | Constant diagonal layers and determinant moduli on active layers. |
| dependency | [two interlacing comparisons (13)](Yin_C_F0694_v1.md#tails) | Finite triangular inverse and transfer to the volume of the represented center. |
| dependency | [the paired algebra and site grouping](Yin_C_F0707_v1.md#determinant) | Fixed-order paired algebra and its grouping of scalar sites. |
| dependency | [complementary minor computation](Yin_C_F0707_v1.md#minors) | Bounded exceptional degrees in the inverse polynomial. |
| dependency | [varying-algebra comparison](Yin_C_F0692_v1.md#statement) | Determinant comparison at the indicated tail and degree hypotheses. |
| dependency | [the comparison of the two balls and removal of the grouping](Yin_C_F0694_v1.md#comparison) | List and coefficient balls with the same represented center and canceling auxiliary factor. |
| dependency | [uniform rank choice](Yin_C_F0692_v1.md#uniform) | Common sufficient sublinear rank on the compact. |
| dependency | [the level calculation for the changed completion](Yin_C_F0707_v1.md#levels) | Clearing and extraction of the fixed field-volume factor. |
| dependency | [scalar level estimate (14)](Yin_C_F0694_v1.md#degree) | Common scalar on the compact and the normalization by the finite denominator. |
| dependency | [the centered logarithmic kernel bound](Yin_C_F0510_v1.md#centering) | Uniform bounds on the centered kernels and continuity in each disk norm. |
| dependency | [passage from area to the unaugmented model](Yin_C_F0703_v2.md#limit) | From area estimates to weak convergence in the original experiment. |
| dependency | [triangular realization with a silent middle layer](Yin_C_F0777_v1.md#example) | Exact finite solution calculation used with a new array violating the site-ratio hypothesis densely. |
| review | [Independent review](../audits/reviews/Yin_R_F0801_v1.md#finding) | Independent review of the full probability limit for the Moore–Penrose realization under qualitative array hypotheses. |
