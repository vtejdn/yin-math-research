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
The double imaginary axis with diagonal noise still has the alternating rather than real symmetric baseline.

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
