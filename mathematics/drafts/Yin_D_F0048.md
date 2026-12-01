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

The [ordinary rectangular Gram theorem](../claims/Yin_C_F0385_v6.md#statement) retains the full-matrix Dyson calculation, rank-one residue and independent-free-row low projection.
It includes the connected-tree comparison for arbitrary remaining upper laws, its single-nonstandard-color extension, extra independent lower-block noise and the real representation for labelled axial colors.

<a id="tall-converse"></a>
## Sharpness of the uniform lower bound over independent tall shifts

Let \(Z_N=\sum_j A_j\otimes W_{j,N}\) have the fixed \(k\)-by-\(\ell\) coefficients and arbitrary original two-moment upper and diagonal laws of the [tall physical theorem](../claims/Yin_C_F0385_v8.md#statement), \(k>\ell\).
That theorem gives a constant least value uniformly over all independent shifts, even after removing a small fixed fraction of output sites, if \(\dim\operatorname{span}_{\mathbb C}\{A_j u\}\ge\ell+1\) for all \(u\ne0\).
The same dimensional condition is necessary for uniformity over the shifts, even before deleting a single output.
Suppose it fails at a unit vector \(u\) and put \(H=\operatorname{span}\{A_j u\}\) of dimension \(r\le\ell\).
Choose \(H_0\subset H\) of dimension \(r'=\min(r,\ell-1)\) and a partial isometry \(K:\mathbb C^\ell\to\mathbb C^k\) with initial space in \(u^\perp\) and final space \(H_0\).
For \(r'=0\) take \(K=0\).
Use the deterministic shift \(F_N=N^6 K\otimes I_N\).
For every unit physical vector \(f\) let
\[
  w=-N^{-6}(K^*\otimes I_N)Z_N(u\otimes f),\qquad v=u\otimes f+w.
\]
Then \(\|v\|\ge1\) since \(w\in u^\perp\otimes\mathbb C^N\), and \(\|w\|\le N^{-6}\|Z_N\|\).
The original vector \(Z_N(u\otimes f)\) lies in \(H\otimes\mathbb C^N\).
The additional drift cancels its \(H_0\)-component exactly, leaving the component in \(H\ominus H_0\) and \(Z_Nw\).
Since \(\mathbb E\|Z_N\|_{\rm HS}^2\le C N\), the probabilities of \(\|Z_N\|>N^2\) are summable over all sizes.
Thus \(\|Z_Nw\|\le N^{-2}\) eventually almost surely under every coupling.
If \(r\le\ell-1\) there is no remaining output component.
This already gives \(s_{\min}(F_N+Z_N)\to0\) almost surely for every original input law and size coupling.

If \(r=\ell\), write \(v_1\) for a unit vector spanning \(H\ominus H_0\).
The sole remaining component is \(v_1\otimes L_N f\) with \(L_N=\sum_j b_j W_{j,N}\), \(b_j=v_1^*A_j u\), not all zero.
The limiting spectral law of \(L_N^*L_N\) is the scale-\(\sum_j|b_j|^2\) free Poisson law of rate one.
In fact the Wick expansion of \((L^*L)^p\) uses noncrossing pairings of an alternating word.
Every pair has endpoints of opposite parity, because the number of intermediate letters must be even.
Its contraction equals \(\sum_j|b_j|^2\).
The resulting moments are \({\rm Cat}_p(\sum_j|b_j|^2)^p\), giving the asserted compactly supported law, whose density is positive arbitrarily close to zero.
The [original weak Gram comparison](../claims/Yin_C_F0186_v4.md#statement) therefore gives \(s_{\min}(L_N)\to0\) almost surely under each coupling.
Choosing \(f\) as a least right singular vector completes the same failure for \(F_N+Z_N\).
The construction proves sharpness of the uniform-drift theorem; the drift \(N^6K\) generally varies with the size, whereas the F0013 determinant contract fixes its coefficients.

There is also a fixed independent output-projection extension to the positive direction of the tall theorem.
Besides all deletions of at most \(\delta_0N\) whole physical sites, allow one complex subspace \(E_N\) of output dimension at most \(\delta_1N\), specified independently of the Wigner input along with the shift.
To bound the distance of the retained output to the restriction of \(E_N\), add the restriction of \(E_N\) to \(I'\) to the output spaces removed in the [physical projection](../claims/Yin_C_F0385_v8.md#projection).
Its extra codimension is at most \(\delta_1N\) and the original conditional cross rectangle remains independent.
Choose \(\delta_1,\delta_0,M^{-1}\) small enough to retain a positive linear number of singular directions.
For a fixed full vector \(f\), the projected norm of the \(I'\)-component tests a contraction of the retained output minus any vector in that restricted subspace.
Thus the exponential conditional failure estimate and the independent-shift uniformity hold in this stronger distance estimate, including all the allowed physical deletions simultaneously.
One can also take a subexponential-sized family of such independently specified subspaces by a union bound.
An arbitrary output line chosen from the realized image could remove one particular output and cannot have this quantifier.

<a id="triangular-gram"></a>
## Lower logarithmic tails for upper triangular rectangular factors

Let \(V_N=(V_{ij,N})_{1\le i,j\le d}\) be block upper triangular with fixed channel dimensions, the \(i\)-th diagonal block \(k_iN\)-by-\(\ell_iN\), \(k_i\ge\ell_i\).
Take the blocks to be fixed matrix polynomials of one original two-moment Wigner tuple, allowing every block to use the same raw coordinates.
For an affine square Schur pencil use affine blocks in \(V_N\).
Suppose the diagonal blocks have full column rank with probability tending to one and their lower logarithms are uniformly integrable in probability, and separately assume the corresponding eventual full rank and lower-log integrability almost surely along one common size sequence when that mode is wanted.
By lower-log integrability on a deterministic sequence we mean
\[
  \lim_{T\to\infty}\limsup_N
       \frac1N\sum_j \big(\log^+(1/s_j(V_{ii,N}))-T\big)_+=0 .
\]
In probability use the vanishing upper limit of the probabilities that this quantity exceeds each positive tolerance as \(T\to\infty\), ignoring the vanishing rank-failure events.
Each block free evaluation is injective with finite free negative logarithm.
This diagonal input holds in the modes of any adopted finite ordinary log comparison with finite free log, a matching weak singular-law comparison and the original positive-log bounds.
Indeed fixed clipping gives the lower-log excess as the difference between the clipped and ordinary traces, up to an arbitrarily small positive-log tail.
For the [tall physical theorem](../claims/Yin_C_F0385_v8.md#statement) the uniform eventual diagonal least floor suffices on the full sequence under every coupling.
Square diagonal blocks may instead have zero in their free spectrum and the known weaker probability or whole-dyadic comparison.
An arbitrary separate favorable subsequence in each block is insufficient without common sizes.

On the simultaneous finite full-rank event write \(L_0=\operatorname{diag}(V_{ii,N}^\dagger)\), with dagger the rectangular Moore--Penrose left inverse, and \(Z=V_N-\operatorname{diag}(V_{ii,N})\).
The square matrix \(L_0 V_N=I+L_0 Z\) is unit upper triangular in channel blocks, and \((L_0 Z)^d=0\).
Thus \(L=\sum_{p=0}^{d-1}(-L_0 Z)^p L_0\) is a true physical left inverse.
Moreover \(V_N^\dagger=L P_{\operatorname{ran}V_N}\).
The positive log tails of \(L_0\) are the assumed lower log tails of the separate diagonal blocks.
Every \(V_{ij,N}\) has the original polynomial positive-log tail, by the [finite-variance controls](../claims/Yin_C_F0186_v4.md#positive-tail) for its finitely many block entries.
Uniform integrability of positive log tails passes to any finite sum or product of compatible matrices in the indicated mode.
For example \(n_{>e^t}(AB)\le n_{>e^{t/2}}(A)+n_{>e^{t/2}}(B)\) by subtracting the two high singular ranges and bounding the remaining norm.
For sums use \(e^t/2\) in each of the two evaluations.
Integrating these count inequalities against \(dt/N\) above a large threshold proves the closure assertion with fixed channel dimensions.
This controls the positive log tail of \(L\) and therefore every lower log tail of \(V_N\), by restricting its left inverse to the true range.
Exactly the same argument applies in the free affiliated algebra with the support projections and tracial singular-number inequalities.
Alternatively the uniform finite lower-log estimate and the weak Gram convergence show the free lower logarithm is integrable.
Injectivity also follows from the individual free affiliated left inverses and the finite triangular formula.

Let \(J\) be a fixed square invertible top pivot in the summed row channel dimension with \(\operatorname{Re}(e^{i\theta}J^{-1})\ge\gamma I>0\).
Use \(S_N=B_N-V_N^*J^{-1}V_N\), where \(\operatorname{Re}(e^{i\theta}B_N)\le0\) and the same holds freely, for example any constant of that sign plus \(i e^{-i\theta}\) times a selfadjoint matrix polynomial in the same colors.
For any ascending input index \(j\), test on the span of the right singular vectors of \(V_N\) corresponding to values at least \(s_j^\uparrow(V_N)\).
On this subspace the real part of \(-e^{i\theta}S_N\) has floor \(\gamma s_j^\uparrow(V_N)^2\); Cauchy--Schwarz and min-max give the same floor for \(s_j^\uparrow(S_N)\).
Its lower-log tails are consequently uniformly integrable in the established common mode, without bounding the full least singular value away from zero.
Fixed clipping, weak singular-law comparison and the pathwise positive-log bounds now give ordinary logarithmic convergence of \(S_N\), and exact constant-pivot Schur elimination gives it for the square block matrix with rows \((J,V_N),(V_N^*,B_N)\).
The proof covers each stated common mode separately, including full-sequence almost-sure convergence when all diagonal inputs supply it.
For a common almost-sure witnessing subsequence the original fixed-point upper bound also gives the full almost-sure limsup.
This retains the possible free-spectrum zero at a singular diagonal and does not infer a uniform true least floor from an ordinary logarithm.

<a id="subspace-expansion"></a>
## Constant least value for bounded shifts under strict dimension expansion

For the tall original Wigner pencil \(V_N=F_N+\sum_c A_c\otimes W_{c,N}\) with \(A_c\in M_{k,\ell}(\mathbb C)\), \(k>\ell\), consider
\[
        \dim\sum_c A_c U>\dim U
                 \qquad(0\ne U\subset\mathbb C^\ell
                               \text{ a complex linear subspace}).     \tag{1}
\]
If (1) holds, the [exponential simultaneous least-value estimate](../claims/Yin_C_F0385_v8.md#statement), including all true complex input directions and all deletions of a fixed small fraction of physical output sites, holds uniformly over independent shifts of any prescribed fixed norm bound.
Indeed the proof below only requires a fixed bound on the singular values of the shift outside at most a sufficiently small fixed multiple of \(N\) exceptional directions.
It uses only the original two moments, even for an upper law on a single real, imaginary or oblique axis.
The positive Gram and accretive square Schur ordinary conclusions of that theorem then hold through all sizes under arbitrary coupling, with constants allowed to depend on the drift bound.
Conversely failure of (1) forces the least singular value of the homogeneous pencil to tend to zero almost surely under every coupling.
This is the sharp coefficient condition for the constant floor uniformly over bounded shifts and in particular for the homogeneous rectangular pencil.
For shifts without any norm or singular-tail restriction the stronger [one-vector criterion](#tall-converse) is necessary.

For every \(1\le r\le\ell\) let \(P_U\) be the orthogonal projection onto an \(r\)-plane \(U\).
By compactness of the complex Grassmannian and (1), the \((r+1)\)-st largest eigenvalue of \(\sum A_cP_UA_c^*\) has a common lower bound \(\kappa>0\), across all \(r,U\).
For a global unit input \(f=(f_i)_{i\le N}\), \(f_i\in\mathbb C^\ell\), put \(Q(f)=\sum f_i f_i^*\) and order its eigenvalues \(\lambda_1\ge\cdots\ge\lambda_\ell\).
Use thresholds \(\eta_1=1/\ell,\eta_2,\ldots,\eta_\ell>0\) chosen successively below, and take the first index \(r\) for which \(\lambda_{r+1}<\eta_{r+1}\) or \(r=\ell\).
Then \(\lambda_r\ge\eta_r\).
For its leading \(r\)-plane \(U\),
\(\|(I-P_U)\otimes I_N\,f\|^2\le\ell\eta_{r+1}\) when \(r<\ell\), and the difference is zero for \(r=\ell\).

For each \(r\) first partition the physical sites into \(M=M_r\) almost equal deterministic cells, a large fixed number chosen after \(\eta_r\).
The average of their matrices \(Q_{J_b}=\sum_{i\in J_b} f_i f_i^*\) equals \(Q(f)/M\).
In the real space of Hermitian \(\ell\)-square matrices a convex combination of at most \(\ell^2+1\) cell matrices gives this average, by Caratheodory's theorem.
Take \(J\) to be the union of those cells: as its coefficients were in \([0,1]\), \(Q_J\ge Q(f)/M\ge(\eta_r/M)P_U\).
The proof tests all the finitely many candidate unions before any vector is selected.
Every \(|J|\) is at most \((\ell^2+1)(N/M+1)\); \(I=J^c\).
Use a fixed sufficiently fine net of \(r\)-planes \(U'\) in the Grassmannian, at a tolerance chosen below.

In the \(k|I|\)-by-\(\ell|I|\) old rectangle \(V_N[I,I]\), the number of singular values above a sufficiently large fixed \(K'\) is at most a small fixed \(\alpha N\), except with \(C e^{-c_\alpha N}\) conditional probability for each independent shift of prescribed bounded norm.
For the centered random part alone its expected count above \(K'/2\) is at most \(CN/(K')^2\) from its expected squared Hilbert--Schmidt norm.
Changing a whole independent upper-row group on \(I\) costs bounded rank, giving exponential concentration at this fixed fraction.
Add the shift by the singular-count sum bound, requiring only that its own count above \(K'/2\) be at most \(\alpha N/2\).
A deterministic uniform bound on the shift is a special case.
The same reasoning applies to each of the finitely many possible unions \(J\); the counted large left spaces \(E_{\rm hi}\) are measurable before the true \(I\)-by-\(J\) cross variables.

For any predetermined set \(S\subset I\) of at most \(\delta N\) physical deletions write \(I'=I\setminus S\).
In the \(I'\) outputs project away the following three subspaces to get \(P\):
the image of \(V_N[I',I]\) on \(U'\otimes\mathbb C^{|I|}\), the image of \(F_N[I',J]\), and the restriction to \(I'\) of \(E_{\rm hi}\).
They cost at most \(r|I|+\ell|J|+\alpha N\) dimensions.
On the old count event, \(\|P V_N[I',I]\|\le K'\): the above-\(K'\) left singular components vanish on projection after restricting their outputs, and the remaining matrix still has norm at most \(K'\).
Thus \(P V_N[I',I] f_I\) has norm at most \(K'(\sqrt{\ell\eta_{r+1}}+\|P_U-P_{U'}\|)\), omitting the square root at \(r=\ell\).
This control costs no unconditioned global norm bound on the Wigner arrays.

For a fixed grid vector \(g=(g_i)_{i\in J}\) on the full \(\ell|J|\)-dimensional complex block, consider the condition
\[
 \lambda_{r+1}^{\downarrow}\Big(\sum_c A_c Q(g) A_c^*\Big)
                                      \ \ge\ \kappa\eta_r/(2M).
\]
The unnormalized complex raw map to one retained site has exactly this matrix as its product with its adjoint.
Across the retained sites the cross array consists of genuinely independent physical edges as in the [true cross projection](../claims/Yin_C_F0385_v8.md#projection).
Even after applying \(P\), there remain at least
\[
     (r+1)|I'|-r|I|-\ell|J|-\alpha N
                \ge |I|-(r+1)\delta N-\ell|J|-\alpha N
\]
singular values of size \(\sqrt{\kappa\eta_r/(2M)}\).
Take \(\alpha,\delta, M^{-1}\) small enough to leave at least \(N/2\) of them.
The [original supported-coordinate estimate](../claims/Yin_C_F0367_v7.md#support) gives a conditional \(C e^{-cN}\) small-ball bound at normalized width \(a_r=c_*\sqrt{\kappa\eta_r/M}\), uniformly over these grid vectors, shifts and fixed upper phases.
The exponent \(c\) is independent of \(M,\eta_r\); the singular-value margin enters the width.
The projection uses only \(F_N\) and old \(I\)-by-\(I\) data for each predetermined choice.
The complement of the old count event is already paid.

Choose \(\delta\) so small that all \(|S|\le\delta N\) cost entropy at most \(cN/8\).
As in the [weighted row deletion and centered rounding](../claims/Yin_C_F0385_v8.md#rounding), the actual high-energy cross rows occupy at most \(\delta N/2\) sites except with an exponentially small probability; remove them together with any allowed additional \(\delta N/2\) output sites.
Then \(\|P(V_N-F_N)[I',J]\|_{\rm HS}^2\le K|J|\) for a fixed \(K\) independent of \(r,M,\eta_r\).
Grid the entire ball of radius \(2\) on the complex block at coordinate step \(\epsilon/\sqrt{2\ell|J|}\).
Any \(f_J\) has a grid neighbor within \(\epsilon\) in Euclidean norm and with tested image error at most \(\epsilon\sqrt{K/\ell}\), by the unbiased independent coordinate rounding of the old theorem.
For \(\|g-f_J\|\le\epsilon\) the covariance difference has norm at most \(C_A\epsilon\), by the elementary Gram difference bound for matrices of Hilbert--Schmidt norm at most two.
The Caratheodory choice then guarantees the required \((r+1)\)-st eigenvalue for each such neighbor if \(C_A\epsilon\le\kappa\eta_r/(2M)\).
Also impose \(\epsilon\sqrt{K/\ell}<a_r/4\).
One can choose \(\epsilon=c'\eta_r/M\) with fixed \(c'>0\) sufficiently small independently of \(M,r\).
The grid entropy is \(O_{\ell,k,A}(N\log(CM/\eta_r)/M)\), since \(|J|\le(\ell^2+1)(N/M+1)\).
Therefore for the given \(\eta_r\) take fixed \(M_r\) large so that it costs at most \(cN/8\) for all sufficiently large \(N\).
The finite Grassmannian nets and the finitely many cell choices do not affect that exponential budget.
The simultaneous fixed-grid lower bound now gives \(\|P(V_N-F_N)[I',J] f_J\|\ge3a_r/4\).

Finally choose the Grassmannian tolerance and the next positive threshold \(\eta_{r+1}\) after \(M_r,a_r\), so that
\(K'(\sqrt{\ell\eta_{r+1}}+\|P_U-P_{U'}\|)<a_r/4\).
Do this successively for the finite list \(1\le r\le\ell\), using \(U'=\mathbb C^\ell\) at the last index.
For any chosen full vector the mesh estimates relate its actual \(I\)-part to the already frozen projection, whereas the \(J\)-part above uses all its original channel components without truncation in \(U\).
Since \(P F_N[I',J]=0\), we have \(\|(V_N f)_{I'}\|\ge a_r/2\).
Thus the full lower floor is the positive fixed minimum over these \(r\)'s.
All removal choices were simultaneous and all singular tests included the original physical conjugation, so the resulting exceptional bound is \(C e^{-c' N}\) under every actual support pattern and all stated shifts.

For the converse let \(U\) have dimension \(r>0\) and let \(W=\sum A_c U\) have dimension at most \(r\).
With zero drift, if \(\dim W<r\) the restriction on \(U\otimes\mathbb C^N\) has a deterministic kernel in every size.
If \(\dim W=r\), identify \(U,W\) by isometries with \(\mathbb C^r\) and let \(Z=\sum D_c s_c\) be the resulting homogeneous square free restriction.
It cannot be bounded below.
Indeed if it were, then by finiteness it would be invertible, giving a gap at zero for its Hermitization \(L=(0,Z;Z^*,0)\).
Simultaneous negation of the free semicirculars sends \(L^{-1}\) to \(-L^{-1}\), so \(({\rm id}\otimes\tau)(L^{-1})=0\).
The positive-height matrix Cauchy transform \(M(z)=({\rm id}\otimes\tau)(z-L)^{-1}\) satisfies \((zI-\sum C_c M(z) C_c)M(z)=I\), with \(C_c=(0,D_c;D_c^*,0)\), by the [semicircular Dyson identity](../claims/Yin_C_F0119_v1.md#resolvent-existence-and-pointwise-uniqueness).
Continuity to \(z=0\) across the supposed gap makes its left side zero.
Thus the free singular spectrum touches zero and every neighborhood of zero has positive spectral mass by faithfulness.
The genuine weak Hermitized law gives \(s_{\min}(V_N|_{U\otimes\mathbb C^N})\to0\) almost surely for zero drift at every original size coupling.

For a two-color example identify the \(\ell\)-dimensional domain with polynomials of degree \(<\ell\).
Take \(A_1p=p,\ A_2p=zp\) into polynomials of degree \(\le\ell\).
For every nonzero \(U\), multiplying a polynomial of largest degree in it by \(z\) gives \(zU\not\subset U\), hence \(\dim(U+zU)\ge\dim U+1\).
Every single nonzero vector has only two image directions, so for \(\ell\ge2\) the previous shift-uniform condition \(\dim\sum A_i u>\ell\) fails.
The true block matrix with one Wigner color on the principal diagonal and the other on its first lower diagonal nevertheless has the simultaneous constant least floor for every bounded independent drift and all original upper-law phases.

<a id="drift-expansion"></a>
## Separate use of a sitewise drift in the expansion test

In the [mixed-domain least-value comparison](../claims/Yin_C_F0385_v10.md#statement), use a fixed sitewise affine drift \(D\otimes I_N\) rather than an arbitrary independent shift.
For the output choose only physical site erasures, with no arbitrary geometric subspace \(G_N\).
There is a stronger sufficient criterion involving both \(D\) and the true noise coefficients separately:
\[
    \dim(DU+\textstyle\sum_j A_j U)>\dim U\quad(0\ne U\subset E),\qquad
                  \bigcap_j\ker A_j=\{0\}\text{ on the exceptional-site space}.
\]
It gives a constant simultaneous least floor for the same mixed-domain vectors, all sets of at most \(\delta N\) exceptional input sites and all \(\delta N\) output erasures, outside probabilities summable in \(N\).
As before \(d=\dim E<k\), and a uniform family of \(E\)'s uses a common positive lower bound \(\kappa\) on the \((r+1)\)-st eigenvalue of \(DP_U D^*+\Phi(P_U)\) for all its \(r\)-planes, \(\Phi(Q)=\sum A_j Q A_j^*\).
This sufficient condition need not be necessary for a particular nonzero fixed drift, which could already give a gap on a balanced subspace.
The genuinely random part continues to use only the original two-moment Hermitian colors; the deterministic drift is never counted as a raw covariance.

Fix \(0<\varepsilon<1/10\), to be chosen small once below.
By the [original simultaneous row regularization](../claims/Yin_C_F0385_v9.md#argument) choose \(R_{\rm reg}\) with at most \(\varepsilon N\) physical sites such that all row restrictions of \(W_j\) to \(R_{\rm reg}^c\) have operator norm at most \(C_g/\varepsilon\) outside summable probabilities.
This polynomial dependence follows from that proof: allocate fractions \(c\varepsilon/(g(l+1)^2)\) to the dyadic levels, and sum \(C\varepsilon_l^{-1/2}\log(1/\varepsilon_l)2^{-l/2}\); the final small leaves have norm at most one with room in the deletion budget.
Only the existence and this norm of the actual retained rows will be used.
For actual input exceptions \(S\) and proposed output erasures \(R\), each of size at most \(\varepsilon N\), set \(S_*=S\cup R\cup R_{\rm reg}\).
Define \(Q_b=\sum_{i\notin S_*} f_i f_i^*\) on \(E\) and \(Q=\sum_i f_i f_i^*\) for a unit input.
The drift is tested only on physical sites outside \(S_*\); hence it cannot be hidden on any row already removed from that test.

Use the same zero-rank branch as in the [mixed-domain rank tiers](../claims/Yin_C_F0385_v10.md#tiers).
When \(\lambda_1(Q_b)<\eta_1\) for the small fixed first threshold there, \(J=S_*\) carries almost all the mass and the genuine common-kernel condition gives one uniformly positive noise covariance direction.
The remaining input mass costs at most \(K'\sqrt{d\eta_1}\) after removing the old high left modes of \(V_N[I,I]\); \(K'\) can be fixed independently of \(\varepsilon\).
The old fixed-vector estimates use a union over all possible \(S_*\), so the random choice of \(R_{\rm reg}\) does not enter the cross conditioning.

For \(r\ge1\) use the leading \(r\)-plane \(U\) of \(Q_b\) with \(\lambda_r(Q_b)\ge\eta_r\) and \(\lambda_{r+1}(Q_b)<\eta_{r+1}\) when \(r<d\).
Set \(\theta_r=b_* \eta_r\varepsilon^2\) with a small fixed \(b_*>0\) depending on \(\kappa,k,g\) and the original row norm constant.
If \(\lambda_{r+1}(\Phi(Q))\ge\theta_r\), the \(r+1\) true random directions suffice.
Indeed adjoin all of \(S_*\) to the union of at most \(p^2+1\) cells capturing \(Q_b/M\) by convexity, so that \(Q_J\ge Q_b/M+(Q-Q_b)\ge Q/M\).
Use the old-to-cross projection, retained-row energy bound, full-channel rounding and real supported-coordinate tests from [the expanding noise proof](../claims/Yin_C_F0385_v10.md#cross) on \(J\).
The input covariance is at least \(\theta_r/M\) on \(r+1\) directions and the projected old codimension uses only \(r|I|+p|J|+N/16\) including the old high modes.
The normal \(I\)-part outside the old tested \(r\)-plane costs \(K'\sqrt{d\eta_{r+1}}\) plus its finite Grassmannian-net error as before.
No property of \(D\) other than being a fixed bounded map enters this random branch.

Otherwise take the leading output \(r\)-plane \(W\) of \(\Phi(Q)\), and let \(P=P_{W^\perp}\).
We have
\[
  \sum_{j,i}\|P A_j f_i\|^2=\operatorname{Tr}(P\Phi(Q))\le k\theta_r.
\]
On \(R_{\rm reg}^c\) the *entire* original projected noise, including returns from all exception sites, has norm at most
\[
 \left\|\mathbf1_{R_{\rm reg}^c}\sum_j(P A_j\otimes W_j)f\right\|
             \le (C_g/\varepsilon)\sqrt{g k\theta_r}.
\]
The output projection on the auxiliary channel commutes with the physical row restriction, and the inequality holds for every choice of \(W,f\) on the same row-norm event.
On the other hand \(Q\ge Q_b\ge\eta_r P_U\), so \(\sum_j\|P A_jP_U\|_{\rm HS}^2\le k\theta_r/\eta_r\).
Since \(W\) has only \(r\) dimensions, its complementary trace in \(DP_U D^*+\Phi(P_U)\) is at least \(\kappa\).
Thus the drift alone has \(\|P D P_U\|_{\rm HS}^2\ge\kappa-k\theta_r/\eta_r\ge\kappa/2\).
Outside **all** of \(S_*\), its measured squared norm equals \(\operatorname{Tr}(Q_bD^*P D)\ge\eta_r\kappa/2\).
Choose \(b_*\) so the displayed true noise norm is at most \(\sqrt{\eta_r\kappa/2}/2\).
On these actually retained sites the projected sum then has a fixed positive lower norm.
This argument needs neither independence of \(W\) from the sample nor randomness in the drift.

The orders can be chosen without assuming arbitrarily small regularization sets at an already fixed row-norm bound.
Use the same \(M=\lceil\varepsilon^{-1/2}\rceil\) in all nonzero ranks and set \(\eta_{r+1}=\eta_r\varepsilon^4\) after the fixed initial \(\eta_1\).
The true cross width in rank \(r\) is \(c\sqrt{\theta_r/M}\asymp\sqrt{\eta_r}\,\varepsilon^{5/4}\), whereas old bulk leakage is \(O(\sqrt{\eta_r}\varepsilon^2)\).
Choose the finite net of \(U\)'s at that width divided by a fixed multiple of \(K'\).
For the full cross-vector grid use a small constant times \(\theta_r/M\) as coordinate-rounding tolerance, enough for its covariance and projected Hilbert--Schmidt error.
Because \(d\) is fixed, all positive thresholds are at least fixed powers of \(\varepsilon\) times constants.
The support entropy of all sets of size at most \(3\varepsilon N\) is \(O(\varepsilon\log(1/\varepsilon))N\).
The grid regions have at most \((3\varepsilon+C/M)N+O(1)\) physical inputs and therefore entropy \(O(\sqrt\varepsilon\log(1/\varepsilon))N\).
The old count threshold \(K'\), the independent costly-cross-row budget, and the raw fixed-vector exponents were fixed independently of \(\varepsilon\).
Taking \(\varepsilon\) sufficiently small pays the total entropy and every leakage ratio, then all constants are fixed before \(N\to\infty\).
The fixed-prefix failures are exponential in \(N\) except for the actual common row regularization, whose proved bound is summable.
For the \(N/2\le m\le N\) principal prefixes at common normalization use the row guard once on the full array and restrict it, enlarging the relative deletion count by at most two.
The remaining fixed tests permit a union over those prefixes and the bounded native scalar factors \(\sqrt{m/N}\) preserve all strict margins.

<a id="axial-first-order"></a>
## An actual imaginary-axis diagonal separates the two signed fields to first order

Use a strictly expanding square combined symbol \(L=D+\sum A_i W_i\) as in the [matrix-base construction](../claims/Yin_C_F0385_v12.md#blowup), with every active strict upper on the real or imaginary axis (\(\epsilon_i=+1,-1\)).
Suppose at least one imaginary-axis color \(h\) with \(A_h\ne0\) has a genuinely positive-variance raw real diagonal.
Remove every such diagonal from its own original matrix to write \(W_i=X_i+\delta H_i\), \(\delta=N^{-1/2}\).
Here \(H_i\) is the independent raw real diagonal on those imaginary colors only, and is zero otherwise.
Keep every real-axis diagonal in its true \(X_i\).
Then \(\bar X_i=\epsilon_i X_i\) exactly on the finite matrices, and \(\overline{W_i}=\epsilon_i(X_i-\delta H_i)\).
The different nonzero \(H_i\)'s are independent centered commuting diagonals and are jointly independent of \(X\).

For each pair \(j,k\) of raw line directions let \(F_{jk,C}\) be the original-field expression with both original and adjoint trace terms from the [physical polarization formula](../claims/Yin_C_F0385_v5.md#panels), including the scalar phase \(\bar\gamma_j\gamma_k\).
Put \(\widetilde F_{jk,C}(x)=\overline{F}_{jk,C}(\epsilon x)\), with the bar conjugating the scalar coefficients.
The real raw kernel seen by a real functional \(C\) on the true Schur output, up to the fixed common factor, is exactly
\[
        F_{jk,C}(X+\delta H)+\widetilde F_{jk,C}(X-\delta H).
\]
Work in the full complex matrix output as a real space when the original and adjoint classes are inequivalent, and in the Hermitian matrix space after the [true constant left normalization](../claims/Yin_C_F0385_v12.md#terminal) when they are equivalent.
Let \(\mathcal N\) consist of all real functionals \(C\) for which every \(F_{jk,C}+\widetilde F_{jk,C}\) is scalar as a free rational function, and choose a real orthogonal complement.
For \(C\in\mathcal N\) the true scalar can be discarded between disjoint physical panels.
The remaining kernel is the exact difference \(F_{jk,C}(X+\delta H)-F_{jk,C}(X-\delta H)\).
This is a finite rational identity on all regular true substitutions, not a division of a previously regularized error.
The normalized limit is \(2\sum_i \partial_i F_{jk,C}(x)\# H_i\), with the ordinary free difference quotient and a two-leg contraction.
The usual inverse identity proves it term by term: for \(M_\pm=D+\sum A_i(X_i\pm\delta H_i)\), \((M_+^{-1}-M_-^{-1})/\delta=-2 M_+^{-1}(\sum A_iH_i)M_-^{-1}\), and likewise in the adjoint branch.
For \(C\in\mathcal N^\perp\) retain the unscaled limit \(F_{jk,C}+\widetilde F_{jk,C}\).
The normal space does not depend on the nearby common native noise scale, since real dilation of all generators by a nonzero constant is invertible in their free field.

Here are the independence details for this combined normalized list.
The semicircular algebra \(\mathcal A\) is scalar free from the tensor product of the joint diagonal algebra \(\mathcal D=W^*(H_i)\) and the equal fast panel labels by the original colored doubled-tree comparison.
If a given real combination has all its ordered panel tests zero, permutations of the labels force its raw function at each \(j,k\) to commute with every fast projection.
By the [two-endpoint fast-label comparison](../claims/Yin_C_F0362_v22.md#panels) it belongs to \(\mathcal U(\mathcal D)\).
For a nonselfadjoint raw function, apply this first to its affiliated real and imaginary Hermitian parts: every ordered off-diagonal corner of both is zero.
Duplicate \(\mathcal A\) freely with another \(\mathcal A'\), fixing the same commuting diagonal algebra.
Subtracting the two copies of the putative relation leaves a pure term of the zeroth-order tests and terms linear in each raw centered \(H_i\).
Common bounded injective multipliers on the left and right regularize all rational coefficients as in the [copied-algebra tensor proof](../claims/Yin_C_F0362_v22.md#tensor).
Conditional expectation onto \(\mathcal A*\mathcal A'\) removes all the diagonal terms, and their squared \(L^2\) norm is the sum of the two-leg tensor norms weighted by \(\operatorname{Var}H_i\).
Indeed the centered independent diagonal coordinates have zero cross covariance.
Undoing the common multipliers, the zeroth-order combination is scalar and therefore its coefficient in \(\mathcal N^\perp\) is zero.
For the normalized coefficient \(C\in\mathcal N\), each \(\partial_iF_{jk,C}\) on a genuine diagonal is equal as an algebraic tensor to its version in the independent copy.
The intersection of the finite algebraic tensors on the two copies consists only of \(\mathbb C(1\otimes1)\); the one-leg affiliated intersection is scalar by spectral projections or polar transforms, and the tensor assertion follows by extending a vector-space basis from their common line.
In particular \(\partial_hF_{jk,C}\) is a scalar tensor for every \(j,k\).

At the Hermitian matrix base of the strict combined pencil this conclusion kills every Taylor coefficient of length at least two containing an increment of the distinguished color \(h\).
Indeed the derivative of \(F_{jk,C}-a_{jk}x_h\) in that letter is zero in the free tensor algebra.
After substituting \(T_i\otimes1+\sum E_{uv}\otimes y_{iuv}\), its variation in each \(y_{huv}\) is identically zero at every regular expansion point, since the total derivative in the original color vanishes.
In the formal series a cut at a marked \(h,u,v\) in a word identifies that word uniquely from its prefix and suffix.
Thus no such marked word remains in the expansion, except possibly the single linear increment of \(a_{jk}x_h\) itself.
The span of words of length at least two containing an \(h\)-increment has the full required image in the original/adjoint algebra from [the matrix-base proof](../claims/Yin_C_F0385_v12.md#terminal).
For detail, every simple projection of the \(h\)-increments is nonzero and the nonempty words span the unital algebra on that component.
Multiplying on both sides by the spans of nonempty words makes the full two-sided ideal of the \(h\)-increment using only words of length at least three, also after separating inequivalent classes.
If the original and adjoint classes are distinct, the original trace then forces \(A_k C^* A_j=0\) on every pair; joint ranges and kernels force \(C=0\).
If the classes are equivalent, normalize exactly to Hermitian symbols and use Hermitian \(C\); the two original trace terms coincide, and the same single simple algebra gives \(C=0\).
This separates every unit real functional on the combined normalized old kernel list.

For the physical realization, keep a true top inverse of \(L(X+\delta H)\) past its \(r\) bottom singular values.
For the finitely many other denominators, including at the reflected \(X-\delta H\), remove a small fixed fraction by a fixed small singular cutoff.
All of their free individual denominators are full, and the raw signs on the diagonal preserve the original two-moment law.
On each regular finite tuple the difference-of-inverses identity precedes all height approximations; replacing either inverse by a top or a hard-cut inverse gives only the sum of the ranks of the omitted images in the difference and in each product.
This persists after dividing by \(\delta\).
If an involved pencil is singular, regularize the *tuple* by generic deterministic Hermitian substitutions of the same original upper symmetry, or work on sizes admitting the invertible substitution, and pass the retained inverse identities modulo the finite rank budgets.
This point requires checking that the simultaneous regular substitutions are dense even if the noiseless alternating limit lacks an odd-dimensional scalar substitution.
One can instead derive the normalized difference directly for arbitrary generalized inverses \(G_\pm\):
\[
 (G_+-G_-)/\delta
  =-G_+((M_+-M_-)/\delta)G_-+
       \{G_+(I-M_-G_-)-(I-G_+M_+)G_-\}/\delta .
\]
The two residual terms have ranks at most the two discarded singular counts.
The rational scalar relations on \(\mathcal N\) must likewise hold modulo the fractional ranks when a regular evaluation at the same physical size is absent.
One way is to compare after adjoining a bounded number of generic physical channels of a common matrix witness size, preserving the original old input as a principal corner up to bounded rank; that same-size padding and perturbation is to be checked before formally using the identity on singular arbitrary prefixes.

After this exact rank transfer, first clip the raw \(H_i\) at sufficiently large fixed levels, then replace the individual hard-cut inverses by fixed-height bounded regularizations with arbitrarily small off-range norm errors.
The normalized true list is thereby compared at fixed precision to the independent-diagonal free model with its full normalized output ball.
The unscaled matrix basis equals that normalized basis on \(\mathcal N^\perp\) and has a factor \(\delta\) on \(\mathcal N\).
Hence both \(\delta I\) and \(\delta(I-ee^*)\) have uniformly bounded target representations.
A true initial product of \(O(H)\) complementary minors pays at most \(N^{-O(H)}\) extra, and a regular site pays \(N^{-O(1)}\); the signed-gap and original-column probabilities are unchanged after enlarging the fixed exponents.
No original diagonal is resampled in the actual future edge experiment.

<a id="axial-alternating"></a>
## Standard-axis finite transposes and an alternating two-site terminal

If every active imaginary upper has zero real diagonal, write \(W_i=\gamma_i H_i\), \(\gamma_i=1\) on the real axis and \(i\) on the imaginary axis.
The physical arrays \(H_i\) are entrywise real with \(H_i^\mathsf T=\epsilon_i H_i\).
For \(B_i=\gamma_iA_i\), the strict upper block is \(\sum B_i r_i\) on real coordinates and its lower return is \(\sum\epsilon_i B_i r_i\).
On coefficient tuples the nontrivial exact operations are entrywise conjugation \(B_i\mapsto\bar B_i\), signed transpose \(B_i\mapsto\epsilon_i B_i^\mathsf T\), and signed adjoint \(B_i\mapsto\epsilon_i B_i^*\), with the usual operations on the constant drift.
A real matrix base of the correct signed symmetry exists without any invertible scalar substitution.
First take simultaneous Hermitian \(S_i\) for which \(L(S)\) and \(L(\epsilon\bar S)\) are invertible, using complex Zariski density of Hermitian inputs and a common multiple of the necessary witness dimensions.
The Hermitian block arrays \(\operatorname{diag}(S_i,\epsilon_i\bar S_i)\) admit the common antiunitary real structure swapping the two blocks after entrywise conjugation.
Its square is one and it sends each such array to its sign \(\epsilon_i\) times itself.
In an orthonormal fixed real basis these are real symmetric for positive signs and purely imaginary Hermitian for negative signs.
Dividing by \(\gamma_i\) gives the promised real signed-transpose base, and the four constant denominators are the original matrix and its three corresponding reflections.
All formal increment matrix units are otherwise independent across the original letters, giving the same intertwiner descent as in the [matrix-base algebra](../claims/Yin_C_F0385_v12.md#blowup).

An equivalence with the signed transpose gives an exact constant normalization to an ordinary symmetric or alternating *full physical matrix*, because the one-dimensional space of intertwiners is invariant under transpose-and-swap.
In the alternating case its fixed coefficient matrices \(K_j\) on the real \(H_j\)'s have \(K_j^\mathsf T=-\epsilon_j K_j\), and \(K_0^\mathsf T=-K_0\).
All genuine returning blocks are the negatives of ordinary transposes, even though a single auxiliary \(K_j\) may itself be symmetric.
If the coefficient package is also equivalent to its complex conjugate, write \(\bar K_j P=QK_j\) for every \(j\), including the drift.
Taking signed transposes gives another such pair \(Q^{-\mathsf T},P^{-\mathsf T}\), so uniqueness implies \(P^\mathsf T\bar K_jP=\lambda K_j\) with one common \(\lambda\).
Composing the original and conjugate pairs gives \(\bar P P=sI,\ \bar Q Q=sI\), where \(s\) is nonzero real by similarity to its conjugate; rescale both pairs to \(s=\pm1\).
Then \(|\lambda|=1\) and a common phase gives \(\lambda=1\).
The antilinear map \(\bar P\circ{\rm conj}\) therefore preserves all the signed bilinear forms up to conjugation.
For positive square its fixed real basis makes all \(K_j\) real; for negative square a quaternionic basis with \(\kappa=J_0\circ{\rm conj}\), \(J_0^\mathsf T=-J_0=J_0^{-1}\) standard real, makes all \(K_j\) quaternion-linear.
In the latter case the whole original alternating pencil is both complex skew and quaternion-linear.
Left multiplication by \(-J_0\) changes it to a Hermitian quaternion-linear matrix, since \(L^*=-\bar L\) and \(\bar L J_0=J_0 L\).
The accepted [paired quaternionic terminal](../claims/Yin_C_F0385_v4.md#terminal) can then use \(I\) and \(I-ee^*-(\kappa e)(\kappa e)^*\), one physical site at a time.
The two-order terms on a Hermitian test agree exactly, and the trace of a quaternion-linear channel product is real on true physical blocks.
Hence the single irreducible matrix algebra sees all Hermitian quaternion-linear functionals.

For a real alternating pencil, or a complex alternating pencil whose coefficient package is inequivalent to its conjugate, group the terminal sites in pairs on sizes with \(qN\) even.
The old skew-Takagi low gap has even bottom dimension \(r\) when the starting old size is \(n=N-4H\).
Use \(r/2\) packages with one genuinely active new channel \(e\) on each physical site, making \(r\) actual columns.
The true low-space puncture from the [sitewise theorem](../claims/Yin_C_F0385_v11.md#statement) and the induced [square observation](../claims/Yin_C_F0385_v12.md#low) give one supported real witness for each successive perpendicular in the complex old space.
The returning data are negative transposes, so at zero old bottom the oriented leading product is the square of this same complex active determinant, up to a nonzero constant sign.
Use two disjoint copies of each early witness as in the genuine matched-coordinate construction.

For each late pair keep its first probe entirely in the first new site of its package and its second probe in the other.
Their polarized package matrix then has only the ordered top-right block \(Q=Z_1(c)^\mathsf T G Z_2(d)\) and its negative transpose in the bottom-left block.
Nothing imposes symmetry on \(Q\).
In the real representation a vanishing real functional forces \(\operatorname{Tr}(C^\mathsf T K_j^\mathsf T G K_k)\) scalar for every ordered pure-color pair; for the inequivalent conjugate complex case the real test adds its conjugate and the two simple matrix factors separate.
The full derivative algebra at the real signed matrix base gives \(K_k C^*K_j^\mathsf T=0\) and joint images and kernels give \(C=0\).
Thus the supported top-right matrices span the full real or full complex \(q\)-square matrix space with a positive convex margin, respectively.
At an initial package choose the exact off-diagonal target \(I-ee^\mathsf T\), and at a regular package \(I\), taking \(e\) as a real coordinate.
These give the full package targets \(J_2\otimes(I-ee^\mathsf T)\) and \(J_2\otimes I\).
In the initial gap each physical site has two early slots and one slot from each of \(2q-2\) matched pairs; a regular package uses \(2q\) matched pairs, one slot at each physical site.
Consequently the degree is \(4q\) per package, \(2q\) per physical site, with no superfluous diagonal term.
Distinct old site labels can be reserved across all early and late probes even inside a package.
The raw vector at one old label is the \(2g\)-dimensional pair of independent new-to-old original site vectors.
Their cross link is internal to the new package and can be fixed beforehand.
The true two-copy reverse-column estimate applies to these entire package vectors with that fixed degree.
The complementary principal trim and largest-gap loss are the previous ones; all packages and the remaining number \(4H-r\) of regular physical sites are even.
For odd \(q\) odd sizes have identically singular alternating matrices and the comparison uses every even size; for even \(q\) all sizes are eligible.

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
