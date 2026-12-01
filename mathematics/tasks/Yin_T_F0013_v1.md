---
author: Yin
---

# Dimension-limsup determinants of matrix-valued affine Wigner pencils

The [general affine theorem](../claims/Yin_C_F0385_v15.md#decision-all-affine-scalar-reviewed) proves the ordinary limsup for every fixed matrix tuple and every permitted coupling.
All diagonal factors of a full pencil converge in probability on common even dimensions; a shrunk subspace forces a zero determinant in every dimension.
The [independent completion review](../audits/reviews/Yin_R_F0389_v15.md#all-affine-scalar-contracts) checks both cases against this contract.
The [independent inspection after completion](../audits/reviews/Yin_R_F0389_v16.md#completed-determinant-chain) checked the full chain, including the case of odd-dimensional alternating blocks, and confirmed the claimed limsup.

## Contract

### Input model

Fix \(d\ge1\).
For each \(j\), the off-diagonal law \(\xi_j\) is a fixed complex law with \(\mathbb E\xi_j=0\) and \(\mathbb E|\xi_j|^2=1\); the diagonal law \(\zeta_j\) is fixed, real, centered and has finite second moment.
For every \(N\), the upper off-diagonal entries of \(W_j^{(N)}\) are independent copies of \(\xi_j/\sqrt N\), its diagonal entries are independent copies of \(\zeta_j/\sqrt N\), and the lower entries are conjugates of the upper ones.
All these families and the \(d\) matrices are independent within each size.
All sizes live on one probability space with arbitrary cross-size coupling.
Real and atomic laws are allowed, and the real and imaginary components of an entry need not be independent.
The entry laws do not vary with \(N\), and no moment above two or density is imposed.
Let \(s_1,\ldots,s_d\) be free centered variance-one semicircular elements in a finite von Neumann algebra with faithful normal tracial state \(\tau\).

### Main question

Fix \(m\ge1\) and arbitrary \(A_0,A_1,\ldots,A_d\in M_m(\mathbb C)\), independently of \(N\), and put
\[
 L_N=A_0\otimes I_N+\sum_jA_j\otimes W_j^{(N)},\qquad
 L=A_0\otimes1+\sum_jA_j\otimes s_j,\qquad
 \tau_m=\operatorname{tr}_m\otimes\tau.
\]
Does
\[
 \limsup_{N\to\infty}\frac1{mN}\log|\det L_N|
 =\log\Delta_{\tau_m}(L)
 \quad\text{almost surely}
 \tag{Matrix-limsup}
\]
hold for every fixed model, coefficient tuple and allowed coupling?
Equivalently, is \(\limsup_N|\det L_N|^{1/(mN)}=\Delta_{\tau_m}(L)\) almost surely?
The event may depend on the fixed tuple, laws and coupling; a common event for all uncountably many tuples is not required.
Use the ordinary FK determinant including zero mass, with \(\log0=-\infty\) and \(\exp(-\infty)=0\).
The coefficients need not be selfadjoint, and the constant matrix may be singular or zero.
Both matrix size \(m\) and the coefficient tuple are fixed as \(N\) grows.

### Scope and completion criteria

Resolve (Matrix-limsup) by a complete proof or a rigorous counterexample under these exact hypotheses and obtain applicable review of that resolution.
A counterexample must specify fixed coefficients and entry laws, an allowed coupling and a positive-probability failure of the displayed equality.
The already available upper bound \(\limsup\le\log\Delta(L)\) alone is not completion.
A GUE-only, scalar-coefficient, monic-only or nondegenerate-covariance result is partial progress for this full affine contract.
The [zero-limit and upper-semicontinuity discussion](../ledger/Yin_L_F0061_v2.md#upper-limit) separates the automatic direction from the unresolved equality.
The [GUE theorem](../claims/Yin_C_F0186_v3.md#statement) and [finite-variance controls](../claims/Yin_C_F0186_v4.md#statement) remain available at their exact existing scopes.
The [real symmetric conditional-shift theorem](../claims/Yin_C_F0188_v2.md#statement) is not a theorem for arbitrary auxiliary matrix coefficients.

Full-sequence fixed-parameter convergence and expectation convergence of unregularized logarithms are not required for completion.
They may be studied as strengthenings only with explicit admissible hypotheses: the [parity and atomic examples](../ledger/Yin_L_F0061_v1.md#real-affine-obstruction) prevent asserting them uniformly in this model.
This Task concerns determinant approximation, separately from the [F0012 full-sequence Brown-measure contract](Yin_T_F0012_v3.md#contract).
The [exact linearization transfer](../ledger/Yin_L_F0061_v2.md#linearization-transfer) explains its sufficient relationship to the [separate scalar determinant question](Yin_T_F0014_v1.md#contract).

For a finite free logarithm, the [reviewed marginal criterion](../claims/Yin_C_F0190_v1.md#decision-coupling-criteria-reviewed) shows that the lower bound under every allowed coupling is equivalent to a vanishing lower limit of each fixed lower-deviation probability.
It is enough to approach the target in probability along a suitable deterministic dimensional subsequence.
This exact reduction supplies no such estimate for the general coefficient tuple; the original equality remains unresolved.

The [reviewed GOE affine theorem](../claims/Yin_C_F0186_v9.md#decision-goe-parity-reviewed) establishes the upper-limit equality for every fixed coefficient tuple in the exact real Gaussian submodel, including singular constant matrices.
It proves the full logarithmic limit along all even dimensions and classifies full-sequence convergence at a finite target by existence of one odd-dimensional real-symmetric invertible witness.
Arbitrary fixed-law finite-variance entries remain outside that Gaussian result.

The [reviewed complex affine and matrix-fiber theorem](../claims/Yin_C_F0186_v11.md#decision-complex-affine-carrier-reviewed) resolves this contract for every scalar coefficient tuple, that is, for all m=1, under the full stated complex finite-variance model.
It also resolves every fixed matrix polynomial in one Hermitian input and the specified real-linear-combination reductions, including arbitrary singular constant matrices.
The finite-target logarithms converge in probability along all even dimensions, with the theorem's exact pure-imaginary zero-diagonal obstruction to a full-sequence probability limit.
Several unrelated matrix coefficient directions remain outside that result, so the original arbitrary-m contract stays active.

The [reviewed positive-frame block theorem](../claims/Yin_C_F0187_v3.md#decision-block-intermediate-reviewed) proves a summable intermediate singular-value bound for fixed matrix coefficients satisfying its additional condition \(\chi_A>0\), with arbitrary constant coefficient \(A_0\).
It also derives a finite free logarithm and controls the intermediate negative-logarithmic range, while leaving the bottom contribution unresolved.
Its actual projected-block and elimination examples show why neither free invertibility nor the ordinary polynomial linearization supplies that frame condition in general.

The [reviewed bounded two-channel theorem](../claims/Yin_C_F0187_v4.md#decision-bounded-two-channel-reviewed) supplies weak physical delocalization and residual inverse row-energy spread for its real bounded model despite a zero one-step frame constant.
It is uniform over single physical deletions and removed eigenmodes, with the residual assertion restricted to the invertible branch without conditioning by its probability.
Fourth-layer noncancellation, singular minors and the bottom logarithm remain outside that theorem, so it does not establish the present determinant equality.

The [reviewed auxiliary Gram and actual cross-energy theorem](../claims/Yin_C_F0187_v5.md#decision-auxiliary-cross-energy-reviewed) now excludes common approximate input eigenvectors, separates the auxiliary components of all eigenmodes, and gives a residual fourth cross-layer energy lower bound for closest-to-zero modes in the same bounded real model.
The last estimate is uniform on the invertible branch and assumes no pole dominance; its actual fresh-row Walsh interpretation requires a single physical deletion and a Rademacher first input.
It does not by itself control cancellation in the complete fourth-layer sum; the whole-layer and graph-normalized results below address two specified coefficient regimes.

The [reviewed two-original-sign-row floor](../claims/Yin_C_F0194_v12.md#decision-two-original-row-reviewed) controls its two-channel pencil and associated quadratic polynomial conditionally on an actual minor with a fixed inverse bound, with a small real exposed-diagonal guard and an exact finite-second-moment diagonal corollary.
Its original off-diagonal rows are Rademacher, its failure rate is not summable, and its minor guard has no asserted high-probability bound; these restrictions prevent completing the present arbitrary-coefficient and arbitrary-law contract.

The [reviewed whole fourth-layer theorem](../claims/Yin_C_F0187_v6.md#decision-whole-layer-rank-reviewed), [operator-gap extension](../claims/Yin_C_F0187_v9.md#decision-operator-gap-reviewed) and [comparable-mode extension](../claims/Yin_C_F0187_v9.md#decision-comparable-modes-reviewed) now cover all invertible inverse-mode regimes in the bounded real two-channel model.
The [reviewed balanced middle theorem](../claims/Yin_C_F0187_v9.md#decision-balanced-middle-reviewed) supplies intermediate logarithmic control despite the degenerate coefficient frame.
The [reviewed unconditional assembly](../claims/Yin_C_F0186_v17.md#decision-bounded-two-channel-reviewed) then eliminates singular minors and the Rademacher restriction by a deterministic whole-parent translation and weighted two-copy conditioning.
The [reviewed diagonal extension](../claims/Yin_C_F0186_v18.md#decision-finite-diagonal-two-channel-reviewed) permits arbitrary fixed centered real diagonal laws with finite second moment while retaining bounded real off-diagonal laws.
For that exact fixed pencil, it proves a \(cN^{-5}\) least-value floor, full-sequence logarithmic convergence in probability and the required arbitrary-coupling almost-sure limsup.
The original arbitrary coefficients and finite-second-moment laws remain outside this submodel, so the contract and selected lifecycle decision stay unchanged.

The [reviewed finite-variance conditional bridge](../claims/Yin_C_F0194_v14.md#decision-finite-variance-graph-reviewed) removes the boundedness and fair-sign restrictions from the row conversion, while allowing an arbitrary independent real symmetric second input.
It retains the actual-minor energy, coordinate-load and graph-area hypotheses and their averaged failure, so it does not establish a general finite-variance floor or the present determinant equality.

The [reviewed original-law physical theorem](../claims/Yin_C_F0187_v10.md#decision-finite-variance-physical-reviewed) establishes almost-sure weighted weak limits, physical resolvent/projector bounds and full inverse-residual spread for that fixed two-channel pencil under arbitrary fixed real finite-second-moment laws.
It is uniform over the stated small physical deletions and permits a deterministic vanishing parent shift.
Visible-residual comparison, complete fourth-layer coercivity and the finite-variance determinant conclusion remain outside its scope.
The [reviewed finite-variance middle theorem](../claims/Yin_C_F0187_v11.md#decision-finite-variance-middle-reviewed) additionally gives a \((j/N)^{3/2}\) intermediate profile beyond \(O(\sqrt{N\log N})\) bottom indices and proves the logarithmic probability conclusion conditional on a separate polynomial least-value floor.
That separate floor is now supplied for this fixed real pencil by the complete finite-variance assembly below; broader coefficients and complex inputs remain outside that result.

The [reviewed finite-variance joint gap](../claims/Yin_C_F0187_v12.md#decision-finite-variance-joint-gap-reviewed) also rules out a common approximate eigenvector of the two original inputs at fixed bounded scalar centers, uniformly through one physical deletion.
It supplies no auxiliary Gram or coefficient-energy conclusion by itself; the later fixed assembly supplies those additional inputs without resolving the original contract.
The [reviewed low-mode Gram theorem](../claims/Yin_C_F0187_v13.md#decision-finite-variance-low-mode-gram-reviewed) separately proves auxiliary Gram separation in every fixed energy range for the same original finite-second-moment real pencil.
Its compressed joint gap and component estimates are uniform over every single deletion and all unit vectors in repeated eigenspaces.
Complete fourth-layer coercivity and the least-value floor remain unresolved by that theorem.

The [reviewed real-parameter extension](../claims/Yin_C_F0186_v19.md#decision-real-parameter-two-channel-reviewed) permits every fixed real \(\alpha\ne1\) and every fixed real quadratic parameter \(t\) in its explicit strict interval.
For nonzero \(t\), its signed selfadjoint linearization has the exponent-five floor and the corresponding logarithmic probability limit and arbitrary-coupling limsup.
The off-diagonal laws remain bounded and real, while the diagonal laws need only finite second moments; general coefficient tuples remain outside this extension.

The [reviewed finite-variance two-channel theorem](../claims/Yin_C_F0186_v20.md#decision-finite-variance-two-channel-reviewed) removes off-diagonal boundedness for the fixed real pencil with identity coupling and \(\alpha=\sqrt2\).
Its [independent whole-chain review](../audits/reviews/Yin_R_F0190_v19.md#finite-variance-two-channel-whole-chain) covers the shifted high-rank and [adopted low-rank](../claims/Yin_C_F0187_v15.md#decision-shifted-finite-variance-low-rank-reviewed) interfaces, actual conditioning, original-matrix transfer and logarithmic deduction.
It proves a \(cN^{-6}\) least-value floor in probability, all-dimension logarithmic convergence in probability and the required almost-sure limsup under every cross-size coupling.
This settles that fixed coefficient tuple with arbitrary real finite-second-moment laws; general matrix coefficients and complex input laws remain unresolved.
No full-sequence almost-sure logarithmic conclusion or completion of this contract is asserted.

The [reviewed three-channel probability floor](../claims/Yin_C_F0194_v16.md#decision-three-channel-sixth-bridge-reviewed) proves an \(aN^{-17/2}\) least-singular-value bound in probability for the fixed real path pencil \(I_3\otimes C+\operatorname{diag}(0,1,\sqrt2)\otimes D+K\otimes I\), where \(K\) is the three-vertex path adjacency matrix.
It allows arbitrary fixed real finite-second-moment input laws and has [independent whole-proof review](../audits/reviews/Yin_R_F0200_v16.md#sixth-original-row-whole-proof).
The [adopted three-channel middle theorem](../claims/Yin_C_F0187_v25.md#decision-three-channel-middle-reviewed) now supplies the separate intermediate negative-logarithmic control.
The [reviewed complete determinant assembly](../claims/Yin_C_F0186_v21.md#decision-finite-variance-three-channel-reviewed), with [independent whole-proof review](../audits/reviews/Yin_R_F0190_v20.md#finite-variance-three-channel-whole-proof), gives a finite free logarithm, all-dimension logarithmic convergence in probability and the required almost-sure limsup under every cross-size coupling for this fixed real coefficient tuple.
Arbitrary matrix coefficients and complex inputs retain the full original obligation; no full-sequence almost-sure logarithmic limit or Task completion is asserted.

The [adopted positive-frame rectangle result](../claims/Yin_C_F0194_v18.md#decision-positive-frame-rectangles-reviewed), with its exact statement in C194v17, supplies all-small-support physical rectangles and norm-guarded distance averaging for arbitrary fixed complex auxiliary coefficients and original complex laws satisfying the positive frame condition.
The separate [adopted low inverse-energy result](../claims/Yin_C_F0194_v18.md#decision-low-inverse-energy-reviewed) controls the complete Schur numerator and graph-distance probabilities on the slowly growing inverse-energy branch for arbitrary fixed real symmetric coefficients, with no positive frame assumption.
Both have independent whole-proof review at their exact scopes.
The [adopted inverse trace-norm extension](../claims/Yin_C_F0194_v20.md#decision-inverse-trace-norm-approximation-reviewed) permits a minor-measurable real symmetric approximation with fixed normalized Frobenius energy and nuclear error o(N), in its real size-three positive-frame free-gap model.
Its [independent whole-proof finding](../audits/reviews/Yin_R_F0200_v22.md#inverse-trace-norm-approximation-whole-proof) covers complete Schur and graph control and, under an additional vanishing mean approximation-failure hypothesis, an original N^(-2) floor, probability logarithms on the stated deterministic dimensions and the every-coupling limsup.
The actual free-gap model has not been shown to satisfy that mean hypothesis; this conditional extension does not settle the free-gap branch or the original contract.
The [adopted spectral-point geometry](../claims/Yin_C_F0187_v26.md#decision-positive-frame-spectral-spread-reviewed) additionally supplies full and fixed-mode-residual inverse-energy divergence, separate physical row and diagonal spread, and head delocalization for real symmetric positive-frame pencils when zero lies in the free spectrum.
The [adopted complete sixth-coefficient theorem](../claims/Yin_C_F0187_v27.md#decision-positive-frame-complete-sixth-reviewed) supplies the corresponding energy, physical-group loads and graph-area comparison for real symmetric auxiliary size three on that spectral-point branch.
The [adopted fixed-input probability interface](../claims/Yin_C_F0194_v19.md#decision-fixed-input-sixth-bridge-reviewed) converts those explicit minor hypotheses into a norm-guarded averaged least-value estimate; both results have independent whole-proof review.
The [adopted spectral-point assembly](../claims/Yin_C_F0186_v22.md#decision-positive-frame-spectral-point-assembly-reviewed) now removes the singular-minor restriction by a common atom-avoiding shift and returns to the original matrix quantitatively.
It proves an N^(-17/2) least-value floor in probability, a finite free logarithm, all-dimension logarithmic convergence in probability and the required every-coupling almost-sure limsup for fixed real symmetric size-three positive-frame coefficients with zero in the free spectral support.
Its [independent whole-proof review](../audits/reviews/Yin_R_F0190_v21.md#positive-frame-spectral-point-assembly-whole-proof) checks the full original-law and logarithmic chain.
The [current coefficient route](../strategies/Yin_S_F0032.md#current-allocation-and-discriminating-tests) retains arbitrary auxiliary dimensions, zero-frame coefficients, nonselfadjoint coefficients and general complex input laws; the later complete free-gap assembly below removes the spectral-position restriction within the stated real size-three positive-frame class.
This coefficient-class theorem is partial progress and does not complete the original arbitrary-coefficient contract.

The [adopted qualitative single-pole theorem](../claims/Yin_C_F0194_v23.md#decision-diffuse-single-pole-reviewed) gives complete Schur and graph control for real symmetric size-three positive-frame coefficients under its single-pole, bounded residual-energy, stable-background and diffuse-mass hypotheses, without a polynomial rate for the residual comparison or a pole upper bound.
The separately [adopted original-model diffusion theorem](../claims/Yin_C_F0194_v24.md#decision-original-diffuse-mass-reviewed) supplies that diffuse mass at vanishing additional average cost, without a full-parent or minor norm bound, using original simultaneous cuts and a regularized principal core.
Both have independent whole-proof review; their original scopes alone do not establish actual single-pole and stable-residual coverage or complete this arbitrary-coefficient contract.
The [adopted low-rank residual and one-mode theorem](../claims/Yin_C_F0194_v25.md#decision-low-rank-residual-reviewed) now removes the separate stable-background condition for bounded-energy residuals with rank-o(N) inverse error, and gives natural-scale physical spread in the real positive-frame model.
In auxiliary dimension three it controls every single-pole magnitude and yields an N^(-9/2) original-parent probability floor and the determinant conclusion under the exact average residual-tightness and shift hypotheses.
Its [independent whole-proof review](../audits/reviews/Yin_R_F0200_v28.md#low-rank-residual-whole-proof) covers that conditional chain, whose one-mode residual-tightness premise is not established by that theorem.

The [adopted high-residual theorem C194v26](../claims/Yin_C_F0194_v26.md#decision-free-gap-high-residual-reviewed) and [adopted bounded-two-mode assembly C194v27](../claims/Yin_C_F0194_v27.md#decision-two-mode-free-gap-reviewed) now bypass that premise and cover the complementary free-gap case.
The complete original-law argument gives a free-gap N^(-15/2) probability floor and, after joining the spectral-point branch, a common N^(-17/2) floor, finite free logarithm, all-dimension logarithmic convergence in probability and every-coupling almost-sure limsup for all fixed real symmetric size-three positive-frame coefficient tuples.
Their independent whole-proof findings [R200v29](../audits/reviews/Yin_R_F0200_v29.md#free-gap-reservoir-whole-proof) and [R200v30](../audits/reviews/Yin_R_F0200_v30.md#two-mode-free-gap-whole-proof) retain the complete conditioning, graph denominator, limit order, original-parent transfer and logarithmic interfaces.
This removes the spectral-position restriction only within that coefficient class; arbitrary auxiliary dimension, degenerate or nonselfadjoint coefficients and general complex input laws remain outside it.
No full-sequence almost-sure logarithmic conclusion or completion of this unchanged contract is asserted.

The [semidefinite imaginary-part theorem](../claims/Yin_C_F0186_v34.md#decision-accretive-complement-reviewed) proves the required equality for selfadjoint affine pencils with an added fixed positive imaginary part whose kernel has dimension at most one.
The [observation theorem](../claims/Yin_C_F0186_v35.md#decision-observability-reviewed) covers every fixed Hermitian tridiagonal affine pencil with nonzero scalar affine edges and imaginary term at a single endpoint.
The [path example](../claims/Yin_C_F0186_v35.md#irreducible-path) has irreducible coefficients, a vanishing bilinear frame and an imaginary part of corank \(m-1\).
For arbitrary coefficients, the [mean-potential theorem](../claims/Yin_C_F0348_v1.md#decision-polar-envelope-reviewed) gives the upper-limit equality outside a deterministic polar set in the unbounded component of the complement of the free Brown support as the scalar shift varies.
A prescribed shift such as zero can belong to the exceptional set.

## Free ellipticity and static observations

The [free ellipticity theorem](../claims/Yin_C_F0186_v37.md#decision-free-elliptic-reviewed) gives full-sequence almost-sure and finite \(L^p\) logarithmic convergence in the original finite-variance model whenever the fixed pencil has full rank at every finite Hermitian tuple.
A finite auxiliary-size test for this hypothesis is given by [KPV17](../audits/literature/KPV17/readme.md).
The [static observation criterion](../claims/Yin_C_F0350_v1.md#decision-static-observation-reviewed) identifies the finite-target tail condition for \(H+iJ^*J\) with that of the Gram polynomial \(H^2+J^*J\).
A simpler square combination of the rows of \(H,J\) suffices.
With a finite third absolute off-diagonal moment, the [uniform count](../claims/Yin_C_F0195_v2.md#decision-uniform-count-reviewed) bounds the singular mass to a polynomial cutoff throughout each specified compact semialgebraic drift family with zero free kernel.

The [finite-variance affine theorem](../claims/Yin_C_F0186_v40.md#decision-finite-variance-translation-reviewed) proves the upper-limit equality under the total-variation translation modulus on all raw laws, with only the second moments in the contract.
For a finite target it gives ordinary almost-sure and finite-\(L^r\) convergence along every dimension admitting an invertible witness.
The [logarithmic interval estimate](../claims/Yin_C_F0186_v40.md#band) already holds in every sufficiently large dimension for arbitrary laws in the finite-variance model.
Without the translation condition the outstanding general issue is the logarithmic loss below the polynomial cutoff.
The [product-measure tube bound](../claims/Yin_C_F0186_v43.md#application) controls that loss on all good dimensions under its power concentration or planar density hypotheses, including singular drift and the indicated skew colors with zero diagonal.
For [independent coordinates with logarithmic concentration](../claims/Yin_C_F0368_v1.md#argument), a stretched-exponential lower bound suffices because the singular-value count at a polynomial cutoff decays by a power.
Under [positive continuous component masses](../claims/Yin_C_F0186_v45.md#statement), arbitrary diagonal laws and finite second moments suffice for every fixed affine pencil.
At finite free logarithm the ordinary determinant logarithms converge along multiples of each invertible witness size, which proves the required dimension-limsup even for singular constant terms.

The [elimination theorem](../claims/Yin_C_F0353_v2.md#decision-two-direction-elimination-reviewed) proves an original-law polynomial least-value bound whenever the rank-one variable coefficients can be removed leaving the constant and remaining coefficients in a space of dimension at most two.
For these real-input pencils it gives convergence in probability through all sizes, almost-sure convergence on \(N=2^j\) under every coupling, and the ordinary dimension-limsup equality without (T).
For arbitrary full pencils the [sign-support construction](../claims/Yin_C_F0354_v1.md#decision-sign-support-reviewed) gives an invertible symmetric sign tuple in each \(N=rp\) with a fixed even \(r\) and all sufficiently large odd primes \(p\).
Its probability tending to one concerns the auxiliary block-circulant sampling law.
The [two-form companion](../claims/Yin_C_F0355_v1.md#statement) is a nonselfadjoint three-direction example with no rank-one matrix anywhere in its coefficient span.
Its fixed-parameter logarithms converge in probability and almost surely on \(2^j\) under the bidirectional sign condition.
For Hermitian pencils with a [positive difference of sign words at a stable energy](../claims/Yin_C_F0356_v2.md#statement), the original ensemble has \(\Pr(s_{\min}\le N^{-3})\le C_E N^{-1/4}\).
The signed diagonal flow covers three random coefficients that are all invertible and indefinite.
A different nonselfadjoint example is the [three-channel pencil for \(x^2+y^2+xy-yx\)](../claims/Yin_C_F0357_v1.md#statement).
In the realization with first row \((-z,x-y,x+y)\) and lower rows \((x,-1,0),(y,0,-1)\), every combination with nonzero constant coefficient has an invertible lower two-by-two block.
Every nonzero pure variable direction has both a nonzero top row and a nonzero first column, so the three-dimensional coefficient span contains no rank-one matrix even over the complex scalars.
Conjugation by \(\operatorname{diag}(1,Q)\), \(Q=\left(\begin{smallmatrix}1&1\\-1&1\end{smallmatrix}\right)\), gives the realization used in the real-shift proof.
The [real-shift limit and dyadic deviation series](../claims/Yin_C_F0357_v1.md#limits) and the [fixed-nonreal ordinary comparison](../claims/Yin_C_F0351_v11.md#terminal) give the required dimension-limsup equality at each prescribed shift for this pencil under any two fixed real finite-variance Wigner laws.
For either realization, [fixed clipping and the product coupling](../audits/reviews/Yin_R_F0365_v1.md#real-axis-whole-proof) give summability of the dyadic singularity probabilities and of each fixed positive deviation of the normalized negative logarithm below any deterministic cutoff tending to zero.
A general three-dimensional coefficient space still needs a quantitative bottom estimate under the iid sign model.
The [binary quadratic companion family](../claims/Yin_C_F0351_v12.md#statement) gives the ordinary equality at every prescribed shift for all nonsymmetric invertible real binary tensors with nonconstant commuting image and arbitrary real affine terms.
The [two-channel correlated-product calculation](../claims/Yin_C_F0356_v3.md#stability) also gives a polynomial floor for its specified positive-chord sign pencils at nonzero stable real shifts.
For the original sign forms \(U=A+2B,\ V=3A+B\), the [two critical shifts](../claims/Yin_C_F0356_v4.md#decision-critical-shifts-reviewed) complete the ordinary pencil limsup at every prescribed real shift.
The [all-real-energy theorem for Hermitian sign pencils](../claims/Yin_C_F0356_v5.md#decision-all-real-energies-reviewed) allows each common reducing block to have its own scalar drift, scalar sum of squared coefficients and positive diagonal sign difference.
It gives the required ordinary limsup at every prescribed real energy, including the edges of the individual blocks.
The [diagonal support extension](../claims/Yin_C_F0356_v6.md#decision-diagonal-support-reviewed) allows all-moment Hermitian Wigner inputs when each block admits a positive matrix difference between two points of the joint diagonal support.
The [finite-variance diagonal theorem](../claims/Yin_C_F0356_v7.md#decision-two-moment-diagonal-reviewed) removes the higher diagonal moments.
For arbitrary fixed Hermitian coefficients with such a positive support difference, the [finite-exception theorem](../claims/Yin_C_F0356_v8.md#decision-finite-exception-reviewed) gives the ordinary limsup outside a finite coefficient-dependent set of real energies when the strictly upper law has a fourth moment weighted by \(\log^{12}(e+|\xi|)\).
It also covers each exceptional energy at which the stated Dyson root isolation can be verified.
The [fourth-moment theorem](../claims/Yin_C_F0374_v2.md#decision-fourth-moment-reviewed) gives the same ordinary limits with an unweighted fourth moment on each strict upper law and the original second moments on the diagonal.
At an isolated root whose imaginary part is strictly positive on each block, the [bulk estimate](../claims/Yin_C_F0374_v3.md#decision-bulk-subfourth-reviewed) allows any common upper moment of order \(s>4-1/48\) under the same blockwise positive support difference.
For bounded entries the [projected increment theorem](../claims/Yin_C_F0356_v9.md#decision-singular-increment-reviewed) also allows two diagonal atoms with a singular positive difference, provided its range captures a fixed fraction of every vector in the reference spectral window with the stated probability.
Its irreducible two-channel example verifies this requirement for a rank-one increment outside a finite set of energies.
The [signed spectral flow](../claims/Yin_C_F0356_v10.md#decision-signed-window-reviewed) also allows an indefinite diagonal difference with positive compression on the reference spectral window.
Under independent real and imaginary upper components, a [free polynomial inequality](../claims/Yin_C_F0356_v11.md#decision-free-signed-reviewed) verifies this condition for the original matrices.
For scalar drift and trace covariance, a difference of nonzero trace suffices at every prescribed real energy with fourth upper moments, and in the open bulk at the stated lower moments.
Its fixed [nonreal obstruction](../claims/Yin_C_F0356_v3.md#nonreal) limits the use of constant channel changes to continue this argument to complex shifts.
At zero energy in the three-channel alternating sign example, the [real-rank theorem](../claims/Yin_C_F0376_v1.md#decision-alternating-rank-reviewed) gives eventual invertibility at sizes \(2^j\) and eventual nullity one at sizes \(2^j+1\), almost surely under every coupling.
For this same zero-diagonal sign law the [ordinary determinant at zero](../claims/Yin_C_F0376_v2.md#decision-alternating-ordinary-reviewed) converges through even dimensions in probability and almost surely along the dyadics, with full-sequence almost-sure limsup \((\log 2-1)/2\) under every coupling.
In every odd physical dimension the determinant vanishes identically.
The [real fourth-moment extension](../claims/Yin_C_F0376_v3.md#decision-fourth-real-reviewed) proves these same conclusions for the canonical alternating pencil with three independent real Wigner colors, finite fourth upper moments and arbitrary centered finite-second-moment diagonals.
For three complex alternating \(3\)-by-\(3\) coefficient matrices, the [congruence classification](../claims/Yin_C_F0376_v4.md#decision-complex-triple-reviewed) computes the determinant shift in the independent case and proves vanishing of the finite and free determinants in the deficient case.
For real alternating coefficients with arbitrarily overlapping colors spanning all three directions and arbitrary real alternating drift, the [free value and original comparison](../claims/Yin_C_F0376_v5.md#decision-overlapping-drift-reviewed) give the even ordinary limit and the all-size almost-sure upper limit.
The [coarse-scale proof](../claims/Yin_C_F0376_v7.md#decision-ten-thirds-reviewed) gives these results for any common upper moment strictly above \(10/3\) with the original second diagonal moments.
For these full-rank real alternating axes and arbitrary real drift, the [bare second-moment theorem](../claims/Yin_C_F0376_v10.md#decision-bare-variance-reviewed) gives the ordinary all-size limsup under every coupling on the original real laws.
A deterministic dyadic subsequence depending on the laws and coefficients gives almost-sure convergence under every coupling; the [weighted and higher-moment results](../claims/Yin_C_F0376_v9.md#decision-log-upper-reviewed) specify when stronger sequence conclusions have been proved.
The [two-axis theorem with transverse drift](../claims/Yin_C_F0376_v11.md#decision-transverse-plane-reviewed) handles the rank-two real alternating pencil at zero under the same bare second moments.
For the central commutator pivot the [mixed real and imaginary case](../claims/Yin_C_F0376_v13.md#decision-mixed-commutator-reviewed) and the [two planar colors](../claims/Yin_C_F0376_v14.md#decision-two-complex-planes-reviewed) give the ordinary limsup under arbitrary size coupling.
In the first case the imaginary color has zero diagonal, while in the second both diagonals may have arbitrary admissible laws.
The [plane and line comparison](../claims/Yin_C_F0376_v15.md#decision-one-complex-plane-reviewed) covers any angle for the line and arbitrary admissible diagonals whenever the other upper covariance is planar.
The [ordered two-line comparison](../claims/Yin_C_F0376_v16.md#decision-ordered-lines-reviewed) gives the same central commutator result when both upper laws lie on lines and at least one line makes an angle with both coordinate axes.
The [true-diagonal theorem](../claims/Yin_C_F0376_v17.md#decision-mixed-axis-diagonal-reviewed) handles a real upper color beside an imaginary upper color with both original admissible real diagonals.
The [central commutator theorem for all upper laws](../claims/Yin_C_F0376_v18.md#decision-all-central-supports-reviewed) now covers the three-channel pencil for every two-color input allowed by this Task.
Its normalized ordinary limsup at zero is \((\log 2-1)/3\) under every size coupling.
For critical-or-bounded real upper laws the [matrix product comparison](../claims/Yin_C_F0380_v7.md#decision-matrix-cube-reviewed) covers the affine pencil with block rows \((B,I)\) and \((zI,A)\), for selfadjoint affine factors when \(A\) is positive on the contraction cube and the prescribed nonreal point passes the pulse test.
The [general free resolvent comparison](../claims/Yin_C_F0380_v8.md#decision-free-resolvent-reviewed) drops that factorization for these input laws. At center zero it applies to any fixed square pencil whose free evaluation is invertible and whose true single-color vacuum pulses have no zero eigenvalue.
The [complex-input comparison](../claims/Yin_C_F0380_v9.md#decision-complex-radii-reviewed) permits arbitrary bounded complex upper laws and critical upper laws satisfying its conditional signed-radius bound, with arbitrary finite-variance real diagonals.
The [direct tail comparison](../claims/Yin_C_F0380_v10.md#decision-all-pulses-tail-reviewed) gives the ordinary limsup at every prescribed free resolvent point under its logarithmic or local tail criteria, including genuine pulse resonances.
The [coefficient frame theorem](../claims/Yin_C_F0385_v2.md#decision-nonselfadjoint-frame-reviewed) also handles pencils whose free evaluation has no bounded inverse.
It gives full-size convergence in probability and whole-dyadic convergence almost surely whenever the active coefficient matrices map each nonzero auxiliary vector onto a spanning family, under either real coefficients and real upper laws or a spanning group of colors with positive definite planar covariance.
For entirely real upper laws the [classification of four reflected coefficient tuples](../claims/Yin_C_F0385_v4.md#decision-real-four-forms-reviewed) permits arbitrary complex coefficients and drift under the same positive frame condition.
The [single nonstandard color theorem](../claims/Yin_C_F0385_v5.md#decision-nonstandard-frame-reviewed) also permits arbitrary complex coefficients as soon as one nonzero coefficient acts on a genuine plane or an oblique line. All colors together supply the frame, and the remaining inputs may have any admissible upper and diagonal laws.
For mixtures of standard real and imaginary upper axes, a [finite test on four coefficient tuples](../claims/Yin_C_F0385_v7.md#decision-axial-separation-reviewed) gives the same conclusion whenever it separates the original and signed-conjugate groups, retaining arbitrary admissible real diagonals.
The [bulk comparison with a degenerate frame](../claims/Yin_C_F0385_v3.md#decision-singular-frame-bulk-reviewed) covers real star pencils and their sum-of-squares models on the indicated open spectral interval, using a stable Dyson solution and the actual low-space observations.
The [rectangular Gram pencil theorem](../claims/Yin_C_F0385_v6.md#decision-rectangular-gram-reviewed) treats matrix-valued rectangular examples, including its stated mixed-support and additional-noise models. For scalar constant blocks the permitted bulk includes the full open Marchenko–Pastur interval.
At boundedly invertible free points the [marked-tail theorem](../claims/Yin_C_F0380_v11.md#decision-parameter-tails-reviewed) gives examples with purely atomic or curved complex upper laws that have no moment of any order greater than two.
Its constant pivot gives the ordinary scalar commutator determinant with the exact factor of three in the channel normalization.
The [signed-window comparison in the open bulk](../claims/Yin_C_F0356_v12.md#decision-coarse-signed-reviewed) allows a common upper moment strictly above \(7/2\) under its reference assumption, or under its free test when the upper components are independent.
For Hermitian pencils, [marked diagonal sites](../claims/Yin_C_F0378_v2.md#decision-marked-sites-reviewed) give full-sequence ordinary convergence at each real energy when selected diagonal laws have positive absolutely continuous components and their coefficients detect every pure channel state.
The [marked upper-edge comparison](../claims/Yin_C_F0378_v3.md#decision-marked-edges-reviewed) proves full-sequence ordinary convergence also for nonselfadjoint pencils under the rank-one real-trace test, permitting arbitrary remaining colors and diagonal laws at only two moments.

For word-chain linearizations of the two [free positive symmetrizer classes](../claims/Yin_C_F0358_v4.md#statement), one deterministic subsequence controls each fixed nonreal parameter outside a deterministic polar set.
For \(P=(c+X)(XY+YX+ZYZ)\) the [fixed nonreal parameter results](../claims/Yin_C_F0360_v1.md#statement) and the [bounded real first-color theorem](../claims/Yin_C_F0361_v1.md#statement) include \(i\) under the stated input hypotheses and transfer with the exact auxiliary trace factor.
The [conditional Hermitian correction](../claims/Yin_C_F0360_v2.md#repair) gives the corresponding full-sequence ordinary limit when the first diagonal is Gaussian and the second color has the specified smoothing law.
The [second-color dilation theorem](../claims/Yin_C_F0365_v1.md#statement) gives the fixed \(i\) limsup for its word-chain pencil with arbitrary finite-variance first and third colors under its stated dilation condition on the middle color.
Under completely arbitrary raw laws the [dyadic strip comparison](../claims/Yin_C_F0365_v2.md#fixed) isolates the remaining sub-polynomial root-distance loss at \(i\).
The [unequal-length cubic theorem](../claims/Yin_C_F0362_v3.md#statement) similarly gives every prescribed shift of its exact scalar linearization in the real two-moment model.

For a tall block pencil, the [least singular value estimate](../claims/Yin_C_F0385_v8.md#decision-tall-wigner-reviewed) survives erasure of a fixed fraction of output sites even with an independent shift of unbounded norm, when each input line has more image directions than there are input channels.
For a square pencil the [two image-dimension bounds](../claims/Yin_C_F0385_v9.md#decision-image-sum-reviewed) give the full ordinary limsup and convergence along all dyadics when the two minimum dimensions sum to more than the channel count and a real scalar substitution is invertible.
This square theorem covers real symmetric data on real inputs and arbitrary complex coefficients with an active planar or oblique-line color.

For arbitrary complex coefficients the [matrix substitution and tight-subspace argument](../claims/Yin_C_F0385_v12.md#decision-combined-blocks-reviewed) gives the ordinary limit in probability through all dimensions and almost surely along all dyadics when every active upper law has planar covariance or lies on an oblique line.
It allows an arbitrary drift, singular scalar substitutions, and an identically zero determinant when the combined tuple has a shrunk subspace.
For Hermitian coefficients the [positive mixed determinant](../claims/Yin_C_F0388_v1.md#decision-positive-mixed-reviewed) permits every original law at a definite real scalar substitution whose imaginary-axis coordinates vanish.
In particular all homogeneous Hermitian pencils satisfy the ordinary limsup at every prescribed nonzero real energy.

## Public literature boundary

The [2026-11-05 primary-source comparison](../ledger/Yin_L_F0062_v1.md#wigner-status) found no theorem or counterexample covering this exact contract and identified explicit related conjectures still discussed in 2026.
It does not certify that this precise finite-variance, fixed-parameter, arbitrary-coupling limsup formulation has already been explicitly named as a public open problem.
The distinction between public source status and the repository's internal results is preserved there.
The contract and selected lifecycle decision are unchanged by this literature assessment.

## Current decision
[Selected decision](#decision-original-affine-limsup-completed)

## Lifecycle and completion

### Decision separated-determinant-objective

| Field | Value |
| --- | --- |
| date | 2026-11-05T03:58 |
| status | active |
| authority | Yin requested separate Tasks for matrix-valued linear-polynomial and scalar-valued polynomial determinants, following the discussion of dimension limsup. |
| reason | The matrix coefficient problem has an independently identifiable analytic obstruction and supplies the scalar determinant problem through exact linearization; the original Brown-measure objective remains separate. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Matrix-pencil determinant question](#contract) | Ordinary normalized determinant limsup equality for arbitrary fixed affine coefficients under fixed-law finite-variance Wigner inputs and arbitrary cross-size couplings. |

### Decision original-affine-limsup-completed

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:47 |
| status | completed |
| authority | Yin selected the original Task for research under its recorded prove-or-counterexample contract. The responsible research agent evaluated the complete proof and the independent contract finding. |
| reason | All finite-variance matrix pencils have the asserted full-dimensional ordinary limsup. Even-dimensional convergence in probability supplies a deterministic witnessing subsequence in the full-rank case. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Original contract and completion criteria](#contract) | All stated fixed laws, within-dimension independence, arbitrary coupling and original mathematical objective. |
| support | [Fixed proof](../claims/Yin_C_F0385_v15.md#statement) | Arbitrary complex affine coefficients, original true laws and diagonals, shrunk and full cases, and the ordinary normalized limsup on every coupling. |
| review | [Independent proof and contract finding](../audits/reviews/Yin_R_F0389_v15.md#all-affine-scalar-contracts) | The independent examiner verified the complete fixed proof against every matrix Task requirement. |
