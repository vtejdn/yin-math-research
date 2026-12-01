---
author: Yin
---

# Diagonal moment requirements for the physical support-difference argument

The [diagonal-support theorem](../claims/Yin_C_F0356_v6.md#decision-diagonal-support-reviewed) permits complex upper entries with dependent real and imaginary parts and a different positive support difference on each reducing block.
The scalar sum of squares and scalar drift on each block are the hypotheses of its [Dyson-root analysis](../claims/Yin_C_F0356_v5.md#dyson-roots).
The remaining moment question is how much integrability the diagonal flow actually needs for the ordinary limsup.

<a id="scalar-square-edge"></a>
## Censoring large diagonal coordinates on favorable dimensions

Keep the coefficient and support hypotheses and all finite moments for the strict upper laws.
As a first test, suppose the original diagonal laws have a finite common moment of order \(p>2\).
Choose \(\gamma>0\) so small that \(s=1/2-2\gamma>1/p\), and set \(b_N=N^{-\gamma}\), with \(\gamma<1/6\).
At each size replace any raw diagonal coordinate of magnitude exceeding \(N^s\) by zero.
Coupling through the original diagonals shows that the probability of changing even one entry is at most \(CN^{1-sp}\), which tends to zero and is summable along dyadic sizes.
The strict upper laws and their conditioning remain untouched.

In the [physical endpoint representation](../claims/Yin_C_F0356_v6.md#endpoints), use bounded neighborhoods of the two support points, sample the latent representation from the original law, and apply the censoring map afterwards at each site.
For large \(N\) it fixes all pre-sampled active endpoints.
Thus the active probability, the central binomial counts and their polynomial conditioning costs stay fixed, and the inactive residual may depend on \(N\).
The diagonal perturbation at every path state is deterministically \(O(N^{-2\gamma})=o(b_N)\).
The concentration of the fresh strict upper rows does not see this coordinate, and the [Dyson initialization and continuation](../claims/Yin_C_F0356_v6.md#upper-rows) use its size in the Schur equation without a centering requirement for the censored diagonal.
At the coarser scale \(b_N\), comparison with the diagonal-free matrix still gives \(O(b_N)\) for every site block of the central spectral projection.
The Bernoulli selector proof with moment order proportional to \(\log N\) retains arbitrary polynomial failure since \(b_N\log N\to0\).
The leakage of the smaller \(2a\)-window outside that projection is \(O((a+N^{-2\gamma})/b_N)=o(1)\) with \(a=N^{-31/32}\).
The [thin-window sampling and inertia estimates](../claims/Yin_C_F0356_v6.md#crossing) use this surviving positive mass and the bounds at \(a\); their block length \(\lceil N^{1/8}\rceil\) is unaffected.
These substitutions give a bound \(C_E N^{-1/4}+C N^{1-sp}\) for the original-law failure of the \(N^{-3}\) floor at each fixed real energy.
The [clipped logarithm](../claims/Yin_C_F0186_v40.md#determinant) on the original centered model then gives all-size convergence in probability, dyadic almost-sure convergence and the all-size almost-sure limsup.
This need not retain the \(N^{-1/4}\) failure rate for the original laws.
In particular only the bound on the physical diagonal blocks at the coarser scale, the selector concentration \(mN(Cb_N\log N)^{\lceil\log N\rceil}\), and the leakage \((2a+O(N^{-2\gamma}))/b_N=o(1)\) use its new exponent.
The endpoint inertia comparison uses the fine-scale dyadic counts from \(a\) to one, already available uniformly from the same weak block estimate.

At precisely two moments, the bound \(N\Pr\{|\zeta|>N^{1/2-2\gamma}\}\to0\) for fixed \(\gamma>0\) can fail.
For instance a symmetric tail comparable at infinity to \(1/(t^2\log^2 t)\) has finite second moment and makes this quantity grow at a positive polynomial rate up to logarithms.
At the second-moment endpoint the [slow raw cutoff and near-space energy argument](../claims/Yin_C_F0356_v7.md#energy-leakage) retain a small original modification probability while comparing the two matrices only on the current thin spectral subspaces.
Its exact original-law assertions and review status are recorded in the [fixed statement](../claims/Yin_C_F0356_v7.md#statement).

<a id="thin-energy-exception"></a>
## Real energies without any support difference

There is a separate full-sequence statement for every fixed Hermitian affine pencil \(H_N\) under the whole [finite-second-moment Wigner contract](../tasks/Yin_T_F0013_v1.md#contract), including zero diagonals, without the scalar sum-of-squares or positive support-difference hypotheses.
It allows an exceptional set of real energies that can contain a prescribed target.
The [mean-potential theorem](../claims/Yin_C_F0348_v1.md#statement) already gives a dimension-limsup comparison outside a polar set when the mean spectral measures converge to the target, as they do here by selfadjointness.
The following counting argument gives full-sequence convergence on its stated parameter set.

Let \(\bar\mu_N\) denote the mean empirical eigenvalue probability measure of the \(mN\)-dimensional Hermitian matrix, and for a fixed positive integer \(B\) put \(r_N=N^{-B}\).
Consider bad centers \(t\in\mathbb R\) satisfying \(mN\,\bar\mu_N([t-r_N,t+r_N])>N^{-2}\).
Choose a maximal collection of such centers with pairwise distances \(>2r_N\).
The closed mass intervals of the selected centers are disjoint, and every such interval has mass \(>1/(mN^3)\).
The procedure therefore stops with at most \(mN^3\) centers, and their intervals of radius \(2r_N\) cover all bad centers.
For \(s>4/B\) the sum of the \(s\)-powers of the covering diameters, over \(N\ge n\), is at most \(C_{s,m}\sum_{N\ge n}N^{3-Bs}\to0\).
Thus the set bad infinitely often for this \(B\) has Hausdorff dimension at most \(4/B\).
The intersection \(\mathcal E\) of these limsup sets over all positive integers \(B\) has Hausdorff dimension zero.
This deterministic exceptional set depends only on the size-wise marginal laws and the chosen Hermitian pencil.

For each fixed \(t\notin\mathcal E\), there is a fixed \(B=B(t)\) such that at every sufficiently large \(N\),
\[
 \Pr\{s_{\min}(H_N-t)\le N^{-B}\}
 \le mN\,\bar\mu_N([t-N^{-B},t+N^{-B}])\le N^{-2}.
\]
The first inequality uses selfadjointness to identify the least singular value with the distance to the finite spectrum.
These failures are summable over all \(N\).
If the free logarithm is finite, the [polynomially clipped logarithm](../claims/Yin_C_F0186_v40.md#determinant) at this fixed \(B\) converges to it almost surely under every coupling and eventually coincides with the ordinary logarithm.
At a free target of minus infinity the fixed-clip upper bound already gives full-sequence convergence in the extended sense.
For a finite target, applying the full-sequence conclusion also to the independent coupling gives summability of every fixed positive absolute log-deviation probability by the second Borel--Cantelli lemma.
The polynomial exponent and probability-one event may depend on the prescribed energy.

The [odd-dimensional skew example](../claims/Yin_C_F0356_v5.md#pauli) has zero as an exact eigenvalue in every odd dimension and a finite free logarithm there.
Thus full-sequence convergence really can fail at a particular energy, and this zero-dimensional exception result does not settle the limsup there.
For a general nonselfadjoint pencil the least singular value need not be the distance to its spectrum, so the interval-count step does not extend to it.

<a id="offdiagonal-at-zero"></a>
## The exceptional energy zero for off-diagonal channel matrices

The [nonisolated two-channel Dyson example](../claims/Yin_C_F0356_v5.md#pauli) can nevertheless be resolved at its prescribed energy zero.
Its matrix with the two Pauli coefficients has upper-right block \(L_N=W_1-iW_2\), lower-left block \(L_N^*\) and zero diagonal channel blocks.
The singular values of this Hermitian dilation consist of two copies of the singular values of \(L_N\), including zeros.
The same normalized spectral identity holds for the absolute value of the free dilation by polar decomposition in the finite tracial algebra.
Thus its normalized ordinary determinant and free logarithm at zero coincide exactly with those of the scalar affine polynomial \(x_1-i x_2\).
The [scalar affine theorem](../claims/Yin_C_F0186_v11.md#statement) gives the F0013 limsup at this point for every permitted complex Hermitian finite-variance law, including zero diagonals.
For independent real symmetric inputs, [rank-one elimination](../claims/Yin_C_F0353_v2.md#statement) also gives the all-dimension convergence in probability and dyadic almost-sure convergence at this energy.
The argument uses the two separate fixed off-diagonal colors of the pencil without assuming that their combination is a Wigner matrix.

This same dilation explains the difficulty of resolving *all* prescribed centers without a sign condition.
For any square affine pencil \(L=b+\sum B_jx_j\), form \(\mathcal H(L)=\left(\begin{smallmatrix}0&L\\L^*&0\end{smallmatrix}\right)\), an affine Hermitian pencil in the same selfadjoint Wigner inputs.
Each variable coefficient has trace zero, so every real linear combination and every diagonal-support difference has trace zero on the full displayed channel space.
The finite identity \(|\det\mathcal H(L_N)|=|\det L_N|^2\) and its normalized free version reduce the unrestricted F0013 question exactly to the prescribed center zero of these Hermitian dilations.
Some specific examples may admit further reducing decompositions or previously proved smaller off-diagonal blocks.
For an unrestricted off-diagonal coefficient block the dilation supplies no new bottom-log estimate.
Translating the scalar drift puts zero at any prescribed real energy; the exceptional energy sets cannot be required to be common to all coefficient tuples even for the full-sequence statement.

<a id="skew-border"></a>
## Three new coordinates at zero for the alternating sign pencil

The [finite-field count](../claims/Yin_C_F0376_v1.md#statement) bounds the probability of excess exact real nullity in either physical parity for the three-channel alternating pencil with genuine independent fair signs and zero diagonal.
At zero its free Dyson solution \(iI/\sqrt2\) is isolated, even though no positive diagonal support difference exists.
Appending three physical coordinates to a simple odd kernel yields a cubic in the new signs, and the [disjoint-coefficient estimate](../claims/Yin_C_F0376_v2.md#cubic) bounds the resulting ratio of the even determinant to the old nonzero singular product.
The ratio alone leaves the old bottom product unconstrained.
The [full comparison](../claims/Yin_C_F0376_v2.md#gap) first controls this product by selecting a growing singular gap and filling its low directions on true physical sites.
For residue two the proof uses the determinant of a codimension-one even minor of the next odd prefix and then resumes with the complete original odd matrix.
The resulting [ordinary-log statement and selected assessment](../claims/Yin_C_F0376_v2.md#statement) concern this sign model at the prescribed zero.
The argument gives a sublinear total loss in the logarithm and leaves a polynomial individual least-value bound unresolved.
Extending the proof past the cross-product coefficients requires verifying transversality for low vectors and recovering sufficiently many off-site inverse entries from the new-coordinate quadratic forms.
Neither condition follows from the trace-zero property of a general channel pencil.

<a id="skew-border-moments"></a>
## Moment thresholds for the alternating comparison

The [ordinary fourth-moment extension](../claims/Yin_C_F0376_v3.md#statement) treats arbitrary real upper entry laws of finite fourth moment and arbitrary centered real diagonal laws of finite second moment.
Its [common cutoff](../claims/Yin_C_F0376_v3.md#common) handles all the selected prefixes with a single raw-law failure.
For an overlapping full-rank real coefficient array and fixed alternating drift, the [drifted zero-height root and original-coordinate comparison](../claims/Yin_C_F0376_v5.md#statement) give the applicable coefficient-dependent free value and the finite-moment proof at its selected assessment.

<a id="skew-subfourth"></a>
<a id="skew-coarse"></a>
<a id="skew-ten-thirds"></a>
<a id="skew-above-two"></a>
<a id="skew-log-moments"></a>
## Large entries and the number of untested bottom values

The [sub-fourth physical comparison](../claims/Yin_C_F0376_v6.md#tail-space) first handles large entries on the actual near-zero subspace using its sitewise mass.
The [two-sided sparse sampling theorem](../claims/Yin_C_F0374_v4.md#compression) gives a variable coarse scale, and the [longer matching comparison](../claims/Yin_C_F0376_v7.md#matching) reaches each fixed moment above ten-thirds.
The [weighted marked resolvent and two preliminary principal trims](../claims/Yin_C_F0376_v8.md#tail-energy) remove the spectral-norm tail loss and the power-sized terminal deficit, giving full even marginal and whole dyadic convergence at every positive upper power surplus.
At a logarithmically weighted second moment the [deficit-dependent cost](../claims/Yin_C_F0376_v9.md#trim-cost) distinguishes the two marginal/dyadic regimes.
Under bare variance the [fixed-precision independent-site Schur argument](../claims/Yin_C_F0376_v10.md#fixed-sites) uses a common deterministic favorable dyadic subsequence; it does not bound all other even-size lower tails.
In particular the power and logarithmic scales in these fixed materials should not be read as a least-value bound.

<a id="complex-commutator"></a>
## The complex ordinary commutator and a remaining line-valued input

The genuine-real [two-axis alternating](../claims/Yin_C_F0376_v11.md#statement), [two purely imaginary axes](../claims/Yin_C_F0376_v12.md#statement), and [opposite real and imaginary axes](../claims/Yin_C_F0376_v13.md#statement) have different physical transpose symmetries.
The real symmetric opposite-axis proof detects all six real symmetric directions of its quadratic Schur statistic and uses a positive late matrix, replacing the odd alternating Pfaffian.
The [positive-plane argument](../claims/Yin_C_F0376_v14.md#statement) uses a nine-dimensional Hermitian kernel test on the genuine complex input coordinates and states its own assessment and scope.
For one arbitrary phase line and one plane, order the raw inputs so the first feature is planar and test the first member of each late polarization only in that plane.
The evaluation then lies exactly in the eight-dimensional subspace of Hermitian matrices with entry \(22\) zero.
Its two complex raw blocks are the \(aa,ab\) blocks in the preceding proof, whose joint nonscalarity detects every nonzero functional of this subspace.
The real-part projection of a complex right singular projection of rank \(d\) onto coordinate phase lines has trace \(d\) and rank at most \(2d\), while the planar output remains completely observable.
Thus both the invertible matrix with the exchange on channels \(1,2\) and identity on channel \(3\), and the matrix \(\operatorname{diag}(1,0,1)\), can be realized by bounded sums of paired physical probes.
In an initial enlargement by \(r\) sites for a bottom frame of dimension \(r\), use the latter matrix at every site and reserve its second channel for the old linear observation \(-V_3^* b\).
Real supported probes span successive volume directions there since every old low unit vector has third-channel mass bounded below.
The [many-column box comparison](../claims/Yin_C_F0362_v9.md#many-power-boxes) then uses one active column per site with its true adjoint, and uses the invertible exchange target for later regular three-channel ratios.
Only high-rank rough projections are needed on earlier principal trims.
The [fixed one-plane version](../claims/Yin_C_F0376_v15.md#statement) gives the full physical argument and its current assessment.

<a id="ordered-phase-lines"></a>
## Two phase lines and the ordered endpoint algebra

For upper phases \(\theta_c\), the joint ordered limit of a Hermitian color and its complex conjugate on homogeneous site panels is modeled by the path Fock space with vertices in \([0,1]\), its Lebesgue diagonal algebra, and edge phases \(f_c(u,v)=\exp(i\theta_c\operatorname{sgn}(v-u))\) and \(\bar f_c\) for the two colors attached to the same original coordinate.
The color letters remain independent between distinct original colors.
The creation term prefixes \(u\) and multiplies by \(f_c(u,v)\); its adjoint integrates the first vertex.
The centered Wick word in one tuple sends the vacuum to the color-word path with the product of its edge phases.
Each color-word sector of the scalar algebra has just that one vector; in the conjugate scalar algebra it has the conjugate phase product.
All prescribed up/down patterns on a finite path have positive Lebesgue measure.
Consequently their bounded von Neumann algebra intersection has only the words in colors with \(\theta_c\in(\pi/2)\mathbb Z\); common affiliated operators reduce to that same subalgebra using their bounded transforms.

An unbounded two-line real part whose blocks vanish between every pair of disjoint dyadic intervals is affiliated to the diagonal algebra.
Indeed it commutes with the dyadic diagonal projections, and the diagonal algebra is maximal abelian here since a positive-length path commuting with every diagonal must have equal first and last vertices, a null set.
Write this diagonal value as \(d\) and \(h_c=\bar f_c/f_c\).
Multiplication of each path by products of arbitrary modulus-one edge phases respecting reversed conjugation implements an automorphism fixing the diagonal.
Thus an identity between the original rational kernel and its reflected conjugate has the form \(F[g]+\widehat F[gh]=d\) at every phase tuple \(g\).
Applying any common measure-preserving permutation \(\pi\) to the vertex coordinates and compensating for the first tuple yields \(F[g]+\widehat F[gh_\pi]=d\circ\pi\).
Subtract and iterate the edge multiplier \(h_\pi/h\) at arbitrary \(g\).
This gives a difference of two identically distributed affiliated operators equal to \(m(d\circ\pi-d)\) for every integer \(m\ge1\).
The differences are uniformly bounded in measure by the singular-value triangle inequality, so \(d=d\circ\pi\) and therefore \(d\) is scalar.
Each original kernel must consequently lie in the scalar intersection described above.

Arrange a nonaxial color as \(X\), and keep the first raw testing panel on just the other color.
If both detected real rows vanish, the complex kernels \(T_{aa},T_{ab}\) of the [Hermitian graph](../claims/Yin_C_F0376_v14.md#kernel) must commute with \(A=-iY\) by the intersection result.
Translate \(X\mapsto X+t\) and scale \(X\mapsto rX\) in the free-field commutation identities: \([R,A]\ne0\) kills \(c_{33},\Re c_{13},c_{11}\).
The remaining commutator \([[R,X],A]\ne0\) already at \(X=\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right)\), \(A=i\operatorname{diag}(1,0)\), where \(S=XA-AX\) is invertible.
This kills \(\Im c_{13}\).
Translating the remaining \(ab\) block kills \(c_{23}\), then \(c_{12}=0\).
Every nonzero functional on \(H_{22}=0\) thus has a nonzero actual two-line corner on some pair of disjoint dyadic intervals.
A finite cover of the unit functional sphere suffices because the late convex evaluation may use a finite union of panel pairs.
The [fixed two-line argument](../claims/Yin_C_F0376_v16.md#statement) includes the ordered Wigner moment limit and the full genuine-atom return for this case.

<a id="mixed-axial-diagonal"></a>
## Real diagonals on an imaginary line in the mixed real/imaginary commutator

Take \(Y\) purely imaginary strictly above the diagonal, with its independent centered real diagonal still present, and take \(X\) real.
In the canonical Hermitian gauge both supported raw variables \(a,b\) at old-to-new edges are real.
Let \(T^0\) be the real symmetric baseline obtained by setting just the \(Y\) diagonal to zero.
For a fixed small \(e>0\) let \(J_e,J_e^0\) be the two bounded spectral inverses on \(|T|,|T^0|>e\), extended by zero.
Writing \(P,P^0\) for their omitted projections gives the exact difference
\[
  J_e-J_e^0=J_e(T^0-T)J_e^0+J_e P^0-P J_e^0 .
\]
The two spectral ranks are \(O(eN)\) and the actual top inverse only differs from \(J_e\) on those low directions and at most \(2H\) selected eigenvectors.
Choose \(0<a<1/2\); all original diagonal entries of normalized magnitude above \(N^{-a}\) occupy \(O(N^{(1+2a)/2})=o(N)\) sites simultaneously over the prefixes outside \(O(N^{-(1-2a)/2})\) by the full finite variance.
After removing these rank ranges jointly with the spectral errors, the true quadratic corner differs from the real one by \(O_e(N^{-a})\) in norm, not merely a fixed approximation error.
On the real baseline the one-sided first-color tests span all five real symmetric directions with entry 22 zero, by the real free graph and the shift identities.
The actual late paired combinations can therefore prescribe their exact real part and have an imaginary part of size \(O_e(N^{-a})\).
Real constraints on earlier crossed observations retain both their real and imaginary parts throughout sparsification.

At the initial \(r\)-frame choose all pure \(b\) witnesses to maximize the determinant modulus of their active columns over the product of supported unit balls after the early reserves.
Writing \(B\) for their square active matrix, greedy selection gives \(|\det B|\ge c^r\).
Replacing one column in this maximum shows each row \(w^*\) of \(B^{-1}\) satisfies \(\sup_{\|g\|\le1,g\text{ real}}|w^*V_3^*g|\le1\); the pure mass bound in whichever of the two real components is larger gives \(\|w\|\le C\).
Thus \(\|B^{-1}\|\le C\sqrt r\), and all other observation columns on these normalized witnesses have norm at most a fixed constant.
For the two late matrices at each added site the mixed adjugate \(J_j=\frac12[st]\operatorname{adj}(sH_{j1}+tH_{j2})\) equals \(e_2 e_2^*+O_e(N^{-a})\) after its fixed bilinear normalization.
At empty old bottom the two matched late quadratics on each site use two of its three rows and columns, leaving one active row and one active column, so the full polarized answer is the sum of products of two old linear determinants weighted by one entry of \(J_j\) per site.
The ideal term is \(|\det B|^2\).
For a term with \(k\) exceptional cofactor matrices, replacing the corresponding \(k\) old columns on either side costs at most \((C\sqrt r)^k\) relative to \(|\det B|\) by multiplying by \(B^{-1}\) and applying Hadamard on the replaced coordinate minor.
After summing over sites and their nine possible index pairs the relative perturbation is at most \((1+C_e r N^{-a})^r-1=o(1)\) for \(r=O(\log^2 N)\), also at every fixed precision.
The regular three-pair determinant only needs continuity at a fixed invertible real target.
These estimates preserve the prior signed gap and actual two-copy coefficient comparison for this mixed axial law with arbitrary real diagonals.
The [fixed mixed-axis comparison](../claims/Yin_C_F0376_v17.md#statement) retains this argument.
The [centered two-color commutator theorem](../claims/Yin_C_F0376_v18.md#statement) covers the double imaginary axis with nonzero real diagonal variance by detecting the first genuine diagonal contribution on the old low space.

<a id="general-bulk-frame"></a>
## Hermitian coefficient spaces beyond the positive frame

The [finite-dimensional transitivity argument](../claims/Yin_C_F0385_v1.md#algebra) yields the full symmetric or Hermitian physical Schur image for a positive frame in any channel dimension.
The [nonselfadjoint classification](../claims/Yin_C_F0385_v2.md#joint) treats the two full coefficient factors and the simultaneously equivalent reflected tuple.
At zero coefficient frame, one sufficient replacement on a positive physical Dyson branch is a uniform free gap of \((L-E)^2+\sum_{j\in J}A_j ee^*A_j\) for all eligible unit channels \(e\), plus nonscalar raw Schur observations for each nonzero auxiliary functional.
The bounded fixed-core spectral estimate for this polynomial can be used simultaneously over a long prefix range by summing native-size marginal failures from strong convergence on an independent-size product.
The original unbounded marks satisfy the [low-vector energy inequality](../claims/Yin_C_F0376_v8.md#tail-energy) after the conditional-small endpoint compression, at the bare favorable or surplus schedules as appropriate.

For an explicit zero-frame example put \(L=\left(\begin{smallmatrix}J&X_{:}\\X_{:}^*&t\end{smallmatrix}\right)\) with real invertible symmetric \(k\)-square \(J\), \(k\ge2\), and independent Wigner columns in the physical block sense.
Its scalar physical Schur complement is \(t-\sum_{ij}(J^{-1})_{ij}X_iX_j\).
Every nonzero noise span element has rank two over the reals and there are two nonzero channel vectors annihilating the coefficient frame.
The free root has form \(\operatorname{diag}((J-bI)^{-1},b)\), where \(t=1/b+\sum_i(\mu_i-b)^{-1}\), \(\mu_i\) the eigenvalues of \(J\).
For \(\Im b>0\), taking imaginary parts gives \(\sum_i|b/(\mu_i-b)|^2=1\); each summand is strictly smaller than one, and their complex squares cannot sum to one since every ratio has nonzero imaginary part.
This proves invertibility of the full Dyson derivative in both the paired off-diagonal and scalar directions.
The graph of a free low vector has leaf components approximately \(-J^{-1}X_{:}f_{k+1}\); the joint gap for two scalar-shifted semicirculars supplies the required coefficient observation.
At commuting evaluations, the numerator for the \(ij\) raw entry of a tested functional is \(C_{ij}-C_{i,k+1}y_j-C_{k+1,j}y_i+C_{k+1,k+1}y_i y_j\) over \(t-y^\mathsf T J y\), up to a constant pivot term, where \(y=J^{-1}x\).
The diagonal numerator at \(i=j\) has only one variable and the denominator genuinely uses another; comparing off-diagonal tests as well forces \(C=0\) if the whole list was scalar.
At \(J=I\) the directly tested positive-bulk interval is \(((\sqrt k-1)^2,(\sqrt k+1)^2)\) for the sum of squares.

<a id="rectangular-gram"></a>
## Matrix-valued quadratic Schur complements at an interior energy

Let \(k,\ell\ge2\), let \(J,H\) be fixed invertible real symmetric matrices of sizes \(k,\ell\), and take \(k\ell\) independent original Wigner colors \(V=(X_{i\alpha})\).
Use either all real upper laws or genuinely positive planar covariances for every upper law.
The true real diagonals may have any admissible finite-second-moment laws.
Consider the Hermitian pencil at zero
\[
             T=\begin{pmatrix}J\otimes I&V\\ V^*&H\otimes I\end{pmatrix}.
\]
A prescribed real energy can equivalently be subtracted from the two deterministic diagonal blocks.
Assume the quadratic forms \(J,H\) take at least one common nonzero sign and there are \(s,t\in\mathbb C^+\) satisfying
\[
    s=\operatorname{Tr}(J-tI)^{-1},\qquad
    t=\operatorname{Tr}(H-sI)^{-1}.
\]
Then the [reviewed three bulk tests](../claims/Yin_C_F0385_v3.md#statement) hold.
The pencil and the \(\ell\)-channel Schur complement \(H\otimes I-V^*(J^{-1}\otimes I)V\) have their ordinary free logarithmic limsups under every coupling on the original two-moment inputs.
Their finite and free log determinants differ by the exact constant pivot with their respective normalizations.
The same deterministic favorable dyadic subsequence and the increased-moment probability modes of that theorem apply.
All coefficient noises \(A_{i\alpha}=E_{i,k+\alpha}+E_{k+\alpha,i}\) have a common bipartite form.
Testing both coefficient-frame vectors in the top channel space gives zero; every nonzero real element of their span has even rank at least two.

Put \(P=(J-tI)^{-1}\), \(Q=(H-sI)^{-1}\).
The covariance on a block \((B_{11},B_{12};B_{21},B_{22})\) has entries \((\operatorname{Tr}B_{22} I_k,B_{21}^{\mathsf T};B_{12}^{\mathsf T},\operatorname{Tr}B_{11} I_\ell)\).
Thus \(M=\operatorname{diag}(P,Q)\) is a strictly positive-imaginary root.
Write \(p_i,q_\alpha\) for the eigenvalues of \(P,Q\), and diagonalize \(J,H\) with real orthogonal matrices when computing the linear stability map.
Imaginary parts in the two scalar equations give \((\sum_i|p_i|^2)(\sum_\alpha|q_\alpha|^2)=1\).
Each \(|p_iq_\alpha|<1\), so the paired off-diagonal fixed-point perturbations \(B_{12}=P^2 B_{12}Q^2\) vanish.
The two diagonal trace perturbations can persist only if \((\sum_i p_i^2)(\sum_\alpha q_\alpha^2)=1\).
For a nonscalar \(J\), two distinct \(p_i\)'s have distinct arguments in \((0,\pi)\) since their inverses have equal nonzero imaginary parts and different real parts.
Consequently \(|\sum p_i^2|<\sum|p_i|^2\); a nonscalar \(H\) works on the other factor.
When \(J=jI,\ H=hI\), \(\Im(pq)=j\Im(q)/|j-\ell q|^2\ne0\), so \(k\ell(pq)^2\ne1\).
This gives stability on the whole complex matrix space.

Suppose unit low vectors \(f=(f_i;g_\alpha)\) violate the free test with a convergent sequence of tested directions, of unit limit \(e=(u;v)\).
The boundedness of the channel matrices lets us use this limiting direction in the vanishing errors.
Each \(\bar v_\alpha f_i+\bar u_i g_\alpha\) tends to zero.
If \(u=0\) the top \(f_i\) vanish and the bottom residual together with \(H^{-1}\) forces \(g\to0\).
If \(v=0\) one uses \(J^{-1}\) instead.
Otherwise a nonzero coordinate from each side gives \(f_i=-\bar u_i h+o(1)\), \(g_\alpha=\bar v_\alpha h+o(1)\) with \(\|h\|\to1\), by solving the corresponding two rows of these equations.
The top residual implies \((\sum_\alpha\bar v_\alpha s_{i\alpha}-(J\bar u)_i)h\to0\) for every \(i\).
The first two of these nonconstant scalar linear polynomials are affiliated-invertible by [faithful free-field evaluation](../audits/literature/MSY23/Yin_U001.md#msy23-u001).
They belong to freely independent row algebras even for complex coefficients and shifts.
Their absolute values therefore have kernel-free laws; let \(p_1,p_2\) be their low spectral projections at a sufficiently small fixed positive threshold.
They are free projections with \(\sqrt{\tau(p_1)}+\sqrt{\tau(p_2)}<1\).
Indeed \(\|p_1p_2\|\le\sqrt{\tau(p_1)}+\sqrt{\tau(p_2)}\): in the free-product Hilbert space let \(E_i\) project onto reduced words starting in row algebra \(i\).
For a projection \(p_i\) in that row, \(p_i\) acts on a word not starting in row \(i\) by prepending \(p_i\) with its scalar and centered parts, hence \(\|p_i(1-E_i)\|=\sqrt{\tau(p_i)}\).
Split the product by \(E_1+(1-E_1)\), using \(E_1\le 1-E_2\) and adjoints.
The residual equations imply \(\|(1-p_i)h\|\to0\), contradicting that norm bound.
Compactness gives the uniformly positive free polynomial margin in the tested channel direction.

For the coefficient test choose real \(\xi\in\mathbb R^k,\eta\in\mathbb R^\ell\) with \(\xi^\mathsf T J\xi=\eta^\mathsf T H\eta=c\ne0\) of the common sign.
At the commuting scalar substitution \(x_\lambda=\lambda(J\xi)(H\eta)^\mathsf T/c\), the bottom Schur complement is \(H-\lambda^2 H\eta\eta^\mathsf T H/c\).
It has a single simple inverse pole at \(\lambda=1\) whose residue is a nonzero scalar multiple of \(\eta\eta^\mathsf T\), by the rank-one inverse formula.
The full inverse residue is proportional to \(ww^\mathsf T\) with \(w=(-\xi,\eta)\).
If every \(\operatorname{Tr}(C^\mathsf T A_{i\alpha}G A_{j\beta})\) were constant, all of its simple residues would vanish.
The real vectors \(A_{i\alpha}w=\eta_\alpha e_i-\xi_i e_{k+\alpha}\) span the hyperplane perpendicular to \(n=(\xi,\eta)\): the equations \(\eta_\alpha z_i=\xi_i z_{k+\alpha}\) force \(z\) proportional to \(n\) using one nonzero coordinate from each group.
Consequently \(\Pi_{n^\perp} C\Pi_{n^\perp}=0\) for all these normals, also for complex Hermitian \(C\).
This gives \(\operatorname{rank}C\le2\).
At rank two, \(C(n^\perp)\) is nonzero and belongs to \(\mathbb C n\), so every \(n\) lies in its fixed two-dimensional image.
At rank one write \(C=ab^*\); each \(n\) must lie in the line of \(a\) or of \(b\).
Both alternatives contradict that the admissible real normals span all \(k+\ell\) coordinates.
Indeed independent sign reversal isolates the two blocks, while the directions with a given allowed strict quadratic sign form an open cone spanning their own real block.
Thus the third bulk test holds by the [finite-substitution criterion](../claims/Yin_C_F0385_v3.md#coefficients).

For \(J=I_k,H=aI_\ell\) the scalar root equations reduce to \(p=1/(1-\ell b)\), \(b=1/(a-kp)\), hence
\[
        \ell a b^2+(k-\ell-a)b+1=0.
\]
Every prescribed \(a\in((\sqrt{k}-\sqrt\ell)^2,(\sqrt{k}+\sqrt\ell)^2)\) is positive and has a strictly positive-imaginary root \(b\) and a positive-imaginary \(p\).
The block Gram polynomial \(V^*V\) therefore obeys the ordinary limsup throughout that open spectral interval, pointwise in \(a\), with normalization \(1/(\ell N)\) on its own determinant.
At \(k<\ell\) the finite block matrix \(V^*V\) has nullity at least \((\ell-k)N\) at zero, a separate exact rank fact.
Neither endpoint of the positive bulk interval is settled by this stability calculation.

### Other independent colors in the square bottom block

For \(k>\ell\), set \(J=I_k\) and replace \(H\otimes I\) in the pencil by \(aI+\sum_j B_j\otimes Z_j\), with additional independent original Wigner colors and fixed Hermitian \(\ell\)-square matrices satisfying \(\sum_j B_j^2=\sigma^2 I_\ell\).
Use real symmetric \(B_j\) and all real additional laws in the all-real branch.
When the rectangle colors have genuine upper planes the added colors can have any original complex upper law and the \(B_j\) can be complex Hermitian.
Take \(a>0\).
The three bulk tests hold whenever
\[
  p=(1-\ell b)^{-1},\qquad a=b^{-1}+kp+\sigma^2 b,\qquad \Im b>0.
\]
At every intensity \(\sigma\ge0\), there is an explicit such strictly positive \(a\).
Indeed the unique \(y>0\) satisfying \(\sigma^2y^2+k\ell y^2/(1+\ell^2 y^2)=1\) exists by strict increase, since \(k>\ell\) also at \(\sigma=0\).
Take \(b=iy\) and \(a=k/(1+\ell^2y^2)\).
Stability gives an open interval of admissible energies around it.

The full Dyson root is \(\operatorname{diag}(pI_k,bI_\ell)\) and its imaginary part gives \(k\ell|pb|^2+\sigma^2|b|^2=1\).
The map \(\Phi(Z)=\sum B_j Z B_j\) preserves the scalar and traceless spaces and has operator norm at most \(\sigma^2\), by the row-column \(C^*\) estimate.
The off-diagonal paired derivative has \(|pb|<1\); the bottom traceless derivative \(b^2\Phi\) is strictly contractive.
The scalar diagonal fixed-point multiplier is \(k\ell(pb)^2+\sigma^2 b^2\), which cannot equal one since \(\Im(pb)>0\) and the sum of the corresponding squared moduli with their weights is one.
In the free covariance test only the case \(u=0\) had used lower-block invertibility.
Now \(f_i\to0\) forces \(\|Vg\|\to0\) by the top equation.
In the full Fock representation \(s_{i\alpha}=\lambda_{i\alpha}+\lambda_{i\alpha}^*\) with orthogonal creation ranges.
The stacked creation part on \(g=(g_\alpha)\) has squared norm \(k\|g\|^2\), while the squared norm of the stacked annihilation part is at most \(\ell\sum_{i,\alpha}\|\lambda_{i\alpha}^* g_\alpha\|^2\le\ell\|g\|^2\).
Hence \(\|Vg\|\ge(\sqrt k-\sqrt\ell)\|g\|\).
When \(u,v\ne0\) only the unchanged top equation and two independent rows were used, and for \(v=0\) the top pivot is still the identity.
In the finite raw tests set all additional variables equal to zero; the previous rank-one poles of the true rectangle still force every functional to vanish.
This gives a matrix-valued lower polynomial with arbitrary allowed independent Hermitian lower noise of this covariance, including intensities outside a small-perturbation regime.

### A connected set of planar colors in the pure Gram matrix

In the pure pencil \(J=I_k,H=aI_\ell\), keep a connected spanning bipartite graph of original rectangle positions with genuine planar upper covariance.
All the other rectangle positions can have any admissible complex two-moment upper law.
The ordinary comparison on the same entire positive bulk interval follows by using just these graph edges for the two active tests.
In particular \(k+\ell-1\) planar colors on a tree suffice and all remaining matrix blocks still consist of their genuine original entries.

For the free low-vector test first exclude a vanishing single top component \(f_i\) of an approximate unit null vector of \(T\), at every \(a>0\).
Let \(r\) be row \(i\) of the free rectangle and \(V'\) the remaining rectangle.
The equations give \(rg=o(1)\), \(f_{\ne i}=-V'g+o(1)\), and \((V'^*V'-aI)g=o(1)\).
Here \(\|g\|\) is bounded below.
The row algebra and the remaining-rectangle algebra are freely independent.
Define \(Q=\mathbf1_{[0,t]}(r^*r)\) and \(P=\mathbf1_{[0,t]}(|V'^*V'-aI|)\) in their respective \(\ell\)-square matrix amplifications.
Take \(t>0\) sufficiently small.
The first expected matrix trace is strictly below one since \(r^*r\ne0\).
The second tends to zero as \(t\downarrow0\) because the free polynomial matrix \(V'^*V'-aI\) is affiliated-invertible: its zero-input evaluation is \(-aI\), so its inner rank is full.
Each projection has a scalar conditional expectation onto the constant \(\ell\)-square matrix algebra.
Indeed free row-color sign changes and permutations of columns implement simultaneous orthogonal conjugations of each Gram matrix, forcing its matrix of entrywise traces to be scalar.
The amplified row algebras are free over the constant matrices by expanding matrix entries.
A centered scalar polynomial of one projection is a multiple of that centered projection and has zero conditional expectation onto the constant matrix algebra.
Thus \(P,Q\) are freely independent projections under normalized scalar trace.
Choosing \(t\) smaller gives \(\sqrt{\tau_\ell(P)}+\sqrt{\tau_\ell(Q)}<1\).
The original component equations place \(g/\|g\|\) asymptotically in both projections, contradicting the preceding free-projection norm estimate.
If a single bottom component vanishes, use \(a\ne0\) to eliminate the remaining bottom coordinates instead and obtain the same two tests at \(a\) for the Gram matrix of the remaining columns and the independent omitted column, now on the \(k\)-dimensional top side.

If the tested auxiliary direction has both zero and nonzero coordinates, the connected active graph has an edge crossing that partition.
On such an edge the relation \(\bar v_\alpha f_i+\bar u_i g_\alpha=o(1)\) forces the physical vector at its zero endpoint to vanish.
This is excluded by the single-component result.
If every coordinate is nonzero, propagation along the connected active graph gives \(f_i=-\bar u_i h+o(1),\ g_\alpha=\bar v_\alpha h+o(1)\) on all sites, and the two independent row tests above give the contradiction.
Compactness completes the uniform free inequality.
For the raw inverse tests take the previously used real \(\xi,\eta\) with all their entries nonzero.
The ratios in the null equations for \(A_{i\alpha}w\) now propagate along the same connected graph, so the active vectors still span the whole hyperplane perpendicular to \((\xi,\eta)\).
These generic normals retain full span by continuity.
The derivative and positive root use all original rectangle colors, whose free semicircular variances remain one as required.

### Real symmetric finite pencils formed by two different axial upper supports

There is a second support choice for a rectangular Gram matrix that need not have a planar upper color.
Give each top and bottom channel a label \(0\) or \(1\), and use a real upper law on an edge whose labels agree, or a purely imaginary upper law on an edge whose labels differ.
The latter colors have identically zero real diagonals; all real upper colors keep their arbitrary admissible real diagonals.
This includes the complete imaginary rectangle with zero diagonals.
Equivalently an assignment of real and imaginary upper types admits these labels precisely when the number of imaginary types on every graph cycle is even, by parity propagation from one fixed vertex.

For \(J=I_k,H=aI_\ell\) let \(U\) multiply the channels with label \(1\) by \(i\) and fix those with label \(0\).
The full actual \(U^*T_NU\) is real symmetric at all sites.
Indeed for color \(j\) with raw upper phase \(\gamma_j=1\) or \(i\), its genuine old-to-new block is \(B_j r_j\), \(B_j=\gamma_j U^*A_jU\) real, where \(r_j\) is the original centered real scalar of unit variance without the ambient normalization.
The block returning on that edge is \(r_j B_j^\mathsf T\), and pure imaginary colors have no diagonal term.
The matrix \(B_j\) can be skew-symmetric, so this application requires verifying the actual rectangular exposures in the [positive-bulk proof](../claims/Yin_C_F0385_v3.md#return).
Its original finite-variance local and truncation estimates are applied to the unchanged original \(A_j,W_j\), whose upper phases are allowed in the [physical compressed bound](../claims/Yin_C_F0374_v4.md#statement).
Conjugation by the fixed \(U\) carries all their spectral projections, original diagonal blocks, inverse square-mass bounds and ranks to the real representation.
The bounded-core inequality uses \(\sum_j B_j e e^\mathsf T B_j^\mathsf T=U^*(\sum_j A_j (Ue)(Ue)^* A_j)U\) for every new real direction \(e\).
Thus the already established free inequality for complex directions supplies the low-space estimate and the real random row has the required covariance from its independent original real coordinates.
Both sides of the physical matrix border use that sample and its transpose.

The regularized old resolvent is \(G'=U^*GU\) and its true full or top inverse is real symmetric on the finite matrices.
For a real symmetric channel functional \(C\), the actual distinct-panel raw kernel is
\[
 \operatorname{Tr}\big(C^\mathsf T B_j^\mathsf T G' B_k\big)
  =\bar\gamma_j\gamma_k\operatorname{Tr}\big((U C^\mathsf T U^*)\, A_j G A_k\big).
\]
Its finite physical entries are real even when the displayed fixed phase factor is imaginary.
The test matrix \((U C^\mathsf T U^*)^\mathsf T\) is Hermitian and nonzero for \(C\ne0\).
The previously proved commuting rank-one residues for the rectangle separate all such tests.
Since each eligible true finite kernel is real, its singular norm on a pair of distinct old panels is attained by real probes, without assuming independent real and imaginary components.
The actual symmetrized matched output is \((Z(c)^\mathsf T G'Z(d)+Z(d)^\mathsf T G' Z(c))/2\), with \(Z(c)_i=\sum_j B_j c_{j,i}\) for the exposed real coordinates.
Thus the [physical Schur comparison](../claims/Yin_C_F0385_v3.md#coefficients) gives the full real symmetric target ball in the gauged coordinates.
Its identity and real codimension-one projection, original linear old-to-new probes, raw two-copy boxes, chronological conditioning and all true norm budgets are then those of the real terminal.
This proves the same bare-moment limsup and the separate surplus-moment modes on this axial family throughout the positive bulk interval.
This argument uses the genuine zero diagonals on imaginary colors; arbitrary real diagonals there break the exact finite real symmetry of \(U^*T_NU\).

<a id="ehr25-fullness"></a>
## The covariance hypothesis in the correlated cusp local law

Theorem 2.8 of Erdős, Henheik and Riabov, *Cusp Universality for Correlated Random Matrices*, assumes their fullness condition, Assumption 2.4, equation (2.9).
For a real symmetric random matrix \(H\) of dimension \(n\), that hypothesis requires a fixed \(c>0\) such that
\[
 n\,\mathbb E\big|\operatorname{Tr}((H-\mathbb EH)T)\big|^2
 \ge c\,\operatorname{Tr}(T^2)
\]
for every deterministic real symmetric \(T\), with the ordinary matrix trace on both sides.
The numbering and hypothesis agree in the [published article](https://link.springer.com/article/10.1007/s00220-025-05417-z) and the [authors' arXiv v2](https://arxiv.org/html/2410.06813v2#S2.A4).

For either [critical pencil](../claims/Yin_C_F0356_v4.md#statement) take \(n=2N\) and \(T=(E_{12}+E_{21})\otimes I_N\) with two-dimensional channel matrix units.
In the channel decomposition \(H-\mathbb EH\) is block diagonal, so \((H-\mathbb EH)T\) has zero diagonal blocks and its trace vanishes for every realization.
On the other hand \(T^2=I_{2N}\), so \(\operatorname{Tr}(T^2)=2N\).
The optimal local law in Theorem 2.8 therefore cannot be applied directly to these pencils.
The [bounded-block estimate for these two shifts](../claims/Yin_C_F0356_v4.md#weak-law) uses the isolated zero-height Dyson solution and the original independent physical rows.
